# -*- coding: utf-8 -*-
# 重写 4.1 最小例子：先故事后符号，并讲清"操作怎么变成矩阵"
import io, glob

NEW = u'''<p>平面上一个点可以用两个数表示：横坐标 \\(x\\)，纵坐标 \\(y\\)。现在做一个操作——<strong>横坐标不动，纵坐标加上横坐标的 3 倍</strong>。操作完，点从 \\((x,y)\\) 变成 \\((x,\\ y+3x)\\)。数学家用箭头 \\(\\mapsto\\) 记“变成”，所以上面这句话写成：</p>
<div class="display-math">\\[
(x,y)\\mapsto(x,y+3x).
\\]</div>
<p>关键一步：这个操作怎么写成矩阵？看新坐标是怎么算出来的——新横坐标 = \\(1\\cdot x+0\\cdot y\\)，新纵坐标 = \\(3\\cdot x+1\\cdot y\\)。把这两行的系数抄进矩阵，再把 \\((x,y)\\) 竖着写成列向量，就得到</p>
<div class="display-math">\\[
E=
\\begin{pmatrix}
1&0\\\\
3&1
\\end{pmatrix},
\\qquad\\text{也就是}\\qquad
E\\begin{pmatrix}x\\\\y\\end{pmatrix}
=
\\begin{pmatrix}x\\\\y+3x\\end{pmatrix}.
\\]</div>
<p>矩阵的每一行就是一条“新坐标公式”。这和前面“矩阵的列是基向量的像”是同一件事的两种看法。</p>
<p>要撤回这个操作，只需要把第二个坐标减去 \\(3x\\)：</p>
<div class="display-math">\\[
(x,y+3x)\\mapsto(x,y).
\\]</div>
<p>撤回的操作同样抄成矩阵，只需把系数 3 换成 \\(-3\\)：</p>
<div class="display-math">\\[
E^{-1}=
\\begin{pmatrix}
1&0\\\\
-3&1
\\end{pmatrix}.
\\]</div>
'''

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/site/pages/*.html']:
    files += glob.glob(pat)
files = sorted(set(files))

LOG = io.open('_work_inv.log', 'w', encoding='utf-8')
for f in files:
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    s = h.find(u'4.1 最小例子')
    if s < 0:
        continue
    e = h.find(u'直接相乘可得', s)
    if e < 0:
        LOG.write(u'SKIP(no end) %s\n' % f.decode('utf-8', 'replace'))
        continue
    pstart = h.rfind(u'<p>', s, e)
    hend = h.find(u'</h3>', s)
    if hend < 0 or pstart < 0:
        LOG.write(u'SKIP(markers) %s\n' % f.decode('utf-8', 'replace'))
        continue
    mid = hend + 5
    h2 = h[:mid] + u'\n' + NEW + h[pstart:]
    io.open(f, 'w', encoding='utf-8').write(h2)
    LOG.write(u'OK %s\n' % f.decode('utf-8', 'replace'))
LOG.close()
print('done')
