# -*- coding: utf-8 -*-
import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\概率论满分手册-习题册.html"
html = open(F, encoding='utf-8').read()

# ex-moment 章第一张卡完整内容
m = re.search(r'<h2 id="ex-moment">.*?</h2>', html)
seg = html[m.end():]
nxt = seg.find('<h2')
seg = seg[:nxt]
# 第一张卡
c = re.search(r'<div class="exam-card".*?(?=<div class="exam-card"|$)', seg, re.S)
print(c.group(0)[:6000])
print('...CARD LEN', len(c.group(0)))
# 检查是否有 svg/figure
print('svg count in moment seg:', seg.count('<svg'), 'figure:', seg.count('<figure'))
# ex-limit 章结构概览
m2 = re.search(r'<h2 id="ex-limit">.*?</h2>', html)
seg2 = html[m2.end():]
nxt2 = seg2.find('<h2')
seg2 = seg2[:nxt2]
print('limit svg:', seg2.count('<svg'), 'figure:', seg2.count('<figure'))
for mm in re.finditer(r'<div class="exam-card" id="(q-[^"]+)"', seg2):
    print('limit card:', mm.group(1))
# 看看 svg 写法样例（找一个 figure/svg）
fs = re.search(r'<figure.*?</figure>', html, re.S)
if fs: print('FIG SAMPLE:', fs.group(0)[:1500])
