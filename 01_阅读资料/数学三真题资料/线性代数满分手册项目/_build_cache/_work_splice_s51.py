# -*- coding: utf-8 -*-
# 在 5.2 小节前插入三类初等矩阵的对照例子
import io, glob

NEW_HTML = io.open('_new_s51.html', encoding='utf-8').read()
NEW_MD = io.open('_new_s51.md', encoding='utf-8').read()

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)

LOG = io.open('_work_splice_s51.log', 'w', encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    if u'同一个矩阵做三种行变换' in h:
        LOG.write(u'0 %s\n' % f.decode('utf-8', 'replace'))
        continue
    anchor = u'<h3><a class="heading-anchor" id="matrix-s22"></a>5.2 左行右列</h3>'
    if anchor in h:
        h = h.replace(anchor, NEW_HTML + anchor, 1)
        n += 1
    else:
        for mark in [u'### 5.2', u'## 5.2', u'<h3>5.2', u'<h2>5.2']:
            i = h.find(mark)
            if i >= 0:
                h = h[:i] + (NEW_MD if f.lower().endswith('.md') else NEW_HTML) + h[i:]
                n += 1
                break
    if n:
        io.open(f, 'w', encoding='utf-8').write(h)
    LOG.write(u'%d %s\n' % (n, f.decode('utf-8', 'replace')))
LOG.close()
print('done')
