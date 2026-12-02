# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
DS = os.path.join(BASE, 'desktop')
# desktop pages: rail-foot add 精华版 link
old_d = u'<a href="../mobile/index.html">手机阅读版 ↗</a>'
new_d = old_d + u'<a href="../精华版/index.html">公式精华版 ↗</a>'
for f in os.listdir(DS):
    if not f.endswith('.html'): continue
    p = os.path.join(DS, f)
    s = io.open(p, encoding='utf-8').read()
    if '精华版' in s: print(('skip ' + f).encode('utf-8')); continue
    if old_d in s:
        io.open(p, 'w', encoding='utf-8').write(s.replace(old_d, new_d, 1))
        print(('OK ' + f).encode('utf-8'))
    else:
        print(('MISS ' + f).encode('utf-8'))
# mobile nav
p = os.path.join(BASE, 'mobile', 'index.html')
s = io.open(p, encoding='utf-8').read()
old_m = u'<a href="../desktop/labs.html">交互实验室</a>'
new_m = old_m + u'<a href="../精华版/index.html">公式精华版</a>'
if '精华版' in s: print('skip mobile')
elif old_m in s:
    io.open(p, 'w', encoding='utf-8').write(s.replace(old_m, new_m, 1))
    print('OK mobile')
else:
    print('MISS mobile')
