# -*- coding: utf-8 -*-
import io

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

OLD = r'<p><b>换结构：</b>把区域换成三角形 \(D=\{x+y\le1\}\)：\(f=2\)。于是 \(P(X+Y\le0.5)=\frac{1/8}{1/2}=\frac14\)——“面积比”在任意区域上照用，只是分母换成区域面积。</p>'
NEW = r'<p><b>换结构：</b>把区域换成三角形 \(D=\{x+y\le1\}\)：\(f=2\)。\(P(X+Y\le0.5)\) 的分子是"\(D\) 里 \(x+y\le0.5\) 的那块"——顶点 \((0,0),(0.5,0),(0,0.5)\) 的小三角形，直角边 0.5，面积 \(=\frac12\times0.5\times0.5=\frac18\)；分母是 \(S_D=\frac12\)。于是 \(P=\frac{1/8}{1/2}=\frac14\)——“面积比”在任意区域上照用，只是分母换成区域面积。</p>'

for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    if OLD not in s:
        print('MISS', f); continue
    s = s.replace(OLD, NEW, 1)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('OK', f)
