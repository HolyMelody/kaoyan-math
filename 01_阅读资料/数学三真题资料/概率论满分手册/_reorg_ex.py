# -*- coding: utf-8 -*-
import io, re

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

# ---------- extract the 3 figures from mobile/index.html ----------
src = io.open(BASE + r'\mobile\index.html', encoding='utf-8').read()

def get_fig(s, aria):
    i = s.find('aria-label="' + aria)
    fs = s.rfind('<figure', 0, i)
    fe = s.find('</figure>', i) + len('</figure>')
    return s[fs:fe]

FIG1 = get_fig(src, '单位正方形上矩形事件的面积计算')
FIG2 = get_fig(src, '三角域上的边缘密度积分限')
FIG3 = get_fig(src, '斜放正方形上的竖直截面')
assert all([FIG1, FIG2, FIG3]), 'figure extraction failed'

NEW_EG = '''<div class="eg"><b>三个例子：区域均匀里，概率就是面积比</b>
<p>三个例子共用同一个套路：概率 = 事件区面积 ÷ D 的面积；真正的看点是<b>边缘是否独立</b>——它由支撑形状决定。每例按同一模板走：认形状 → 算边缘 → 检验独立。</p>
<p><b>例 1（矩形：独立成立的正面例子）</b>\\((X,Y)\\) 在单位正方形 \\((0,1)^2\\) 上均匀，密度恒为 1。</p>
<p><b>① 概率就是矩形面积。</b>\\(P(X\\lt0.3,\\ Y\\lt0.5)=0.3\\times0.5=0.15\\)。</p>
<p><b>② 边缘。</b>\\(f_X(x)=\\int_0^1 1\\,dy=1\\)（把 \\(y\\) 从 0 积到 1），同理 \\(f_Y(y)=1\\)。</p>
<p><b>③ 检验。</b>联合 \\(f=1\\)，乘积 \\(f_X\\cdot f_Y=1\\times1=1\\)，处处相等 → <b>独立成立</b>。</p>
''' + FIG1 + '''
<p><b>例 2（三角形：斜边让独立失效）</b>\\((X,Y)\\) 在 \\(D=\\{0\\lt y\\lt x\\lt1\\}\\) 上均匀——直角边为 1 的直角三角形，顶点 \\((0,0),(1,0),(1,1)\\)，\\(S_D=\\frac12\\)，密度 \\(f=1/S_D=2\\)。</p>
<p><b>① 边缘——先交代积分限从哪来。</b>\\(f_X(x)=\\int f(x,y)\\,dy\\)：固定 \\(x\\)，条件 \\(y\\lt x\\) 把 \\(y\\) 夹在 \\(0\\) 到 \\(x\\) 之间，所以上限是 \\(x\\) 不是 1：
\\[f_X(x)=\\int_0^x 2\\,dy=2x;\\qquad f_Y(y)=\\int_y^1 2\\,dx=2(1-y).\\]
两个边缘都是非常数。</p>
<p><b>② 检验。</b>\\(f_Xf_Y=2x\\cdot2(1-y)=4x(1-y)\\) 随 \\(x,y\\) 变，不可能恒等于常数 2——在 \\(x=y=0.5\\) 处乘积是 \\(4\\times0.5\\times0.5=1\\)、联合密度是 2，\\(1\\ne2\\) → 不独立。</p>
<p><b>③ 面积比顺带验证。</b>\\(P(X\\lt0.5)\\) 的分子是"D 里 \\(x\\lt0.5\\) 的那块"：顶点 \\((0,0),(0.5,0),(0.5,0.5)\\) 的小三角形，直角边 0.5，面积 \\(=\\frac12\\times0.5\\times0.5=0.125\\)，故 \\(P=\\frac{0.125}{0.5}=0.25\\)。交叉验证：\\(F_X(0.5)=\\int_0^{0.5}2x\\,dx=0.25\\)，两条路答案一致。</p>
''' + FIG2 + '''
<p><b>例 3（斜放正方形：连边都是斜的）</b>顶点 \\((0,0),(1,1),(0,2),(-1,1)\\) 的正方形，边长 \\(\\sqrt2\\)，\\(S_D=2\\)，密度 \\(f=1/S_D=\\frac12\\)。</p>
<p><b>① 边缘——截面长×密度。</b>\\(f_X(x)=\\int f(x,y)\\,dy=\\frac12\\times(\\text{该 }x\\text{ 处竖直截面长})\\)。菱形写成 \\(|x|+|y-1|\\le1\\)：\\(x=0\\) 处截面长 2，\\(x=0.5\\) 处只剩 1——截面长随位置变，边缘非常数。</p>
<p><b>② 检验。</b>取中心 \\((0,1)\\)：\\(f_X(0)=\\frac12\\times2=1\\)，\\(f_Y(1)=1\\)，而 \\(f(0,1)=\\frac12\\ne1\\times1\\) → 不独立。选中心只因最好算，任何内点都能找到反例。</p>
''' + FIG3 + '''
<p><b>三例合起来的结论：</b>二维均匀分布独立 ⟺ 支撑是<b>边与坐标轴平行的矩形</b>。矩形的每条竖/横截面长度都恒定（等于矩形的高/宽），边缘是常数、乘积检验处处通过；一旦形状有斜边或整体斜放，截面长度随位置变化，边缘就非常数，独立必然失败——例 2 的斜边三角形和例 3 的斜放正方形是同一件事的两种长相。</p>
</div>'''

for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    a = s.find('<div class="eg"><b>三个例子：区域均匀里')
    if a < 0:
        print('MISS start', f); continue
    # find closing </div> before "7. 本节真题精讲"
    z = s.find('7. 本节真题精讲', a)
    b = s.rfind('</div>', a, z)
    if b < 0:
        print('MISS end', f); continue
    b += len('</div>')
    s2 = s[:a] + NEW_EG + s[b:]
    io.open(p, 'w', encoding='utf-8').write(s2)
    print('OK', f, len(s), '->', len(s2), 'figs', s2.count('<figure'))
