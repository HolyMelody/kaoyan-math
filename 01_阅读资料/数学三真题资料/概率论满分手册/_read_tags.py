# -*- coding: utf-8 -*-
import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\概率论满分手册-习题册.html"
html = open(F, encoding='utf-8').read()
for qid in ['q-1989-5','q-2001-19','q-2022-9']:
    m = re.search(r'<div class="exam-card" id="' + qid + r'">.*?</div>\s*</div>', html, re.S)
    if not m:
        # 退化：打印 tag 行
        t = re.search(r'id="' + qid + r'"[^>]*><span class="tag">([^<]+)</span>', html)
        print(qid, 'TAG:', t.group(1) if t else 'MISS')
        continue
    blk = m.group(0)
    tag = re.search(r'<span class="tag">([^<]+)</span>', blk)
    print('='*15, qid)
    print('TAG:', tag.group(1) if tag else '?')
    # exam-meta
    meta = re.search(r'<p class="exam-meta">(.*?)</p>', blk, re.S)
    print('META:', re.sub(r'\s+',' ',meta.group(1))[:300] if meta else '?')
    # 题目段前两行
    qm = re.search(r'<div class="exam-q">(.*?)</div>\s*<div class="exam-a">', blk, re.S)
    if qm:
        qtxt = re.sub(r'<[^>]+>',' ', qm.group(1))
        qtxt = re.sub(r'\s+',' ', qtxt)
        print('Q:', qtxt[:300])
    print('LEN', len(blk))
