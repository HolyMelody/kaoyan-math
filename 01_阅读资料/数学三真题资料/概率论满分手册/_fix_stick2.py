# -*- coding: utf-8 -*-
import io, re
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()

c16 = s.find('<div class="exam-card exam-stick"><span class="tag">2016')
tag20 = '<div class="exam-card"><span class="tag">2020 数三 · 解答第 22 题 · 完整真题</span>'
c20a = s.find(tag20, c16)      # stub
c20b = s.find(tag20, c20a+10)  # real
print('c16', c16, 'stub', c20a, 'real', c20b)
whole = s[c16:c20b]
print('whole opens', len(re.findall(r'<div\b', whole)), 'closes', whole.count('</div>'))

# pieces from 2016 card
inner_q_open = s.find('<div class="exam-q">', s.find('exam-meta', c16))
q_open_end = s.find('>', inner_q_open) + 1
q_close = s.find('</div>', q_open_end)
q_content = s[q_open_end:q_close]           # meta+题目

a_open = s.find('<div class="exam-a">', q_close)
a_open_end = s.find('>', a_open) + 1
# exam-a content ends right before '</div>\n</div>\n' at seg end (97700ish)
a_close = s.rfind('</div>', c16, c20a)      # last </div> before stub = ? 
# actually exam-a close is the FIRST of the trailing closes; content ends before '</div>\n</div>\n' tail
tail_marker = s.rfind('</p>\n\n</div>\n</div>\n', c16, c20a)
a_content_end = tail_marker + len('</p>\n\n')
a_content = s[a_open_end:a_content_end]
print('q head:', q_content[:80])
print('a head:', a_content[:80])
print('a tail:', a_content[-80:])

# rebuild
new_card = ('<div class="exam-card exam-stick"><span class="tag">2016 数三 · 解答第 22 题 · 完整真题</span>\n'
            '<div class="exam-q">\n' + q_content + '</div>\n'
            '<div class="exam-a">\n' + a_content + '</div>\n</div>\n')
new_seg = s[:c16] + new_card + s[c20b:]
print('new opens-closes delta check: old whole', len(re.findall(r'<div\b', whole)) - whole.count('</div>'),
      '| new card', len(re.findall(r'<div\b', new_card)) - new_card.count('</div>'))
io.open(BASE + '/mobile/index.html', 'w', encoding='utf-8').write(new_seg)
print('written, new len', len(new_seg))
