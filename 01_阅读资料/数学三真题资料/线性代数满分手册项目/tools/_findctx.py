# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    BASE = BASE.decode('utf-8')
except UnicodeDecodeError:
    BASE = BASE.decode('gbk')
out = []
for f, keys in [('desktop/space.html', ['行最简', '阶梯形', 'span', 'mathbb']),
                ('desktop/quadratic.html', ['Q^TQ', '正交矩阵', 'Gram']),
                ('desktop/structure.html', ['特征向量', 'lambda I-A', '(\\lambda I-A)'])]:
    s = io.open(os.path.join(BASE, f), encoding='utf-8').read()
    for key in keys:
        i = s.find(key)
        while i >= 0:
            out.append(f + ' :: ' + key + ' @' + str(i) + ' :: ' + s[max(0,i-100):i+250])
            i = s.find(key, i + 1)
            if len([x for x in out if x.startswith(f)]) > 40:
                break
io.open(os.path.join(BASE, 'tools', '_ctx.txt'), 'w', encoding='utf-8').write('\n=====\n'.join(out))
print('done', len(out))
