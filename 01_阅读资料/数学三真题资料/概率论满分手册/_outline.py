# -*- coding: utf-8 -*-
import io,re,sys
t=io.open('mobile/index.html',encoding='utf-8').read()
for sid in ['guide','events','rv','joint','moment','limit','stats']:
    m=re.search(r'<section class="book-section" id="'+sid+r'">(.*?)</section>',t,re.S)
    seg=m.group(1)
    print('=====',sid,'=====')
    for h in re.finditer(r'<h([12])[^>]*>(.*?)</h\1>',seg,re.S):
        txt=re.sub(r'<[^>]+>','',h.group(2)).strip()
        io.open('_h.txt','w',encoding='utf-8').write(txt)
        sys.stdout.write((h.group(1)+' '+txt[:70]).encode('utf-8')+'\n')
