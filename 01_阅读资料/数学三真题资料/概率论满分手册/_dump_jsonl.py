# -*- coding: utf-8 -*-
import json, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SRC = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl"
want = {(2017,22),(2019,22),(2022,10),(2024,10),(2026,8)}
with open(SRC, encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        key = (d.get('year'), d.get('number'))
        if key in want:
            print('='*20, key, '='*20)
            for k,v in d.items():
                print(f'--- {k} ---')
                print(v)
            want.discard(key)
print('missing:', want)
