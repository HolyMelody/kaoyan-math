const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'desktop');

function stripTags(s) {
  return s.replace(/<[^>]+>/g, ' ')
    .replace(/&[a-z]+;/g, ' ')
    .replace(/\\\(|\\\)|\\\[|\\\]/g, ' ')
    .replace(/\\(?:begin|end)\{[^}]*\}/g, ' ')
    .replace(/\\\\/g, ' ')
    .replace(/\\[a-zA-Z]+/g, ' ')
    .replace(/[{}]/g, ' ')
    .replace(/\s+/g, ' ').trim();
}

// rebuild text for space-s9 from space.html
const sh = fs.readFileSync(path.join(dir, 'space.html'), 'utf8');
const all = [...sh.matchAll(/<h[23][^>]*>[\s\S]*?<\/h[23]>/g)];
let body = '';
for (let i = 0; i < all.length; i++) {
  if (all[i][0].includes('id="space-s9"')) {
    const start = all[i].index + all[i][0].length;
    const next = i + 1 < all.length ? all[i + 1].index : sh.indexOf('</main>', start);
    body = sh.slice(start, next);
    break;
  }
}
const entry = { theme: 'space', title: '为什么需要秩？', id: 'space-s9', text: stripTags(body).slice(0, 240) };
console.log('entry text head:', entry.text.slice(0, 100));

for (const f of fs.readdirSync(dir).filter(x => x.endsWith('.html') && !x.startsWith('__'))) {
  const p = path.join(dir, f);
  let h = fs.readFileSync(p, 'utf8');
  const m = h.match(/window\.SEARCH_INDEX=(\[[\s\S]*?\]);<\/script>/);
  if (!m) continue;
  const idx = JSON.parse(m[1]);
  if (idx.some(e => e.id === 'space-s9')) { console.log(f, 'already has space-s9'); continue; }
  const k = idx.findIndex(e => e.id === 'space-s10');
  idx.splice(k < 0 ? idx.length : k, 0, entry);
  const out = 'window.SEARCH_INDEX=' + JSON.stringify(idx).replace(/</g, '\\u003c') + ';</script>';
  h = h.replace(m[0], out);
  fs.writeFileSync(p, h, 'utf8');
  console.log('patched', f, 'entries:', idx.length);
}
