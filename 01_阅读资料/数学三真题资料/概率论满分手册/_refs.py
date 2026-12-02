# -*- coding: utf-8 -*-
import io,re
t=io.open('mobile/index.html',encoding='utf-8').read()
for m in re.finditer(u'.{30}主题[一二三四五六][^<]{0,40}',t):
    s=m.group(0).replace('\n',' ')
    io.open('_r.txt','a',encoding='utf-8').write(s+'\n')
