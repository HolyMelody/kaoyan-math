# -*- coding: utf-8 -*-
# t3a -> before structure-s10 (3. 伴随矩阵把行列式接到逆矩阵)
# t3b -> before structure-s19 (7. 完整真题案例)
import io, glob

A_HTML = io.open('_new_t3a.html', encoding='utf-8').read()
A_MD = io.open('_new_t3a.md', encoding='utf-8').read()
B_HTML = io.open('_new_t3b.html', encoding='utf-8').read()
B_MD = io.open('_new_t3b.md', encoding='utf-8').read()

files = []
for pat in ['*.html','mobile/*.html','desktop/*.html',
            'source/four-theme-draft/*.html','source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)

ANCH_A = u'<h3><a class="heading-anchor" id="structure-s10"></a>3. 伴随矩阵'
ANCH_B = u'<h3><a class="heading-anchor" id="structure-s19"></a>7. 完整真题案例'

LOG = io.open('_work_splice_t3.log','w',encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    ismd = f.lower().endswith('.md')
    if u'行列式就是' not in h or u'面积倍率' not in h:
        i = h.find(ANCH_A)
        if i < 0:
            for mark in [u'### 3. 伴随矩阵',u'## 3. 伴随矩阵',u'<h3>3. 伴随矩阵',u'<h2>3. 伴随矩阵']:
                i = h.find(mark)
                if i >= 0: break
        if i >= 0:
            h = h[:i] + (A_MD if ismd else A_HTML) + h[i:]
            n += 1
    if u'特征值、相似、正交对角化' not in h:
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
