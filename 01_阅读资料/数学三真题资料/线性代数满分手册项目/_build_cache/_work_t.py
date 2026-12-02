# -*- coding: utf-8 -*-
import io, re
h = io.open('desktop/matrix.html', encoding='utf-8').read()
events = []
for m in re.finditer(ur'\\\[', h):
    events.append((m.start(), u'['))
for m in re.finditer(ur'\\\]', h):
    events.append((m.start(), u']'))
events.sort()
depth = 0
stack = []
for pos, tok in events:
    if tok == u'[':
        depth += 1
        stack.append(pos)
    else:
        depth -= 1
        if stack:
            stack.pop()
        if depth < 0:
            print('extra close at', pos, repr(h[pos-60:pos+60]))
            depth = 0
if depth > 0:
    print('unclosed opens at:', stack)
    for pos in stack:
        print(pos, repr(h[pos:pos+120]))
