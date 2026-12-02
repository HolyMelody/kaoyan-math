# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    BASE = BASE.decode('utf-8')
except UnicodeDecodeError:
    BASE = BASE.decode('gbk')
D = os.path.join(BASE, 'source', 'four-theme-draft')
MOBILE = os.path.join(BASE, 'mobile', 'index.html')
SI = os.path.join(D, '线性代数满分手册_四主题版.html')
DS = os.path.join(BASE, 'desktop')

cache = {}
def get(p):
    if p not in cache:
        cache[p] = io.open(p, encoding='utf-8').read()
    return cache[p]

EDITS = []

# ---- 主题一 §2 线性表示 三连（插在 §3 之前）----
space_lin = (
'<h3><a class="heading-anchor" id="space-lin-sanli"></a>三个向量组：能拼出、拼不出、能拼出很多种</h3>\n'
'<p><b>例 1（能表示）：</b>\\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(1,-1)^T\\)，目标 \\(b=(3,1)^T\\)。解 \\(c_1\\alpha_1+c_2\\alpha_2=b\\) 得 \\(c_1=2,c_2=1\\)，即 \\(b=2\\alpha_1+\\alpha_2\\)——\\(b\\) 在这两列张成的范围内。</p>\n'
'<p><b>例 2（不能表示）：</b>\\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(2,2)^T\\) 是共线的，两列只能拼出斜率为 1 的那条直线；目标 \\(b=(1,0)^T\\) 不在这条直线上，<b>怎么组合都拼不出</b>——这正是"\\(b\\notin C(A)\\) 无解"的几何画面。</p>\n'
'<p><b>例 3（能拼出很多种）：</b>\\(e_1=(1,0)^T\\)、\\(e_2=(0,1)^T\\)、\\(\\alpha_3=(1,1)^T\\)，目标 \\(b=(2,3)^T\\)。设 \\(c_3=t\\) 任意，则 \\(c_1=2-t,c_2=3-t\\) 都满足——同一个 \\(b\\) 有无穷多种表示，系数不唯一。</p>\n'
)
for p in [MOBILE, SI, os.path.join(DS, 'space.html')]:
    EDITS.append((p, '<h2><a class="heading-anchor" id="space-s6"></a>', space_lin))

# ---- 主题一 §3 零空间 三连（插在 §4 之前）----
space_zero = (
'<h3><a class="heading-anchor" id="space-zero-sanli"></a>三个零空间：一个点、一条线、一个平面</h3>\n'
'<p><b>例 1（零空间只有原点）：</b>\\(A=\\operatorname{diag}(1,2)\\) 可逆，\\(Ax=0\\) 只有零解，\\(N(A)=\\{0\\}\\)——没有"能白加的方向"，解唯一。</p>\n'
'<p><b>例 2（零空间是一条直线）：</b>\\(A=\\begin{pmatrix}1&-1\\\\1&-1\\end{pmatrix}\\)，\\(Ax=0\\) 要求 \\(x_1=x_2\\)，零空间是直线 \\(\\operatorname{span}\\{(1,1)^T\\}\\)——齐次解可以沿这条线任意滑动，非齐次解就不唯一。</p>\n'
'<p><b>例 3（零空间是一个平面）：</b>\\(A=\\operatorname{diag}(1,0,0)\\)，\\(Ax=0\\) 只要求 \\(x_1=0\\)，零空间是 \\(yz\\) 平面——三维里有两整个自由方向，通解里就有两个参数。</p>\n'
)
for p in [MOBILE, SI, os.path.join(DS, 'space.html')]:
    EDITS.append((p, '<h2><a class="heading-anchor" id="space-s8"></a>', space_zero))

# ---- 主题一 §6 相关性 三连（插在 §7 之前）----
space_rel = (
'<h3><a class="heading-anchor" id="space-rel-sanli"></a>三个向量组：无关、相关但不共线、共线</h3>\n'
'<p><b>例 1（线性无关）：</b>\\(\\alpha_1=(1,0)^T,\\ \\alpha_2=(0,1)^T\\)。\\(c_1\\alpha_1+c_2\\alpha_2=0\\) 只有 \\(c_1=c_2=0\\)，两个向量不共线、各自有独立贡献。</p>\n'
'<p><b>例 2（相关但两两不共线）：</b>\\(\\alpha_1=(1,0)^T,\\ \\alpha_2=(1,1)^T,\\ \\alpha_3=(2,1)^T\\)。任意两个都不成比例，但 \\(\\alpha_3=\\alpha_1+\\alpha_2\\)——三个向量里有"重复贡献"，所以相关；这正是 \\(r(A)&lt;3\\) 的情形。</p>\n'
'<p><b>例 3（最强相关：共线）：</b>\\(\\alpha_1=(1,2)^T,\\ \\alpha_2=(2,4)^T=2\\alpha_1\\)。第二个向量完全是第一个的 2 倍，张成的范围只是一条直线，秩只有 1。</p>\n'
)
for p in [MOBILE, SI, os.path.join(DS, 'space.html')]:
    EDITS.append((p, '<h2><a class="heading-anchor" id="space-s12"></a>', space_rel))

# ---- 主题三 §4 特征值 三连（插在 §5 之前）----
struct_eig = (
'<h3><a class="heading-anchor" id="structure-eig-sanli"></a>三个矩阵的特征值：互异、重根、没有实根</h3>\n'
'<p><b>例 1（互异特征值）：</b>\\(\\operatorname{diag}(1,2,3)\\) 的特征值是 1、2、3，各不相同——每个特征方向上的伸缩倍数都不同。</p>\n'
'<p><b>例 2（重根）：</b>\\(\\operatorname{diag}(2,2,3)\\) 的特征值是 2（二重）、3——\\(\\lambda=2\\) 对应的不止一个方向，是整个 \\(xy\\) 平面。</p>\n'
'<p><b>例 3（反例：旋转矩阵没有实特征值）：</b>\\(R=\\begin{pmatrix}0&-1\\\\1&0\\end{pmatrix}\\) 把每个向量都转 90°，特征方程 \\(\\lambda^2+1=0\\) 没有实数根——不是所有矩阵都有实特征方向，实对称矩阵能保证有，是它的特权。</p>\n'
)
for p in [MOBILE, SI, os.path.join(DS, 'structure.html')]:
    EDITS.append((p, '<h2><a class="heading-anchor" id="structure-s14"></a>', struct_eig))

# ---- 主题四 §1 二次型 三连（插在 §2 之前）----
quad_ex = (
'<h3><a class="heading-anchor" id="quadratic-sanli2"></a>三个二次型：椭圆、双曲线、退化成直线</h3>\n'
'<p><b>例 1（正定型）：</b>\\(f=x_1^2+x_2^2\\)，等高线 \\(x_1^2+x_2^2=c\\) 是一圈圈椭圆（这里是圆）——从原点向任何方向都在往上走。</p>\n'
'<p><b>例 2（不定型）：</b>\\(f=x_1x_2\\)，等高线 \\(x_1x_2=c\\) 是双曲线——沿 \\(x_1=x_2\\) 方向取正值、沿 \\(x_1=-x_2\\) 方向取负值，符号随方向变。</p>\n'
'<p><b>例 3（退化型）：</b>\\(f=(x_1+x_2)^2\\)，等高线是两条平行直线 \\(x_1+x_2=\\pm\\sqrt c\\)——垂直于 \\((1,1)\\) 方向的整条轴上 \\(f=0\\)，说明这个二次型"压扁"了一个方向。</p>\n'
)
for p in [MOBILE, SI, os.path.join(DS, 'quadratic.html')]:
    EDITS.append((p, '<h2><a class="heading-anchor" id="quadratic-s5"></a>', quad_ex))

# ---------- md 版本 ----------
MD = []
MD.append((os.path.join(D, '01_主题一_方程组与空间.md'),
'## 3. 为什么会有唯一解和无穷多解',
'''### 三个向量组：能拼出、拼不出、能拼出很多种

**例 1（能表示）：** \\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(1,-1)^T\\)，目标 \\(b=(3,1)^T\\)。解 \\(c_1\\alpha_1+c_2\\alpha_2=b\\) 得 \\(c_1=2,c_2=1\\)，即 \\(b=2\\alpha_1+\\alpha_2\\)。

**例 2（不能表示）：** \\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(2,2)^T\\) 是共线的，只能拼出斜率为 1 的直线；\\(b=(1,0)^T\\) 不在这条直线上，怎么组合都拼不出——这正是"\\(b\\notin C(A)\\) 无解"的几何画面。

**例 3（能拼出很多种）：** \\(e_1=(1,0)^T\\)、\\(e_2=(0,1)^T\\)、\\(\\alpha_3=(1,1)^T\\)，目标 \\(b=(2,3)^T\\)。设 \\(c_3=t\\) 任意，则 \\(c_1=2-t,c_2=3-t\\) 都满足——同一个 \\(b\\) 有无穷多种表示。

## 3. 为什么会有唯一解和无穷多解'''))

MD.append((os.path.join(D, '01_主题一_方程组与空间.md'),
'## 4. 秩是“有效独立条件”的数量',
'''### 三个零空间：一个点、一条线、一个平面

**例 1（零空间只有原点）：** \\(A=\\operatorname{diag}(1,2)\\) 可逆，\\(Ax=0\\) 只有零解，\\(N(A)=\\{0\\}\\)。

**例 2（零空间是一条直线）：** \\(A=\\begin{pmatrix}1&-1\\\\1&-1\\end{pmatrix}\\)，\\(Ax=0\\) 要求 \\(x_1=x_2\\)，零空间是直线 \\(\\operatorname{span}\\{(1,1)^T\\}\\)。

**例 3（零空间是一个平面）：** \\(A=\\operatorname{diag}(1,0,0)\\)，\\(Ax=0\\) 只要求 \\(x_1=0\\)，零空间是 \\(yz\\) 平面，通解里有两个参数。

## 4. 秩是“有效独立条件”的数量'''))

MD.append((os.path.join(D, '01_主题一_方程组与空间.md'),
'## 7. 极大无关组为什么从原矩阵的主元列中选',
'''### 三个向量组：无关、相关但不共线、共线

**例 1（线性无关）：** \\(\\alpha_1=(1,0)^T,\\ \\alpha_2=(0,1)^T\\)，\\(c_1\\alpha_1+c_2\\alpha_2=0\\) 只有零解。

**例 2（相关但两两不共线）：** \\(\\alpha_1=(1,0)^T,\\ \\alpha_2=(1,1)^T,\\ \\alpha_3=(2,1)^T\\)，任意两个不成比例，但 \\(\\alpha_3=\\alpha_1+\\alpha_2\\)——有重复贡献所以相关，\\(r(A)<3\\)。

**例 3（最强相关：共线）：** \\(\\alpha_1=(1,2)^T,\\ \\alpha_2=(2,4)^T=2\\alpha_1\\)，张成范围只是一条直线，秩只有 1。

## 7. 极大无关组为什么从原矩阵的主元列中选'''))

MD.append((os.path.join(D, '03_主题三_不变量特征方向与结构分解.md'),
'## 5. 相似是同一个操作换坐标',
'''### 三个矩阵的特征值：互异、重根、没有实根

**例 1（互异特征值）：** \\(\\operatorname{diag}(1,2,3)\\) 的特征值是 1、2、3。

**例 2（重根）：** \\(\\operatorname{diag}(2,2,3)\\) 的特征值是 2（二重）、3——\\(\\lambda=2\\) 对应整个 \\(xy\\) 平面。

**例 3（反例：旋转矩阵没有实特征值）：** \\(R=\\begin{pmatrix}0&-1\\\\1&0\\end{pmatrix}\\) 把每个向量转 90°，特征方程 \\(\\lambda^2+1=0\\) 没有实数根——实对称矩阵能保证有实特征值，是它的特权。

## 5. 相似是同一个操作换坐标'''))

MD.append((os.path.join(D, '04_主题四_二次型正交与正定.md'),
'## 2. 为什么总能使用对称矩阵',
'''### 三个二次型：椭圆、双曲线、退化成直线

**例 1（正定型）：** \\(f=x_1^2+x_2^2\\)，等高线是椭圆（这里是圆）——从原点向任何方向都往上走。

**例 2（不定型）：** \\(f=x_1x_2\\)，等高线是双曲线——沿 \\(x_1=x_2\\) 取正值、沿 \\(x_1=-x_2\\) 取负值。

**例 3（退化型）：** \\(f=(x_1+x_2)^2\\)，等高线是两条平行直线——垂直于 \\((1,1)\\) 的整条轴上 \\(f=0\\)，说明压扁了一个方向。

## 2. 为什么总能使用对称矩阵'''))

# ---------- apply ----------
for path, anchor, block in EDITS:
    s = get(path)
    if anchor in s:
        cache[path] = s.replace(anchor, block + anchor, 1)
        print(('OK   ' + os.path.basename(path)).encode('utf-8'))
    else:
        print(('MISS ' + os.path.basename(path)).encode('utf-8'))

for path, anchor, block in MD:
    s = get(path)
    if anchor in s:
        cache[path] = s.replace(anchor, block, 1)
        print(('OK   ' + os.path.basename(path)).encode('utf-8'))
    else:
        print(('MISS ' + os.path.basename(path)).encode('utf-8'))

for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
