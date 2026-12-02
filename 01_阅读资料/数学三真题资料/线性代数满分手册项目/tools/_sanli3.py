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

# 主题二 §7 特殊矩阵 三连（插在 §8 秩之前）
matrix_sp = (
'<h3><a class="heading-anchor" id="matrix-sp-sanli"></a>三个特殊矩阵：投影、对合、秩一</h3>\n'
'<p><b>例 1（幂等 = 投影）：</b>\\(P=\\operatorname{diag}(1,0)\\)，\\(P^2=P\\)——它把平面压到 \\(x\\) 轴上再投影回来，做两次和做一次效果相同。</p>\n'
'<p><b>例 2（对合 = 撤回自己的操作）：</b>\\(S=\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}\\)，\\(S^2=I\\)——交换 \\(x,y\\) 坐标，再交换一次就还原；它自己就是自己的逆矩阵。</p>\n'
'<p><b>例 3（秩一：所有列都挤在一条直线上）：</b>\\(M=\\begin{pmatrix}1&2\\\\2&4\\end{pmatrix}=\\begin{pmatrix}1\\\\2\\end{pmatrix}\\begin{pmatrix}1&2\\end{pmatrix}\\)，两列成比例，秩 1——它把整个平面压到一条直线方向上，信息大量丢失。</p>\n'
)
for p in [MOBILE, SI, os.path.join(DS, 'matrix.html')]:
    EDITS.append((p, '<h2><a class="heading-anchor" id="matrix-s36"></a>', matrix_sp))

# 主题三 §8 矩阵多项式 三连（插在 §9 之前）
struct_poly = (
'<h3><a class="heading-anchor" id="structure-poly-sanli"></a>三个矩阵多项式：验证、圈定、反例</h3>\n'
'<p><b>例 1（矩阵方程验证）：</b>\\(A=\\operatorname{diag}(1,2)\\)，算 \\(A^2-3A+2I=\\operatorname{diag}(1,4)-\\operatorname{diag}(3,6)+\\operatorname{diag}(2,2)=O\\)——特征值 1、2 恰好都是 \\(\\lambda^2-3\\lambda+2=0\\) 的根。</p>\n'
'<p><b>例 2（由矩阵方程圈定特征值）：</b>若 \\(A^2=A\\)（幂等），特征向量上 \\(\\lambda^2=\\lambda\\)，所以特征值只能是 0 或 1。</p>\n'
'<p><b>例 3（反例提醒：不能开方）：</b>\\(A^2=I\\) 推出 \\(\\lambda=\\pm1\\)，但 <b>推不出</b> \\(A=\\pm I\\)——\\(S=\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}\\) 满足 \\(S^2=I\\) 却不是 \\(\\pm I\\)。矩阵方程只约束特征值，不锁定矩阵本身。</p>\n'
)
for p in [MOBILE, SI, os.path.join(DS, 'structure.html')]:
    EDITS.append((p, '<h2><a class="heading-anchor" id="structure-s24"></a>', struct_poly))

# md 版本
MD = []
MD.append((os.path.join(D, '02_矩阵及其运算_逆矩阵_伴随矩阵_秩.md'),
'## 8. 秩是信息保留量',
'''### 三个特殊矩阵：投影、对合、秩一

**例 1（幂等 = 投影）：** \\(P=\\operatorname{diag}(1,0)\\)，\\(P^2=P\\)——把平面压到 \\(x\\) 轴再投影回来，做两次和做一次效果相同。

**例 2（对合 = 撤回自己的操作）：** \\(S=\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}\\)，\\(S^2=I\\)——交换 \\(x,y\\) 坐标再交换一次就还原，它自己就是自己的逆矩阵。

**例 3（秩一：所有列都挤在一条直线上）：** \\(M=\\begin{pmatrix}1&2\\\\2&4\\end{pmatrix}=\\begin{pmatrix}1\\\\2\\end{pmatrix}\\begin{pmatrix}1&2\\end{pmatrix}\\)，两列成比例，秩 1——把整个平面压到一条直线方向，信息大量丢失。

## 8. 秩是信息保留量'''))

MD.append((os.path.join(D, '03_主题三_不变量特征方向与结构分解.md'),
'## 9. 本主题与其他三个主题的连接',
'''### 三个矩阵多项式：验证、圈定、反例

**例 1（矩阵方程验证）：** \\(A=\\operatorname{diag}(1,2)\\)，\\(A^2-3A+2I=O\\)——特征值 1、2 都是 \\(\\lambda^2-3\\lambda+2=0\\) 的根。

**例 2（由矩阵方程圈定特征值）：** 若 \\(A^2=A\\)，特征向量上 \\(\\lambda^2=\\lambda\\)，特征值只能是 0 或 1。

**例 3（反例提醒：不能开方）：** \\(A^2=I\\) 推出 \\(\\lambda=\\pm1\\)，但推不出 \\(A=\\pm I\\)——\\(S=\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}\\) 满足 \\(S^2=I\\) 却不是 \\(\\pm I\\)。矩阵方程只约束特征值，不锁定矩阵本身。

## 9. 本主题与其他三个主题的连接'''))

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
