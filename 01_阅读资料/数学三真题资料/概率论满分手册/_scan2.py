# -*- coding: utf-8 -*-
import io,re
t=io.open(u'精华版/index.html'.encode('utf-8').decode('utf-8'),encoding='utf-8').read()
for m in re.finditer(r'<h([12])[^>]*>(.*?)</h\1>',t,re.S):
    txt=re.sub(r'<[^>]+>','',m.group(2)).strip()
    print(m.group(1),txt[:70].encode('utf-8'))
