# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    BASE = BASE.decode('utf-8')
except UnicodeDecodeError:
    BASE = BASE.decode('gbk')
p = os.path.join(BASE, 'desktop', 'quadratic.html')
s = io.open(p, encoding='utf-8').read()
old = '<div class="display-math">\\[f=(y_1+y_2+y_3)^2-y_2^2-y_3^2+2y_2y_3-3y_2^2+2y_2y_3-y_3^2+2y_2y_3.\\]</div><p>整理：令 \\(z_1=y_1+y_2+y_3\\)，剩余部分继续配方：</p><div class="display-math">\\[f=z_1^2-4y_2^2+4y_2y_3-2y_3^2=z_1^2-(2y_2-y_3)^2-y_3^2.\\]</div><p>令 \\(z_2=2y_2-y_3\\)，\\(z_3=y_3\\)，最终标准形：</p>'
new = '<div class="display-math">\\[f=(y_1+y_2+y_3)^2-(y_2+y_3)^2-3y_2^2+2y_2y_3.\\]</div><p>把 \\(-(y_2+y_3)^2=-y_2^2-2y_2y_3-y_3^2\\) 展开合并，交叉项 \\(2y_2y_3\\) 恰好抵消：</p><div class="display-math">\\[f=z_1^2-4y_2^2-y_3^2,\\qquad z_1=y_1+y_2+y_3.\\]</div><p>剩下的 \\(-4y_2^2-y_3^2\\) 已经是两个负平方项，令 \\(z_2=2y_2\\)，\\(z_3=y_3\\)，最终标准形：</p>'
if old in s:
    s = s.replace(old, new, 1)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('fixed')
else:
    print('MISS')
