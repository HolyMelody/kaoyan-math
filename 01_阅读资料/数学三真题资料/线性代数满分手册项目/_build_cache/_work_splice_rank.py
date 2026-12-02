# -*- coding: utf-8 -*-
# 在 8.1 小节前插入秩的三例
import io, glob

NEW_HTML = io.open('_new_rank.html', encoding='utf-8').read()
NEW_MD = io.open('_new_rank.md', encoding='utf-8').read()

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)

LOG = io.open('_work_splice_rank.log', 'w', encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    if u'三种秩，各看一个' in h:
        LOG.write(u'0 %s\n' % f.decode('utf-8', 'replace'))
        continue
    anchor = u'<h3><a class="heading-anchor" id="matrix-s37"></a>8.1 初等变换为什么不改变秩</h3>'
    if anchor in h:
        h = h.replace(anchor, NEW_HTML + anchor, 1)
        n += 1
    else:
        for mark in [u'### 8.1', u'## 8.1', u'<h3>8.1', u'<h2>8.1']:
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
