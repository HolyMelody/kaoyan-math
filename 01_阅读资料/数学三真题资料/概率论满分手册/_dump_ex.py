# -*- coding: utf-8 -*-
import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
t = open(r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\概率论满分手册-习题册.html', encoding='utf-8').read()
i = t.find('id="ex-stats"')
j = t.find('id="ex-events"')
print('=== STATS SECTION (first 7000 chars) ===')
print(t[i:i+7000])
print('=== EVENTS SECTION head ===')
print(t[j:j+1500])
