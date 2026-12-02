# -*- coding: utf-8 -*-
import io,re
t=io.open('desktop/quadratic.html',encoding='utf-8').read()
i=t.find(u'考场题型'.encode('utf-8').decode('utf-8'))
# find raw html around 考场题型 occurrences
for m in re.finditer(u'考场题型',t):
    print(repr(t[m.start()-120:m.start()+150]))
    print('---')
    break
# also check回血/速查表 markup
for key in [u'五分钟回血',u'速查表']:
    i=t.find(key)
    print('=====',key)
    print(t[i-200:i+100].encode('utf-8'))
