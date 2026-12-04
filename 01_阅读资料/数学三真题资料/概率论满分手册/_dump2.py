# -*- coding: utf-8 -*-
import io, sys, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
p = r'E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl'
keys = [(2017,8),(2023,9),(2021,9),(2018,8),(2025,10),
        (2017,7),(2022,16),(2016,14),(2019,7),(2024,16),(2026,10)]
want = set(keys)
for line in open(p, encoding='utf-8'):
    try:
        d = json.loads(line)
    except Exception:
        continue
    if (d.get('year'), d.get('number')) in want:
        print('='*20, d.get('year'), d.get('number'), d.get('section'))
        for k in ('stem','options','answer','solution','ideas','tricks','pitfalls'):
            v = d.get(k)
            if v:
                print(f'[{k}]', v if isinstance(v,str) else json.dumps(v,ensure_ascii=False))
        print()
