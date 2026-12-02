# -*- coding: utf-8 -*-
import io,re
t=io.open('desktop/quadratic.html',encoding='utf-8').read()
# extract: 五分钟回血 block, 前置词 block, 速查表 block
for key in [u'五分钟回血',u'三个前置词',u'第一步用什么']:
    i=t.find(key)
    print('='*20,key,'pos',i)
    seg=t[i:i+2500]
    txt=re.sub(r'<[^>]+>',' ',seg); txt=re.sub(r'\s+',' ',txt)
    io.open('_q.txt','w',encoding='utf-8').write(txt)
    print(txt[:1800].encode('utf-8'))
    print()
