# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

FILES = [
 r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\概率选择填空手册.html",
 r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\概率大题手册.html",
 r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\概率突击手册.html",
 r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\母题精练手册.html",
]
kw = re.compile(r'大数定律|中心极限|切比雪夫|依概率|辛钦|列维|林德伯|频率')
for F in FILES:
    try:
        html = open(F, encoding='utf-8').read()
    except Exception as e:
        print('ERR', F, e); continue
    print('#'*20, F.split('\\')[-1], 'len', len(html))
    # 找题目标识：通常形如 1989年第5题 或 id
    for m in kw.finditer(html):
        s = max(0, m.start()-400)
        seg = html[s:m.start()+400]
        # 提取年份题号
        ids = re.findall(r'(19|20)\d{2}\s*年?\s*第?\s*\d+\s*题|q-\d{4}-\d+|id="[^"]*\d{4}[^"]*"', seg)
        txt = re.sub(r'<[^>]+>', ' ', seg)
        txt = re.sub(r'\s+', ' ', txt)
        print('--- ids:', ids[:3])
        print('   ', txt[:330])
