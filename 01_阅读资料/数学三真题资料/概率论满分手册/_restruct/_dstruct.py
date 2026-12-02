# -*- coding: utf-8 -*-
import io,re
for f in ['dist.html','calc.html','moment.html','limit.html','stats.html']:
    t=io.open(f,encoding='utf-8').read()
    print('=====',f,len(t))
    for m in re.finditer(r'<h([12])[^>]*>(.*?)</h\1>',t,re.S):
        txt=re.sub(r'<[^>]+>','',m.group(2)).strip()
        io.open('_x.txt','w',encoding='utf-8').write(txt)
        print(' ',m.group(1),txt[:60].encode('utf-8'))
