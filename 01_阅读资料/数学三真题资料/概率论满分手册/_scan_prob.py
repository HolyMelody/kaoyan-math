# -*- coding: utf-8 -*-
import json, io
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/阅读版'
f = io.open(BASE + '/数学三真题按题号整理.jsonl', encoding='utf-8')
recs = [json.loads(l) for l in f if l.strip()]
prob = [r for r in recs if '概率' in r.get('subject', '')]
print('prob count', len(prob))
for r in prob:
    kid = r.get('primary_knowledge_ids', '')
    print(r['year'], r['number'], r['section'], r.get('difficulty_level', ''),
          '|', r['stem'][:80].replace('\n', ' '))
    print('    K:', kid[:120])
