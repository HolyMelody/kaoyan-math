# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
for rel in ['desktop/structure.html','mobile/index.html','source/four-theme-draft/线性代数满分手册_四主题版.html','source/four-theme-draft/03_主题三_不变量特征方向与结构分解.md']:
    s = io.open(os.path.join(BASE,rel), encoding='utf-8').read()
    print((rel + ' | g1:' + str(u'最多能挑几个线性无关的' in s) + ' g0:' + str(u'（几何重数 2=代数重数 2）' in s) + ' r1:' + str(u'特征值原样保留' in s) + ' r0:' + str(u'<p>相似不表示元素相同' in s) + ' rm:' + str(u'相似不表示元素相同' in s)).encode('utf-8'))
