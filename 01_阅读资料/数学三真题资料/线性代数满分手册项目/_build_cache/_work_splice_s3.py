# -*- coding: utf-8 -*-
import io, glob
NEW_HTML = io.open('_new_s3.html', encoding='utf-8').read()
NEW_MD = io.open('_new_s3.md', encoding='utf-8').read()
files = []
for pat in ['*.html','mobile/*.html','desktop/*.html','source/four-theme-draft/*.html','source/four-theme-draft/*.md','source/site/pages/*.html']:
    files += glob.glob(pat)
anchor = u'<h3><a class="heading-anchor" id="matrix-s11"></a>4. 逆矩阵就是撤回操作</h3>'
LOG = io.open('_work_splice_s3.log','w',encoding='utf-8')
for f in sorted(set(files)):
    try: h = io.open(f, encoding='utf-8').read()
    except Exception: continue
    n = 0
    if u'单位矩阵的三种面貌' in h:
        LOG.write(u'0 %s\n' % f.decode('utf-8','replace')); continue
    i = h.find(anchor)
    if i >= 0:
        h = h[:i] + NEW_HTML + h[i:]; n += 1
    else:
        for mark in [u'### 4. 逆矩阵',u'## 4. 逆矩阵',u'<h3>4. 逆矩阵',u'<h2>4. 逆矩阵']:
            i = h.find(mark)
            if i >= 0:
                h = h[:i] + (NEW_MD if f.lower().endswith('.md') else NEW_HTML) + h[i:]
                n += 1; break
    if n: io.open(f,'w',encoding='utf-8').write(h)
    LOG.write(u'%d %s\n' % (n, f.decode('utf-8','replace')))
LOG.close(); print('done')
