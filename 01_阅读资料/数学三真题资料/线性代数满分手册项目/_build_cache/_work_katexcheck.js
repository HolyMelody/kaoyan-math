// 校验 HTML 中所有 \(...\) 与 \[...\] 能否被 KaTeX 渲染
const fs = require('fs');
const katex = require('./vendor/katex/katex.min.js');
const files = process.argv.slice(2);
let total = 0, failed = 0;
const MATH = /\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g;
for (const f of files) {
  let html = fs.readFileSync(f, 'utf8')
    .replace(/<script[\s\S]*?<\/script>/gi, '')
    .replace(/<style[\s\S]*?<\/style>/gi, '')
    // 浏览器 textContent 会还原实体，KaTeX 实际收到的是解码后的字符
    .replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')
    .replace(/&quot;/g, '"').replace(/&#39;/g, "'");
  let m, bad = [];
  MATH.lastIndex = 0;
  while ((m = MATH.exec(html))) {
    total++;
    const tex = m[1] !== undefined ? m[1] : m[2];
    const display = m[1] !== undefined;
    try { katex.renderToString(tex, { throwOnError: true, displayMode: display, strict: false }); }
    catch (e) { failed++; bad.push(tex.slice(0, 90).replace(/\s+/g, ' ') + '  << ' + e.message.slice(0, 80)); }
  }
  console.log(f + ' : ' + bad.length + ' failed');
  bad.slice(0, 8).forEach(b => console.log('   ' + b));
}
console.log('TOTAL ' + total + ' formulas, ' + failed + ' failed');
process.exit(failed ? 1 : 0);
