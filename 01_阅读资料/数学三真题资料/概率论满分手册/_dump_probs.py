# -*- coding: utf-8 -*-
import json, io, sys
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/阅读版'
WANT = [(2020,14), (2024,8), (2023,8), (2022,10),
        (2021,16), (2023,16), (2017,22), (2019,22),
        (2024,10), (2018,22), (2026,8), (2020,8)]
f = io.open(BASE + '/数学三真题按题号整理.jsonl', encoding='utf-8')
for l in f:
    if not l.strip():
        continue
    r = json.loads(l)
    if (r['year'], r['number']) in WANT:
        print('='*70)
        print(r['year'], r['number'], r['section'], r.get('difficulty_level',''))
        print('STEM:', r['stem'])
        if r.get('options'):
            print('OPTIONS:', r['options'])
        print('ANSWER:', r.get('answer'))
        print('SOLUTION:', (r.get('solution') or '')[:1800])
