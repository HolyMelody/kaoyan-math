# -*- coding: utf-8 -*-
import json, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SRC = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl"
want = {(2017,14),(2019,8),(2025,8)}
out = io.open(r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\_moment_dump.txt",'w',encoding='utf-8')
with open(SRC, encoding='utf-8') as f:
    for line in f:
        d = json.loads(line)
        if (d.get('year'), d.get('number')) in want:
            out.write(json.dumps(d, ensure_ascii=False, indent=1) + '\n' + '='*40 + '\n')
out.close()
print('ok')
