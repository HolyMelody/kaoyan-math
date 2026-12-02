# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
FILES = [os.path.join(BASE, 'mobile', 'index.html'),
         os.path.join(BASE, 'source', 'four-theme-draft', u'线性代数满分手册_四主题版.html'),
         os.path.join(BASE, 'desktop', 'quadratic.html')]
M4 = os.path.join(BASE, 'source', 'four-theme-draft', u'04_主题四_二次型正交与正定.md')

OLD = (u'\\[ \\det(\\lambda I-A)=(\\lambda-4)\\bigl[(\\lambda-3)^2-(-1)(-1)\\bigr]'
       u'=(\\lambda-4)(\\lambda^2-6\\lambda+8)=(\\lambda-4)^2(\\lambda-2). \\]')
NEW = (u'\\[ \\begin{aligned} \\det(\\lambda I-A)&=(\\lambda-4)\\bigl[(\\lambda-3)^2-(-1)(-1)\\bigr] \\\\'
       u'&=(\\lambda-4)(\\lambda^2-6\\lambda+8)=(\\lambda-4)^2(\\lambda-2). \\end{aligned} \\]')
OLD_MD = OLD  # md 用同样的 \[ \]

for p in FILES + [M4]:
    s = io.open(p, encoding='utf-8').read()
    if OLD in s:
        s = s.replace(OLD, NEW, 1)
        io.open(p, 'w', encoding='utf-8').write(s)
        print('OK', os.path.basename(p))
    else:
        print('MISS', os.path.basename(p))
