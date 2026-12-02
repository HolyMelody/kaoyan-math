# -*- coding: utf-8 -*-
import io,re
t=io.open('mobile/index.html',encoding='utf-8').read()
marks=[(m.start(),m.group(1)) for m in re.finditer(r'<section class="book-section" id="(\w+)">',t)]
first=marks[0][0]
head=t[:first]
tail_start=None
# find end: last section close before footer/scripts — locate '</section>' after last mark? safer: find '</main>' 
tail=t[t.rfind('</main>'):]
body_end=t.rfind('</main>')
secs={}
for k,(pos,sid) in enumerate(marks):
    end=marks[k+1][0] if k+1<len(marks) else body_end
    seg=t[pos:end]
    # trim trailing whitespace before next section
    io.open(u'_restruct/%s.html'%sid,'w',encoding='utf-8').write(seg)
    print(sid,len(seg))
io.open('_restruct/_head.html','w',encoding='utf-8').write(head)
io.open('_restruct/_tail.html','w',encoding='utf-8').write(tail)
print('head',len(head),'tail',len(tail))
