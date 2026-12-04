# -*- coding: utf-8 -*-
import io

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

FIX = [
 (r'先算 \(E(X)=\int_0^2\tfrac{x}{2}\cdot x\,dx=\tfrac43\)，故阈值',
  r'先算期望——公式是 \(E(X)=\int xf(x)\,dx\)（主题二有完整定义，这里只用结论）：\(E(X)=\int_0^2 x\cdot\tfrac{x}{2}\,dx=\tfrac43\)，故阈值'),
 (r'还是那个三角形 \(D\)：\(E(X)=E(Y)=\int_0^1 2x(1-x)\,dx=\frac13\)，',
  r'还是那个三角形 \(D\)。期望公式 \(E(X)=\int xf(x)\,dx\)（主题二§1 定义）：\(E(X)=E(Y)=\int_0^1 x\cdot2x(1-x)\,dx=\frac13\)，'),
]

for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    n = 0
    for a, b in FIX:
        if a in s:
            s = s.replace(a, b, 1); n += 1
        else:
            print('MISS', f, a[:40])
    io.open(p, 'w', encoding='utf-8').write(s)
    print('OK', f, n)
