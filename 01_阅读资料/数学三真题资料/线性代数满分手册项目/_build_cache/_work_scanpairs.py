# -*- coding: utf-8 -*-
import io, re, glob

files = []
for pat in ['desktop/*.html', 'source/site/pages/*.html', 'mobile/*.html', 'source/four-theme-draft/*.html']:
    files += glob.glob(pat)

LP = re.compile(r'\\\(')
for f in sorted(set(files)):
    h = io.open(f, encoding='utf-8').read()
    h = re.sub(r'<script[\s\S]*?</script>', '', h)
    bad = []
    for m in LP.finditer(h):
        s = m.end()
        e = h.find('\\)', s)
        if e < 0:
            bad.append(('NO_CLOSE', h[s:s+60]))
            continue
        inner = h[s:e]
        if '</' in inner or '<' in inner or u'。' in inner or u'，' in inner or len(inner) > 300:
            bad.append((inner[:80].replace('\n', ' '), len(inner)))
    if bad:
        print('=====', f, len(bad))
        for b in bad[:8]:
            print('   ', b)
