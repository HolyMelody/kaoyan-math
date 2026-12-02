# -*- coding: utf-8 -*-
# t1a -> before space-s6 (3. 为什么会有唯一解和无穷多解)
# t1b -> before space-s8 (4. 秩是"有效独立条件"的数量)
import io, glob

A_HTML = io.open('_new_t1a.html', encoding='utf-8').read()
A_MD = io.open('_new_t1a.md', encoding='utf-8').read()
B_HTML = io.open('_new_t1b.html', encoding='utf-8').read()
B_MD = io.open('_new_t1b.md', encoding='utf-8').read()

files = []
for pat in ['*.html','mobile/*.html','desktop/*.html',
            'source/four-theme-draft/*.html','source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)

ANCH_A = u'<h3><a class="heading-anchor" id="space-s6"></a>3. 为什么会有唯一解和无穷多解</h3>'
ANCH_B = u'<h3><a class="heading-anchor" id="space-s8"></a>4. 秩是'

LOG = io.open('_work_splice_t1.log','w',encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    ismd = f.lower().endswith('.md')
    if u'同一个方程组，三种命运' not in h:
        i = h.find(ANCH_A)
        if i < 0:
            for mark in [u'### 3. 为什么会有唯一解',u'## 3. 为什么会有唯一解',u'<h3>3. 为什么会有唯一解',u'<h2>3. 为什么会有唯一解']:
                i = h.find(mark)
                if i >= 0: break
        if i >= 0:
            h = h[:i] + (A_MD if ismd else A_HTML) + h[i:]
            n += 1
    if u'零空间决定自由度' not in h:
        i = h.find(ANCH_B)
        if i < 0:
            for mark in [u'### 4. 秩是',u'## 4. 秩是',u'<h3>4. 秩是',u'<h2>4. 秩是']:
                i = h.find(mark)
                if i >= 0: break
        if i >= 0:
            h = h[:i] + (B_MD if ismd else B_HTML) + h[i:]
            n += 1
    if n:
        io.open(f,'w',encoding='utf-8').write(h)
    LOG.write(u'%d %s\n' % (n, f.decode('utf-8','replace')))
LOG.close()
print('done')
