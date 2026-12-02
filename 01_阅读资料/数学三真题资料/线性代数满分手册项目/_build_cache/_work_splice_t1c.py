# -*- coding: utf-8 -*-
# t1c -> before space-s14 (9. 完整真题案例)
import io, glob
NEW_HTML = io.open('_new_t1c.html', encoding='utf-8').read()
NEW_MD = io.open('_new_t1c.md', encoding='utf-8').read()
files = []
for pat in ['*.html','mobile/*.html','desktop/*.html',
            'source/four-theme-draft/*.html','source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)
anchor = u'<h3><a class="heading-anchor" id="space-s14"></a>9. 完整真题案例'
LOG = io.open('_work_splice_t1c.log','w',encoding='utf-8')
for f in sorted(set(files)):
    try: h = io.open(f, encoding='utf-8').read()
    except Exception: continue
    n = 0
    if u'相关与无关，各看一组' in h:
        LOG.write(u'0 %s\n' % f.decode('utf-8','replace')); continue
    i = h.find(anchor)
    if i < 0:
        for mark in [u'### 9. 完整真题案例',u'## 9. 完整真题案例',u'<h3>9. 完整真题案例',u'<h2>9. 完整真题案例']:
            i = h.find(mark)
            if i >= 0: break
    if i >= 0:
        h = h[:i] + (NEW_MD if f.lower().endswith('.md') else NEW_HTML) + h[i:]
        n += 1
    if n: io.open(f,'w',encoding='utf-8').write(h)
    LOG.write(u'%d %s\n' % (n, f.decode('utf-8','replace')))
LOG.close(); print('done')
