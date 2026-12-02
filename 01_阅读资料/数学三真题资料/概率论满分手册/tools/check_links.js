// 链接检查：扫描项目内 HTML 的 href/src，验证本地文件存在（忽略锚点与外链）。
// 用法: node tools/check_links.js
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, '..');
const DIRS = ['.', 'mobile', 'desktop', '精华版'];
const files = [];
for (const d of DIRS) {
  const abs = path.join(ROOT, d);
  if (!fs.existsSync(abs)) continue;
  for (const f of fs.readdirSync(abs)) {
    if (f.endsWith('.html')) files.push(path.join(abs, f));
  }
}
let bad = 0, total = 0;
const seen = new Set();
for (const file of files) {
  const html = fs.readFileSync(file, 'utf8');
  const re = /(?:href|src)="([^"#]+)(#[^"]*)?"/g;
  let m;
  while ((m = re.exec(html))) {
    const url = m[1];
    if (/^(https?:|mailto:|data:|javascript:)/.test(url)) continue;
    total++;
    const target = path.resolve(path.dirname(file), decodeURIComponent(url));
    const key = file + ' -> ' + url;
    if (seen.has(key)) continue;
    seen.add(key);
    if (!fs.existsSync(target)) {
      bad++;
      console.log('BROKEN', path.relative(ROOT, file), '->', url);
    }
  }
}
console.log('checked', total, 'refs,', bad, 'broken');
process.exit(bad ? 1 : 0);
