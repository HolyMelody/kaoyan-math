# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
for rel in ['desktop/structure.html','mobile/index.html','source/four-theme-draft/线性代数满分手册_四主题版.html']:
    s = io.open(os.path.join(BASE,rel), encoding='utf-8').read()
    body = s.split(u'window.SEARCH_INDEX')[0]
    i = body.find(u'相似是同一个操作换坐标')
    print(('=== '+rel).encode('utf-8'))
    print(body[i-260:i+80].encode('utf-8'))
    print('eigvec body:', u'structure-eigvec' in body, '| eig3 body:', u'structure-eig3' in body)
