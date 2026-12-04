# -*- coding: utf-8 -*-
import io, re
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()
cards = [m.start() for m in re.finditer(r'<div class="exam-card', s)]
print('total', len(cards))
for c in cards:
    seg = s[c:c+400]
    tag = re.search(r'<span class="tag">([^<]+)</span>', seg)
    has_q = '<p><b>题目：</b>' in s[c:c+3000]
    has_full = '完整解答' in s[c:c+8000] or 'ans-open' in s[c:c+8000]
    has_stick = 'exam-stick' in s[c:c+60]
    print(c, '|', tag.group(1) if tag else '?', '| 题目', has_q, '| 解答', has_full, '| stick', has_stick)
