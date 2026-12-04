# -*- coding: utf-8 -*-
import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
p = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\_gen_exercises.py"
d = open(p, encoding='utf-8').read()
n = d.count('\x0c')
d = d.replace('\x0c(X)\x0c', '\\(X\\)')
open(p, 'w', encoding='utf-8').write(d)
print('formfeeds found:', n, 'remaining:', open(p, encoding='utf-8').read().count('\x0c'))
