# -*- coding: utf-8 -*-
import io, re
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()
print('global <div:', len(re.findall(r'<div\b', s)), '</div>:', s.count('</div>'))

c16 = s.find('<div class="exam-card exam-stick"><span class="tag">2016')
c20 = s.find('<div class="exam-card"><span class="tag">2020 数三 · 解答第 22 题', c16)
print('c16', c16, 'c20', c20)
seg = s[c16:c20]
print('seg opens', len(re.findall(r'<div\b', seg)), 'closes', seg.count('</div>'))

# extract pieces
aq = seg.find('<div class="exam-q">', seg.find('exam-meta'))  # inner exam-q (second)
aq_start = c16 + aq
# inner exam-q content: after its open tag to its close </div>
aq_open_end = s.find('>', aq_start) + 1
aq_close = s.find('</div>', aq_open_end)
q_content = s[aq_open_end:aq_close]   # meta+题目+（Ⅱ）（Ⅲ）
print('q_content head:', q_content[:120])

aa = s.find('<div class="exam-a">', aq_close)
aa_open_end = s.find('>', aa) + 1
aa_close = s.find('</div>\n\n</div>', aa_open_end)  # exam-a close followed by card close?
# find exam-a close: it's the </div> right before the two stray closes near end of seg
aa_close = seg.rfind('</div>')  # last close in seg = ? check
print('seg tail:', repr(seg[-200:]))
