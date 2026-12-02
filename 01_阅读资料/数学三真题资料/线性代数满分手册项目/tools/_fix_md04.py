# -*- coding: utf-8 -*-
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
M4 = os.path.join(BASE, 'source', 'four-theme-draft', u'04_主题四_二次型正交与正定.md')
s = io.open(M4, encoding='utf-8').read()
old = u'交叉项 \\(2x_1x_2\\) 由对称的两个位置分摊，所以矩阵里对应元素是 1。'
new = (u'把 \\(x^TAx\\) 完全展开就能看出元素是怎么进来的：\\(x^TAx=a_{11}x_1^2+a_{12}x_1x_2+a_{21}x_2x_1+a_{22}x_2^2\\)。'
       u'交叉项一共出现**两次**——\\(a_{12}\\) 和 \\(a_{21}\\) 各贡献一份 \\(x_1x_2\\)，要凑出 \\(2x_1x_2\\)，每个位置只放 1 就够了，这就是"分摊"。')
print('found:', old in s)
if old in s:
    s = s.replace(old, new, 1)
    io.open(M4, 'w', encoding='utf-8').write(s)
    print('written')
# 同时补 md 的 S1num / S2ex / S6plain（与 HTML 对齐）
s = io.open(M4, encoding='utf-8').read()
additions = []
old1 = u'它不是线性函数。向量扩大两倍时，函数值扩大四倍。'
new1 = (u'它不是线性函数。向量扩大两倍时，函数值扩大四倍。代几个数感受一下"方向测量"：'
        u'\\(x=(1,0)^T\\) 时 \\(f=1\\)，\\(x=(0,1)^T\\) 时 \\(f=2\\)，\\(x=(1,1)^T\\) 时 \\(f=5\\)。'
        u'同一个矩阵 \\(A\\)，不同方向给出不同的值——这就是"方向测量器"。')
if old1 in s and u'方向测量' not in s.split(old1)[-1][:50]:
    s = s.replace(old1, new1, 1); additions.append('S1num')
old2 = u'x^TAx=x^T\\left(\\frac{A+A^T}{2}\\right)x.'
if old2 in s:
    # 在公式块后插入数字例
    idx = s.find(old2)
    end = s.find('\\]', idx)
    ins = (u'\n\n举个数字例子看这个公式在干嘛：取非对称矩阵 \\(A=\\begin{pmatrix}0&2\\\\0&0\\end{pmatrix}\\)，'
           u'\\(x^TAx=2x_1x_2\\)；它的对称部分 \\((A+A^T)/2=\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}\\)，'
           u'\\(x^T\\frac{A+A^T}{2}x\\) 也是 \\(2x_1x_2\\)——一模一样。所以二次型题里矩阵不对称时，先换成 \\((A+A^T)/2\\) 再算，结果不变。')
    s = s[:end+2] + ins + s[end+2:]
    additions.append('S2ex')
old3 = u'除了零向量以外，二次型是否在所有方向都取正值？'
if old3 in s and u'大白话翻译' not in s:
    s = s.replace(old3, old3 + u'\n\n大白话翻译：正定 = 所有方向上 f 都是正数 = 矩阵所有特征值为正 = 顺序主子式全为正 = 等高线是封闭椭球。下面这四种判法是同一件事的四种说法，考场上哪个顺手用哪个。', 1)
    additions.append('S6plain')
io.open(M4, 'w', encoding='utf-8').write(s)
print('md additions:', additions)
