# -*- coding: utf-8 -*-
import io, re
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
css = io.open(BASE + '/assets/css/mobile-book.css', encoding='utf-8').read()
i = css.find('exam-stick')
print('=== CSS ctx ===')
print(css[max(0,i-300):i+1200])
s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()
cards = [m.start() for m in re.finditer(r'<div class="exam-card', s)]
print('total cards', len(cards))
# show structure of 2nd and 3rd card
for c in cards[1:3]:
    print('=' * 20, 'card @', c)
    print(s[c:c+800])
