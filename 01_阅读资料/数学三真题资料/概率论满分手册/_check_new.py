# -*- coding: utf-8 -*-
import json, io
p = r'E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl'
want = {(2017,14),(2019,8),(2025,8),(2017,8),(2023,9),(2021,9),(2017,7),(2022,16),(2016,14),(2018,7),(2025,9),(2022,9),(2021,16)}
for line in io.open(p, encoding='utf-8'):
    try: o = json.loads(line)
    except: continue
    if (o.get('year'), o.get('number')) in want:
        print('='*60)
        print(o['year'], o['number'], o.get('type'), o.get('difficulty'))
        print('STEM:', (o.get('stem') or '')[:200])
        if o.get('options'): print('OPTIONS:', o['options'])
        print('ANSWER:', o.get('answer'))
        print('SOLUTION:', (o.get('solution') or '')[:400])
