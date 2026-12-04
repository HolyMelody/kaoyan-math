# -*- coding: utf-8 -*-
import io
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()
for pos, name in [(97723, '2020解答22'), (132769, '2023速览'), (223724, '2025填空16')]:
    # find card end: next '</div>' at same level is hard; print 2500 chars
    print('=' * 25, name, '@', pos)
    print(s[pos:pos + 2600])
    print()
