// 重建 desktop/*.html 内联的 window.SEARCH_INDEX。
// 扫描每页 main.desktop-book 内 h1/h2/h3（含 .heading-anchor 的 id），
// 主题名 = 文件名（index.html → guide），id 沿用锚点 id。
// 用法: node tools/build_index.js
const fs = require('fs');
const path = require('path');

const DESK = path.join(__dirname, '..', 'desktop');
const files = fs.readdirSync(DESK).filter(f => f.endsWith('.html') && !f.startsWith('__'));

function stripTags(s) {
  return s
    .replace(/<script[\s\S]*?<\/script>/g, ' ')
    .replace(/<style[\s\S]*?<\/style>/g, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&nbsp;/g, ' ')
    .replace(/\s+/g, ' ').trim();
}

const index = [];
const perFile = {};

for (const file of files) {
  const theme = file === 'index.html' ? 'guide' : file.replace(/\.html$/, '');
  const html = fs.readFileSync(path.join(DESK, file), 'utf8');
  const m = html.match(/<main class="desktop-book book">([\s\S]*?)<footer class="page-footer">/);
  if (!m) { console.log('skip (no main):', file); continue; }
  const body = m[1];
  // 找所有 h1/h2/h3 及其锚点 id 与标题
  const headRe = /<h([123])[^>]*>([\s\S]*?)<\/h\1>/g;
  const marks = [];
  let mm;
  while ((mm = headRe.exec(body))) {
    const inner = mm[2];
    const idm = inner.match(/<a class="heading-anchor" id="([^"]+)"><\/a>/);
    const title = stripTags(inner.replace(/<a class="heading-anchor"[^>]*><\/a>/, ''));
    marks.push({ pos: mm.index, end: mm.index + mm[0].length, level: +mm[1], id: idm ? idm[1] : null, title });
  }
  marks.forEach((h, i) => {
    if (!h.id) return;
    const next = marks[i + 1];
    const seg = body.slice(h.end, next ? next.pos : body.length);
    const text = stripTags(seg).slice(0, 3000);
    index.push({ theme, title: h.title, id: h.id, text });
    (perFile[file] = perFile[file] || []).push(h.id);
  });
}

// 注入每个 desktop 页面
for (const file of files) {
  const p = path.join(DESK, file);
  let html = fs.readFileSync(p, 'utf8');
  const payload = 'window.SEARCH_INDEX=' + JSON.stringify(index) + ';';
  if (/window\.SEARCH_INDEX=\[[\s\S]*?\];<\/script>/.test(html)) {
    html = html.replace(/window\.SEARCH_INDEX=\[[\s\S]*?\];<\/script>/, payload + '</script>');
  } else if (html.includes('</body>')) {
    html = html.replace('</body>', '<script>' + payload + '</' + 'script></body>');
  }
  fs.writeFileSync(p, html);
}

console.log('pages:', files.length, 'index entries:', index.length);
for (const f of files) console.log(' ', f, (perFile[f] || []).length, 'heads');
