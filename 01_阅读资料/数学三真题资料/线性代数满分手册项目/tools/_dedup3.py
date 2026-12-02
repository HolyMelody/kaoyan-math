# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
D = os.path.join(BASE, 'source', 'four-theme-draft')
files = [os.path.join(BASE,'desktop','structure.html'),
         os.path.join(BASE,'mobile','index.html'),
         os.path.join(D,'线性代数满分手册_四主题版.html'),
         os.path.join(D,'03_主题三_不变量特征方向与结构分解.md')]
para_html = u'<p>为什么这些量不变？若 \\(Av=\\lambda v\\)，两边左乘 \\(P^{-1}\\)：\\(B(P^{-1}v)=P^{-1}AP(P^{-1}v)=P^{-1}Av=\\lambda(P^{-1}v)\\)——特征值原样保留，只是特征向量换了坐标写法。行列式、迹、秩同理：它们都是"操作本身"的属性，与坐标选择无关。</p>\n'
para_md = u'为什么这些量不变？若 \\(Av=\\lambda v\\)，两边左乘 \\(P^{-1}\\)：\\(B(P^{-1}v)=P^{-1}AP(P^{-1}v)=P^{-1}Av=\\lambda(P^{-1}v)\\)——特征值原样保留，只是特征向量换了坐标写法。行列式、迹、秩同理：它们都是"操作本身"的属性，与坐标选择无关。\n\n'
for p in files:
    s = io.open(p, encoding='utf-8').read()
    is_md = p.endswith('.md')
    para = para_md if is_md else para_html
    # count occurrences in body region
    body_end = s.find(u'window.SEARCH_INDEX')
    head, tail = (s[:body_end], s[body_end:]) if body_end > 0 else (s, u'')
    n = head.count(para)
    if n > 1:
        # keep first occurrence only
        first = head.find(para)
        rest = head[first+len(para):]
        rest = rest.replace(para, u'')
        head = head[:first+len(para)] + rest
        s = head + tail
        print(('dedup ' + os.path.basename(p) + ' removed ' + str(n-1)).encode('utf-8'))
    else:
        print(('ok ' + os.path.basename(p) + ' count=' + str(n)).encode('utf-8'))
    io.open(p, 'w', encoding='utf-8').write(s)
# also dedup the 几何重数 gloss if doubled in body
for p in files[:3]:
    s = io.open(p, encoding='utf-8').read()
    body_end = s.find(u'window.SEARCH_INDEX')
    head, tail = s[:body_end], s[body_end:]
    gloss = u'（几何重数——该特征值对应的特征向量里最多能挑几个线性无关的——是 2，等于代数重数 2）'
    n = head.count(gloss)
    print((os.path.basename(p) + ' gloss body=' + str(n)).encode('utf-8'))
    if n > 1:
        first = head.find(gloss); rest = head[first+len(gloss):].replace(gloss, u'')
        io.open(p,'w',encoding='utf-8').write(head[:first+len(gloss)] + rest + tail)
        print('  deduped')
# md gloss check
s = io.open(files[3], encoding='utf-8').read()
gloss = u'（几何重数——该特征值对应的特征向量里最多能挑几个线性无关的——是 2，等于代数重数 2）'
print(('md03 gloss=' + str(s.count(gloss))).encode('utf-8'))
