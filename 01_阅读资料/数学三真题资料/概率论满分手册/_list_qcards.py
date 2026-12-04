# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

FILES = [
 r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\概率选择填空手册.html",
 r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\概率大题手册.html",
]
kw = re.compile(r'大数定律|中心极限|切比雪夫|依概率|辛钦|列维|林德伯')
for F in FILES:
    html = open(F, encoding='utf-8').read()
    name = F.split('\\')[-1]
    print('#'*20, name)
    # 找所有 qcard / 卡片 id
    ids = re.findall(r'id="(q-\d{4}-\d+)"', html)
    print('cards:', ids)
    # 对每个 id，取其块内容看是否含关键词
    for m in re.finditer(r'<div class="qcard" id="(q-\d{4}-\d+)"', html):
        start = m.start()
        nxt = html.find('<div class="qcard"', start+10)
        blk = html[start: nxt if nxt>0 else start+20000]
        if kw.search(blk):
            # 提取题干纯文本
            stem = re.search(r'class="qstem"[^>]*>(.*?)</div>', blk, re.S) or re.search(r'(<p[^>]*>.*?</p>)', blk, re.S)
            txt = re.sub(r'<[^>]+>', ' ', blk[:3000])
            txt = re.sub(r'\s+', ' ', txt)
            print('HIT', m.group(1), '::', txt[:200])
