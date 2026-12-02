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

# ---- 第一步：λ=4 的完整推导 ----
old1 = (u'<p>方程只给出 \\(x_3=x_1\\)，\\(x_2\\) 自由——两个独立特征向量 \\((1,0,1)^T\\) 和 \\((0,1,0)^T\\)，'
        u'恰好已经互相垂直（内积为 0），只需各自除以长度单位化：\\((\\tfrac{1}{\\sqrt2},0,\\tfrac{1}{\\sqrt2})^T\\) 和 \\((0,1,0)^T\\)。'
        u'<b>二重根凑出两个特征向量</b>正是"几何重数=代数重数才能对角化"的实例。</p>')
new1 = (u'<p>把方程组逐行写出来：</p>\n'
 u'<div class="display-math">\\[ \\begin{cases} -x_1+x_3=0 \\\\ 0=0 \\\\ x_1-x_3=0 \\end{cases} \\quad\\Longrightarrow\\quad x_3=x_1,\\quad x_2\\ \\text{自由}. \\]</div>\n'
 u'<p>也就是说解向量长这样：\\(x=(x_1,x_2,x_1)^T\\)。关键一步——把它拆成"系数 × 基本向量"的形式：</p>\n'
 u'<div class="display-math">\\[ x=x_1\\begin{pmatrix}1\\\\0\\\\1\\end{pmatrix}+x_2\\begin{pmatrix}0\\\\1\\\\0\\end{pmatrix}. \\]</div>\n'
 u'<p>读出两个基本解：取 \\(x_1=1,x_2=0\\) 得 \\((1,0,1)^T\\)；取 \\(x_1=0,x_2=1\\) 得 \\((0,1,0)^T\\)。'
 u'它们恰好互相垂直：内积 \\(1\\cdot0+0\\cdot1+1\\cdot0=0\\)。'
 u'单位化就是<b>每个分量除以向量长度</b>：\\((1,0,1)^T\\) 的长度 \\(\\sqrt{1+0+1}=\\sqrt2\\)，除以 \\(\\sqrt2\\) 得 \\((\\tfrac{1}{\\sqrt2},0,\\tfrac{1}{\\sqrt2})^T\\)；'
 u'\\((0,1,0)^T\\) 长度本来就是 1，不用动。'
 u'<b>二重根凑出两个特征向量</b>正是"几何重数=代数重数才能对角化"的实例。</p>')
for p in FILES: rep(p, old1, new1, 'step1')

# ---- 第二步：λ=2 的完整推导 ----
old2 = (u'<p>方程给出 \\(x_2=0\\)、\\(x_1=-x_3\\)，特征向量 \\((1,0,-1)^T\\)，'
        u'单位化得 \\((\\tfrac{1}{\\sqrt2},0,-\\tfrac{1}{\\sqrt2})^T\\)。</p>')
new2 = (u'<p>方程组同样逐行写：</p>\n'
 u'<div class="display-math">\\[ \\begin{cases} x_1+x_3=0 \\\\ 2x_2=0 \\\\ x_1+x_3=0 \\end{cases} \\quad\\Longrightarrow\\quad x_2=0,\\quad x_3=-x_1. \\]</div>\n'
 u'<p>解向量 \\(x=(x_1,0,-x_1)^T=x_1\\begin{pmatrix}1\\\\0\\\\-1\\end{pmatrix}\\)——只有一个自由参数 \\(x_1\\)，所以只有一个基本解方向 \\((1,0,-1)^T\\)（取 \\(x_1=1\\)）。'
 u'它的长度 \\(\\sqrt{1+0+1}=\\sqrt2\\)，每个分量除以 \\(\\sqrt2\\) 得 \\((\\tfrac{1}{\\sqrt2},0,-\\tfrac{1}{\\sqrt2})^T\\)。</p>')
for p in FILES: rep(p, old2, new2, 'step2')

# ---- md04 同步 ----
s = get(M4)
old_md1 = (u'方程只给出 \\(x_3=x_1\\)，\\(x_2\\) 自由——两个独立特征向量 \\((1,0,1)^T\\) 和 \\((0,1,0)^T\\)，'
           u'恰好已经互相垂直（内积为 0），只需各自除以长度单位化：\\((\\tfrac{1}{\\sqrt2},0,\\tfrac{1}{\\sqrt2})^T\\) 和 \\((0,1,0)^T\\)。')
new_md1 = (u'把方程组逐行写出来：\n\n'
 u'\\[ \\begin{cases} -x_1+x_3=0 \\\\ 0=0 \\\\ x_1-x_3=0 \\end{cases} \\quad\\Longrightarrow\\quad x_3=x_1,\\quad x_2\\ \\text{自由}. \\]\n\n'
 u'解向量 \\(x=(x_1,x_2,x_1)^T=x_1\\begin{pmatrix}1\\\\0\\\\1\\end{pmatrix}+x_2\\begin{pmatrix}0\\\\1\\\\0\\end{pmatrix}\\)。'
 u'取 \\(x_1=1,x_2=0\\) 得 \\((1,0,1)^T\\)，取 \\(x_1=0,x_2=1\\) 得 \\((0,1,0)^T\\)——这就是两个基本解。'
 u'它们互相垂直：内积 \\(1\\cdot0+0\\cdot1+1\\cdot0=0\\)。'
 u'单位化 = 每个分量除以长度：\\((1,0,1)^T\\) 长 \\(\\sqrt2\\)，得 \\((\\tfrac{1}{\\sqrt2},0,\\tfrac{1}{\\sqrt2})^T\\)；\\((0,1,0)^T\\) 长度为 1 不用动。')
old_md2 = u'方程给出 \\(x_2=0\\)、\\(x_1=-x_3\\)，特征向量 \\((1,0,-1)^T\\)，单位化得 \\((\\tfrac{1}{\\sqrt2},0,-\\tfrac{1}{\\sqrt2})^T\\)。'
new_md2 = (u'方程组：\n\n\\[ \\begin{cases} x_1+x_3=0 \\\\ 2x_2=0 \\\\ x_1+x_3=0 \\end{cases} \\quad\\Longrightarrow\\quad x_2=0,\\quad x_3=-x_1. \\]\n\n'
 u'解向量 \\(x=(x_1,0,-x_1)^T=x_1\\begin{pmatrix}1\\\\0\\\\-1\\end{pmatrix}\\)，取 \\(x_1=1\\) 得 \\((1,0,-1)^T\\)。'
 u'长度 \\(\\sqrt2\\)，单位化得 \\((\\tfrac{1}{\\sqrt2},0,-\\tfrac{1}{\\sqrt2})^T\\)。')
if old_md1 in s:
    s = s.replace(old_md1, new_md1, 1); print('OK step1 md04')
else: print('MISS step1 md04')
if old_md2 in s:
    s = s.replace(old_md2, new_md2, 1); print('OK step2 md04')
else: print('MISS step2 md04')
cache[M4] = s

for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
print('written', len(cache))
