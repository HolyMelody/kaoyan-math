# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, re, os
p = u'C:\\Users\\xyh\\Desktop\\考研\\数学\\_work\\fav_server.py'
s = io.open(p, encoding='utf-8').read()
for m in re.finditer(r'/线代手册/[^"\' <>]+', s):
    print(m.group(0).encode('utf-8'))
i = s.find(u'线代手册')
print('first idx', i)
# show context around the card links
j = s.find(u'desktop/index.html')
io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_navctx.txt'), 'w', encoding='utf-8').write(s[j-600:j+900])
