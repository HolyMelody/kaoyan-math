# -*- coding: utf-8 -*-
import io, re

LP = re.compile(r'\\\(')
RP = re.compile(r'\\\)')

for f in ['source/site/pages/guide.html', 'source/site/pages/matrix.html', 'source/site/pages/space.html']:
    h = io.open(f, encoding='utf-8').read()
    def fixsvg(m):
        s = m.group(0)
        s = LP.sub('(', s)
        s = RP.sub(')', s)
        return s
    h2 = re.sub(r'<svg[\s>][\s\S]*?</svg>', fixsvg, h)
    io.open(f, 'w', encoding='utf-8').write(h2)
    print(f, h != h2)
