# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
FILES = [os.path.join(BASE, 'mobile', 'index.html'),
         os.path.join(BASE, 'source', 'four-theme-draft', u'线性代数满分手册_四主题版.html'),
         os.path.join(BASE, 'desktop', 'quadratic.html')]
M4 = os.path.join(BASE, 'source', 'four-theme-draft', u'04_主题四_二次型正交与正定.md')
cache = {}
def get(p):
    if p not in cache: cache[p] = io.open(p, encoding='utf-8').read()
    return cache[p]
def rep(p, old, new, tag):
    s = get(p)
    if old in s:
        cache[p] = s.replace(old, new, 1); print(('OK ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))
    else:
        print(('MISS ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))

# ===== 1. Q 的完整推导（真题 2022-21）=====
# 把"取相应的标准正交特征向量组成"扩成三步
old_q = u'取相应的标准正交特征向量组成</p>'
new_q = (u'特征向量怎么求、Q 怎么拼？分三步走。</p>\n'
 u'<p><b>第一步：二重根 \\(\\lambda=4\\) 解 \\((A-4I)x=0\\)。</b></p>\n'
 u'<div class="display-math">\\[ A-4I= \\begin{pmatrix} -1&0&1\\\\ 0&0&0\\\\ 1&0&-1 \\end{pmatrix}. \\]</div>\n'
 u'<p>方程只给出 \\(x_3=x_1\\)，\\(x_2\\) 自由——两个独立特征向量 \\((1,0,1)^T\\) 和 \\((0,1,0)^T\\)，'
 u'恰好已经互相垂直（内积为 0），只需各自除以长度单位化：\\((\\tfrac{1}{\\sqrt2},0,\\tfrac{1}{\\sqrt2})^T\\) 和 \\((0,1,0)^T\\)。'
 u'<b>二重根凑出两个特征向量</b>正是"几何重数=代数重数才能对角化"的实例。</p>\n'
 u'<p><b>第二步：\\(\\lambda=2\\) 解 \\((A-2I)x=0\\)。</b></p>\n'
 u'<div class="display-math">\\[ A-2I= \\begin{pmatrix} 1&0&1\\\\ 0&2&0\\\\ 1&0&1 \\end{pmatrix}. \\]</div>\n'
 u'<p>方程给出 \\(x_2=0\\)、\\(x_1=-x_3\\)，特征向量 \\((1,0,-1)^T\\)，单位化得 \\((\\tfrac{1}{\\sqrt2},0,-\\tfrac{1}{\\sqrt2})^T\\)。</p>\n'
 u'<p><b>第三步：三个单位特征向量按列排进矩阵。</b>特征值顺序对应 \\(\\operatorname{diag}(4,4,2)\\)，'
 u'所以 \\(Q\\) 的三列依次是 \\(\\lambda=4\\) 的两个、\\(\\lambda=2\\) 的一个（特征向量差一个负号不影响）：</p>\n'
 u'<p>取相应的标准正交特征向量组成</p>')
for p in FILES: rep(p, old_q, new_q, 'Qsteps')

# ===== 2. 惯性指数/标准形/规范形 补定义 =====
old_inertia = u'合同变换保的是惯性指数：正平方项、负平方项、零平方项各几个。</p>'
new_inertia = (u'合同变换保的是惯性指数：正平方项、负平方项、零平方项各几个。'
 u'顺手对齐三个词：<b>标准形</b> = 只剩平方项、没有交叉项的式子；<b>规范形</b> = 标准形里系数只取 \\(\\pm1\\) 或 0 的最简形式；'
 u'<b>惯性指数</b> \\(p,q\\) 就是标准形里正、负平方项各自的个数——合同变换不改变 \\(p,q\\)，这就是"惯性"。</p>')
for p in FILES: rep(p, old_inertia, new_inertia, 'inertia')

# ===== 3. md04 同步 =====
s = get(M4)
# md Q 段
old_md_q = u'取相应的标准正交特征向量组成'
if old_md_q in s and u'分三步走' not in s:
    new_md_q = (u'特征向量怎么求、Q 怎么拼？分三步走。\n\n'
     u'**第一步：二重根 \\(\\lambda=4\\) 解 \\((A-4I)x=0\\)。**\n\n'
     u'\\[ A-4I= \\begin{pmatrix} -1&0&1\\\\ 0&0&0\\\\ 1&0&-1 \\end{pmatrix}. \\]\n\n'
     u'方程只给出 \\(x_3=x_1\\)，\\(x_2\\) 自由——两个独立特征向量 \\((1,0,1)^T\\) 和 \\((0,1,0)^T\\)，'
     u'恰好已经互相垂直（内积为 0），只需各自除以长度单位化：\\((\\tfrac{1}{\\sqrt2},0,\\tfrac{1}{\\sqrt2})^T\\) 和 \\((0,1,0)^T\\)。'
     u'**二重根凑出两个特征向量**正是"几何重数=代数重数才能对角化"的实例。\n\n'
     u'**第二步：\\(\\lambda=2\\) 解 \\((A-2I)x=0\\)。**\n\n'
     u'\\[ A-2I= \\begin{pmatrix} 1&0&1\\\\ 0&2&0\\\\ 1&0&1 \\end{pmatrix}. \\]\n\n'
     u'方程给出 \\(x_2=0\\)、\\(x_1=-x_3\\)，特征向量 \\((1,0,-1)^T\\)，单位化得 \\((\\tfrac{1}{\\sqrt2},0,-\\tfrac{1}{\\sqrt2})^T\\)。\n\n'
     u'**第三步：三个单位特征向量按列排进矩阵。**特征值顺序对应 \\(\\operatorname{diag}(4,4,2)\\)，'
     u'所以 \\(Q\\) 的三列依次是 \\(\\lambda=4\\) 的两个、\\(\\lambda=2\\) 的一个（特征向量差一个负号不影响）：\n\n'
     u'取相应的标准正交特征向量组成')
    cache[M4] = s.replace(old_md_q, new_md_q, 1); print('OK Qsteps md04')
# md inertia
old_md_in = u'合同变换保的是惯性指数：正平方项、负平方项、零平方项各几个。'
if old_md_in in s and u'规范形' not in s:
    s2 = s.replace(old_md_in, old_md_in + u'顺手对齐三个词：**标准形** = 只剩平方项、没有交叉项的式子；**规范形** = 标准形里系数只取 \\(\\pm1\\) 或 0 的最简形式；**惯性指数** \\(p,q\\) 就是标准形里正、负平方项各自的个数——合同变换不改变 \\(p,q\\)，这就是"惯性"。', 1)
    cache[M4] = s2; print('OK inertia md04')

for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
print('written', len(cache))
