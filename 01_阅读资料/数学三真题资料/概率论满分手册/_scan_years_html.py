# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按年份整理.html"
html = open(F, encoding='utf-8').read()
print('len', len(html))
kw = re.compile(r'大数定律|中心极限|切比雪夫|依概率收敛|辛钦|列维|林德伯|频率.*概率|概率.*频率')
for m in kw.finditer(html):
    s = max(0, m.start()-300)
    seg = html[s:m.start()+300]
    txt = re.sub(r'<[^>]+>', ' ', seg)
    txt = re.sub(r'\s+', ' ', txt)
    print('---', txt[:380])
