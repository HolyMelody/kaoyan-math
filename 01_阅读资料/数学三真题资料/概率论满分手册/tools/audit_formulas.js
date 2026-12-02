/* 全项目公式链路审计：node tools/audit_formulas.js [文件或目录...]
 * 方法：模拟浏览器解析（剥离 script/style/pre/code，去掉标签，再还原实体），
 *       逐条提取公式并调用项目内置 KaTeX 的 renderToString({throwOnError:true}) 实渲染。
 *       HTML 产物按浏览器视角检查：未转义的 < 会被当成标签起始，吞掉 \] 与后续正文。
 *       Markdown 源稿按纯文本检查定界符与公式，不做 HTML 标签模拟。
 * 输出：tools/formula_audit_report.md
 */
const fs = require('fs');
const path = require('path');
const katex = require('../vendor/katex/katex.min.js');

const project = path.resolve(__dirname, '..');

function listTargets() {
  const files = [];
  const push = (p) => { if (fs.existsSync(p)) files.push(p); };
  const draft = path.join(project, 'source', 'four-theme-draft');
  ['00_全局导读', '01_主题一_方程组与空间', '02_矩阵及其运算_逆矩阵_伴随矩阵_秩',
   '03_主题三_不变量特征方向与结构分解', '04_主题四_二次型正交与正定']
    .forEach(n => push(path.join(draft, n + '.md')));
  const pageDir = path.join(project, 'source', 'site', 'pages');
  if (fs.existsSync(pageDir)) fs.readdirSync(pageDir).filter(f => f.endsWith('.html')).forEach(f => push(path.join(pageDir, f)));
  push(path.join(project, 'index.html'));
  push(path.join(project, 'mobile', 'index.html'));
  const desk = path.join(project, 'desktop');
  if (fs.existsSync(desk)) fs.readdirSync(desk).filter(f => f.endsWith('.html')).forEach(f => push(path.join(desk, f)));
  const chap = path.join(project, 'chapters');
  if (fs.existsSync(chap)) fs.readdirSync(chap).filter(f => f.endsWith('.html')).forEach(f => push(path.join(chap, f)));
  push(path.join(project, '全局导读.html'));
  push(path.join(project, '精华版', 'index.html'));
  push(path.join(project, 'source', 'desktop-index.template.html'));
  push(path.join(draft, '线性代数满分手册_四主题版.html'));
  return files;
}

function stripNonText(src) {
  return src
    .replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '')
    .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, '')
    .replace(/<pre\b[^>]*>[\s\S]*?<\/pre>/gi, '')
    .replace(/<code\b[^>]*>[\s\S]*?<\/code>/gi, '');
}
function plainText(src) {
  // 先剥离标签（&lt; 等实体中没有裸 <，不会被误剥离），再还原实体
  return stripNonText(src).replace(/<[^>]+>/g, ' ')
    .replace(/&lt;/g, '<').replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&amp;/g, '&');
}
const MOJIBAKE = /[\ufffd]|锟斤拷|锘|ï¿½/g;
// (?<!\\) 排除 LaTeX 换行命令 \\[...] 被误认成 \[ 定界符
const MATH_RE = /(?<!\\)\\\[([\s\S]*?)(?<!\\)\\\]|(?<!\\)\\\(([\s\S]*?)(?<!\\)\\\)/g;
function extractFormulas(text) {
  const out = [];
  const re = new RegExp(MATH_RE.source, 'g');
  let m;
  while ((m = re.exec(text)) !== null) {
    out.push({ tex: (m[1] !== undefined ? m[1] : m[2]).trim(), display: m[1] !== undefined, index: m.index });
  }
  return out;
}
function lineOf(text, offset) { return text.slice(0, offset).split('\n').length; }

function audit(file) {
  const buf = fs.readFileSync(file);
  const src = buf.toString('utf8');
  const isMd = /\.md$/i.test(file);
  const rel = path.relative(project, file);
  const r = { file: rel, bytes: buf.length, errors: [], warnings: [] };
  if (buf[0] === 0xff && buf[1] === 0xfe) r.errors.push('文件为 UTF-16 LE，浏览器按 UTF-8 会乱码');
  const mojibake = (src.match(MOJIBAKE) || []).length;
  if (mojibake) r.errors.push(`乱码/替换字符 ${mojibake} 处`);

  // 构建输入（Markdown 源稿、内容片段）允许公式里直接写 <，按纯文本检查；
  // 只有浏览器会直接打开的 HTML 产物才按"标签剥离"的浏览器视角检查。
  const isSource = isMd || rel.startsWith('source' + path.sep + 'site' + path.sep + 'pages');
  const text = isSource ? src : plainText(src);
  // \ 后直接跟中文才是可疑残留；LaTeX 的 "\ "、\, \; \! 等单字符命令合法，不误报
  const lone = (text.replace(/\\\\/g, '').match(/\\(?=[\u4e00-\u9fff])/g) || []).length;
  if (lone) r.warnings.push(`反斜杠后紧跟中文 ${lone} 处，请人工确认`);

  const count = (re) => (text.match(re) || []).length;
  const c = {
    dOpen: count(/(?<!\\)\\\[/g), dClose: count(/(?<!\\)\\\]/g),
    iOpen: count(/(?<!\\)\\\(/g), iClose: count(/(?<!\\)\\\)/g),
    begin: count(/\\begin\{/g), end: count(/\\end\{/g)
  };
  if (c.dOpen !== c.dClose) r.errors.push(`\\[ 与 \\] 不配对：${c.dOpen} / ${c.dClose}`);
  if (c.iOpen !== c.iClose) r.errors.push(`\\( 与 \\) 不配对：${c.iOpen} / ${c.iClose}`);

  const formulas = extractFormulas(text);
  r.formulaCount = formulas.length;
  r.counts = c;
  formulas.forEach((f) => {
    const b = (f.tex.match(/\\begin\{/g) || []).length, e = (f.tex.match(/\\end\{/g) || []).length;
    if (b !== e) r.errors.push(`第 ${lineOf(text, f.index)} 行环境未闭合（begin ${b}/end ${e}）：${f.tex.slice(0, 90)}`);
    try {
      katex.renderToString(f.tex, { throwOnError: true, displayMode: f.display, strict: false });
    } catch (err) {
      r.errors.push(`第 ${lineOf(text, f.index)} 行 KaTeX 失败：${err.message.replace(/\s+/g, ' ').slice(0, 140)} | ${f.tex.slice(0, 100)}`);
    }
  });
  return r;
}

const targets = process.argv.slice(2).length ? process.argv.slice(2).map(p => path.resolve(p)) : listTargets();
let totalFormula = 0, totalError = 0;
const lines = [
  '# 公式链路审计报告', '',
  `生成时间：${new Date().toLocaleString('zh-CN')}`, '',
  '审计方法：HTML 产物按浏览器视角解析（剥离 script/style/pre/code，去标签，还原实体），Markdown 源稿按纯文本解析；',
  '逐条提取 `\\(...\\)` 与 `\\[...\\]` 公式，调用项目内置 KaTeX `renderToString({throwOnError:true})` 实际渲染。', '',
  '乱码根因复现：公式中未转义的 `<`（如 `r(A)<n`）会被浏览器当作标签起始，吞掉 `\\[` 结束符与后续正文，',
  '因此本审计对 HTML 产物保留"标签剥离"步骤，任何残留的截断公式都会被 KaTeX 判为失败。', ''
];
targets.forEach((file) => {
  if (!fs.existsSync(file)) { lines.push(`- 缺失文件：${file}`); return; }
  const r = audit(file);
  totalFormula += r.formulaCount; totalError += r.errors.length;
  lines.push(`## ${r.file}`, '');
  lines.push(`- 字节 ${r.bytes}；公式 ${r.formulaCount}；定界符 \\[ ${r.counts.dOpen}/${r.counts.dClose}、\\( ${r.counts.iOpen}/${r.counts.iClose}、\\begin ${r.counts.begin}/${r.counts.end}`);
  r.warnings.forEach(w => lines.push(`- 警告：${w}`));
  if (!r.errors.length) lines.push('- 无公式错误');
  else {
    lines.push(`- **错误 ${r.errors.length} 项**`);
    r.errors.slice(0, 12).forEach(e => lines.push(`  - ${e}`));
    if (r.errors.length > 12) lines.push(`  - …… 另有 ${r.errors.length - 12} 项`);
  }
  lines.push('');
});
lines.unshift(`> 汇总：${targets.length} 个文件，${totalFormula} 条公式，${totalError} 项问题。`, '');
const out = path.join(project, 'tools', 'formula_audit_report.md');
fs.writeFileSync(out, lines.join('\n'), 'utf8');
console.log(`审计：${targets.length} 个文件 / ${totalFormula} 条公式 / ${totalError} 项问题 → ${out}`);
if (totalError) process.exitCode = 1;
