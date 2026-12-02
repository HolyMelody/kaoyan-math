# -*- coding: utf-8 -*-
import io,re
t=io.open(u'_restruct/events.html',encoding='utf-8').read()
# print each h2 + first 200 chars of following text
txt_all=re.sub(r'<[^>]+>',' ',t)
# section sizes by h2
parts=re.split(r'(<h2)',t)
for i in range(1,len(parts),2):
    seg=parts[i]+parts[i+1]
    end=seg.find('<h2')
    m=re.search(r'>(.*?)</h2>',seg,re.S)
    title=re.sub(r'<[^>]+>','',m.group(1)).strip() if m else ''
    print(len(seg),title[:60].encode('utf-8'))
