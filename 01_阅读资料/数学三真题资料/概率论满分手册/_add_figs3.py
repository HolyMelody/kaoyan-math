# -*- coding: utf-8 -*-
import io

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

FONT = "system-ui,'Microsoft YaHei','PingFang SC',sans-serif"

# ---------- FIG A: 例1 单位正方形矩形 ----------
FIG1 = f'''<figure class="figure"><svg viewBox="0 0 700 250" font-family="{FONT}" role="img" aria-label="单位正方形上矩形事件的面积计算">
<text x="330" y="24" text-anchor="middle" font-size="14" fill="#103452">概率 = 矩形面积：横 0.3 × 纵 0.5 = 0.15</text>
<defs><marker id="mE1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#5b6d7e"/></marker></defs>
<line x1="45" y1="190" x2="225" y2="190" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mE1)"/>
<line x1="60" y1="200" x2="60" y2="30" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mE1)"/>
<rect x="60" y="40" width="150" height="150" fill="#fff" stroke="#8a9aa8" stroke-width="1.6"/>
<rect x="60" y="115" width="45" height="75" fill="#f6d9b8" fill-opacity="0.9" stroke="#b45309" stroke-width="1.5"/>
<line x1="105" y1="40" x2="105" y2="190" stroke="#92400e" stroke-width="1.2" stroke-dasharray="5 4"/>
<line x1="60" y1="115" x2="210" y2="115" stroke="#92400e" stroke-width="1.2" stroke-dasharray="5 4"/>
<text x="82" y="152" text-anchor="middle" font-size="12" fill="#92400e" font-weight="bold">0.15</text>
<text x="82" y="205" text-anchor="middle" font-size="11" fill="#5b6d7e">0.3</text>
<text x="50" y="120" text-anchor="end" font-size="11" fill="#5b6d7e">0.5</text>
<text x="60" y="32" font-size="11" fill="#5b6d7e">y</text><text x="228" y="205" font-size="11" fill="#5b6d7e">x</text>
<text x="300" y="80" font-size="13" fill="#103452" font-weight="bold">边缘密度怎么算</text>
<text x="300" y="112" font-size="12" fill="#5b6d7e">f_X(x)=∫₀¹ 1 dy = 1（把 y 从 0 积到 1）</text>
<text x="300" y="140" font-size="12" fill="#5b6d7e">f_Y(y)=∫₀¹ 1 dx = 1，同理</text>
<text x="300" y="176" font-size="13" fill="#92400e" font-weight="bold">独立检验</text>
<text x="300" y="204" font-size="12" fill="#5b6d7e">联合 f=1，乘积 f_X·f_Y=1×1=1</text>
<text x="300" y="228" font-size="12" fill="#5b6d7e">处处相等 → 独立成立 ✓</text>
</svg><figcaption>例 1 的图形版：橙色矩形就是事件 &#123;X&lt;0.3, Y&lt;0.5&#125;，面积 0.3×0.5=0.15 就是概率；右侧文字说明边缘密度的积分限（y 从 0 到 1）和独立检验的乘积对比。</figcaption></figure>'''

# ---------- FIG B: 例2 三角域 ----------
FIG2 = f'''<figure class="figure"><svg viewBox="0 0 700 320" font-family="{FONT}" role="img" aria-label="三角域上的边缘密度积分限与x小于0.5的截获面积">
<text x="170" y="22" text-anchor="middle" font-size="13" fill="#103452">左：边缘密度的积分限（y 被 y&lt;x 夹住）</text>
<text x="530" y="22" text-anchor="middle" font-size="13" fill="#103452">右：P(X&lt;0.5) 的分子是小三角形</text>
<defs><marker id="mF1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#5b6d7e"/></marker></defs>
<line x1="55" y1="240" x2="305" y2="240" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mF1)"/>
<line x1="80" y1="250" x2="80" y2="30" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mF1)"/>
<polygon points="80,240 280,240 280,40" fill="#eef4fb" fill-opacity="0.6" stroke="#4a6fa5" stroke-width="1.8"/>
<line x1="80" y1="240" x2="280" y2="40" stroke="#8a9aa8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="200" y1="240" x2="200" y2="120" stroke="#b45309" stroke-width="1.8"/>
<text x="206" y="130" font-size="11" fill="#b45309">x=0.6</text>
<text x="206" y="160" font-size="11" fill="#b45309">y 从 0 到 x=0.6</text>
<text x="130" y="200" font-size="11" fill="#b45309">f_X(0.6)=∫₀^0.6 2dy=1.2</text>
<line x1="160" y1="160" x2="280" y2="160" stroke="#1d4e79" stroke-width="1.8"/>
<text x="150" y="152" font-size="11" fill="#1d4e79" text-anchor="end">y=0.4</text>
<text x="160" y="180" font-size="11" fill="#1d4e79">x 从 y=0.4 到 1</text>
<text x="160" y="300" font-size="11" fill="#5b6d7e">竖切：y∈(0,x) → f_X(x)=∫₀ˣ2dy=2x</text>
<text x="160" y="316" font-size="11" fill="#5b6d7e">横切：x∈(y,1) → f_Y(y)=∫_y¹2dx=2(1−y)</text>
<line x1="380" y1="240" x2="630" y2="240" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mF1)"/>
<line x1="405" y1="250" x2="405" y2="30" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mF1)"/>
<polygon points="405,240 605,240 605,40" fill="#eef4fb" fill-opacity="0.6" stroke="#4a6fa5" stroke-width="1.8"/>
<polygon points="405,240 505,240 505,140" fill="#f6d9b8" fill-opacity="0.9" stroke="#b45309" stroke-width="1.6"/>
<line x1="505" y1="240" x2="505" y2="140" stroke="#92400e" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="512" y="200" font-size="11" fill="#92400e">x=0.5 一刀</text>
<text x="450" y="228" font-size="11" fill="#92400e" font-weight="bold">S=½×0.5×0.5=0.125</text>
<text x="505" y="300" text-anchor="middle" font-size="12" fill="#5b6d7e">P(X&lt;0.5)=0.125 ÷ 0.5 = 0.25</text>
</svg><figcaption>例 2 的图形版：左图两条切片展示边缘密度的积分限——竖切时 y 只能跑到 x（不是 1），横切时 x 从 y 跑到 1；右图 x=0.5 一刀截出的橙色小三角形面积 0.125 就是 P(X&lt;0.5) 的分子。</figcaption></figure>'''

# ---------- FIG C: 例3 斜放正方形 ----------
FIG3 = f'''<figure class="figure"><svg viewBox="0 0 700 395" font-family="{FONT}" role="img" aria-label="斜放正方形上的竖直截面与水平截面长度">
<text x="215" y="24" text-anchor="middle" font-size="14" fill="#103452">斜放正方形：两条截面都长 2，但位置一变就变短</text>
<polygon points="300,110 395,205 300,300 205,205" fill="#eef4fb" fill-opacity="0.6" stroke="#4a6fa5" stroke-width="1.8"/>
<line x1="300" y1="110" x2="300" y2="300" stroke="#b45309" stroke-width="1.6" stroke-dasharray="6 4"/>
<line x1="205" y1="205" x2="395" y2="205" stroke="#1d4e79" stroke-width="1.6" stroke-dasharray="6 4"/>
<circle cx="300" cy="205" r="4" fill="#33475c"/>
<text x="308" y="150" font-size="11" fill="#b45309">竖直截面：y 从 0 到 2，长 2</text>
<text x="300" y="190" text-anchor="middle" font-size="11" fill="#1d4e79">水平截面：x 从 −1 到 1，长 2</text>
<text x="300" y="330" text-anchor="middle" font-size="12" fill="#92400e" font-weight="bold">f_X(0)=截面长2×密度½=1，f_Y(1)=2×½=1</text>
<text x="300" y="352" text-anchor="middle" font-size="12" fill="#92400e" font-weight="bold">检验：f(0,1)=½ ≠ f_X(0)·f_Y(1)=1×1=1 → 不独立</text>
<text x="470" y="70" font-size="13" fill="#103452" font-weight="bold">密度 1/2 怎么算的</text>
<text x="470" y="98" font-size="12" fill="#5b6d7e">这个正方形面积 S_D=2</text>
<text x="470" y="122" font-size="12" fill="#5b6d7e">（边长 √2，√2×√2=2）</text>
<text x="470" y="152" font-size="12" fill="#5b6d7e">均匀分布密度 f=1/S_D</text>
<text x="470" y="178" font-size="13" fill="#92400e" font-weight="bold">=1/2，处处相同</text>
<text x="470" y="222" font-size="13" fill="#103452" font-weight="bold">截面长怎么算</text>
<text x="470" y="250" font-size="12" fill="#5b6d7e">x=0 竖切：穿过 (0,0) 到 (0,2)</text>
<text x="470" y="274" font-size="12" fill="#5b6d7e">两顶点，y 跨度=2</text>
<text x="470" y="306" font-size="12" fill="#5b6d7e">y=1 横切：穿过 (−1,1) 到 (1,1)</text>
<text x="470" y="330" font-size="12" fill="#5b6d7e">两顶点，x 跨度=2</text>
<text x="470" y="366" font-size="11" fill="#8a7a2f">斜放时截面长随位置变 →</text>
<text x="470" y="384" font-size="11" fill="#8a7a2f">边缘不再是常数 → 独立失效</text>
</svg><figcaption>例 3 的图形版：菱形是顶点 (0,0),(1,1),(0,2),(−1,1) 的正方形（面积 2，密度恒 1/2）；过中心 (0,1) 的竖直橙线和水平蓝线就是两条截面，长度都是 2——边缘密度=截面长×密度=1，乘积检验失败说明不独立。</figcaption></figure>'''

# insertion anchors (before these paragraphs)
ANCHORS = [
    ('<p><b>例子 2（换结构：三角域上不独立）：</b>', FIG1),
    ('<p><b>例子 3（反例：斜放的正方形）：</b>', FIG2),
    ('<p>击中的是"矩形必须边与坐标轴平行"', FIG3),
]

for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    ok = True
    for anchor, fig in ANCHORS:
        if fig[:60] in s:
            continue  # already inserted
        i = s.find(anchor)
        if i < 0:
            print('MISS anchor', f, anchor[:30]); ok = False; continue
        s = s[:i] + fig + '\n' + s[i:]
    io.open(p, 'w', encoding='utf-8').write(s)
    print('DONE', f, 'figs now', s.count('<figure'))
