# -*- coding: utf-8 -*-
import io

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

OLD_P = ('<p><b>① 边缘——截面长×密度。</b>\\(f_X(x)=\\int f(x,y)\\,dy=\\frac12'
         '\\times(\\text{该 }x\\text{ 处竖直截面长})\\)。菱形写成 \\(|x|+|y-1|\\le1\\)：'
         '\\(x=0\\) 处截面长 2，\\(x=0.5\\) 处只剩 1——截面长随位置变，边缘非常数。</p>')

NEW_P = ('<p><b>① 边缘——把积分式真的算一遍，"截面长×密度"就不是黑盒。</b>'
         '\\(f_X(x)=\\int f(x,y)\\,dy\\) 的意思是：把 \\(x\\) 固定，让 \\(y\\) 跑遍一切再加起来。'
         '落到这个菱形上，固定一个 \\(x\\) 后，只有一段 \\(y\\) 区间里的点还在 \\(D\\) 内、'
         '密度是 \\(\\frac12\\)，区间外密度是 0——所以积分实际只在这段区间上进行，'
         '\\(f_X(x)=\\int_{y_1}^{y_2}\\frac12\\,dy\\)。常数 \\(\\frac12\\) 提到积分号外，'
         '剩下 \\(\\int_{y_1}^{y_2}dy=y_2-y_1\\) 正好是区间长度——也就是该 \\(x\\) 处'
         '竖直截面的长度。于是 \\(f_X(x)=\\frac12\\times\\)截面长，跟 '
         '\\(\\int_0^5 3\\,dx=3\\times5=15\\) 是同一件事：常数×区间长。'
         '菱形写成 \\(|x|+|y-1|\\le1\\)：\\(x=0\\) 处截面长 2，\\(x=0.5\\) 处只剩 1——'
         '截面长随位置变，边缘非常数。</p>')

for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    n0 = s.count(OLD_P)
    s = s.replace(OLD_P, NEW_P)
    # formfeed/backspace corruptions -> restore \frac / \varepsilon
    s = s.replace('\x0crac12', '\\frac12')
    s = s.replace('\x0crac{D}{n\x0barepsilon^2}', '\\frac{D}{n\\varepsilon^2}')
    s = s.replace('D/\x0barepsilon^2', 'D/\\varepsilon^2')
    # safety: report any remaining control chars
    bad = [hex(ord(c)) for c in s if ord(c) < 32 and c not in '\n\t\r']
    io.open(p, 'w', encoding='utf-8').write(s)
    print(f, '| para replaced:', n0, '| remaining ctrl:', bad)
