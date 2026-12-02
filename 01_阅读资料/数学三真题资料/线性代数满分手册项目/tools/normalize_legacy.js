/* 归一化旧版页面（chapters、全局导读、旧桌面模板）的公式链路。
 * 这些页面不再是正式入口，但保留在项目内，必须保证打开时不出现原始 LaTeX 乱码。
 * 用法：node tools/normalize_legacy.js
 */
const fs = require('fs');
const path = require('path');
const project = path.resolve(__dirname, '..');

function escBody(body) {
  return body
    .replace(/&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}
function sanitizeMath(html) {
  return html.replace(/\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g, (m) => {
    const open = m.slice(0, 2), close = m.slice(-2);
    return open + escBody(m.slice(2, -2)) + close;
  });
}

const notice = '<div style="background:#fff8e8;border:1px solid #e6c98a;border-left:4px solid #c98b22;padding:10px 16px;margin:0 0 18px;font:14px/1.7 system-ui,\'Microsoft YaHei\',sans-serif;color:#6b4a13">这是保留的旧版七章页面，仅作资料留存。<b>正式入口已改为四主题版</b>：<a href="../desktop/index.html">电脑互动版</a> · <a href="../mobile/index.html">手机阅读版</a>。</div>';

const targets = [];
const chapterDir = path.join(project, 'chapters');
fs.readdirSync(chapterDir).filter(f => f.endsWith('.html')).forEach(f => targets.push(path.join(chapterDir, f)));
['全局导读.html', 'source/desktop-index.template.html'].forEach(f => {
  const p = path.join(project, f); if (fs.existsSync(p)) targets.push(p);
});

let changed = 0;
targets.forEach((file) => {
  let s = fs.readFileSync(file, 'utf8');
  const before = s;
  // 1. 旧版把定界符写成双反斜杠；只归一化定界符，不动矩阵里的 \\ 换行
  s = s.replace(/\\\\([()\[\]])/g, '\\$1');
  // 2. 公式内部 < > & 实体化，避免 r(A)<n 吞掉结束符
  s = sanitizeMath(s);
  // 3. 移除旧的双反斜杠预处理 onload，改用统一的 KaTeX 初始化
  s = s.replace(/<script\b[^>]*auto-render\.min\.js[^>]*><\/script>/gi,
    '<script src="../vendor/katex/auto-render.min.js"></script>');
  if (!/MATH_INIT_V2/.test(s)) {
    const init = '<script>/* MATH_INIT_V2 */window.addEventListener(\'load\',function(){if(window.renderMathInElement){renderMathInElement(document.body,{delimiters:[{left:\'\\\\(\',right:\'\\\\)\',display:false},{left:\'\\\\[\',right:\'\\\\]\',display:true}],throwOnError:false,ignoredTags:[\'script\',\'noscript\',\'style\',\'textarea\',\'pre\',\'code\',\'option\']});}});</script>';
    s = s.replace(/<\/body>/i, init + '</body>');
  }
  // 4. 清除历史编码损坏留下的替换字符
  s = s.replace(/\ufffd|锟斤拷|锘/g, '');
  // 5. 旧页顶部加导航提示
  if (!/正式入口已改为四主题版/.test(s)) {
    s = s.replace(/<body([^>]*)>/i, (m, attrs) => '<body' + attrs + '>' + notice);
  }
  if (s !== before) { fs.writeFileSync(file, s, 'utf8'); changed++; }
  console.log('归一化：' + path.relative(project, file));
});
console.log(`完成，共处理 ${targets.length} 个旧页，实际改动 ${changed} 个。`);
