# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三新结构模拟卷.html"
html = open(F, encoding='utf-8').read()
for kw in ['qbox','qmeta','qstem','class="q', 'exam-card', '题']:
    idxs = [m.start() for m in re.finditer(re.escape(kw), html)]
    print(kw, len(idxs), idxs[:10])
# 打印 body 开始后第一段结构
body = html.find('<body')
print(html[body:body+2000])
