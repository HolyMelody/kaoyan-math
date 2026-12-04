# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三新结构模拟卷.html"
html = open(F, encoding='utf-8').read()
print('len', len(html))
# 找卡片/题目块：打印所有题目标题行与是否概率
for m in re.finditer(r'<h[34][^>]*>(.*?)</h[34]>', html, re.S):
    t = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    if re.search(r'概率|随机|期望|方差|大数|中心极限|切比雪夫|正态|独立同分布', t):
        print('H:', t[:120])
# 也扫含概率关键词的段落上下文
for kw in ['大数定律','中心极限','切比雪夫','依概率','正态近似']:
    for m in re.finditer(kw, html):
        s = max(0, m.start()-200)
        print('---KW', kw, 'at', m.start())
        print(re.sub(r'\s+',' ', html[s:m.start()+200])[:400])
        break
