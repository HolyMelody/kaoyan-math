# -*- coding: utf-8 -*-
import io
def rd(f): return io.open(f,encoding='utf-8').read()
head=rd('_restruct/_head.html'); tail=rd('_restruct/_tail.html')
order=['guide','dist','moment','limit','stats','calc']
out=head+''.join(rd('_restruct/%s.html'%s) for s in order)+tail
io.open('mobile/index.html','w',encoding='utf-8').write(out)
print('assembled',len(out))
