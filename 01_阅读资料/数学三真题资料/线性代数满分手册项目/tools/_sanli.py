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

# ---------- HTML blocks ----------
HTML_EDITS = []

# 主题一：§5 三种解的情况 之后、§6 之前 —— 三个最小方程组
space_html = (
'<h3><a class="heading-anchor" id="space-sanli"></a>三个最小方程组：把表格落到实处</h3>\n'
'<p><b>例 1（无解）：</b>\\(x+y=1,\\ x+y=2\\)。两式左边完全相同、右边不同——同一个组合不可能同时等于 1 和 2。增广矩阵秩 2 大于系数矩阵秩 1，判无解。</p>\n'
'<p><b>例 2（唯一解）：</b>\\(x+y=3,\\ x-y=1\\)。两个方程独立，正好两个方程定两个未知数，秩 2=未知数个数，唯一解 \\((2,1)\\)。</p>\n'
'<p><b>例 3（无穷多解）：</b>\\(x+y=2,\\ 2x+2y=4\\)。第二式就是第一式乘 2，没有提供新信息，秩 1&lt;2，解是一条直线 \\(x+y=2\\) 上的所有点。</p>\n'
)
for anchor in ['<h2><a class="heading-anchor" id="space-s11"></a>']:
    for path in [MOBILE, SI, os.path.join(BASE, 'desktop', 'space.html')]:
        HTML_EDITS.append((path, anchor, space_html))

# 主题二：§8 秩 之后、§9 伴随之前 —— 三个矩阵看秩
matrix_html = (
'<h3><a class="heading-anchor" id="matrix-sanli"></a>三个矩阵看秩：满秩、亏秩、零矩阵</h3>\n'
'<p><b>例 1（r=3，满秩）：</b>\\(\\operatorname{diag}(1,2,3)\\) 三个对角元都非零，秩 3，可逆。</p>\n'
'<p><b>例 2（r=2，亏秩）：</b>\\(\\begin{pmatrix}1&0&0\\\\0&1&0\\\\0&0&0\\end{pmatrix}\\) 第三行全零，秩 2——有一个方向被操作压成了零向量。</p>\n'
'<p><b>例 3（r=0，反例提醒）：</b>零矩阵 \\(O\\) 秩 0，一切向量都被送到原点。但要注意：秩数的是"还有多少独立输出"，不是"有多少非零元素"——全 1 矩阵 \\(\\begin{pmatrix}1&1\\\\1&1\\end{pmatrix}\\) 元素全非零，秩却只有 1（两行成比例）。</p>\n'
)
for path in [MOBILE, SI, os.path.join(BASE, 'desktop', 'matrix.html')]:
    HTML_EDITS.append((path, '<h2><a class="heading-anchor" id="matrix-s39"></a>', matrix_html))

# 主题三：§6 对角化 之后、§7 真题之前 —— 三个矩阵能不能对角化
structure_html = (
'<h3><a class="heading-anchor" id="structure-sanli"></a>三个矩阵：能不能对角化</h3>\n'
'<p><b>例 1（互异特征值，必可对角化）：</b>\\(\\operatorname{diag}(1,2,3)\\) 本身已是对角形；即使不是对角阵，只要三个特征值互不相同，特征向量自动线性无关，就能对角化。</p>\n'
'<p><b>例 2（重根但几何重数够）：</b>\\(\\begin{pmatrix}2&0&0\\\\0&2&0\\\\0&0&3\\end{pmatrix}\\) 特征值 2 是二重根，但 \\(\\lambda=2\\) 的特征空间是整个 \\(xy\\) 平面（几何重数 2=代数重数 2），照样可对角化——它本身就是对角形。</p>\n'
'<p><b>例 3（反例：重根几何重数不足）：</b>\\(J=\\begin{pmatrix}2&1\\\\0&2\\end{pmatrix}\\) 特征值只有 2（二重根），但 \\((J-2I)x=0\\) 只解出一条特征方向，几何重数 1&lt;代数重数 2，<b>不能对角化</b>——这就是 Jordan 块的形状。</p>\n'
)
for path in [MOBILE, SI, os.path.join(BASE, 'desktop', 'structure.html')]:
    HTML_EDITS.append((path, '<h2><a class="heading-anchor" id="structure-s19"></a>', structure_html))

# 主题四：§6 正定性 之后、§7 真题之前 —— 三个二次型
quadratic_html = (
'<h3><a class="heading-anchor" id="quadratic-sanli"></a>三个二次型：正定、不定、半正定</h3>\n'
'<p><b>例 1（正定）：</b>\\(f=x_1^2+x_2^2\\)，任何非零 \\((x_1,x_2)\\) 代入都大于 0——等高线是椭圆（这里还是圆）。</p>\n'
'<p><b>例 2（不定）：</b>\\(f=x_1^2-x_2^2=(x_1-x_2)(x_1+x_2)\\)，取 \\((1,0)\\) 得 1、取 \\((0,1)\\) 得 \\(-1\\)，符号随方向改变——等高线是双曲线。</p>\n'
'<p><b>例 3（半正定，反例提醒）：</b>\\(f=x_1^2\\)，非零向量代入 \\(&ge;0\\) 但在整条 \\(x_1=0\\) 的轴上取 0——不是正定。它说明"处处非负"和"除零向量外处处为正"只差一个零特征值；上面 pitfall 里对角元全正却不正定的矩阵也是同类陷阱。</p>\n'
)
for path in [MOBILE, SI, os.path.join(BASE, 'desktop', 'quadratic.html')]:
    HTML_EDITS.append((path, '<h2><a class="heading-anchor" id="quadratic-s13"></a>', quadratic_html))

# ---------- md blocks ----------
MD_EDITS = []

MD_EDITS.append((os.path.join(D, '01_主题一_方程组与空间.md'),
'## 6. 向量组相关性是秩的另一种语言',
'''### 三个最小方程组：把表格落到实处

**例 1（无解）：** \\(x+y=1,\\ x+y=2\\)。两式左边完全相同、右边不同——同一个组合不可能同时等于 1 和 2。增广矩阵秩 2 大于系数矩阵秩 1，判无解。

**例 2（唯一解）：** \\(x+y=3,\\ x-y=1\\)。两个方程独立，正好两个方程定两个未知数，秩 2=未知数个数，唯一解 \\((2,1)\\)。

**例 3（无穷多解）：** \\(x+y=2,\\ 2x+2y=4\\)。第二式就是第一式乘 2，没有提供新信息，秩 1<2，解是一条直线 \\(x+y=2\\) 上的所有点。

## 6. 向量组相关性是秩的另一种语言'''))

MD_EDITS.append((os.path.join(D, '02_矩阵及其运算_逆矩阵_伴随矩阵_秩.md'),
'## 9. 伴随矩阵是逆矩阵的行列式版本',
'''### 三个矩阵看秩：满秩、亏秩、零矩阵

**例 1（r=3，满秩）：** \\(\\operatorname{diag}(1,2,3)\\) 三个对角元都非零，秩 3，可逆。

**例 2（r=2，亏秩）：** \\(\\begin{pmatrix}1&0&0\\\\0&1&0\\\\0&0&0\\end{pmatrix}\\) 第三行全零，秩 2——有一个方向被操作压成了零向量。

**例 3（r=0，反例提醒）：** 零矩阵 \\(O\\) 秩 0，一切向量都被送到原点。但要注意：秩数的是"还有多少独立输出"，不是"有多少非零元素"——全 1 矩阵 \\(\\begin{pmatrix}1&1\\\\1&1\\end{pmatrix}\\) 元素全非零，秩却只有 1（两行成比例）。

## 9. 伴随矩阵是逆矩阵的行列式版本'''))

MD_EDITS.append((os.path.join(D, '03_主题三_不变量特征方向与结构分解.md'),
'## 7. 完整真题案例：伴随矩阵与迹',
'''### 三个矩阵：能不能对角化

**例 1（互异特征值，必可对角化）：** \\(\\operatorname{diag}(1,2,3)\\) 本身已是对角形；即使不是对角阵，只要三个特征值互不相同，特征向量自动线性无关，就能对角化。

**例 2（重根但几何重数够）：** \\(\\begin{pmatrix}2&0&0\\\\0&2&0\\\\0&0&3\\end{pmatrix}\\) 特征值 2 是二重根，但 \\(\\lambda=2\\) 的特征空间是整个 \\(xy\\) 平面（几何重数 2=代数重数 2），照样可对角化——它本身就是对角形。

**例 3（反例：重根几何重数不足）：** \\(J=\\begin{pmatrix}2&1\\\\0&2\\end{pmatrix}\\) 特征值只有 2（二重根），但 \\((J-2I)x=0\\) 只解出一条特征方向，几何重数 1<代数重数 2，**不能对角化**——这就是 Jordan 块的形状。

## 7. 完整真题案例：伴随矩阵与迹'''))

MD_EDITS.append((os.path.join(D, '04_主题四_二次型正交与正定.md'),
'## 7. 完整真题案例：正交变换与最小值',
'''### 三个二次型：正定、不定、半正定

**例 1（正定）：** \\(f=x_1^2+x_2^2\\)，任何非零 \\((x_1,x_2)\\) 代入都大于 0——等高线是椭圆（这里还是圆）。

**例 2（不定）：** \\(f=x_1^2-x_2^2=(x_1-x_2)(x_1+x_2)\\)，取 \\((1,0)\\) 得 1、取 \\((0,1)\\) 得 \\(-1\\)，符号随方向改变——等高线是双曲线。

**例 3（半正定，反例提醒）：** \\(f=x_1^2\\)，非零向量代入 \\(&ge;0\\) 但在整条 \\(x_1=0\\) 的轴上取 0——不是正定。它说明"处处非负"和"除零向量外处处为正"只差一个零特征值；上面 pitfall 里对角元全正却不正定的矩阵也是同类陷阱。

## 7. 完整真题案例：正交变换与最小值'''))

# ---------- apply ----------
cache = {}
def get(path):
    if path not in cache:
        cache[path] = io.open(path, encoding='utf-8').read()
    return cache[path]

def put(path):
    io.open(path, 'w', encoding='utf-8').write(cache[path])

for path, anchor, block in HTML_EDITS:
    s = get(path)
    if anchor in s:
        s = s.replace(anchor, block + anchor, 1)
        cache[path] = s
        print(('OK   ' + os.path.basename(path)).encode('utf-8'))
    else:
        print(('MISS ' + os.path.basename(path)).encode('utf-8'))

for path, anchor, block in MD_EDITS:
    s = get(path)
    if anchor in s:
        s = s.replace(anchor, block, 1)
        cache[path] = s
        print(('OK   ' + os.path.basename(path)).encode('utf-8'))
    else:
        print(('MISS ' + os.path.basename(path)).encode('utf-8'))

for path in cache:
    put(path)
