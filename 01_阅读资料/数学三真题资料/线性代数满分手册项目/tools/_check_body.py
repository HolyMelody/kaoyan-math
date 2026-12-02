# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
files = [
 os.path.join(BASE,'desktop','space.html'),
 os.path.join(BASE,'mobile','index.html'),
 os.path.join(BASE,'source','four-theme-draft','线性代数满分手册_四主题版.html'),
 os.path.join(BASE,'desktop','quadratic.html'),
 os.path.join(BASE,'desktop','structure.html'),
]
terms = [u'转置', u'属于', u'张成', u'单位化', u'Gram', u'行最简形']
for f in files:
    s = io.open(f, encoding='utf-8').read()
    body = s.split(u'window.SEARCH_INDEX')[0]
    idx = s.split(u'window.SEARCH_INDEX')[-1]
    row = [os.path.basename(f)]
    for t in terms:
        row.append('%s:%s/%s' % (t, t in body, t in idx))
    print(' | '.join(row).encode('utf-8'))
