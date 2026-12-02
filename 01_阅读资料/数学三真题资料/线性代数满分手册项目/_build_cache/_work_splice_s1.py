# -*- coding: utf-8 -*-
# 在 1.1 小节前插入例2/例3，并给原例子加"例 1"标签
import io, glob

NEW_HTML = io.open('_new_s1.html', encoding='utf-8').read()
NEW_MD = io.open('_new_s1.md', encoding='utf-8').read()

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)

LOG = io.open('_work_splice_s1.log', 'w', encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    # 例1 标签
    a1 = u'先看一个最简单的二维操作。把平面上的向量'
    if a1 in h:
        h = h.replace(a1, u'<b>例 1：一般的线性操作。</b>把平面上的向量', 1)
        n += 1
    # 插入例2/例3：anchor 版
    anchor = u'<h3><a class="heading-anchor" id="matrix-s4"></a>1.1 矩阵乘向量的列向量解释</h3>'
    if anchor in h and u'例 2：对角矩阵' not in h:
        h = h.replace(anchor, NEW_HTML + anchor, 1)
        n += 1
    # md / 无 anchor 版：插到 "### 1.1" 或 "## 1.1" 或 "1.1 矩阵乘向量" 所在标题前
    elif u'例 2：对角矩阵' not in h:
        for mark in [u'### 1.1 矩阵乘向量', u'## 1.1 矩阵乘向量', u'<h3>1.1 矩阵乘向量', u'<h2>1.1 矩阵乘向量']:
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
