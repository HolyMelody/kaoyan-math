# -*- coding: utf-8 -*-
import io
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()
# region between the two 2020 cards and after second
print('=== @100864 (second 2020 card) ===')
print(s[100864:100864+1500])
print()
# find where first card's wrong exam-a ends and what follows
i = s.find('变式训练', 97723)
print('=== after wrong exam-a (~变式训练) ===')
print(s[i:i+2500])
