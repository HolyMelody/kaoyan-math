# -*- coding: utf-8 -*-
import io, sys, re, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SRC = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl"
kw = re.compile(r'依概率|依分布|极限定理|大数定律|中心极限|切比雪夫|频率收敛|相合')
with open(SRC, encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        if d.get('subject') != '概率论与数理统计':
            continue
        text = ' '.join(str(d.get(k) or '') for k in ('stem','solution','answer')) + ' ' + ' '.join(d.get('knowledge_ids') or [])
        if kw.search(text):
            print(f"{d['year']} {d['number']} {d.get('section')}")
            print('   ST:', (d.get('stem') or '')[:150].replace('\n',' '))
            print('   AN:', (d.get('answer') or '')[:100])
