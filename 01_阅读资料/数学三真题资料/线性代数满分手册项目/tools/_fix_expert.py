# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    BASE = BASE.decode('utf-8')
except UnicodeDecodeError:
    BASE = BASE.decode('gbk')

MOBILE = os.path.join(BASE, 'mobile', 'index.html')
SI = os.path.join(BASE, 'source', 'four-theme-draft', '线性代数满分手册_四主题版.html')
D_SPACE = os.path.join(BASE, 'desktop', 'space.html')
D_MATRIX = os.path.join(BASE, 'desktop', 'matrix.html')
D_STRUCT = os.path.join(BASE, 'desktop', 'structure.html')
D_QUAD = os.path.join(BASE, 'desktop', 'quadratic.html')

ALL3 = [MOBILE, SI, D_STRUCT]   # structure edits
ALL3M = [MOBILE, SI, D_MATRIX]  # matrix edits
ALL3Q = [MOBILE, SI, D_QUAD]    # quadratic main-text edits

EDITS = []

# 1) tr 说明（主题三 §4）
EDITS.append((ALL3,
'<p>因此行列式记录特征值的乘积，迹记录特征值的总和。</p>',
'<p>这里 \\(\\operatorname{tr}(A)\\) 读作"迹"，就是 \\(A\\) 对角线元素之和 \\(a_{11}+a_{22}+\\cdots+a_{nn}\\)（主题二见过）；\\(\\det A\\) 是行列式。行列式记录特征值的乘积，迹记录特征值的总和——一个管"乘起来多大"，一个管"加起来多少"。</p>'))

# 2) Λ / diag 说明（主题三 §5）
EDITS.append((ALL3,
'<p>在这套坐标里，复杂操作变成各个特征方向上各自独立的伸缩。</p>',
'<p>在这套坐标里，复杂操作变成各个特征方向上各自独立的伸缩。式子里 \\(P\\) 的每一列是一个特征向量，\\(\\Lambda=\\operatorname{diag}(\\lambda_1,\\ldots,\\lambda_n)\\) 是对角矩阵——对角线上依次摆着特征值、其余位置全是 0；\\(\\operatorname{diag}(\\cdots)\\) 是"以括号里这些数为对角元的对角矩阵"的简写。</p>'))

# 3) A* 元素定义 + 2×2 例（主题二 §9）
EDITS.append((ALL3M,
'<p>设 \\(A^*\\) 是 \\(A\\) 的伴随矩阵。代数余子式展开给出核心恒等式：</p>',
'<p>设 \\(A^*\\) 是 \\(A\\) 的伴随矩阵——它的元素由代数余子式"转置"拼成：\\(A^*\\) 的第 \\((i,j)\\) 元等于 \\(A\\) 的第 \\((j,i)\\) 位置的代数余子式（行列号对调）。例如 \\(A=\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}\\) 时，\\(A^*=\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}\\)。代数余子式展开给出核心恒等式：</p>'))

# 4) 实对称正交对角化动机 + Gram–Schmidt（主题四 §4）
EDITS.append((ALL3Q,
'<p>正交对角化找出的就是二次型最自然的方向：每个特征向量是一个主方向，每个特征值是该方向上平方项的系数。</p>',
'<p>正交对角化找出的就是二次型最自然的方向：每个特征向量是一个主方向，每个特征值是该方向上平方项的系数。</p>\n'
'<p><b>为什么实对称矩阵有这个特权？</b>上面三条性质里，第 2 条是关键：不同特征值的特征向量自动两两正交（主题三有完整证明）；相同特征值的特征空间内部不够正交时，用 Gram–Schmidt 正交化补齐——把每个新向量里与已有方向重复的分量减掉，再除以长度，得到两两正交的单位向量。于是总能凑出一整套正交特征向量排成 \\(Q\\) 的列，这就是"可以正交对角化"的全部理由。</p>'))

# 5) 配方法例题2 修正错误推导（仅 desktop/quadratic.html 有此 proof-ladder）
EDITS.append(([D_QUAD],
'<div class="display-math">\\[f=(y_1+y_2+y_3)^2-y_2^2-y_3^2+2y_2y_3-3y_2^2+2y_2y_3-y_3^2+2y_2y_3.\\]</div>\n'
'<p>整理：令 \\(z_1=y_1+y_2+y_3\\)，剩余部分继续配方：</p>\n'
'<div class="display-math">\\[f=z_1^2-4y_2^2+4y_2y_3-2y_3^2=z_1^2-(2y_2-y_3)^2-y_3^2.\\]</div>\n'
'<p>令 \\(z_2=2y_2-y_3\\)，\\(z_3=y_3\\)，最终标准形：</p>',
'<div class="display-math">\\[f=(y_1+y_2+y_3)^2-(y_2+y_3)^2-3y_2^2+2y_2y_3.\\]</div>\n'
'<p>把 \\(-(y_2+y_3)^2=-y_2^2-2y_2y_3-y_3^2\\) 展开合并，交叉项 \\(2y_2y_3\\) 恰好抵消：</p>\n'
'<div class="display-math">\\[f=z_1^2-4y_2^2-y_3^2,\\qquad z_1=y_1+y_2+y_3.\\]</div>\n'
'<p>剩下的 \\(-4y_2^2-y_3^2\\) 已经是两个负平方项，令 \\(z_2=2y_2\\)，\\(z_3=y_3\\)，最终标准形：</p>'))

# 6) mobile 无图提示
EDITS.append(([MOBILE],
'<p>行列式、秩、向量组、初等矩阵、逆矩阵、特征值、二次型，全都装进这四个主题里讲。每个名词第一次出现时都会当场解释，不用担心前后脱节。</p>',
'<p>行列式、秩、向量组、初等矩阵、逆矩阵、特征值、二次型，全都装进这四个主题里讲。每个名词第一次出现时都会当场解释，不用担心前后脱节。</p>\n'
'<p class="dim">本手机版为通读复习设计，省略了电脑版的图示——遇到几何直觉内容（特征方向、等高线等）建议配合电脑互动版，导航栏可直接切换。</p>'))

for targets, old, new in EDITS:
    for path in targets:
        with io.open(path, 'r', encoding='utf-8') as f:
            s = f.read()
        if old in s:
            s = s.replace(old, new, 1)
            with io.open(path, 'w', encoding='utf-8') as f:
                f.write(s)
            print(('OK   ' + os.path.basename(path)).encode('utf-8'))
        else:
            print(('MISS ' + os.path.basename(path)).encode('utf-8'))
