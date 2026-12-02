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

# HTML 旧段
old_html = (u'<p><b>特征值怎么来的？</b> 解特征方程 \\(\\det(\\lambda I-A)=0\\)：这个矩阵中间一行只有对角元 4，'
            u'行列式按它展开只剩 \\((\\lambda-4)\\) 乘一个二阶行列式，\\((\\lambda-4)^2(\\lambda-2)=0\\)，'
            u'所以特征值为 \\(4,4,2\\)。')
new_html = (u'<p><b>特征值怎么来的？</b> 解特征方程 \\(\\det(\\lambda I-A)=0\\)。先写出 \\(\\lambda I-A\\)：</p>\n'
            u'<div class="display-math">\\[ \\lambda I-A= \\begin{pmatrix} \\lambda-3&0&-1\\\\ 0&\\lambda-4&0\\\\ -1&0&\\lambda-3 \\end{pmatrix}. \\]</div>\n'
            u'<p>按第 2 行展开——这一行只有中间一个非零元 \\((\\lambda-4)\\)，它左上角剩下的二阶块就是余子式：</p>\n'
            u'<div class="display-math">\\[ \\det(\\lambda I-A)=(\\lambda-4)\\bigl[(\\lambda-3)^2-(-1)(-1)\\bigr]'
            u'=(\\lambda-4)(\\lambda^2-6\\lambda+8)=(\\lambda-4)^2(\\lambda-2). \\]</div>\n'
            u'<p>令行列式为 0：\\((\\lambda-4)^2(\\lambda-2)=0\\)。两个 4 是从哪来的？一个是第 2 行单独贡献的 \\(\\lambda-4\\)，'
            u'另一个藏在二阶块拆出的因式 \\((\\lambda-4)\\) 里；\\((\\lambda-2)\\) 也是二阶块 \\(\\lambda^2-6\\lambda+8\\) 分解出来的。'
            u'3 阶矩阵共有 3 个特征值（相同的要计重数），所以是 \\(4,4,2\\)——4 是二重根。</p>')
for p in FILES: rep(p, old_html, new_html, 'eigexpand')

# md 版本：找对应段落
s = get(M4)
import re
m = re.search(u'特征值怎么来的[\\s\\S]{0,400}?所以特征值为 \\(4,4,2\\)。', s)
if m:
    old_md = m.group(0)
    new_md = (u'**特征值怎么来的？** 解特征方程 \\(\\det(\\lambda I-A)=0\\)。先写出 \\(\\lambda I-A\\)：\n\n'
              u'\\[ \\lambda I-A= \\begin{pmatrix} \\lambda-3&0&-1\\\\ 0&\\lambda-4&0\\\\ -1&0&\\lambda-3 \\end{pmatrix}. \\]\n\n'
              u'按第 2 行展开——这一行只有中间一个非零元 \\((\\lambda-4)\\)，它左上角剩下的二阶块就是余子式：\n\n'
              u'\\[ \\det(\\lambda I-A)=(\\lambda-4)\\bigl[(\\lambda-3)^2-(-1)(-1)\\bigr]=(\\lambda-4)(\\lambda^2-6\\lambda+8)=(\\lambda-4)^2(\\lambda-2). \\]\n\n'
              u'令行列式为 0：\\((\\lambda-4)^2(\\lambda-2)=0\\)。两个 4 是从哪来的？一个是第 2 行单独贡献的 \\(\\lambda-4\\)，'
              u'另一个藏在二阶块拆出的因式 \\((\\lambda-4)\\) 里；\\((\\lambda-2)\\) 也是二阶块 \\(\\lambda^2-6\\lambda+8\\) 分解出来的。'
              u'3 阶矩阵共有 3 个特征值（相同的要计重数），所以是 \\(4,4,2\\)——4 是二重根。')
    cache[M4] = s.replace(old_md, new_md, 1)
    print('OK eigexpand md04')
else:
    print('MISS eigexpand md04')

for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
print('written', len(cache))
