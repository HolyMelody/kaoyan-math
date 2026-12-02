# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
D = os.path.join(BASE, 'source', 'four-theme-draft')
MOBILE = os.path.join(BASE, 'mobile', 'index.html')
SI = os.path.join(D, '线性代数满分手册_四主题版.html')
DS = os.path.join(BASE, 'desktop')
M3 = os.path.join(D, '03_主题三_不变量特征方向与结构分解.md')
cache = {}
def get(p):
    if p not in cache: cache[p] = io.open(p, encoding='utf-8').read()
    return cache[p]

HTML3 = [MOBILE, SI, os.path.join(DS, 'structure.html')]
# Fix 1: 几何重数首现解释
old1 = u'（几何重数 2=代数重数 2）'
new1 = u'（几何重数——该特征值对应的特征向量里最多能挑几个线性无关的——是 2，等于代数重数 2）'
# Fix 2: 相似保持特征值补一行理由
old2 = u'<p>相似不表示元素相同，也不等于初等变换。</p>'
new2 = (u'<p>为什么这些量不变？若 \\(Av=\\lambda v\\)，两边左乘 \\(P^{-1}\\)：\\(B(P^{-1}v)=P^{-1}AP(P^{-1}v)=P^{-1}Av=\\lambda(P^{-1}v)\\)——特征值原样保留，只是特征向量换了坐标写法。行列式、迹、秩同理：它们都是"操作本身"的属性，与坐标选择无关。</p>\n'
        + old2)
for p in HTML3:
    s = get(p); c = 0
    if old1 in s: s = s.replace(old1, new1, 1); c += 1
    if old2 in s: s = s.replace(old2, new2, 1); c += 1
    cache[p] = s
    print((('%d/2 ' % c) + os.path.basename(p)).encode('utf-8'))

# md 03
s = get(M3); c = 0
if old1 in s: s = s.replace(old1, new1, 1); c += 1
old2m = u'相似不表示元素相同，也不等于初等变换。'
new2m = (u'为什么这些量不变？若 \\(Av=\\lambda v\\)，两边左乘 \\(P^{-1}\\)：\\(B(P^{-1}v)=P^{-1}AP(P^{-1}v)=P^{-1}Av=\\lambda(P^{-1}v)\\)——特征值原样保留，只是特征向量换了坐标写法。行列式、迹、秩同理：它们都是"操作本身"的属性，与坐标选择无关。\n\n'
         + old2m)
if old2m in s: s = s.replace(old2m, new2m, 1); c += 1
cache[M3] = s
print(('md03 %d/2' % c).encode('utf-8'))

for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
print('written', len(cache))
