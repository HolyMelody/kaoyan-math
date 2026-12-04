# -*- coding: utf-8 -*-
import json, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SRC = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl"
kw = re.compile(r'大数定律|中心极限|切比雪夫|正态近似|频率|二项分布.*近似|泊松.*近似|独立同分布|简单随机样本.*和|样本均值')
hits = []
with open(SRC, encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        if d.get('subject') != '概率论与数理统计':
            continue
        text = (d.get('stem') or '') + ' ' + (d.get('solution') or '') + ' ' + ' '.join(d.get('knowledge_ids') or [])
        if kw.search(text):
            hits.append(d)
for d in hits:
    print('='*15, d['year'], d['number'], d.get('section'), '='*15)
    print('STEM:', (d.get('stem') or '')[:300])
    print('OPTS:', d.get('options'))
    print('ANS:', (d.get('answer') or '')[:200])
    print('KIDS:', d.get('knowledge_ids'))
print('total:', len(hits))
