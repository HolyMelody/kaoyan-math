# -*- coding: utf-8 -*-
import json, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SRC = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl"
# 找可能考极限定理但没写明关键词的：含"近似""正态分布""二项"的选择/填空概率题
kw = re.compile(r'近似|正态分布|中心极限|大数定律|切比雪夫|二项分布|二项分布|独立同分布')
with open(SRC, encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        if d.get('subject') != '概率论与数理统计':
            continue
        if d.get('section') not in ('选择题','填空题'):
            continue
        stem = d.get('stem') or ''
        kids = ' '.join(d.get('knowledge_ids') or [])
        if re.search(r'limit\.|clt|lln|大数|中心极限', kids):
            tag = 'KID'
        elif kw.search(stem):
            tag = 'STEM'
        else:
            continue
        print(f"{d['year']} {d['number']} {d.get('section')} [{tag}] kids={kids}")
        print('   ', stem[:150].replace('\n',' '))
