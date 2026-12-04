# -*- coding: utf-8 -*-
# 对比 index.html 与手机版.html 的 body 差异
import io, difflib
d = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
m = '<div id="readProgress">'
a = io.open(d + r'\mobile\index.html', encoding='utf-8').read().split(m, 1)[1].splitlines()
b = io.open(d + r'\概率论满分手册-手机版.html', encoding='utf-8').read().split(m, 1)[1].splitlines()
for line in difflib.unified_diff(b, a, '手机版', 'index', lineterm='', n=1):
    print(line[:300])
