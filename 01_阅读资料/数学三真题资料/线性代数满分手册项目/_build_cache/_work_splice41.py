# -*- coding: utf-8 -*-
# 把 _new41.html / _new41.md 拼接进各版本文件的 4.1 小节
import io, glob

NEW_HTML = io.open('_new41.html', encoding='utf-8').read()
NEW_MD = io.open('_new41.md', encoding='utf-8').read()

# HTML 锚点：matrix-s13 的 h3 开始 到 matrix-s14 的 h3 开始
H_START = u'<h3><a class="heading-anchor" id="matrix-s13"></a>'
H_END = u'<h3><a class="heading-anchor" id="matrix-s14"></a>'
# md 锚点
M_START = u'### 4.1 最小例子'
M_END = u'### 为什么有些矩阵可逆'

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)

LOG = io.open('_work_splice41.log', 'w', encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    if 'matrix-s13' in h and H_START in h and H_END in h:
        s = h.find(H_START)
        e = h.find(H_END, s)
        if e > s:
            h = h[:s] + NEW_HTML + h[e:]
            n += 1
    elif M_START in h and M_END in h:
        s = h.find(M_START)
        e = h.find(M_END, s)
        if e > s:
            h = h[:s] + NEW_MD + h[e:]
            n += 1
    if n:
        io.open(f, 'w', encoding='utf-8').write(h)
    LOG.write(u'%d %s\n' % (n, f.decode('utf-8', 'replace')))
LOG.close()
print('done')
