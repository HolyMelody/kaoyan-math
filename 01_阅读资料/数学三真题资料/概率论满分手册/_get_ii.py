# -*- coding: utf-8 -*-
import io
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()
i = s.find('（Ⅱ）当')
j = s.find('关键：不独立的证明', i)
print(s[i:j+80])
