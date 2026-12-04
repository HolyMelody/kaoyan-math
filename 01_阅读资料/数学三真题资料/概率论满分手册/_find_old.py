# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
t = open(r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\mobile\index.html', encoding='utf-8').read()
for m in re.finditer(r'<h2><a class="heading-anchor" id="([^"]+)"></a>([^<]*)</h2>', t):
    print(m.group(1), '|', m.group(2).strip())
