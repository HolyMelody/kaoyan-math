# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io
p = u'C:\\Users\\xyh\\Desktop\\考研\\数学\\_work\\fav_server.py'
s = io.open(p, encoding='utf-8').read()
j = s.find(u'/线代手册/index.html')
io.open('tools/_navctx.txt', 'w', encoding='utf-8').write(s[j-800:j+300])
print('ok')
