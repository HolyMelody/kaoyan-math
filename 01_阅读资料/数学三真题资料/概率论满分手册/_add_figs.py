# -*- coding: utf-8 -*-
import io
P = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册/mobile/index.html'
s = io.open(P, encoding='utf-8').read()

FIG1 = '''<figure class="figure"><svg viewBox="0 0 700 300" font-family="system-ui,'Microsoft YaHei','PingFang SC',sans-serif" role="img" aria-label="面积比概念图：事件区域面积除以支撑区域面积">
<text x="180" y="24" text-anchor="middle" font-size="14" fill="#103452">概率 = 事件区域面积 ÷ 支撑区域 D 的面积</text>
<path d="M150,105 C205,76 305,78 348,118 C385,150 372,208 328,230 C286,250 192,250 156,214 C124,186 120,138 150,105 Z" fill="#fff" stroke="#8a9aa8" stroke-width="1.8"/>
<path d="M198,138 C232,120 288,122 312,148 C332,168 324,202 296,216 C266,232 212,228 194,204 C180,186 182,156 198,138 Z" fill="#f6d9b8" fill-opacity="0.85" stroke="#b45309" stroke-width="1.6"/>
<circle cx="240" cy="160" r="4" fill="#b45309"/><circle cx="275" cy="150" r="4" fill="#b45309"/><circle cx="255" cy="195" r="4" fill="#b45309"/><circle cx="215" cy="185" r="4" fill="#b45309"/>
<circle cx="175" cy="140" r="4" fill="#5b6d7e"/><circle cx="200" cy="120" r="4" fill="#5b6d7e"/><circle cx="320" cy="140" r="4" fill="#5b6d7e"/><circle cx="330" cy="190" r="4" fill="#5b6d7e"/><circle cx="180" cy="225" r="4" fill="#5b6d7e"/><circle cx="270" cy="235" r="4" fill="#5b6d7e"/><circle cx="140" cy="180" r="4" fill="#5b6d7e"/>
<text x="255" y="180" text-anchor="middle" font-size="12" fill="#92400e" font-weight="bold">事件区</text>
<text x="255" y="197" text-anchor="middle" font-size="11" fill="#92400e">{g(x,y)≤z}</text>
<text x="110" y="262" font-size="12" fill="#5b6d7e">点 (X,Y) 在 D 内均匀落点：橙点=落进事件区，灰点=没落进</text>
<line x1="470" y1="60" x2="470" y2="240" stroke="#d5ddd2" stroke-width="1" stroke-dasharray="4 4"/>
<text x="585" y="80" text-anchor="middle" font-size="13" fill="#103452" font-weight="bold">分子（上面橙色那块）</text>
<text x="585" y="105" text-anchor="middle" font-size="12" fill="#5b6d7e">S&#123;(x,y)∈D : g(x,y)≤z&#125;</text>
<text x="585" y="135" text-anchor="middle" font-size="13" fill="#103452" font-weight="bold">分母（整个 D）</text>
<text x="585" y="160" text-anchor="middle" font-size="12" fill="#5b6d7e">S_D = D 的面积</text>
<text x="585" y="200" text-anchor="middle" font-size="12" fill="#92400e">概率 = 分子面积 ÷ 分母面积</text>
<text x="585" y="222" text-anchor="middle" font-size="11" fill="#5b6d7e">密度常数 1/S_D 被约掉，</text>
<text x="585" y="238" text-anchor="middle" font-size="11" fill="#5b6d7e">只剩两块面积相除</text>
</svg><figcaption>「面积比」的分子是事件 &#123;g(x,y)≤z&#125; 在 D 里截出的那一块（图中橙色），分母是整个支撑 D——均匀分布的密度常数 1/S_D 正好约掉，所以概率就是两块面积之比，跟一维几何概型「有利长度÷总长度」是同一个道理。</figcaption></figure>'''

FIG2 = '''<figure class="figure"><svg viewBox="0 0 700 300" font-family="system-ui,'Microsoft YaHei','PingFang SC',sans-serif" role="img" aria-label="单位正方形上X+Y分布函数的面积计算：z小于等于1与大于1两种情形">
<defs><marker id="mA1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#5b6d7e"/></marker></defs>
<text x="170" y="22" text-anchor="middle" font-size="13" fill="#103452">z ≤ 1：斜线切出左下小三角形</text>
<text x="470" y="22" text-anchor="middle" font-size="13" fill="#103452">z &gt; 1：被切掉的是右上小三角形</text>
<line x1="55" y1="225" x2="215" y2="225" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mA1)"/>
<line x1="60" y1="230" x2="60" y2="55" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mA1)"/>
<rect x="60" y="55" width="150" height="150" fill="#fff" stroke="#8a9aa8" stroke-width="1.6"/>
<polygon points="60,225 135,225 60,150" fill="#f6d9b8" fill-opacity="0.85" stroke="#b45309" stroke-width="1.5"/>
<line x1="135" y1="225" x2="60" y2="150" stroke="#92400e" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="142" y="232" font-size="11" fill="#92400e">x+y=z</text>
<text x="98" y="200" font-size="12" fill="#92400e" font-weight="bold">z²/2</text>
<text x="135" y="272" text-anchor="middle" font-size="12" fill="#5b6d7e">F_Z(z)=z²/2（D 面积=1）</text>
<text x="60" y="48" font-size="11" fill="#5b6d7e">y</text><text x="218" y="240" font-size="11" fill="#5b6d7e">x</text>
<text x="60" y="242" font-size="10" fill="#8a9aa8">0</text><text x="205" y="242" font-size="10" fill="#8a9aa8">1</text>
<line x1="355" y1="225" x2="515" y2="225" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mA1)"/>
<line x1="360" y1="230" x2="360" y2="55" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mA1)"/>
<rect x="360" y="55" width="150" height="150" fill="#dbe9f2" fill-opacity="0.7" stroke="#8a9aa8" stroke-width="1.6"/>
<polygon points="435,55 510,55 510,130" fill="#fff" stroke="#b45309" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="435" y1="55" x2="510" y2="130" stroke="#92400e" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="470" y="48" font-size="11" fill="#92400e">x+y=z</text>
<text x="478" y="95" text-anchor="middle" font-size="11" fill="#92400e">(2−z)²/2</text>
<text x="462" y="105" text-anchor="middle" font-size="10" fill="#92400e">被切掉的</text>
<text x="462" y="272" text-anchor="middle" font-size="12" fill="#5b6d7e">F_Z(z)=1−(2−z)²/2（取补）</text>
<text x="360" y="48" font-size="11" fill="#5b6d7e">y</text><text x="518" y="240" font-size="11" fill="#5b6d7e">x</text>
</svg><figcaption>同一个正方形、同一条斜线 x+y=z，z 取值不同截出的形状完全不同：z≤1 是「左下小三角形面积 z²/2」；z&gt;1 时 &#123;x+y≤z&#125; 几乎是整个正方形，只需减去右上角那个边长 2−z 的小三角形——这就是「用补集对称」的图形含义。</figcaption></figure>'''

FIG3 = '''<figure class="figure"><svg viewBox="0 0 700 260" font-family="system-ui,'Microsoft YaHei','PingFang SC',sans-serif" role="img" aria-label="三角形支撑上的面积比：分子小三角形面积z平方除以2，分母整个三角形面积1/2">
<text x="250" y="24" text-anchor="middle" font-size="14" fill="#103452">支撑换成三角形：分子分母都要重算</text>
<defs><marker id="mB1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#5b6d7e"/></marker></defs>
<line x1="80" y1="225" x2="330" y2="225" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mB1)"/>
<line x1="85" y1="230" x2="85" y2="50" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mB1)"/>
<polygon points="85,225 325,225 85,55" fill="#eef4fb" fill-opacity="0.6" stroke="#4a6fa5" stroke-width="1.8"/>
<polygon points="85,225 136,225 85,174" fill="#f6d9b8" fill-opacity="0.9" stroke="#b45309" stroke-width="1.5"/>
<line x1="136" y1="225" x2="85" y2="174" stroke="#92400e" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="143" y="232" font-size="11" fill="#92400e">x+y=z（z&lt;1）</text>
<text x="105" y="205" font-size="12" fill="#92400e" font-weight="bold">z²/2</text>
<text x="205" y="120" font-size="12" fill="#4a6fa5">D：x&gt;0, y&gt;0, x+y&lt;1</text>
<text x="205" y="140" font-size="12" fill="#4a6fa5">面积 S_D = 1/2 → 密度 f = 2</text>
<text x="85" y="48" font-size="11" fill="#5b6d7e">y</text><text x="330" y="240" font-size="11" fill="#5b6d7e">x</text>
<line x1="420" y1="70" x2="680" y2="70" stroke="#d5ddd2" stroke-width="1" stroke-dasharray="4 4"/>
<text x="550" y="105" text-anchor="middle" font-size="13" fill="#103452" font-weight="bold">F_Z(z) = 分子 ÷ 分母</text>
<text x="550" y="135" text-anchor="middle" font-size="13" fill="#92400e">= (z²/2) ÷ (1/2) = z²</text>
<text x="550" y="168" text-anchor="middle" font-size="12" fill="#5b6d7e">正方形情形分母是 1，这里分母只有 1/2，</text>
<text x="550" y="188" text-anchor="middle" font-size="12" fill="#5b6d7e">所以同样的 z²/2 分子，概率翻倍成 z²。</text>
<text x="550" y="220" text-anchor="middle" font-size="11" fill="#8a7a2f">密度 f=2 不用单独乘——它就是 1/S_D，面积比里已含</text>
</svg><figcaption>例 4 的三角形支撑是「换结构」的标准考法：形状变了，分母 S_D 从 1 变 1/2（密度随之从 1 变 2），分子截获区域也要按新边界重算——面积比的威力在于分子分母各自独立算，最后才相除。</figcaption></figure>'''

FIG4 = '''<figure class="figure"><svg viewBox="0 0 700 300" font-family="system-ui,'Microsoft YaHei','PingFang SC',sans-serif" role="img" aria-label="半单位圆被两条直线分成的三个扇形区域及其概率">
<text x="185" y="24" text-anchor="middle" font-size="14" fill="#103452">上半单位圆被 y=x 与 y=−x 分成三个扇形</text>
<defs><marker id="mC1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#5b6d7e"/></marker></defs>
<path d="M55,185 A130,130 0 0 1 315,185 Z" fill="#dbe9f2" fill-opacity="0.55" stroke="#4a6fa5" stroke-width="1.8"/>
<line x1="30" y1="185" x2="340" y2="185" stroke="#5b6d7e" stroke-width="1.6" marker-end="url(#mC1)"/>
<line x1="185" y1="235" x2="185" y2="35" stroke="#5b6d7e" stroke-width="1.6" marker-end="url(#mC1)"/>
<line x1="185" y1="185" x2="277" y2="93" stroke="#92400e" stroke-width="1.4" stroke-dasharray="6 4"/>
<line x1="185" y1="185" x2="93" y2="93" stroke="#92400e" stroke-width="1.4" stroke-dasharray="6 4"/>
<path d="M185,185 L315,185 L277,93 Z" fill="#f6d9b8" fill-opacity="0.9"/>
<path d="M185,185 L277,93 L93,93 Z" fill="#fff" fill-opacity="0.65"/>
<path d="M185,185 L93,93 L55,185 Z" fill="#e4ece2" fill-opacity="0.9"/>
<circle cx="185" cy="185" r="3" fill="#33475c"/>
<text x="248" y="160" text-anchor="middle" font-size="12" fill="#92400e" font-weight="bold">X&gt;Y 且 X+Y&gt;0</text>
<text x="248" y="178" text-anchor="middle" font-size="12" fill="#92400e">P = 1/4</text>
<text x="185" y="140" text-anchor="middle" font-size="12" fill="#1d4e79" font-weight="bold">X≤Y 且 X+Y&gt;0</text>
<text x="185" y="158" text-anchor="middle" font-size="12" fill="#1d4e79">P = 1/2</text>
<text x="122" y="160" text-anchor="middle" font-size="12" fill="#3c5a44" font-weight="bold">X+Y≤0</text>
<text x="122" y="178" text-anchor="middle" font-size="12" fill="#3c5a44">P = 1/4</text>
<text x="275" y="80" font-size="11" fill="#92400e">y=x（θ=45°）</text>
<text x="82" y="80" font-size="11" fill="#92400e">y=−x（θ=135°）</text>
<text x="330" y="200" font-size="10" fill="#8a9aa8">1</text><text x="40" y="200" font-size="10" fill="#8a9aa8">−1</text>
<line x1="400" y1="60" x2="400" y2="240" stroke="#d5ddd2" stroke-width="1" stroke-dasharray="4 4"/>
<text x="550" y="85" text-anchor="middle" font-size="13" fill="#103452" font-weight="bold">扇形面积 ÷ 半圆面积 π/2</text>
<text x="550" y="115" text-anchor="middle" font-size="12" fill="#5b6d7e">橙色扇形角 45° → 面积 π/8 → P=1/4</text>
<text x="550" y="140" text-anchor="middle" font-size="12" fill="#5b6d7e">中间扇形角 90° → 面积 π/4 → P=1/2</text>
<text x="550" y="165" text-anchor="middle" font-size="12" fill="#5b6d7e">左侧扇形角 45° → 面积 π/8 → P=1/4</text>
<text x="550" y="200" text-anchor="middle" font-size="12" fill="#92400e">{X&gt;Y}⊂{X+Y&gt;0}：橙色整个</text>
<text x="550" y="220" text-anchor="middle" font-size="12" fill="#92400e">落在蓝色里，所以 P{Z1=1,Z2=0}=0</text>
</svg><figcaption>这道真题的「面积比」是三块扇形面积各除以半圆面积 π/2：两条直线 y=x、y=−x 把半圆切成 45°+90°+45° 三块，概率直接读成 1/4、1/2、1/4——联合分布律就是这三块面积的归一化。</figcaption></figure>'''

def ins_after(anchor, fig, tag):
    global s
    assert anchor in s, tag + ' anchor missing'
    s = s.replace(anchor, anchor + fig, 1)
    print('inserted', tag)

# Fig1: after display formula S_D, before 例3 paragraph
a1 = 'S_D}.\\]</div>\n<p><b>例 3'
assert a1 in s, 'a1 missing'
s = s.replace(a1, 'S_D}.\\]</div>\n' + FIG1 + '\n<p><b>例 3', 1)
print('inserted fig1')

# Fig2: after 例3 explanatory paragraph ending 求导：</p>
a2 = '对称得 \\(F_Z(z)=1-(2-z)^2/2\\)。求导：</p>'
assert a2 in s, 'a2 missing'
s = s.replace(a2, a2 + FIG2, 1)
print('inserted fig2')

# Fig3: after 例4 paragraph
a3 = '不能照抄上一题的系数。</p>'
assert a3 in s, 'a3 missing'
s = s.replace(a3, a3 + FIG3, 1)
print('inserted fig3')

# Fig4: after the first gather block in 真题 (three sectors intro formula)
a4 = 'P\\{Z_2=1\\}=P\\{X+Y\\gt 0\\}=\\frac{3\\pi/8}{\\pi/2}=\\frac34\n\\end{gathered}\n\\]</div>'
assert a4 in s, 'a4 missing'
s = s.replace(a4, a4 + FIG4, 1)
print('inserted fig4')

io.open(P, 'w', encoding='utf-8').write(s)
print('DONE, size', len(s))
