# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
D = os.path.join(BASE, 'source', 'four-theme-draft')
MOBILE = os.path.join(BASE, 'mobile', 'index.html')
SI = os.path.join(D, '线性代数满分手册_四主题版.html')
DS = os.path.join(BASE, 'desktop')
cache = {}
def get(p):
    if p not in cache: cache[p] = io.open(p, encoding='utf-8').read()
    return cache[p]

SPACE3 = [MOBILE, SI, os.path.join(DS, 'space.html')]
STRUCT3 = [MOBILE, SI, os.path.join(DS, 'structure.html')]

# Fix A: §8 读出基础解系向量的最后一步
anchorA = '这就是"从行最简形读出自由变量"的样子。</p>'
newA = ('这就是"从行最简形读出自由变量"的样子。</p>\n'
 '<p>再把答案读出来：行最简形两行对应方程 \(x_1-x_3=0,\\ x_2+2x_3=0\)。令自由变量 \(x_3=1\)，解得 \(x_1=1,\\ x_2=-2\)，所以 \(\\eta=(1,-2,1)^T\)——这就是上面说的"取 1、其余取 0"的具体样子。</p>')
for p in SPACE3:
    s = get(p)
    if anchorA in s:
        cache[p] = s.replace(anchorA, newA, 1); print(('OK  A '+os.path.basename(p)).encode('utf-8'))
    else: print(('MISS A '+os.path.basename(p)).encode('utf-8'))

# Fix B: 3x3 完整计算示范（特征值+特征向量）
eig3 = (
 '<h3><a class="heading-anchor" id="structure-eig3"></a>完整计算示范：3 阶矩阵求特征值与特征向量</h3>\n'
 '<p>取 \(A=\\begin{pmatrix}1&2&1\\\\0&3&1\\\\0&0&2\\end{pmatrix}\)。第一步求特征值：它是上三角矩阵，特征值直接在对角线上——1、3、2（验证：特征方程 \((\\lambda-1)(\\lambda-3)(\\lambda-2)=0\)）。第二步逐个解特征向量，流程都是解 \((\\lambda I-A)x=0\)：</p>\n'
 '<p><b>\\(\\lambda=1\\)：</b>\((A-I)x=0\) 化简后只剩 \(x_3=0,\\ 2x_2+x_3=0\)，取 \(v_1=(1,0,0)^T\)。<b>\\(\\lambda=2\\)：</b>\((A-2I)x=0\) 给出 \(x_2+x_3=0,\\ -x_1+2x_2+x_3=0\)，令 \(x_3=1\) 得 \(v_2=(-1,-1,1)^T\)。<b>\\(\\lambda=3\\)：</b>\((A-3I)x=0\) 给出 \(x_3=0,\\ x_1=x_2\)，取 \(v_3=(1,1,0)^T\)。三步流程不变：先特征值，再逐个回代解齐次方程组。</p>\n'
)
anchorB = '<h2><a class="heading-anchor" id="structure-s14"></a>'
for p in STRUCT3:
    s = get(p)
    if anchorB in s:
        cache[p] = s.replace(anchorB, eig3 + anchorB, 1); print(('OK  B '+os.path.basename(p)).encode('utf-8'))
    else: print(('MISS B '+os.path.basename(p)).encode('utf-8'))

# md 版本
M1 = os.path.join(D, '01_主题一_方程组与空间.md')
s = get(M1)
old_md_a = '这就是"从行最简形读出自由变量"的样子。'
if old_md_a in s:
    cache[M1] = s.replace(old_md_a, old_md_a + '\n\n再把答案读出来：行最简形两行对应方程 \\(x_1-x_3=0,\\ x_2+2x_3=0\\)。令自由变量 \\(x_3=1\\)，解得 \\(x_1=1,\\ x_2=-2\\)，所以 \\(\\eta=(1,-2,1)^T\\)——这就是上面说的"取 1、其余取 0"的具体样子。', 1)
    print('OK  A md01')
else: print('MISS A md01')

M3 = os.path.join(D, '03_主题三_不变量特征方向与结构分解.md')
s = get(M3)
eig3_md = (
 '### 完整计算示范：3 阶矩阵求特征值与特征向量\n\n'
 '取 \\(A=\\begin{pmatrix}1&2&1\\\\0&3&1\\\\0&0&2\\end{pmatrix}\\)。第一步求特征值：它是上三角矩阵，特征值直接在对角线上——1、3、2（验证：特征方程 \\((\\lambda-1)(\\lambda-3)(\\lambda-2)=0\\)）。第二步逐个解特征向量，流程都是解 \\((\\lambda I-A)x=0\\)：\n\n'
 '**\\(\\lambda=1\\)：** \\((A-I)x=0\\) 化简后只剩 \\(x_3=0,\\ 2x_2+x_3=0\\)，取 \\(v_1=(1,0,0)^T\\)。**\\(\\lambda=2\\)：** \\((A-2I)x=0\\) 给出 \\(x_2+x_3=0,\\ -x_1+2x_2+x_3=0\\)，令 \\(x_3=1\\) 得 \\(v_2=(-1,-1,1)^T\\)。**\\(\\lambda=3\\)：** \\((A-3I)x=0\\) 给出 \\(x_3=0,\\ x_1=x_2\\)，取 \\(v_3=(1,1,0)^T\\)。三步流程不变：先特征值，再逐个回代解齐次方程组。\n\n'
)
anchor_md_b = '## 5. 相似是同一个操作换坐标'
if anchor_md_b in s:
    cache[M3] = s.replace(anchor_md_b, eig3_md + anchor_md_b, 1); print('OK  B md03')
else: print('MISS B md03')

for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
print('written', len(cache))
