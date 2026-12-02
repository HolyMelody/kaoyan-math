# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
FILES = [os.path.join(BASE, 'mobile', 'index.html'),
         os.path.join(BASE, 'source', 'four-theme-draft', u'线性代数满分手册_四主题版.html'),
         os.path.join(BASE, 'desktop', 'quadratic.html')]
M4 = os.path.join(BASE, 'source', 'four-theme-draft', '04_主题四_二次型正交与正定.md')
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

# 修非法嵌套：<p> 内含 <div class="display-math">
old1 = u'，所以\n<div class="display-math">\n\\[\nx^T(A-A^T)x=0.\n\\]\n</div>\n——反对称部分在二次型里白占位置，丢掉不影响结果。数三统一用实对称矩阵处理就行。</p>'
new1 = u'，所以\n</p>\n<div class="display-math">\n\\[\nx^T(A-A^T)x=0.\n\\]\n</div>\n<p>——反对称部分在二次型里白占位置，丢掉不影响结果。数三统一用实对称矩阵处理就行。</p>'
for p in FILES: rep(p, old1, new1, 'nestfix')

# md04 F2 旧文本 → 新解释
s = get(M4)
old_md = (u'因为反对称部分满足：\n\n\\[\nx^T(A-A^T)x=0.\n\\]\n\n所以二次型只看对称部分。数三的二次型，统一用实对称矩阵处理就行。')
new_md = (u'为什么反对称部分贡献为 0？\\(x^TBx\\) 是一个数，它必然等于自己的转置：\\(x^TBx=(x^TBx)^T=x^TB^Tx\\)。'
          u'若 \\(B\\) 反对称（\\(B^T=-B\\)），就有 \\(x^TBx=-x^TBx\\)，左右同号只能等于 0。而 \\(A-A^T\\) 正好反对称，所以\n\n'
          u'\\[\nx^T(A-A^T)x=0.\n\\]\n\n'
          u'——反对称部分在二次型里白占位置，丢掉不影响结果。数三统一用实对称矩阵处理就行。')
if old_md in s:
    cache[M4] = s.replace(old_md, new_md, 1); print('OK mdF2')
else:
    print('MISS mdF2')

for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
print('written', len(cache))
