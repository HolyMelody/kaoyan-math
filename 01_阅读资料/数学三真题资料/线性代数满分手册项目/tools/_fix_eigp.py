# -*- coding: utf-8 -*-
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
FILES = [os.path.join(BASE, 'mobile', 'index.html'),
         os.path.join(BASE, 'source', 'four-theme-draft', u'线性代数满分手册_四主题版.html'),
         os.path.join(BASE, 'desktop', 'quadratic.html')]
for p in FILES:
    s = io.open(p, encoding='utf-8').read()
    old = u'——4 是二重根。</p>\\(\\lambda=4\\) 是二重根'
    new = u'——4 是二重根。</p>\n<p>\\(\\lambda=4\\) 是二重根'
    if old in s:
        s = s.replace(old, new, 1)
        io.open(p, 'w', encoding='utf-8').write(s)
        print('OK', os.path.basename(p))
    else:
        print('MISS', os.path.basename(p))
