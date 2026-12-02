# -*- coding: utf-8 -*-
# 自包含修复：记号先用后定义 + 自引用 + JSON 数据块同步
import io, glob

PAIRS = [
# 1) 主题一 N(A) 先用后定义：在秩—零度定理前补记号说明
(u'这就是秩—零度定理。它说明：',
 u'其中 \\(N(A)\\) 是零空间：所有满足 \\(Ax=0\\) 的输入向量 \\(x\\)，也就是被 \\(A\\) 送到零向量的方向；\\(\\dim\\) 表示维数。这就是秩—零度定理。它说明：'),

# 2) e_1/e_2 首次出现补定义
(u'矩阵的两列分别是标准基向量的像：',
 u'矩阵的两列，就是它作用在两个标准基向量上的结果。标准基向量 \\(e_1=(1,0)^T\\)、\\(e_2=(0,1)^T\\) 分别是“只动横坐标、只动纵坐标”的单位点：'),

# 3) tr 首次出现补定义（主题二幂零矩阵处）
(u'因此全部特征值都是 0，\\(\\det N=0\\)，\\(\\operatorname{tr}N=0\\)。',
 u'因此全部特征值都是 0，\\(\\det N=0\\)，迹 \\(\\operatorname{tr}N=0\\)（迹就是矩阵对角线元素相加的结果）。'),

# 4) 4.1 新段落去掉"前面"自引用
(u'矩阵的每一行就是一条“新坐标公式”。这和前面“矩阵的列是基向量的像”是同一件事的两种看法。',
 u'矩阵的每一行就是一条“新坐标公式”——行看系数，列看基向量的像，两种看法其实是一回事。'),
]

# JSON 数据块里的 4.1 旧文案（降级格式），整段替换
JSON_OLD_START = u'先研究一个只改变第二个坐标的操作'
JSON_END = u'直接相乘可得'
JSON_NEW = (u'平面上一个点可以用两个数表示：横坐标 x，纵坐标 y。现在做一个操作——横坐标不动，纵坐标加上横坐标的 3 倍。'
 u'操作完，点从 (x,y) 变成 (x, y+3x)。数学家用箭头 mapsto 记“变成”，所以上面这句话写成：\\n\\n'
 u' [\\n(x,y) mapsto(x,y+3x).\\n ]\\n\\n'
 u'关键一步：这个操作怎么写成矩阵？看新坐标是怎么算出来的——新横坐标 = 1乘x+0乘y，新纵坐标 = 3乘x+1乘y。'
 u'把这两行的系数抄进矩阵，再把 (x,y) 竖着写成列向量，就得到\\n\\n'
 u' [\\nE=\\n begin pmatrix \\n1&0  \\n3&1\\n end pmatrix ,\\n qquad text 也就是 qquad\\nE begin pmatrix x  \\ny end pmatrix\\n=\\n begin pmatrix x  \\ny+3x end pmatrix .\\n ]\\n\\n'
 u'矩阵的每一行就是一条“新坐标公式”——行看系数，列看基向量的像，两种看法其实是一回事。\\n\\n'
 u'要撤回这个操作，只需要把第二个坐标减去 3x：\\n\\n'
 u' [\\n(x,y+3x) mapsto(x,y).\\n ]\\n\\n'
 u'撤回的操作同样抄成矩阵，只需把系数 3 换成 -3：\\n\\n'
 u' [\\nE^ -1 =\\n begin pmatrix \\n1&0  \\n-3&1\\n end pmatrix .\\n ]\\n\\n')

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)
files = sorted(set(files))

LOG = io.open('_work_sc.log', 'w', encoding='utf-8')
for f in files:
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    for a, b in PAIRS:
        c = h.count(a)
        if c:
            h = h.replace(a, b)
            n += c
    # JSON blob 更新（仅当文件含 JSON 版旧文案且无 HTML 版）
    jn = 0
    s = h.find(JSON_OLD_START)
    if s >= 0 and 'book-section' not in h:
        e = h.find(JSON_END, s)
        if e > s:
            h = h[:s] + JSON_NEW + h[e:]
            jn = 1
    if n or jn:
        io.open(f, 'w', encoding='utf-8').write(h)
    LOG.write(u'%d+%d %s\n' % (n, jn, f.decode('utf-8', 'replace')))
LOG.close()
print('done')
