# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
D = os.path.join(BASE, 'source', 'four-theme-draft')
FILES = [os.path.join(BASE, 'mobile', 'index.html'),
         os.path.join(D, u'线性代数满分手册_四主题版.html'),
         os.path.join(BASE, 'desktop', 'quadratic.html')]
M4 = os.path.join(D, '04_主题四_二次型正交与正定.md')
cache = {}
def get(p):
    if p not in cache: cache[p] = io.open(p, encoding='utf-8').read()
    return cache[p]
def save_all():
    for p, s in cache.items(): io.open(p, 'w', encoding='utf-8').write(s)
def rep(p, old, new, tag):
    s = get(p)
    if old in s:
        cache[p] = s.replace(old, new, 1); print(('OK ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))
    else:
        print(('MISS ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))

# ============ 1. 修复 F2 的非法嵌套：div 在 p 内部 ============
old_bad = (u'，所以 <div class="display-math">\\[ x^T(A-A^T)x=0. \\]</div> ——反对称部分在二次型里白占位置，丢掉不影响结果。数三统一用实对称矩阵处理就行。</p>')
new_good = (u'，所以\\[ x^T(A-A^T)x=0. \\]</p>\n<p>——反对称部分在二次型里白占位置，丢掉不影响结果。数三统一用实对称矩阵处理就行。</p>')
for p in FILES: rep(p, old_bad, new_good, 'F2fix')

# ============ 2. 主题开头加"先看懂三句话" ============
anchor_intro = u'<p>矩阵描述的是向量怎样被搬动。现在换一个问题：</p>'
box = (u'<div class="box"><b>先看懂三句话：</b>二次型 \\(f(x)=x^TAx\\) 就是"同一个矩阵、不同方向、不同平方量"的计分器——'
       u'正交变换是转动坐标轴（长度不变），实对称矩阵总能转成对角形，转完后 \\(f=\\lambda_1y_1^2+\\cdots+\\lambda_ny_n^2\\)，'
       u'每个特征值 \\(\\lambda_i\\) 就是新坐标轴上那个方向的"平方系数"。全部 \\(\\lambda_i>0\\) 叫正定——'
       u'几何上 \\(f=\\) 常数 是封闭椭球，而不是双曲面或退化直线。</div>\n')
for p in FILES: rep(p, anchor_intro, box + anchor_intro, 'INTRO')

# ============ 3. §1 加具体数值演示"方向测量器" ============
old_s1 = u'<p>它不是线性函数。向量扩大两倍时，函数值扩大四倍。</p>'
new_s1 = (u'<p>它不是线性函数。向量扩大两倍时，函数值扩大四倍。代几个数感受一下"方向测量"：'
          u'\\(x=(1,0)^T\\) 时 \\(f=1\\)，\\(x=(0,1)^T\\) 时 \\(f=2\\)，\\(x=(1,1)^T\\) 时 \\(f=5\\)。'
          u'同一个矩阵 \\(A\\)，不同方向给出不同的值——这就是"方向测量器"。</p>')
for p in FILES: rep(p, old_s1, new_s1, 'S1num')

# ============ 4. §2 对称化加 2×2 数字例 ============
old_s2 = u'<h2><a class="heading-anchor" id="quadratic-s5"></a>2. 为什么总能使用对称矩阵</h2> <p>对任意方阵'
# 找该 h2 后插入例子：锚定 display-math 公式块结束后的 </p>
probe = u'x^TAx=x^T\\left(\\frac{A+A^T}{2}\\right)x.'
add = (u'</p>\n<p>举个数字例子看这个公式在干嘛：取非对称矩阵 \\(A=\\begin{pmatrix}0&2\\\\0&0\\end{pmatrix}\\)，'
       u'\\(x^TAx=2x_1x_2\\)；它的对称部分 \\((A+A^T)/2=\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}\\)，'
       u'\\(x^T\\frac{A+A^T}{2}x\\) 也是 \\(2x_1x_2\\)——一模一样。反对称部分 \\((A-A^T)/2\\) 算出来的贡献恰好是 0。'
       u'所以二次型题里矩阵不对称时，先换成 \\((A+A^T)/2\\) 再算，结果不变。</p>\n<p>')
for p in FILES:
    s = get(p)
    i = s.find(probe)
    if i >= 0:
        j = s.find('</p>', i)
        if j >= 0:
            # 在该公式所在 <p> 结束处后插入新段
            pos = j + 4
            cache[p] = s[:pos] + '\n' + add.lstrip('</p>\n<p>')[:-4] + s[pos:]
            # 上面手法太绕，直接重做
            cache[p] = s[:pos] + (u'\n<p>举个数字例子看这个公式在干嘛：取非对称矩阵 \\(A=\\begin{pmatrix}0&2\\\\0&0\\end{pmatrix}\\)，'
                u'\\(x^TAx=2x_1x_2\\)；它的对称部分 \\((A+A^T)/2=\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}\\)，'
                u'\\(x^T\\frac{A+A^T}{2}x\\) 也是 \\(2x_1x_2\\)——一模一样。'
                u'所以二次型题里矩阵不对称时，先换成 \\((A+A^T)/2\\) 再算，结果不变。</p>') + s[pos:]
            print(('OK S2ex ' + os.path.basename(p)).encode('utf-8'))
        else:
            print(('MISS S2ex-nop ' + os.path.basename(p)).encode('utf-8'))
    else:
        print(('MISS S2ex ' + os.path.basename(p)).encode('utf-8'))

# ============ 5. §5 合同不保特征值补理由（剩余文件） ============
old_f3b = u'<p>合同变换一般不保持特征值。</p>'
new_f3b = (u'<p>合同变换一般不保持特征值——相似变换两边乘 \\(P^{-1}\\) 和 \\(P\\)，乘积是单位阵所以特征值被完整保留；'
           u'合同变换两边乘 \\(P^T\\) 和 \\(P\\)，乘积不是单位阵，特征值会变。</p>')
for p in FILES: rep(p, old_f3b, new_f3b, 'F3b')

# ============ 6. §6 正定加大白话翻译 ============
old_s6 = u'<blockquote>除了零向量以外，二次型是否在所有方向都取正值？</blockquote>'
new_s6 = (u'<blockquote>除了零向量以外，二次型是否在所有方向都取正值？</blockquote>\n'
          u'<p>大白话翻译：正定 = 所有方向上 f 都是正数 = 矩阵所有特征值为正 = 顺序主子式全为正 = 等高线是封闭椭球。'
          u'下面这四种判法是同一件事的四种说法，考场上哪个顺手用哪个。</p>')
for p in FILES: rep(p, old_s6, new_s6, 'S6plain')

# ============ 7. md04 同步 ============
s = get(M4)
# F2 反对称：找 md 里的对应句
if u'反对称部分贡献为 0' in s:
    print('md04 F2 already has explanation? check')
else:
    # md 可能还是旧文本
    old_md_f2 = u'因为反对称部分满足'
    if old_md_f2 in s:
        print('md04 still has OLD F2 text - needs manual check')
# F3 合同
if u'合同变换一般不保持特征值' in s and u'乘积不是单位阵' not in s:
    s = s.replace(u'合同变换一般不保持特征值',
        u'合同变换一般不保持特征值——相似变换两边乘 \\(P^{-1}\\) 和 \\(P\\)，乘积是单位阵所以特征值被完整保留；合同变换两边乘 \\(P^T\\) 和 \\(P\\)，乘积不是单位阵，特征值会变', 1)
    print('md04 F3 patched')
# INTRO/大白话 box for md
if u'先看懂三句话' not in s:
    # md 结构：主题四开头
    m_anchor = u'这就是二次型和正定性'
    if m_anchor in s:
        s = s.replace(m_anchor, m_anchor + u'\n\n> **先看懂三句话：**二次型 \\(f(x)=x^TAx\\) 就是"同一个矩阵、不同方向、不同平方量"的计分器——正交变换是转动坐标轴（长度不变），实对称矩阵总能转成对角形，转完后 \\(f=\\lambda_1y_1^2+\\cdots+\\lambda_ny_n^2\\)，每个特征值 \\(\\lambda_i\\) 就是新坐标轴上那个方向的"平方系数"。全部 \\(\\lambda_i>0\\) 叫正定——几何上 \\(f=\\) 常数 是封闭椭球，而不是双曲面或退化直线。', 1)
        print('md04 INTRO added')
save_all()
print('written', len(cache))
