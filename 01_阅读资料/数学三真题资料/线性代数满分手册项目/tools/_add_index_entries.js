const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'desktop');
const ids = {
  space: ['space-lin-sanli', 'space-zero-sanli', 'space-sanli', 'space-rel-sanli'],
  matrix: ['matrix-sanli', 'matrix-sp-sanli'],
  structure: ['structure-sanli', 'structure-eig-sanli', 'structure-poly-sanli', 'structure-eigvec', 'structure-eig3'],
  quadratic: ['quadratic-sanli', 'quadratic-sanli2'],
};
function strip(s) {
  return s.replace(/<[^>]+>/g, ' ')
    .replace(/&[a-z]+;/g, ' ')
    .replace(/\\\(|\\\)|\\\[|\\\]/g, ' ')
    .replace(/\\(?:begin|end)\{[^}]*\}/g, ' ')
    .replace(/\\\\/g, ' ')
    .replace(/\\[a-zA-Z]+/g, ' ')
    .replace(/[{}]/g, ' ')
    .replace(/\s+/g, ' ').trim();
}
const entries = [];
for (const theme in ids) {
  const h = fs.readFileSync(path.join(dir, theme + '.html'), 'utf8');
  for (const id of ids[theme]) {
    const re = new RegExp('<h3><a class="heading-anchor" id="' + id + '"></a>([\\s\\S]*?)</h3>');
    const m = h.match(re);
    if (!m) { console.log('MISS', id); continue; }
    const title = strip(m[1]);
    const start = m.index + m[0].length;
    const rest = h.slice(start);
    const nxt = rest.search(/<h[23]><a class="heading-anchor"/);
    const body = nxt > 0 ? rest.slice(0, nxt) : rest;
    entries.push({ theme: theme, title: title, id: id, text: strip(body).slice(0, 240) });
  }
}
console.log(entries.map(e => e.id + ' | ' + e.title).join('\n'));

// append to index.html canonical SEARCH_INDEX
const p0 = path.join(dir, 'index.html');
let h0 = fs.readFileSync(p0, 'utf8');
const have = new Set([...h0.matchAll(/"id":"([^"]+)"/g)].map(x => x[1]));
const add = entries.filter(e => !have.has(e.id));
const objs = add.map(e => JSON.stringify(e).replace(/</g, '\\u003c'));
if (objs.length) {
  h0 = h0.replace(/window\.SEARCH_INDEX=(\[[\s\S]*?\]);<\/script>/,
    (mm, arr) => 'window.SEARCH_INDEX=' + arr.replace(/\]\s*$/, '') + ',' + objs.join(',') + '];</script>');
  fs.writeFileSync(p0, h0, 'utf8');
}
console.log('appended', objs.length, 'entries to index.html');
