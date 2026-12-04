# -*- coding: utf-8 -*-
import io, sys, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SRC = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl"
subs = {}
years = set()
with open(SRC, encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        subs[d.get('subject')] = subs.get(d.get('subject'),0)+1
        years.add(d.get('year'))
print(subs)
print('years:', sorted(y for y in years if y))
