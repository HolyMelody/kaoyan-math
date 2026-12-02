// Rebuild the GLOBAL window.SEARCH_INDEX (same 131 entries in every desktop page)
// from current section HTML across all desktop pages. Writes identical index to all.
const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'desktop');
const files = fs.readFileSync ? fs.readdirSync(dir).filter(f => f.endsWith('.html') && !f.startsWith('__')) : [];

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

// 1) collect section bodies from every desktop page
const byId = {};
for (const file of files) {
  const html = fs.readFileSync(path.join(dir, file), 'utf8');
  const heads = [];
  const re = /<h([23])[^>]*>[\s\S]*?<a class="heading-anchor" id="([^"]+)"[^>]*><\/a>([\s\S]*?)<\/h\1>/g;
  let mm;
  while ((mm = re.exec(html)) !== null) heads.push({ id: mm[2], start: mm.index, end: re.lastIndex });
  heads.forEach((h, i) => {
    const bodyEnd = i + 1 < heads.length ? heads[i + 1].start : html.indexOf('</main>', h.end);
    if (bodyEnd > h.end) byId[h.id] = html.slice(h.end, bodyEnd);
  });
}
console.log('sections found:', Object.keys(byId).length);

// 2) canonical entry list from index.html, rebuild every text
const p0 = path.join(dir, 'index.html');
let html0 = fs.readFileSync(p0, 'utf8');
const m0 = html0.match(/window\.SEARCH_INDEX=(\[[\s\S]*?\]);<\/script>/);
// entries via tolerant regex: capture whole objects
const objs = [];
const objRe = /\{"theme":"[^"]*","title":"(?:[^"\\]|\\.)*","id":"[^"]*","text":"(?:[^"\\]|\\.)*"\}/g;
let om;
while ((om = objRe.exec(m0[1])) !== null) objs.push(om[0]);
console.log('entries:', objs.length);

let missing = 0, changed = 0;
const entryRe = /("id":"([^"]*)","text":")(?:[^"\\]|\\.)*("\})/;
const newObjs = objs.map(o => {
  const im = o.match(entryRe);
  if (!im) return o;
  const id = im[2];
  const body = byId[id];
  if (!body) { missing++; return o; }
  const t = stripTags(body).slice(0, 240);
  const esc = JSON.stringify(t).slice(1, -1);
  const old = o.slice(im[0].indexOf(im[3]) - 0); // not needed
  const prev = o.match(/"text":"((?:[^"\\]|\\.)*)"/)[1];
  if (esc !== prev) changed++;
  return o.replace(/"text":"(?:[^"\\]|\\.)*"/, '"text":"' + esc + '"');
});
const newIndex = '[' + newObjs.join(',') + ']';
console.log('changed:', changed, 'missing:', missing);

// 3) write identical index into every desktop page
for (const file of files) {
  const p = path.join(dir, file);
  let h = fs.readFileSync(p, 'utf8');
  h = h.replace(/window\.SEARCH_INDEX=\[[\s\S]*?\];<\/script>/, 'window.SEARCH_INDEX=' + newIndex.replace(/</g, '\\u003c') + ';</script>');
  fs.writeFileSync(p, h, 'utf8');
}
console.log('written to', files.length, 'pages');
