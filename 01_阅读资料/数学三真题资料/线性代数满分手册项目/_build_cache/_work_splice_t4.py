# -*- coding: utf-8 -*-
# t4a -> before quadratic-s9 (5. 合同和相似)
# t4b -> before quadratic-s13 (7. 完整真题案例)
import io, glob

A_HTML = io.open('_new_t4a.html', encoding='utf-8').read()
A_MD = io.open('_new_t4a.md', encoding='utf-8').read()
B_HTML = io.open('_new_t4b.html', encoding='utf-8').read()
B_MD = io.open('_new_t4b.md', encoding='utf-8').read()

files = []
for pat in ['*.html','mobile/*.html','desktop/*.html',
            'source/four-theme-draft/*.html','source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)

ANCH_A = u'<h3><a class="heading-anchor" id="quadratic-s9"></a>5. 合同和相似'
ANCH_B = u'<h3><a class="heading-anchor" id="quadratic-s13"></a>7. 完整真题案例'

LOG = io.open('_work_splice_t4.log','w',encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    ismd = f.lower().endswith('.md')
    if u'二次型、正交、合同' not in h:
        i = h.find(ANCH_A)
        if i < 0:
            for mark in [u'### 5. 合同和相似',u'## 5. 合同和相似',u'<h3>5. 合同和相似',u'<h2>5. 合同和相似']:
                i = h.find(mark)
                if i >= 0: break
        if i >= 0:
            h = h[:i] + (A_MD if ismd else A_HTML) + h[i:]
            n += 1
    if u'正定性的三种命运' not in h:
        i = h.find(ANCH_B)
        if i < 0:
            for mark in [u'### 7. 完整真题案例',u'## 7. 完整真题案例',u'<h3>7. 完整真题案例',u'<h2>7. 完整真题案例']:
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
