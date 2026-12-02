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

EDITS = []  # (paths, old, new)
SPACE3 = [MOBILE, SI, os.path.join(DS, 'space.html')]
QUAD3 = [MOBILE, SI, os.path.join(DS, 'quadratic.html')]
STRUCT3 = [MOBILE, SI, os.path.join(DS, 'structure.html')]

# F1 转置 ^T：space-lin-sanli 例1 首现处加注
EDITS.append((SPACE3,
'\\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(1,-1)^T\\)，目标',
'\\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(1,-1)^T\\)<span class="dim">（上标 \\(T\\) 是"转置"：把横排的数竖过来写成列向量，\\(A^T\\) 就是把 \\(A\\) 的行列互换）</span>，目标'))

# F7 span：zero-sanli 例2
EDITS.append((SPACE3,
'零空间是直线 \\(\\operatorname{span}\\{(1,1)^T\\}\\)——齐次解可以沿这条线任意滑动',
'零空间是直线 \\(\\operatorname{span}\\{(1,1)^T\\}\\)（\\(\\operatorname{span}\\) 读作"张成"：这个向量的所有倍数构成的集合，就是这条直线）——齐次解可以沿这条线任意滑动'))

# F4 ∈ / R^n：C(A) 定义式后
EDITS.append((SPACE3,
'<p>所以“有没有解”不是算出来的结果，而是一个归属问题',
'<p>这行式子里 \\(\\in\\) 读作"属于"，\\(\\mathbb R^n\\) 指"所有 \\(n\\) 维实数组成的列向量的集合"——\\(C(A)\\) 就是 \\(A\\) 所有可能输出的集合。</p>\n<p>所以“有没有解”不是算出来的结果，而是一个归属问题'))

# F5 行最简形完整消元例（§8 开头）
EDITS.append((SPACE3,
'<p>把齐次方程组 \\(Ax=0\\) 化为行最简形。</p>',
'<p>把齐次方程组 \\(Ax=0\\) 化为行最简形。看一个完整过程：\\(A=\\begin{pmatrix}1&1&1\\\\1&2&3\\end{pmatrix}\\)，第 2 行减第 1 行得 \\(\\begin{pmatrix}1&1&1\\\\0&1&2\\end{pmatrix}\\)，再第 1 行减第 2 行，化成行最简形 \\(\\begin{pmatrix}1&0&-1\\\\0&1&2\\end{pmatrix}\\)——主元落在第 1、2 列，只有 \\(x_3\\) 是自由变量，这就是"从行最简形读出自由变量"的样子。</p>'))

# F2+F3 主题四：Gram-Schmidt 步骤 + 单位化
EDITS.append((QUAD3,
'于是总能凑出一整套正交特征向量排成 \\(Q\\) 的列，这就是"可以正交对角化"的全部理由。</p>',
'于是总能凑出一整套正交特征向量排成 \\(Q\\) 的列，这就是"可以正交对角化"的全部理由。</p>\n'
'<p><b>Gram–Schmidt 一步一步算（二维示范）：</b>给 \\(\\alpha_1=(1,1)^T,\\ \\alpha_2=(1,0)^T\\)。第一步<b>单位化</b>：\\(e_1=\\alpha_1/\\|\\alpha_1\\|=\\frac1{\\sqrt2}(1,1)^T\\)（\\(\\|v\\|=\\sqrt{v^Tv}\\) 是向量的长度）。第二步把 \\(\\alpha_2\\) 在 \\(e_1\\) 方向上的分量减掉：\\(\\beta_2=\\alpha_2-(\\alpha_2^Te_1)e_1=(1,0)^T-\\frac1{\\sqrt2}\\cdot\\frac1{\\sqrt2}(1,1)^T=(\\frac12,-\\frac12)^T\\)。再单位化：\\(e_2=\\beta_2/\\|\\beta_2\\|=\\frac1{\\sqrt2}(1,-1)^T\\)。检验：\\(e_1^Te_2=\\frac12-\\frac12=0\\)，两两正交。</p>'))

EDITS.append((QUAD3,
'<p>它保持内积，也保持长度和夹角。</p>',
'<p>它保持内积，也保持长度和夹角。把 \\(Q^TQ=I\\) 翻译成大白话：\\(Q\\) 的每一列都是<b>单位向量</b>（长度为 1）且两两正交。考场上由特征向量拼 \\(Q\\) 时，最后一步永远是<b>单位化</b>——把每个特征向量除以它的长度 \\(\\|v\\|=\\sqrt{v^Tv}\\)，否则 \\(Q\\) 不正交、\\(Q^TQ\\ne I\\)。</p>'))

# F6 特征向量完整例（§4 末尾，structure-s14 之前）
struct_eigvec = (
'<h3><a class="heading-anchor" id="structure-eigvec"></a>一个完整例子：从特征值解出特征向量</h3>\n'
'<p>取 \\(A=\\begin{pmatrix}1&2\\\\0&3\\end{pmatrix}\\)，特征值是 1 和 3（特征方程 \\((\\lambda-1)(\\lambda-3)=0\\)）。求 \\(\\lambda=1\\) 的特征向量：解 \\((A-I)x=0\\)，即 \\(\\begin{pmatrix}0&2\\\\0&2\\end{pmatrix}\\begin{pmatrix}x_1\\\\x_2\\end{pmatrix}=0\\)，得 \\(x_2=0\\)，取 \\(v_1=(1,0)^T\\)。求 \\(\\lambda=3\\) 的：\\((A-3I)x=0\\) 即 \\(\\begin{pmatrix}-2&2\\\\0&0\\end{pmatrix}x=0\\)，得 \\(x_1=x_2\\)，取 \\(v_2=(1,1)^T\\)。流程固定：特征值 → 解 \\((\\lambda I-A)x=0\\) → 得特征向量。</p>\n'
)
EDITS.append((STRUCT3, '<h2><a class="heading-anchor" id="structure-s14"></a>', struct_eigvec))

# ---------- md 版本 ----------
MDE = []
MDE.append((os.path.join(D, '01_主题一_方程组与空间.md'),
'**例 1（能表示）：** \\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(1,-1)^T\\)，目标',
'**例 1（能表示）：** \\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(1,-1)^T\\)（上标 \\(T\\) 是"转置"：把横排的数竖过来写成列向量）' if False else '**例 1（能表示）：** \\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(1,-1)^T\\)（上标 \\(T\\) 是"转置"：把横排的数竖过来写成列向量，\\(A^T\\) 就是把 \\(A\\) 的行列互换）、目标'))
# fix: above replacement drops the second vector; do simpler targeted replaces below instead
MDE.pop()

# md: F1 — insert gloss after first ^T use in lin-sanli block
MDE.append((os.path.join(D, '01_主题一_方程组与空间.md'),
'\\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(1,-1)^T\\)，目标',
'\\(\\alpha_1=(1,1)^T\\)、\\(\\alpha_2=(1,-1)^T\\)（上标 \\(T\\) 是"转置"：把横排的数竖过来写成列向量，\\(A^T\\) 就是把 \\(A\\) 的行列互换），目标'))
# md: F7 span
MDE.append((os.path.join(D, '01_主题一_方程组与空间.md'),
'零空间是直线 \\(\\operatorname{span}\\{(1,1)^T\\}\\)——齐次解可以沿这条线任意滑动',
'零空间是直线 \\(\\operatorname{span}\\{(1,1)^T\\}\\)（\\(\\operatorname{span}\\) 读作"张成"：这个向量的所有倍数构成的集合，就是这条直线）——齐次解可以沿这条线任意滑动'))
# md: F5 行最简形 — md 01 §8 开头
MDE.append((os.path.join(D, '01_主题一_方程组与空间.md'),
'把齐次方程组 \\(Ax=0\\) 化为行最简形。',
'把齐次方程组 \\(Ax=0\\) 化为行最简形。看一个完整过程：\\(A=\\begin{pmatrix}1&1&1\\\\1&2&3\\end{pmatrix}\\)，第 2 行减第 1 行得 \\(\\begin{pmatrix}1&1&1\\\\0&1&2\\end{pmatrix}\\)，再第 1 行减第 2 行，化成行最简形 \\(\\begin{pmatrix}1&0&-1\\\\0&1&2\\end{pmatrix}\\)——主元落在第 1、2 列，只有 \\(x_3\\) 是自由变量，这就是"从行最简形读出自由变量"的样子。'))
# md: F4 C(A)/∈ — find the display-math line in md 01
MDE.append((os.path.join(D, '01_主题一_方程组与空间.md'),
'C(A)=\\{Ax:x\\in\\mathbb R^n\\}.',
'C(A)=\\{Ax:x\\in\\mathbb R^n\\}.\n\n这里 \\(\\in\\) 读作"属于"，\\(\\mathbb R^n\\) 指"所有 \\(n\\) 维实数组成的列向量的集合"——\\(C(A)\\) 就是 \\(A\\) 所有可能输出的集合。'))
# md: F2+F3 主题四 — GS example + 单位化. anchors in md 04
MDE.append((os.path.join(D, '04_主题四_二次型正交与正定.md'),
'它保持内积，也保持长度和夹角。',
'它保持内积，也保持长度和夹角。把 \\(Q^TQ=I\\) 翻译成大白话：\\(Q\\) 的每一列都是**单位向量**（长度为 1）且两两正交。考场上由特征向量拼 \\(Q\\) 时，最后一步永远是**单位化**——把每个特征向量除以它的长度 \\(\\|v\\|=\\sqrt{v^Tv}\\)，否则 \\(Q\\) 不正交、\\(Q^TQ\\ne I\\)。'))
MDE.append((os.path.join(D, '04_主题四_二次型正交与正定.md'),
'## 5. 合同和相似解决的是不同问题',
'''### Gram–Schmidt 一步一步算（二维示范）

给 \\(\\alpha_1=(1,1)^T,\\ \\alpha_2=(1,0)^T\\)。第一步**单位化**：\\(e_1=\\alpha_1/\\|\\alpha_1\\|=\\frac1{\\sqrt2}(1,1)^T\\)（\\(\\|v\\|=\\sqrt{v^Tv}\\) 是向量的长度）。第二步把 \\(\\alpha_2\\) 在 \\(e_1\\) 方向上的分量减掉：\\(\\beta_2=\\alpha_2-(\\alpha_2^Te_1)e_1=(1,0)^T-\\frac1{\\sqrt2}\\cdot\\frac1{\\sqrt2}(1,1)^T=(\\frac12,-\\frac12)^T\\)。再单位化：\\(e_2=\\beta_2/\\|\\beta_2\\|=\\frac1{\\sqrt2}(1,-1)^T\\)。检验：\\(e_1^Te_2=\\frac12-\\frac12=0\\)，两两正交。

## 5. 合同和相似解决的是不同问题'''))
# md: F6 特征向量例 — before "## 5. 相似" in 03 md
MDE.append((os.path.join(D, '03_主题三_不变量特征方向与结构分解.md'),
'## 5. 相似是同一个操作换坐标',
'''### 一个完整例子：从特征值解出特征向量

取 \\(A=\\begin{pmatrix}1&2\\\\0&3\\end{pmatrix}\\)，特征值是 1 和 3。求 \\(\\lambda=1\\) 的特征向量：解 \\((A-I)x=0\\)，即 \\(\\begin{pmatrix}0&2\\\\0&2\\end{pmatrix}\\begin{pmatrix}x_1\\\\x_2\\end{pmatrix}=0\\)，得 \\(x_2=0\\)，取 \\(v_1=(1,0)^T\\)。求 \\(\\lambda=3\\) 的：\\((A-3I)x=0\\) 即 \\(\\begin{pmatrix}-2&2\\\\0&0\\end{pmatrix}x=0\\)，得 \\(x_1=x_2\\)，取 \\(v_2=(1,1)^T\\)。流程固定：特征值 → 解 \\((\\lambda I-A)x=0\\) → 得特征向量。

## 5. 相似是同一个操作换坐标'''))

for paths, old, new in EDITS:
    for p in paths:
        s = get(p)
        if old in s:
            cache[p] = s.replace(old, new, 1)
            print(('OK   ' + os.path.basename(p)).encode('utf-8'))
        else:
            print(('MISS ' + os.path.basename(p)).encode('utf-8'))
for p, old, new in MDE:
    s = get(p)
    if old in s:
        cache[p] = s.replace(old, new, 1)
        print(('OK   ' + os.path.basename(p)).encode('utf-8'))
    else:
        print(('MISS ' + os.path.basename(p)).encode('utf-8'))
for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
