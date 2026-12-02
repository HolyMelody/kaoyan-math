# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
s = io.open(os.path.join(BASE,'desktop','structure.html'), encoding='utf-8').read()
body = s.split(u'window.SEARCH_INDEX')[0]
for kw in [u'几何重数', u'代数重数', u'保持特征值', u'特征值不变', u'相似']:
    i = 0; hits = []
    while True:
        i = body.find(kw, i)
        if i < 0: break
        hits.append(i); i += 1
    print((kw + ' -> ' + str(hits[:8])).encode('utf-8'))
