# -*- coding: utf-8 -*-
import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
F = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\概率论满分手册-习题册.html"
html = open(F, encoding='utf-8').read()
m = re.search(r'<div class="exam-card" id="q-2022-9">(.*?)<div class="exam-a">', html, re.S)
print(m.group(1))
