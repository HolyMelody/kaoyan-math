# -*- coding: utf-8 -*-
import io,re
t=io.open('mobile/index.html',encoding='utf-8').read()
# count theme cross-references
for m in re.finditer(u'主题[一二三四五六]',t):
    pass
from collections import Counter
c=Counter(re.findall(u'主题[一二三四五六]',t))
print('mobile 主题 refs:',dict(c))
# same in desktop pages
import glob
for f in glob.glob('desktop/*.html')+['精华版/index.html','desktop/labs.html']:
    tt=io.open(f,encoding='utf-8').read()
    c=Counter(re.findall(u'主题[一二三四五六]',tt))
    if c: print(f,dict(c))
