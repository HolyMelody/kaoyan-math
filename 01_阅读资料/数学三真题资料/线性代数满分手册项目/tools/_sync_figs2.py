# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os, re, sys
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    BASE = BASE.decode('utf-8')
except UnicodeDecodeError:
    BASE = BASE.decode('gbk')
DESKTOP = os.path.join(BASE, 'desktop')
TARGET = sys.argv[1]
figs = {}
for page in ['index.html', 'space.html', 'matrix.html', 'structure.html', 'quadratic.html']:
    s = io.open(os.path.join(DESKTOP, page), encoding='utf-8').read()
    for m in re.finditer(r'<div class="figure">.*?</div>', s, re.S):
        hm = re.search(r'<h[23]><a class="heading-anchor" id="([^"]+)"></a>', s[m.end():])
        figs.setdefault(hm.group(1) if hm else '__END__', []).append(m.group(0))
s = io.open(TARGET, encoding='utf-8').read()
n = 0
for anchor, blocks in figs.items():
    if anchor == '__END__':
        continue
    pat = re.compile(r'(<h[23]><a class="heading-anchor" id="' + re.escape(anchor) + r'"></a>)')
    mm = pat.search(s)
    if mm:
        s = s[:mm.start()] + '\n'.join(blocks) + '\n' + s[mm.start():]
        n += len(blocks)
    else:
        print(('MISS ' + anchor).encode('utf-8'))
io.open(TARGET, 'w', encoding='utf-8').write(s)
print(('inserted ' + str(n)).encode('utf-8'))
