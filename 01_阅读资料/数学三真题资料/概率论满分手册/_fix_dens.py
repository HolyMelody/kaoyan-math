# -*- coding: utf-8 -*-
import io
BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']
OLD = r'的正方形（边长 \(\sqrt2\)，面积 2），密度恒为 \(\frac12\)。'
NEW = r'的正方形（边长 \(\sqrt2\)，面积 \(S_D=2\)）。均匀分布的密度是"总面积的倒数"：\(f=1/S_D=\frac12\)，处处相同。'
for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    if OLD not in s:
        print('MISS', f); continue
    s = s.replace(OLD, NEW, 1)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('OK', f)
