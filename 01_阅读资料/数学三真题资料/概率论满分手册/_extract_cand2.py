# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

JOBS = [
 (r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\概率选择填空手册.html", ['q-2001-4','q-2003-6','q-1993-5']),
 (r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\概率大题手册.html", ['q-1996-21','q-1988-22']),
]
out = io.open(r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\_cand_out.txt", 'w', encoding='utf-8')
for F, want in JOBS:
    html = open(F, encoding='utf-8').read()
    out.write('#'*25 + ' ' + F.split('\\')[-1] + '\n')
    for wid in want:
        m = re.search(r'<div class="qcard" id="' + wid + r'"', html)
        if not m:
            out.write('MISS ' + wid + '\n'); continue
        nxt = html.find('<div class="qcard"', m.start()+10)
        blk = html[m.start(): nxt if nxt>0 else m.start()+30000]
        txt = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', blk, flags=re.S)
        txt = re.sub(r'<br\s*/?>', '\n', txt)
        txt = re.sub(r'</(p|div|li|h\d)>', '\n', txt)
        txt = re.sub(r'<[^>]+>', ' ', txt)
        txt = re.sub(r'[ \t]+', ' ', txt)
        txt = re.sub(r'\n\s*\n+', '\n', txt)
        out.write('='*20 + ' ' + wid + ' ' + '='*20 + '\n')
        out.write(txt[:5000] + '\n\n')
out.close()
print('ok')
