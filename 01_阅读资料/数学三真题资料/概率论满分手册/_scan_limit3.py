# -*- coding: utf-8 -*-
import json, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SRC = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl"
with open(SRC, encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        if d.get('subject') != '概率论与数理统计':
            continue
        kids = ' '.join(d.get('knowledge_ids') or [])
        if re.search(r'limit\.', kids):
            print(f"{d['year']} {d['number']} {d.get('section')} kids={kids}")
            print('   ', (d.get('stem') or '')[:200].replace('\n',' '))
            print('   ANS:', (d.get('answer') or '')[:120])
