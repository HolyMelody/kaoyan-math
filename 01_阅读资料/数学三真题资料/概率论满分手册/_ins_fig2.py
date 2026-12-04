# -*- coding: utf-8 -*-
import io

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
src = io.open(BASE + r'\mobile\index.html', encoding='utf-8').read()
i = src.find('aria-label="单位正方形上X+Y')
fs = src.rfind('<figure', 0, i)
fe = src.find('</figure>', i) + 9
FIG = src[fs:fe]
print('fig len', len(FIG))

ANCHOR = 'f_Z(z)=\\begin{cases}z,'   # literal LaTeX in file
for f in ['概率论满分手册-手机版.html', '概率论满分手册-V2.html']:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    k = s.find(ANCHOR)
    if k < 0:
        print('MISS anchor', f); continue
    dpos = s.rfind('<div class="display-math">', 0, k)
    s2 = s[:dpos] + FIG + '\n' + s[dpos:]
    io.open(p, 'w', encoding='utf-8').write(s2)
    print('OK', f, len(s), '->', len(s2))
