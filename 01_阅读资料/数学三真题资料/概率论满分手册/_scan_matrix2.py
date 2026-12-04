# -*- coding: utf-8 -*-
import io, sys, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\真题考点证据矩阵.jsonl"
keys = set()
with open(F, encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        if d.get('chapter_id') == 'prob.limit' and d.get('is_primary'):
            keys.add((d['year'], d['number'], d.get('section'), d.get('knowledge_title')))
for k in sorted(keys):
    print(k)
