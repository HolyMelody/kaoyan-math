# -*- coding: utf-8 -*-
import io, re

BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册/'

ROWS = [
 ('下标','\\(F_X,\\ p_{ij},\\ X_i\\)','下标标"属于谁 / 第几个"：\\(F_X\\) 是 <b>X 的</b>分布函数；\\(p_{ij}\\) 是分布律表第 i 行第 j 列那个格子；\\(X_i\\) 是第 i 个样本'),
 ('上标','\\(\\sigma^2,\\ X^2\\)','上标是幂：\\(\\sigma^2\\) 读作"sigma 平方"；撇号 \\(f\'\\) 是"求导一次"'),
 ('竖线 \\(\\mid\\)','\\(P(A\\mid B),\\ f_{Y\\mid X}\\)','"在……条件下"：竖线<b>左边是被问的事，右边是已知成立的条件</b>——\\(P(A\\mid B)\\) 读作"已知 B 发生时 A 的概率"'),
 ('圆括号 \\(( )\\)','\\(E(X),\\ \\operatorname{Cov}(X,Y),\\ N(\\mu,\\sigma^2)\\)','圈住"这个算子/分布作用的对象"：\\(E(\\cdot)\\) 里放随机变量，\\(N(\\cdot)\\) 里放参数'),
 ('花括号 \\(\\{ \\}\\)','\\(P\\{X\\le x\\},\\ \\{x+y\\le z\\}\\)','事件/区域的集合写法，和圆括号混用，看到别慌'),
 ('波浪号 \\(\\sim\\)','\\(X\\sim N(0,1)\\)','"服从"：左边是变量，右边是分布'),
 ('上横 \\(\\bar{\\ \\}\\)','\\(\\bar X\\)','样本均值：n 个样本加起来除以 n'),
 ('尖角 \\(\\hat{\\ }\\)','\\(\\hat\\theta\\)','估计量："用样本算出来猜 \\(\\theta\\)"的帽子版本，主题四才用'),
 ('中点 \\(\\cdot\\)','\\(p_{i\\cdot},\\ p_{\\cdot j}\\)','"这一行/列加起来"：\\(p_{i\\cdot}\\) 是第 i 行所有格子之和，即 X 的边缘分布'),
]
TH = ['写法','例子','含义']
trs = '\n'.join('<tr><td data-th="%s">%s</td><td data-th="%s">%s</td><td data-th="%s">%s</td></tr>' % (TH[0],a,TH[1],b,TH[2],c) for a,b,c in ROWS)

NOTATION = '''<h3>记号解剖：符号的位置决定含义</h3>
<p>概率论记号约定俗成，但<b>位置都有讲究</b>——同一个字母，写在下标、上标、竖线哪一边，含义完全不同。先把"符号放在哪"翻译成"它管什么"：</p>
<div class="table-scroll"><table><thead><tr><th>写法</th><th>例子</th><th>含义</th></tr></thead><tbody>
%s
</tbody></table></div>
<p><b>读记号的顺序</b>（以后遇到生面孔就按这个顺序拆）：先认<b>运算符</b>——\\(P,E,D,\\operatorname{Cov}\\) 是"动词"，说明要对什么做什么；再看<b>括号里装的是谁</b>——随机变量还是参数；然后看<b>下标属谁</b>——是 X 的还是 Y 的；最后看<b>竖线右边"已知什么"</b>——条件概率的世界已经缩圈了。</p>''' % trs

OLD_BOUNDARY = '<p><b>边界：</b>反例：\\(Y=X^2\\)、\\(X\\) 关于 0 对称——线性相关性为零却不独立；所以“相关性为零”绝不能当独立用（二维正态除外）。</p>'
NEW_BOUNDARY = '''<p><b>边界：</b>这条反例要拆开才看得懂。设 \\(X\\) 的密度关于 0 左右对称（比如 \\(N(0,1)\\)），取 \\(Y=X^2\\)。对称性给出 \\(E(X)=0\\) 且三阶矩 \\(E(X^3)=0\\)（奇次函数在对称分布下期望为零），于是<br>
\\[\\operatorname{Cov}(X,Y)=E(X^3)-E(X)\\,E(X^2)=0-0=0,\\qquad \\rho=0.\\]<br>
用"最贴合的直线"去量两者联动（相关系数 \\(\\rho\\)，主题二细讲），\\(X\\) 与 \\(X^2\\) 之间确实拉不出斜率——线性尺子量出来是零。但 \\(Y\\) 完全由 \\(X\\) 决定：知道 \\(X\\) 就唯一确定 \\(Y\\)，这是<b>最强</b>的依赖，只是它走的是抛物线而不是直线，线性关联测不出来。所以 \\(\\rho=0\\) 只排除线性关系，排除不了任何弯曲依赖；方向永远是"独立 \\(\\Rightarrow\\) 不相关"，反过来仅二维正态例外。</p>'''

def patch(path, anchor):
    s = io.open(path, encoding='utf-8').read()
    ch = False
    if '记号解剖' not in s:
        assert anchor in s, path + ' anchor missing'
        s = s.replace(anchor, anchor.replace('<h2', NOTATION + '\n<h2', 1) if False else NOTATION + '\n' + anchor, 1)
        ch = True
    if '这条反例要拆开才看得懂' not in s:
        assert OLD_BOUNDARY in s, path + ' boundary missing'
        s = s.replace(OLD_BOUNDARY, NEW_BOUNDARY, 1)
        ch = True
    # upgrade already-inserted table (no data-th) if present: add data-th attrs
    if '记号解剖' in s and '<td>下标</td>' in s:
        seg_start = s.find('<h3>记号解剖')
        seg_end = s.find('</table>', seg_start)
        seg = s[seg_start:seg_end]
        newseg = seg
        for i,(a,b,c) in enumerate(ROWS):
            old = '<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (a,b,c)
            new = '<tr><td data-th="%s">%s</td><td data-th="%s">%s</td><td data-th="%s">%s</td></tr>' % (TH[0],a,TH[1],b,TH[2],c)
            newseg = newseg.replace(old, new)
        s = s[:seg_start] + newseg + s[seg_end:]
        ch = True
    if ch:
        io.open(path, 'w', encoding='utf-8').write(s)
    print('patched' if ch else 'already', path)

# files already patched (index + 手机版): only need data-th upgrade + boundary(already done?)
for f, anchor in [
    ('mobile/index.html', None),
    ('概率论满分手册-手机版.html', None),
]:
    p = BASE + f
    s = io.open(p, encoding='utf-8').read()
    ch = False
    if '这条反例要拆开才看得懂' not in s:
        assert OLD_BOUNDARY in s, f + ' boundary missing'
        s = s.replace(OLD_BOUNDARY, NEW_BOUNDARY, 1); ch = True
    if '<td>下标</td>' in s:
        st = s.find('<h3>记号解剖'); en = s.find('</table>', st)
        seg = s[st:en]; ns = seg
        for a,b,c in ROWS:
            old = '<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (a,b,c)
            new = '<tr><td data-th="%s">%s</td><td data-th="%s">%s</td><td data-th="%s">%s</td></tr>' % (TH[0],a,TH[1],b,TH[2],c)
            ns = ns.replace(old, new)
        s = s[:st] + ns + s[en:]; ch = True
    if ch: io.open(p,'w',encoding='utf-8').write(s)
    print('patched' if ch else 'already', f)

# V2 + 印刷版: different anchor
for f in ['概率论满分手册-V2.html', '概率论满分手册-印刷版.html']:
    p = BASE + f
    patch(p, '<h2>每个概念都要回答的七个问题</h2>')
