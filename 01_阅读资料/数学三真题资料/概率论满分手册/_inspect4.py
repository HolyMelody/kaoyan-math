# -*- coding: utf-8 -*-
import io
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()
print('=== exam-q 区域 94400-94600 ===')
print(s[94400:94620])
print()
print('=== 孤儿块边界 97700-97800 ===')
print(s[97700:97820])
print('=== 100800-100880 ===')
print(s[100800:100880])
