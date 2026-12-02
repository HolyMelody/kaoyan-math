# -*- coding: utf-8 -*-
import io,re
t=io.open('calc.html',encoding='utf-8').read()
# print text from 为什么把它放在最后 to first numbered section
i=t.find(u'为什么把它放在最后')
j=t.find(u'1. ')
seg=t[i-100:j+200]
txt=re.sub(r'<[^>]+>','|',seg); txt=re.sub(r'\|+',' | ',txt); txt=re.sub(r'\s+',' ',txt)
io.open('_c.txt','w',encoding='utf-8').write(txt)
print(txt[:2500].encode('utf-8'))
print('---h2 list---')
for m in re.finditer(r'<h2[^>]*>(.*?)</h2>',t,re.S):
    print(re.sub(r'<[^>]+>','',m.group(1)).strip()[:50].encode('utf-8'))
