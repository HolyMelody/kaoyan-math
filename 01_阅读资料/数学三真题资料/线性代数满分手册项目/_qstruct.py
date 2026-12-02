# -*- coding: utf-8 -*-
import io,re
t=io.open('desktop/quadratic.html',encoding='utf-8').read()
# list h1/h2/h3 with order
for m in re.finditer(r'<h([123])[^>]*>(.*?)</h\1>',t,re.S):
    txt=re.sub(r'<[^>]+>','',m.group(2)).strip()
    if txt: print(m.group(1),txt[:80].encode('utf-8'))
