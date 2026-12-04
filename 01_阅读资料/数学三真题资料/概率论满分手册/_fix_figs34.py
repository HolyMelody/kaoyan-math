# -*- coding: utf-8 -*-
import io, re

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']
FONT = "system-ui,'Microsoft YaHei','PingFang SC',sans-serif"

FIG2 = f'''<figure class="figure"><svg viewBox="0 0 700 322" font-family="{FONT}" role="img" aria-label="三角域上的边缘密度积分限与x小于0.5的截获面积">
<text x="170" y="22" text-anchor="middle" font-size="13" fill="#103452">左：边缘密度的积分限（y 被 y&lt;x 夹住）</text>
<text x="530" y="22" text-anchor="middle" font-size="13" fill="#103452">右：P(X&lt;0.5) 的分子是小三角形</text>
<defs><marker id="mF1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#5b6d7e"/></marker></defs>
<line x1="55" y1="240" x2="305" y2="240" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mF1)"/>
<line x1="80" y1="250" x2="80" y2="30" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mF1)"/>
<polygon points="80,240 280,240 280,40" fill="#eef4fb" fill-opacity="0.6" stroke="#4a6fa5" stroke-width="1.8"/>
<line x1="80" y1="240" x2="280" y2="40" stroke="#8a9aa8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="200" y1="240" x2="200" y2="120" stroke="#b45309" stroke-width="1.8"/>
<text x="206" y="130" font-size="11" fill="#b45309">x=0.6</text>
<text x="206" y="146" font-size="10" fill="#b45309">y∈(0,0.6)</text>
<text x="118" y="200" font-size="11" fill="#b45309">f_X(0.6)=2×0.6=1.2</text>
<line x1="160" y1="160" x2="280" y2="160" stroke="#1d4e79" stroke-width="1.8"/>
<text x="150" y="152" font-size="11" fill="#1d4e79" text-anchor="end">y=0.4</text>
<text x="155" y="182" font-size="10" fill="#1d4e79">x∈(0.4,1)</text>
<text x="180" y="302" text-anchor="middle" font-size="11" fill="#5b6d7e">竖切：y∈(0,x)，f_X(x)=∫₀ˣ2dy=2x</text>
<text x="180" y="320" text-anchor="middle" font-size="11" fill="#5b6d7e">横切：x∈(y,1)，f_Y(y)=∫_y¹2dx=2(1−y)</text>
<line x1="380" y1="240" x2="630" y2="240" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mF1)"/>
<line x1="405" y1="250" x2="405" y2="30" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mF1)"/>
<polygon points="405,240 605,240 605,40" fill="#eef4fb" fill-opacity="0.6" stroke="#4a6fa5" stroke-width="1.8"/>
<polygon points="405,240 505,240 505,140" fill="#f6d9b8" fill-opacity="0.9" stroke="#b45309" stroke-width="1.6"/>
<line x1="505" y1="240" x2="505" y2="140" stroke="#92400e" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="512" y="200" font-size="11" fill="#92400e">x=0.5 一刀</text>
<text x="505" y="296" text-anchor="middle" font-size="11" fill="#92400e">S=½×0.5×0.5=0.125</text>
<text x="505" y="314" text-anchor="middle" font-size="11" fill="#5b6d7e">P(X&lt;0.5)=0.125÷0.5=0.25</text>
</svg><figcaption>例 2 的图形版：左图两条切片展示边缘密度的积分限——竖切时 y 只能跑到 x（不是 1），横切时 x 从 y 跑到 1；右图 x=0.5 一刀截出的橙色小三角形面积 0.125 就是 P(X&lt;0.5) 的分子。</figcaption></figure>'''

FIG3 = f'''<figure class="figure"><svg viewBox="0 0 700 400" font-family="{FONT}" role="img" aria-label="斜放正方形上的竖直截面与水平截面长度">
<text x="215" y="24" text-anchor="middle" font-size="14" fill="#103452">斜放正方形：过中心的两条截面都长 2，位置一变就变短</text>
<polygon points="300,110 395,205 300,300 205,205" fill="#eef4fb" fill-opacity="0.6" stroke="#4a6fa5" stroke-width="1.8"/>
<line x1="300" y1="110" x2="300" y2="300" stroke="#b45309" stroke-width="1.6" stroke-dasharray="6 4"/>
<line x1="205" y1="205" x2="395" y2="205" stroke="#1d4e79" stroke-width="1.6" stroke-dasharray="6 4"/>
<circle cx="300" cy="205" r="4" fill="#33475c"/>
<text x="292" y="205" text-anchor="end" font-size="11" fill="#b45309">长2</text>
<text x="403" y="200" font-size="11" fill="#1d4e79">长2</text>
<text x="300" y="322" text-anchor="middle" font-size="12" fill="#5b6d7e">竖直截面 x=0：y 从 0 到 2，长 2</text>
<text x="300" y="344" text-anchor="middle" font-size="12" fill="#5b6d7e">水平截面 y=1：x 从 −1 到 1，长 2</text>
<text x="300" y="368" text-anchor="middle" font-size="12" fill="#92400e" font-weight="bold">f_X(0)=f_Y(1)=截面长2×密度½=1</text>
<text x="300" y="390" text-anchor="middle" font-size="12" fill="#92400e" font-weight="bold">f(0,1)=½ ≠ f_X(0)·f_Y(1)=1×1=1 → 不独立</text>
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
<text x="470" y="368" font-size="11" fill="#8a7a2f">斜放时截面长随位置变 →</text>
<text x="470" y="386" font-size="11" fill="#8a7a2f">边缘不再是常数 → 独立失效</text>
</svg><figcaption>例 3 的图形版：菱形是顶点 (0,0),(1,1),(0,2),(−1,1) 的正方形（面积 2，密度恒 1/2）；过中心 (0,1) 的竖直橙线和水平蓝线就是两条截面，长度都是 2——边缘密度=截面长×密度=1，乘积检验失败说明不独立。</figcaption></figure>'''

FIGS = {
    '三角域上的边缘密度积分限': FIG2,
    '斜放正方形上的竖直截面': FIG3,
}

for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    for key, fig in FIGS.items():
        i = s.find('aria-label="' + key)
        if i < 0:
            print('MISS', f, key); continue
        fs = s.rfind('<figure', 0, i)
        fe = s.find('</figure>', i) + len('</figure>')
        s = s[:fs] + fig + s[fe:]
    io.open(p, 'w', encoding='utf-8').write(s)
    print('DONE', f, 'figs', s.count('<figure'))
