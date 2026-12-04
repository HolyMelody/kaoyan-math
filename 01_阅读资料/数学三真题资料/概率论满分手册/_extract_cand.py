# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

JOBS = [
 (r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\概率选择填空手册.html", ['q-2001-4','q-2003-6','q-1993-5']),
 (r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\概率大题手册.html", ['q-1996-21','q-1988-22']),
]
for F, want in JOBS:
    html = open(F, encoding='utf-8').read()
    print('#'*25, F.split('\\')[-1])
    for wid in want:
        m = re.search(r'<div class="qcard" id="' + wid + r'"', html)
        if not m:
            print('MISS', wid); continue
        nxt = html.find('<div class="qcard"', m.start()+10)
        blk = html[m.start(): nxt if nxt>0 else m.start()+30000]
        # 提取关键文本：题干、选项、答案、解析
        txt = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', blk, flags=re.S)
        txt = re.sub(r'<br\s*/?>', '\n', txt)
        txt = re.sub(r'</(p|div|li|h\d)>', '\n', txt)
        txt = re.sub(r'<[^>]+>', ' ', txt)
        txt = re.sub(r'[ \t]+', ' ', txt)
        txt = re.sub(r'\n\s*\n+', '\n', txt)
        print('='*20, wid, '='*20)
        print(txt[:4500])
        print()
