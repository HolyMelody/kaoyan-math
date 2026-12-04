# -*- coding: utf-8 -*-
import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\概率论满分手册-习题册.html"
html = open(F, encoding='utf-8').read()

def section(aid):
    m = re.search(r'<h2 id="' + re.escape(aid) + r'">.*?</h2>', html)
    nxt = html.find('<h2', m.end())
    return html[m.end():nxt if nxt>0 else len(html)]

for aid in ['ex-moment','ex-limit']:
    seg = section(aid)
    # 打印每张卡的 tag + id + exam-meta 行 + exam-a 的段落标签概览
    print('='*25, aid, '='*25)
    for cm in re.finditer(r'<div class="exam-card" id="(q-[^"]+)"><span class="tag">([^<]+)</span>', seg):
        print('CARD', cm.group(1), '|', cm.group(2))
    # 打印 exam-meta 全文
    for mm in re.finditer(r'<p class="exam-meta">(.*?)</p>', seg):
        print('META:', mm.group(1)[:220])
