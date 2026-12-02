/* 全站唯一构建入口：node tools/build_site.js
 * 生成：根入口、移动书籍版、桌面四主线 5 页、交互实验室、真题与自测、搜索索引、真题数据。
 *
 * 公式安全策略（针对用户反馈的乱码）：
 *   内容源里公式照常写 \(...\) / \[...\]，允许出现 r(A)<n 这类小于号；
 *   写入 HTML 前统一把公式内部的 < > & 转成实体。浏览器解析后 textContent 还原为
 *   原始 LaTeX，KaTeX 自动渲染读到的是正确公式；而 < 不会再被当成标签起始吞掉 \]。
 *   生成后逐条交给项目内置 KaTeX 实渲染，任何一条失败即中止构建。
 */
const fs = require('fs');
const path = require('path');
const katex = require('../vendor/katex/katex.min.js');

const project = path.resolve(__dirname, '..');
const pagesDir = path.join(project, 'source', 'site', 'pages');
const draftDir = path.join(project, 'source', 'four-theme-draft');
const desktopDir = path.join(project, 'desktop');
const mobileDir = path.join(project, 'mobile');
const dataDir = path.join(project, 'data');
const examSource = null;

const THEMES = [
  { id: 'guide', file: 'guide', title: '全局导读', short: '全局导读' },
  { id: 'space', file: 'space', title: '方程组与空间', short: '方程组与空间' },
  { id: 'matrix', file: 'matrix', title: '矩阵与线性变换', short: '矩阵与线性变换' },
  { id: 'structure', file: 'structure', title: '不变量、特征方向与结构分解', short: '不变量与结构分解' },
  { id: 'quadratic', file: 'quadratic', title: '二次型、正交与正定', short: '二次型与正定' }
];
const EXTRA = [{ id: 'labs', file: 'labs', title: '交互实验室', short: '交互实验室' }];

/* ---------- 公式安全化 ---------- */
function escFormulaBody(body) {
  return body
    .replace(/&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}
// (?<!\\) 排除 LaTeX 换行命令 \\[...]（如 \\begin{pmatrix}...\\[8pt]）被误认成 \[ 定界符
const MATH_RE = /(?<!\\)\\\[([\s\S]*?)(?<!\\)\\\]|(?<!\\)\\\(([\s\S]*?)(?<!\\)\\\)/g;
function sanitizeMath(html) {
  return html.replace(MATH_RE, (m) => {
    const open = m.slice(0, 2), close = m.slice(-2);
    return open + escFormulaBody(m.slice(2, -2)) + close;
  });
}
function decodeEntities(s) {
  return s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&amp;/g, '&');
}
function collectFormulas(html) {
  const out = [];
  const re = new RegExp(MATH_RE.source, 'g');
  let m;
  while ((m = re.exec(html)) !== null) {
    out.push({ tex: decodeEntities(m[1] !== undefined ? m[1] : m[2]), display: m[1] !== undefined });
  }
  return out;
}
function gate(file, html, bag) {
  // 门禁只扫描正文：内联搜索索引是 JSON，其中的 \\( 是转义字符，不是公式
  const body = html.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '')
                   .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, '');
  const formulas = collectFormulas(body);
  let failed = 0;
  formulas.forEach((f) => {
    const b = (f.tex.match(/\\begin\{/g) || []).length;
    const e = (f.tex.match(/\\end\{/g) || []).length;
    if (b !== e) { failed++; bag.push(`${file}: 公式环境未闭合（begin ${b}/end ${e}）：${f.tex.slice(0, 80)}`); }
    try {
      katex.renderToString(f.tex, { throwOnError: true, displayMode: f.display, strict: false });
    } catch (err) {
      failed++;
      bag.push(`${file}: KaTeX 失败 ${err.message.replace(/\s+/g, ' ').slice(0, 110)} | ${f.tex.slice(0, 100)}`);
    }
  });
  bag.count = (bag.count || 0) + formulas.length;
  bag.failed = (bag.failed || 0) + failed;
  return formulas.length;
}

/* ---------- Markdown → HTML（移动版书稿） ---------- */
function escapeHtml(v) { return v.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
function inlineMd(value) {
  const formulas = [];
  let text = value.replace(/\\\([\s\S]*?\\\)|\$[^$\n]+\$/g, (m) => {
    formulas.push(m);
    return '\u0001M' + (formulas.length - 1) + '\u0001';
  });
  text = escapeHtml(text).replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>').replace(/`([^`]+)`/g, '<code>$1</code>');
  return text.replace(/\u0001M(\d+)\u0001/g, (_, n) => formulas[Number(n)] ?? '');
}
function renderMarkdown(markdown) {
  const lines = markdown.replace(/\r\n/g, '\n').split('\n');
  const html = [];
  let para = [], list = [], quote = [], code = [], math = [];
  let inCode = false, inMath = false, mathFence = '';
  const flushAll = () => {
    if (para.length) { html.push('<p>' + inlineMd(para.join(' ')) + '</p>'); para = []; }
    if (list.length) { const tag = list.ordered ? 'ol' : 'ul'; html.push('<' + tag + '>' + list.items.map(i => '<li>' + inlineMd(i) + '</li>').join('') + '</' + tag + '>'); list = []; }
    if (quote.length) { html.push('<blockquote>' + inlineMd(quote.join(' ')) + '</blockquote>'); quote = []; }
  };
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i], t = line.trim();
    if (inCode) { if (t === '~~~' || t === '```') { inCode = false; html.push('<pre><code>' + escapeHtml(code.join('\n')) + '</code></pre>'); code = []; } else code.push(line); continue; }
    if (inMath) {
      if (mathFence === '$$' ? t === '$$' : /\\\]/.test(t)) {
        const tail = t.replace(/\\\].*$/, '');
        if (tail) math.push(tail);
        math.push(mathFence === '$$' ? '$$' : '\\]');
        inMath = false;
        html.push('<div class="display-math">' + math.join('\n') + '</div>'); math = [];
      } else math.push(line);
      continue;
    }
    if (t === '~~~' || t === '```') { flushAll(); inCode = true; continue; }
    if (t === '\\[' || t === '$$') { flushAll(); inMath = true; mathFence = t; math.push(t); continue; }
    if (/^\\\[[\s\S]*\\\]$/.test(t)) { flushAll(); html.push('<div class="display-math">' + t + '</div>'); continue; }
    if (/^\|/.test(t)) {
      flushAll();
      const rows = [line];
      while (i + 1 < lines.length && /^\|/.test(lines[i + 1].trim())) { i++; rows.push(lines[i]); }
      const cells = rows.filter(r => r.trim().startsWith('|')).map(r => r.trim().slice(1, -1).split('|').map(c => c.trim()));
      if (cells.length >= 2) {
        html.push('<div class="table-scroll"><table><thead><tr>' + cells[0].map(c => '<th>' + inlineMd(c) + '</th>').join('') + '</tr></thead><tbody>' + cells.slice(2).map(r => '<tr>' + r.map(c => '<td>' + inlineMd(c) + '</td>').join('') + '</tr>').join('') + '</tbody></table></div>');
      }
      continue;
    }
    const h = line.match(/^(#{1,4})\s+(.+)$/);
    if (h) { flushAll(); html.push('<h' + h[1].length + '>' + inlineMd(h[2]) + '</h' + h[1].length + '>'); continue; }
    if (/^>\s?/.test(t)) { quote.push(t.replace(/^>\s?/, '')); continue; }
    const b = line.match(/^\s*-\s+(.+)$/);
    if (b) { if (!list.length) list = { ordered: false, items: [] }; list.items.push(b[1]); continue; }
    const o = line.match(/^\s*\d+[.、]\s+(.+)$/);
    if (o) { if (!list.length) list = { ordered: true, items: [] }; list.items.push(o[1]); continue; }
    if (!t) { flushAll(); continue; }
    para.push(t);
  }
  flushAll();
  if (inMath) throw new Error('源稿存在未闭合显示公式块：' + math.slice(0, 2).join(' ').slice(0, 100));
  return html.join('\n');
}

/* ---------- 搜索索引 ---------- */
function stripTags(s) {
  return s.replace(/<[^>]+>/g, ' ')
    .replace(/&[a-z]+;/g, ' ')
    .replace(/\\\(|\\\)|\\\[|\\\]/g, ' ')   // 索引里不保留定界符，避免 JSON 转义干扰
    .replace(/\\(?:begin|end)\{[^}]*\}/g, ' ')
    .replace(/\\\\/g, ' ')
    .replace(/\\[a-zA-Z]+/g, ' ')          // 只保留公式中的文字与数字，不留 LaTeX 命令
    .replace(/[{}]/g, ' ')
    .replace(/\s+/g, ' ').trim();
}
function buildIndex(pageId, html) {
  const out = [];
  const re = /<(h[23])[^>]*>([\s\S]*?)<\/\1>/g;
  let m, last = 0;
  const heads = [];
  while ((m = re.exec(html)) !== null) heads.push({ tag: m[1], title: stripTags(m[2]), start: m.index, end: re.lastIndex });
  heads.forEach((h, i) => {
    const body = html.slice(h.end, i + 1 < heads.length ? heads[i + 1].start : html.length);
    out.push({ theme: pageId, id: 'sec-' + pageId + '-' + i, title: h.title, text: stripTags(body).slice(0, 240) });
  });
  return out;
}

/* ---------- 桌面页模板 ---------- */
function navHtml(active) {
  return THEMES.map(t => `<a class="${t.id === active ? 'active' : ''}" href="${t.id === 'guide' ? 'index.html' : t.id + '.html'}">${t.short}</a>`).join('')
    + EXTRA.map(t => `<a class="extra ${t.id === active ? 'active' : ''}" href="${t.id}.html">${t.short}</a>`).join('');
}
function railHtml(active) {
  return THEMES.map((t, i) => `<a href="${t.id === 'guide' ? 'index.html' : t.id + '.html'}#top" class="${t.id === active ? 'active' : ''}"><span>${String(i).padStart(2, '0')}</span>${t.short}</a>`).join('')
    + `<div class="rail-split">工具</div>`
    + EXTRA.map(t => `<a href="${t.id}.html" class="${t.id === active ? 'active' : ''}"><span>→</span>${t.short}</a>`).join('');
}
function desktopPage(page, content, index, title) {
  const pageTitle = title || page.title;
  return `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${pageTitle}｜考研数学三线性代数·电脑互动版</title>
<link rel="stylesheet" href="../vendor/katex/katex.min.css">
<link rel="stylesheet" href="../assets/css/book.css">
<link rel="stylesheet" href="../assets/css/desktop.css">
<script src="../vendor/katex/katex.min.js"><\/script>
<script src="../vendor/katex/auto-render.min.js"><\/script>
</head><body class="desktop" data-page="${page.id}">
<header class="desktop-header"><a class="brand" href="../index.html">线性代数<span>满分手册</span></a><nav class="theme-nav">${navHtml(page.id)}</nav><div class="header-tools"><button id="openSearch" title="全局搜索（Ctrl+K）">⌕ 搜索 <kbd>Ctrl K</kbd></button><button id="toggleFilters" title="内容分层筛选">筛选</button><button id="printPage" title="打印本页">打印</button></div></header>
<div class="desktop-layout">
<aside class="chapter-rail"><div class="rail-label">四主线 · 学习路径</div><nav>${railHtml(page.id)}</nav><div class="rail-foot"><a href="../mobile/index.html">手机连续阅读版 ↗</a><a href="../index.html">返回项目入口</a><span id="localProgress">进度保存在本机</span></div></aside>
<main class="desktop-book book" id="content"><a id="top"></a>
${content}
<footer class="page-footer">考研数学三 · 四主题系统版　|　图示辅助理解，定义与代数推导为准　|　所有资源本地离线</footer></main>
<aside class="section-toc"><div class="toc-title">本页目录</div><nav id="sectionLinks"></nav><div class="filter-panel" id="filterPanel" hidden><b>内容分层</b><label><input type="checkbox" id="showExtension" checked> 显示理解拓展（C 层）</label><label><input type="checkbox" id="onlyCore" > 只看 ★★★★ 以上核心</label><b>真题年份</b><select id="yearFilter"><option value="all">全部年份</option></select></div><div class="qa-indicator" id="formulaStatus">公式校验中…</div></aside>
</div>
<dialog id="searchDialog"><form method="dialog"><input id="globalSearch" autocomplete="off" placeholder="搜索概念、公式、考点、真题年份……"><button>关闭</button></form><div id="searchResults"></div></dialog>
<script>window.SEARCH_INDEX=${JSON.stringify(index).replace(/</g, '\\u003c')};<\/script>
<script src="../assets/js/labs-engine.js"><\/script>
<script src="../assets/js/desktop-app.js"><\/script>
</body></html>`;
}

/* ---------- 移动版 ---------- */
function mobilePage(body, title) {
  return `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title>
<link rel="stylesheet" href="../vendor/katex/katex.min.css">
<link rel="stylesheet" href="../assets/css/book.css">
<link rel="stylesheet" href="../assets/css/mobile-book.css">
<script src="../vendor/katex/katex.min.js"><\/script>
<script src="../vendor/katex/auto-render.min.js"><\/script>
</head><body><main class="book"><nav class="book-nav"><a href="../index.html">项目入口</a><span>移动书籍版</span><button id="tocToggle" type="button">目录</button></nav><aside id="bookToc" class="book-toc" hidden></aside>
<div class="eyebrow">考研数学三 · 线性代数</div>
${body}
</main><script>window.addEventListener('load',function(){if(window.renderMathInElement){renderMathInElement(document.body,{delimiters:[{left:'\\\\(',right:'\\\\)',display:false},{left:'\\\\[',right:'\\\\]',display:true}],throwOnError:false,ignoredTags:['script','noscript','style','textarea','pre','code','option']});}var toc=document.getElementById('bookToc'),toggle=document.getElementById('tocToggle');document.querySelectorAll('main.book h1,main.book h2,h3').forEach(function(h,i){if(!h.id)h.id='section-'+i;var a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;toc.appendChild(a);});toggle.addEventListener('click',function(){toc.hidden=!toc.hidden;});});<\/script></body></html>`;
}

function rootPage() {
  return `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>考研数学三 · 线性代数满分手册</title><style>
body{margin:0;background:#eef2f5;color:#183953;font:16px/1.8 system-ui,"Microsoft YaHei",sans-serif}.wrap{max-width:1000px;margin:0 auto;padding:52px 22px}.hero{background:linear-gradient(120deg,#103452,#0b7d78);color:#fff;border-radius:18px;padding:34px 38px}.hero h1{margin:0 0 10px;font-size:32px}.hero p{margin:0;opacity:.9}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;margin-top:22px}.card{background:#fff;border:1px solid #d9e2e9;border-radius:12px;padding:22px;box-shadow:0 8px 20px #18395312}.card h2{margin:0 0 8px;font-size:20px}.card p{color:#54687d;font-size:14px;margin:0 0 10px}.card a{display:inline-block;margin-top:8px;color:#0b7d78;font-weight:700;text-decoration:none}.themes{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin-top:22px}.theme{background:#fff;border:1px solid #d9e2e9;border-left:4px solid #0b7d78;border-radius:8px;padding:14px 16px}.theme b{display:block;color:#103452}.theme small{color:#637285}.small{color:#637285;font-size:14px;margin-top:24px}</style></head><body><main class="wrap"><section class="hero"><h1>考研数学三 · 线性代数满分手册</h1><p>四条主线、同一套内容语义：连续阅读版适合通读，电脑互动版适合动手验证与真题训练。全部资源本地离线。</p></section><section class="grid"><article class="card"><h2>电脑互动版</h2><p>四主线结构、知识关系图、11 个可操作实验、真题案例与自测、全局搜索与分层筛选。</p><a href="desktop/index.html">打开电脑互动版 →</a></article><article class="card"><h2>手机连续阅读版</h2><p>四主题书稿连续排版，公式紧凑不截断，浮层目录，适合通读与复习。</p><a href="mobile/index.html">打开手机阅读版 →</a></article></section><div class="themes"><div class="theme"><b>01 方程组与空间</b><small>解的存在性、列空间、零空间、秩、基础解系</small></div><div class="theme"><b>02 矩阵与线性变换</b><small>操作观、复合、逆、初等矩阵、伴随、秩</small></div><div class="theme"><b>03 不变量与结构分解</b><small>行列式、迹、特征值、相似、对角化</small></div><div class="theme"><b>04 二次型、正交与正定</b><small>合同、正交变换、标准形、惯性指数、正定</small></div></div><p class="small">正式文件全部位于本项目目录内；公式使用项目内置 KaTeX，无 CDN 依赖。制作说明见 制作说明.md，公式审计报告见 tools/formula_audit_report.md。</p></main></body></html>`;
}

/* ---------- 真题数据（来自本地已核实的定位文件） ---------- */
function buildExamData() {
  if (!examSource || !fs.existsSync(examSource)) return null;
  const rows = fs.readFileSync(examSource, 'utf8').trim().split('\n')
    .map(l => { try { return JSON.parse(l); } catch (e) { return null; } })
    .filter(q => q && q.subject === '线性代数');
  return rows.map(q => ({
    key: q.question_key, year: q.year, number: q.number, section: q.section,
    difficulty: q.difficulty_level,
    main: (q.main_points || []).map(p => ({ id: p.knowledge_id, title: p.knowledge_title })),
    integrated: (q.integrated_points || []).map(p => p.knowledge_title),
    chain: q.solution_chain || '', first: q.first_action || '',
    verify: q.verification_status || ''
  }));
}

/* ---------- 真题表 ---------- */
function examTableHtml(exams) {
  if (!exams || !exams.length) return '<p>未找到真题定位数据。</p>';
  const rows = exams.slice().sort((a, b) => b.year - a.year || a.number - b.number).map((q) => {
    const points = q.main.map(p => p.title).join('、');
    const integ = q.integrated.length ? q.integrated.join('、') : '—';
    return `<tr class="exam-row" data-year="${q.year}"><td>${q.year}</td><td>${q.number}</td><td>${q.section}</td><td>${points}</td><td>${q.difficulty || '—'}</td><td><details><summary>展开解题主链</summary><p><b>第一动作：</b>${escapeHtml(q.first)}</p><p><b>主链：</b>${escapeHtml(q.chain)}</p><p><b>综合考点：</b>${escapeHtml(integ)}　·　核验：${escapeHtml(q.verify)}</p></details></td></tr>`;
  }).join('');
  return `<div class="table-scroll exam-table-wrap"><table class="exam-table"><thead><tr><th>年份</th><th>题号</th><th>题型</th><th>主考点</th><th>难度</th><th>解题主链</th></tr></thead><tbody>${rows}</tbody></table></div>`;
}

/* ---------- 主构建 ---------- */
function buildAll() {
  const bag = [];
  fs.mkdirSync(desktopDir, { recursive: true });
  fs.mkdirSync(mobileDir, { recursive: true });
  fs.mkdirSync(dataDir, { recursive: true });

  // 1. 内容片段 → 桌面页
  const exams = null;
  let index = [];
  THEMES.concat(EXTRA).forEach((page) => {
    const src = path.join(pagesDir, page.file + '.html');
    if (!fs.existsSync(src)) throw new Error('缺少内容片段：' + src);
    let content = sanitizeMath(fs.readFileSync(src, 'utf8'));
    if (page.id === 'review') content = content.replace('<!--EXAM_TABLE-->', examTableHtml(exams));
    const idx = buildIndex(page.id, content);
    index = index.concat(idx);
    const html = desktopPage(page, content, index, page.title + '｜电脑互动版');
    gate('desktop/' + (page.id === 'guide' ? 'index' : page.id) + '.html', html, bag);
    fs.writeFileSync(path.join(desktopDir, (page.id === 'guide' ? 'index' : page.id) + '.html'), html, 'utf8');
  });

  // 2. 移动版书稿
  const mdSources = ['00_全局导读', '01_主题一_方程组与空间', '02_矩阵及其运算_逆矩阵_伴随矩阵_秩', '03_主题三_不变量特征方向与结构分解', '04_主题四_二次型正交与正定'];
  const md = mdSources.map(n => fs.readFileSync(path.join(draftDir, n + '.md'), 'utf8')).join('\n\n');
  const mobileBody = sanitizeMath(renderMarkdown(md));
  const mobileHtml = mobilePage(mobileBody, '考研数学三·线性代数满分手册｜四主题系统版');
  gate('mobile/index.html', mobileHtml, bag);
  fs.writeFileSync(path.join(mobileDir, 'index.html'), mobileHtml, 'utf8');
  // 书稿 HTML 同步保留一份，便于单文件分发
  fs.writeFileSync(path.join(draftDir, '线性代数满分手册_四主题版.html'), mobileHtml
    .replace(/\.\.\/assets\/css\//g, '../../assets/css/')
    .replace(/\.\.\/vendor\//g, '../../vendor/'), 'utf8');

  // 3. 搜索索引 / 真题数据 / 根入口
  fs.writeFileSync(path.join(dataDir, 'search-index.json'), JSON.stringify(index), 'utf8');
  if (exams) fs.writeFileSync(path.join(dataDir, 'exams.json'), JSON.stringify(exams, null, 1), 'utf8');
  fs.writeFileSync(path.join(project, 'index.html'), rootPage(), 'utf8');

  // 4. 报告
  const report = [
    '# 站点构建报告', '', `构建时间：${new Date().toLocaleString('zh-CN')}`,
    '', `- 桌面页：${THEMES.length + EXTRA.length} 页（含交互实验室、真题与自测）`,
    `- 搜索索引条目：${index.length}`,
    `- 真题定位记录：${exams ? exams.length + ' 条（2016—2026 线性代数，来自本地已核对数据）' : '未找到源数据'}`,
    `- 公式门禁：共 ${bag.count} 条公式，失败 ${bag.failed} 条`,
    '', '## 公式安全化说明', '',
    '所有内容源中的 `\\(...\\)` 与 `\\[...\\]` 在写入 HTML 前，其内部的 `<`、`>`、`&` 被转成实体。',
    '浏览器的 textContent 会还原为原始 LaTeX，KaTeX 自动渲染因此得到正确公式；',
    '同时避免 `r(A)<n` 中的 `<` 被当作标签起始、吞掉 `\\[` 结束符与后续正文（这正是此前乱码的根因）。',
    '', '## 门禁错误', '', bag.length ? bag.map(x => '- ' + x).join('\n') : '- 无'
  ].join('\n');
  fs.writeFileSync(path.join(__dirname, 'build_report.md'), report, 'utf8');

  if (bag.failed) { console.error(`构建中止：${bag.failed} 条公式无法渲染，详见 tools/build_report.md`); process.exit(1); }
  console.log(`构建完成：桌面 ${THEMES.length + EXTRA.length} 页、移动版、根入口；公式 ${bag.count} 条全部通过 KaTeX 实渲染；索引 ${index.length} 条；真题 ${exams ? exams.length : 0} 条。`);
}

module.exports = { buildAll, sanitizeMath, renderMarkdown, collectFormulas };
if (require.main === module) buildAll();

