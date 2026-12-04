# -*- coding: utf-8 -*-
import io, sys, re, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\真题考点证据矩阵.jsonl"
kw = re.compile(r'大数定律|中心极限|切比雪夫|依概率|极限定理|辛钦|列维|林德伯|频率')
n=0
with open(F, encoding='utf-8') as f:
    for line in f:
        if not kw.search(line):
            continue
        d = json.loads(line)
        s = json.dumps(d, ensure_ascii=False)
        print(s[:400])
        n+=1
        if n>30: break
print('shown', n)
