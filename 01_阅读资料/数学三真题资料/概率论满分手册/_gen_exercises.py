# -*- coding: utf-8 -*-
"""生成《概率论满分手册-习题册.html》：迁移手册真题卡 + 新增5题。"""
import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册"
OUT = BASE + r"\概率论满分手册-习题册.html"
# 卡片内容取自 git 中迁移前的 mobile/index.html（commit c52aed6 的父提交，
# 该提交把六节"本节真题精讲"从 index.html 换成了指向本习题册的索引链接）
import subprocess
blob = subprocess.run(
    ['git', '-C', r'E:\考研\数学', 'show',
     'c52aed6~1:01_阅读资料/数学三真题资料/概率论满分手册/mobile/index.html'],
    capture_output=True, check=True).stdout
html = blob.decode('utf-8')

def section(anchor_id):
    m = re.search(r'<h2><a class="heading-anchor" id="' + re.escape(anchor_id) + r'"></a>.*?</h2>', html)
    assert m, anchor_id
    nxt = html.find('<h2>', m.end())
    return html[m.end():nxt]

def cards(seg):
    out, pos = [], 0
    while True:
        i = seg.find('<div class="exam-card', pos)
        if i < 0:
            break
        depth, j = 0, i
        while j < len(seg):
            if seg.startswith('<div', j):
                depth += 1; j += 4
            elif seg.startswith('</div>', j):
                depth -= 1; j += 6
                if depth == 0:
                    break
            else:
                j += 1
        out.append(seg[i:j]); pos = j
    return out

rv = cards(section('rv-s9'))   # 7 张
jt = cards(section('joint-s9')) # 2 张
assert len(rv) == 7 and len(jt) == 2, (len(rv), len(jt))

def stick(card, qid, handbook):
    card = card.replace('<div class="exam-card exam-stick">',
                        '<div class="exam-card" id="%s">' % qid, 1)
    card = card.replace('</span>', ' · 手册·%s</span>' % handbook, 1)
    return card

def add_answer(card, ans):
    return card.replace('<div class="exam-a">',
                        '<div class="exam-a">\n<p><b>答案：</b>%s</p>' % ans, 1)

# ---------- 一维章：手写重排的三张“速览”卡 ----------
CARD_2018 = r'''<div class="exam-card" id="q-2018-7"><span class="tag">2018 数三 · 选择第 7 题 · 完整真题 · 手册·主题一·密度与对称</span>
<div class="exam-q"><p class="exam-meta"><b>考点：</b>概率密度 · 对称性 · 区间概率　<b>方法：</b>密度对称性搬区间 + 总积分为 1 反复对半</p>
<p><b>题目：</b>\(X\) 的密度满足 \(f(1+x)=f(1-x)\)，且 \(\int_0^2f(x)dx=0.6\)，求 \(P\{X\lt0\}\)。</p></div>
<div class="exam-a">
<p><b>思路：</b>条件 \(f(1+x)=f(1-x)\) 是“密度图像关于 \(x=1\) 左右对称”的代数写法——把自变量绕 \(x=1\) 翻折后密度不变。对称是免费信息：所求区间 \((-\infty,0)\) 可以镜像搬到已知积分 \(\int_0^2\) 覆盖的范围上。</p>
<p><b>完整解答：</b>\(f(1+x)=f(1-x)\) 说明密度图像关于 \(x=1\) 对称，故 \(\int_{-\infty}^1f=\int_1^{+\infty}f=\tfrac12\)（密度总积分为 1，对半分）；又 \(\int_0^2f=0.6\) 由对称性知 \(\int_0^1f=\int_1^2f=0.3\)。</p>
<p>于是 \(P\{X\lt0\}=\int_{-\infty}^0f=\int_{-\infty}^1f-\int_0^1f=0.5-0.3=0.2\)。</p>
<p><b>答案：</b>\(P\{X\lt0\}=0.2\)。</p>
<p><b>解后反思：</b>密度的对称性是免费信息：凡见 \(f(a+x)=f(a-x)\) 先写“关于 \(x=a\) 对称”，再把所求区间镜像搬到已知积分上。</p>
<p><b>易错边界：</b>① 对称轴是 \(x=1\) 不是 \(x=0\)，区间 \((-\infty,0)\) 要拆成“左半轴减去 \([0,1)\)”两步，不能直接对半；② \(\int_0^2f=0.6\) 给的是区间概率不是密度值，别当成 \(f\) 在某点的取值。</p></div></div>'''

CARD_2019 = r'''<div class="exam-card" id="q-2019-14"><span class="tag">2019 数三 · 填空第 14 题 · 完整真题 · 手册·主题一·函数的分布</span>
<div class="exam-q"><p class="exam-meta"><b>考点：</b>分布函数 · 函数的分布（\(F(X)\)）· 期望　<b>方法：</b>用 \(F\) 的单调性把事件翻译成 \(X\) 的区间</p>
<p><b>题目：</b>设 \(X\) 的密度为 \(f(x)=\dfrac{x}{2}\ (0\lt x\lt2)\)，\(F\) 为其分布函数，\(E(X)\) 为期望，求 \(P\{F(X)\gt E(X)-1\}\)。</p></div>
<div class="exam-a">
<p><b>思路：</b>\(F(X)\) 本身是一个随机变量，但事件 \(\{F(X)\gt c\}\) 不能直接套概率公式——先用 \(F\) 的单调性把它翻译成 \(X\) 的区间，再算面积。</p>
<p><b>完整解答：</b>先算期望，公式 \(E(X)=\int_{-\infty}^{+\infty}xf(x)\,dx\)，代入密度：</p>
<div class="display-math">\[E(X)=\int_0^2 x\cdot\frac{x}{2}\,dx=\frac12\cdot\frac{x^3}{3}\Big|_0^2=\frac12\cdot\frac{8}{3}=\frac43.\]</div>
<p>阈值 \(E(X)-1=\frac43-1=\frac13\)。在 \((0,2)\) 上分布函数是密度的变上限积分：</p>
<div class="display-math">\[F(x)=\int_0^x\frac{t}{2}\,dt=\frac{x^2}{4},\qquad 0\lt x\lt2.\]</div>
<p>\(F\) 在 \((0,2)\) 上严格增（导数 \(F'(x)=\frac{x}{2}>0\)），所以不等号可以翻转方向：</p>
<div class="display-math">\[P\{F(X)\gt\tfrac13\}=P\{X\gt\tfrac{2}{\sqrt3}\}=\int_{2/\sqrt3}^{2}\frac{x}{2}\,dx=\Bigl[\frac{x^2}{4}\Bigr]_{2/\sqrt3}^{2}=1-\frac{1}{3}=\frac23.\]</div>
<p><b>答案：</b>\(\dfrac23\)。</p>
<p><b>解后反思：</b>“\(F(X)\gt c\)”不是概率公式直接能吃的形式，必须先用 \(F\) 的单调性翻译成 \(X\) 的事件——这是分布函数作为“随机变量的函数”出现时的标准动作。</p>
<p><b>易错边界：</b>① 阈值要先算出数再代入，不要让 \(E(X)\) 以符号形式留在不等式里；② 翻转不等号要求 \(F\) 在该段严格增，分段密度要先确认没有平台段。</p></div></div>'''

CARD_2025 = r'''<div class="exam-card" id="q-2025-9"><span class="tag">2025 数三 · 选择第 9 题 · 完整真题 · 手册·主题三·泊松近似</span>
<div class="exam-q"><p class="exam-meta"><b>考点：</b>二项分布 · 泊松近似（泊松定理）　<b>方法：</b>独立同分布 0-1 变量之和识别为二项分布 → 泊松定理近似</p>
<p><b>题目：</b>\(x_1,\ldots,x_{20}\) 来自总体 \(B(1,0.1)\) 的简单随机样本（简单随机样本：\(n\) 次独立抽样、每次从同一总体按同一规则抽一个），\(T=\sum_{i=1}^{20}x_i\)，用泊松分布近似求 \(P\{T\le1\}\)。</p></div>
<div class="exam-a">
<p><b>思路：</b>每个 \(x_i\) 是 0 或 1 的伯努利变量（\(B(1,p)\) 就是“只取 0/1、取 1 概率为 \(p\)”），20 个独立同分布的 0-1 变量相加，数的就是“成功了几次”——这正是二项分布 \(B(20,0.1)\) 的定义。\(n=20\) 大、\(p=0.1\) 小，切泊松近似。</p>
<p><b>完整解答：</b>\(T\sim B(20,0.1)\)，取 \(\lambda=np=20\times0.1=2\)，泊松近似下 \(T\) 近似服从参数 2 的泊松分布：\(P\{T=k\}\approx\dfrac{e^{-2}2^k}{k!}\)。</p>
<div class="display-math">\[P\{T\le1\}=P\{T=0\}+P\{T=1\}\approx e^{-2}+2e^{-2}=3e^{-2}=\frac{3}{e^2}.\]</div>
<p><b>答案：</b>\(\dfrac{3}{e^2}\)。</p>
<p><b>解后反思：</b>“\(n\) 个独立 \(B(1,p)\) 之和是 \(B(n,p)\)”是识别二项的第一反应；\(n\) 大 \(p\) 小（这里 \(np=2\)，近似有一定误差但选择题够用）时切换到泊松分布，组合数计算全部换成指数与阶乘。</p>
<p><b>易错边界：</b>① 泊松近似要同时满足 \(n\) 大、\(p\) 小、\(np\) 适中，本题 \(np=2\) 属于边缘够用；② \(P\{T\le1\}\) 是两项相加 \(P(T=0)+P(T=1)\)，别漏掉 \(T=0\) 那一项；③ \(B(1,0.1)\) 的参数顺序是 \((n,p)\)，这里 \(n=1,p=0.1\)。</p></div></div>'''

# ---------- 多维章新增五题 ----------
CARD_2017 = r'''<div class="exam-card" id="q-2017-22"><span class="tag">2017 数三 · 解答第 22 题 · 完整真题 · 手册·主题一 Part B·函数分布</span>
<div class="exam-q"><p class="exam-meta"><b>考点：</b>离散×连续混合 · 和的分布（分布函数法）· 期望与区间概率　<b>方法：</b>先算 \(E(Y)\) 当阈值 → 按 \(X\) 的取值分层写 \(F_Z\) → 分段求导</p>
<p><b>题目：</b>设随机变量 \(X,Y\) 相互独立，且 \(X\) 的概率分布为 \(P\{X=0\}=P\{X=2\}=\dfrac{1}{2}\)，\(Y\) 的概率密度为 \(f(y)=\begin{cases}2y, & 0\lt y\lt 1,\\ 0, & 其他.\end{cases}\)（Ⅰ）求 \(P\{Y\le E(Y)\}\)；（Ⅱ）求 \(Z=X+Y\) 的概率密度。</p></div>
<div class="exam-a">
<p><b>思路：</b>（Ⅰ）就是“先算期望、再拿期望当阈值算概率”两步。(Ⅱ) 的难点：\(X\) 离散、\(Y\) 连续，卷积公式 \(f_Z(z)=\int f_X(z-y)f_Y(y)\,dy\) 用不了——\(X\) 没有密度可积。改走分布函数路线：按 \(X\) 只取 0 和 2 两个值，用全概率把 \(F_Z(z)\) 写成两个 \(F_Y\) 的加权和，再分段求导。</p>
<p><b>完整解答：</b>（Ⅰ）先求 \(E(Y)\)，公式 \(E(Y)=\int_{-\infty}^{+\infty}y f(y)\,dy\)，代入密度：</p>
<div class="display-math">\[E(Y)=\int_0^1 y\cdot 2y\,dy=\int_0^1 2y^2\,dy=\Bigl[\frac{2y^3}{3}\Bigr]_0^1=\frac{2}{3}.\]</div>
<p>阈值就是 \(\frac23\)，再算概率（公式 \(P(Y\le a)=\int_{-\infty}^{a}f(y)\,dy\)，代入 \(a=\frac23\)）：</p>
<div class="display-math">\[P\{Y\le E(Y)\}=\int_0^{2/3}2y\,dy=\Bigl[y^2\Bigr]_0^{2/3}=\frac{4}{9}.\]</div>
<p>（Ⅱ）先写 \(Y\) 的分布函数备用：\(F_Y(y)=0\ (y<0)\)，\(F_Y(y)=y^2\ (0\le y<1)\)，\(F_Y(y)=1\ (y\ge1)\)（自查：\(y=1\) 时 \(y^2=1\)，正好接上）。</p>
<p>\(X\) 只有两个取值，用全概率按 \(X\) 分层：</p>
<div class="display-math">\[F_Z(z)=P\{X+Y\le z\}=P\{X=0\}P\{Y\le z\}+P\{X=2\}P\{Y\le z-2\}=\frac12F_Y(z)+\frac12F_Y(z-2).\]</div>
<p>分段点由 \(X\) 的支撑 \(\{0,2\}\) 和 \(Y\) 的支撑端点 \(\{0,1\}\) 两两相加得到：\(0,1,2,3\)。逐段代入：</p>
<ul>
<li>\(z<0\)：\(F_Y(z)=F_Y(z-2)=0\)，\(F_Z(z)=0\)；</li>
<li>\(0\le z<1\)：\(F_Y(z)=z^2\)，\(F_Y(z-2)=0\)，\(F_Z(z)=\dfrac{z^2}{2}\)；</li>
<li>\(1\le z<2\)：\(F_Y(z)=1\)，\(F_Y(z-2)=0\)，\(F_Z(z)=\dfrac12\)；</li>
<li>\(2\le z<3\)：\(F_Y(z)=1\)，\(F_Y(z-2)=(z-2)^2\)，\(F_Z(z)=\dfrac12+\dfrac{(z-2)^2}{2}\)；</li>
<li>\(z\ge3\)：两个都取 1，\(F_Z(z)=1\)。</li>
</ul>
<p>分段函数求导得密度：</p>
<div class="display-math">\[f_Z(z)=\begin{cases}z, & 0<z<1,\\ 0, & 1<z<2,\\ z-2, & 2<z<3,\\ 0, & \text{其他}.\end{cases}\]</div>
<p><b>解后反思：</b>这题的机关是 \(Z\) 的支撑有一个“空洞”：\(X=0\) 时 \(Z=Y\in(0,1)\)，\(X=2\) 时 \(Z=2+Y\in(2,3)\)，\(Z\) 永远落不进 \([1,2]\)。所以 \(1\le z<2\) 那段 \(F_Z\) 是常数 \(\frac12\)（图上是一段水平线），求导后密度就是 0——不是“密度很小”，是“那里根本没有概率质量”。</p>
<figure class="figure"><svg viewBox="0 0 680 205" font-family="system-ui,'Microsoft YaHei','PingFang SC',sans-serif" role="img" aria-label="Z的密度支撑由(0,1)和(2,3)两段组成，中间(1,2)是空洞">
<line x1="50" y1="100" x2="640" y2="100" stroke="#5b6d7e" stroke-width="1.5"/>
<line x1="70" y1="94" x2="70" y2="106" stroke="#5b6d7e" stroke-width="1.5"/><line x1="250" y1="94" x2="250" y2="106" stroke="#5b6d7e" stroke-width="1.5"/><line x1="430" y1="94" x2="430" y2="106" stroke="#5b6d7e" stroke-width="1.5"/><line x1="610" y1="94" x2="610" y2="106" stroke="#5b6d7e" stroke-width="1.5"/>
<text x="70" y="124" font-size="12" fill="#33475c" text-anchor="middle">0</text><text x="250" y="124" font-size="12" fill="#33475c" text-anchor="middle">1</text><text x="430" y="124" font-size="12" fill="#33475c" text-anchor="middle">2</text><text x="610" y="124" font-size="12" fill="#33475c" text-anchor="middle">3</text>
<line x1="70" y1="100" x2="250" y2="100" stroke="#2f5f9e" stroke-width="6"/>
<text x="160" y="78" font-size="12" fill="#2f5f9e" text-anchor="middle">密度 f_Z=z（X=0 时 Z=Y）</text>
<line x1="250" y1="100" x2="430" y2="100" stroke="#9aa7b4" stroke-width="3" stroke-dasharray="8 6"/>
<text x="340" y="78" font-size="12" fill="#7a4a12" text-anchor="middle">空洞：F_Z 恒为 1/2，密度为 0</text>
<line x1="430" y1="100" x2="610" y2="100" stroke="#b45309" stroke-width="6"/>
<text x="520" y="78" font-size="12" fill="#b45309" text-anchor="middle">密度 f_Z=z-2（X=2 时 Z=2+Y）</text>
<text x="345" y="160" font-size="12" fill="#5b6d7e" text-anchor="middle">Z=X+Y 的可能取值：两段支撑，中间 [1,2] 永远落不进</text>
</svg><figcaption>这张图回答“为什么 \(1\le z\lt2\) 段密度是 0”：\(Z\) 的取值只能来自 \(Y\in(0,1)\)（当 \(X=0\)）或 \(2+Y\in(2,3)\)（当 \(X=2\)），中间整段没有概率质量，分布函数在这一段是水平的。</figcaption></figure>
<p>归一化自查：\(\int_0^1 z\,dz+\int_2^3(z-2)\,dz=\frac12+\frac12=1\)，对上了。</p>
<p><b>易错边界：</b>① \(X\) 离散不能用卷积公式，必须走分布函数+全概率；② \(1\le z<2\) 段 \(F_Z=\frac12\) 是“左半概率 + 右半概率都已积满一半”叠出来的，不是 \(\frac{z^2+(z-2)^2}{2}\) 之类；③ \(z=2\) 处密度可写 0，单点取值不影响积分。</p></div></div>'''

CARD_2019J = r'''<div class="exam-card" id="q-2019-22"><span class="tag">2019 数三 · 解答第 22 题 · 完整真题 · 手册·主题一 Part B + 主题二·协方差</span>
<div class="exam-q"><p class="exam-meta"><b>考点：</b>离散×连续乘积分布 · 协方差 · 独立性判定　<b>方法：</b>按 \(Y\) 的两个取值用全概率写 \(F_Z\) → 协方差化简为 \(D(X)\cdot E(Y)\) → 找一个反例事件证不独立</p>
<p><b>题目：</b>设随机变量 \(X\) 与 \(Y\) 相互独立，\(X\) 服从参数为 1 的指数分布，\(Y\) 的概率分布为 \(P\{Y=-1\}=p\)，\(P\{Y=1\}=1-p\ (0\lt p\lt1)\)。令 \(Z=XY\)。（Ⅰ）求 \(Z\) 的概率密度；（Ⅱ）\(p\) 为何值时，\(X\) 与 \(Z\) 不相关；（Ⅲ）\(X\) 与 \(Z\) 是否相互独立？</p></div>
<div class="exam-a">
<p><b>思路：</b>\(Z=XY\) 是“连续 × 只取 \(\pm1\)”的乘积：\(Y=-1\) 时 \(Z=-X\) 落在负半轴，\(Y=1\) 时 \(Z=X\) 落在正半轴。所以 \(Z\) 的密度应该是左右两条指数曲线拼起来，权重分别是 \(p\) 和 \(1-p\)。(Ⅱ) 用协方差定义硬算，但先把 \(E(X^2)\) 算出来才有得算。(Ⅲ) 独立性不能只看不相关——要找一对“该同时发生却几乎不能同时发生”的事件。</p>
<p><b>完整解答：</b>先把 \(X\) 的工具备齐。\(X\sim E(1)\)（参数 1 的指数分布）意味着 \(f_X(x)=e^{-x}\ (x>0)\)，分布函数 \(F_X(x)=1-e^{-x}\ (x\ge0)\)，尾概率 \(P(X>t)=e^{-t}\)。期望 \(E(X)=\int_0^\infty xe^{-x}dx=1\)；二阶矩 \(E(X^2)=\int_0^\infty x^2e^{-x}dx=2\)，所以方差 \(D(X)=E(X^2)-(E X)^2=2-1=1\)。</p>
<p>（Ⅰ）\(Y\) 只有两个取值，用全概率按 \(Y\) 分层写分布函数：</p>
<div class="display-math">\[F_Z(z)=P\{XY\le z\}=p\,P\{-X\le z\}+(1-p)\,P\{X\le z\}.\]</div>
<p>\(z<0\) 时：\(P\{-X\le z\}=P\{X\ge -z\}=e^{-(-z)}=e^{z}\)（用尾概率公式，\(-z>0\)），而 \(P\{X\le z\}=0\)。代入：</p>
<div class="display-math">\[F_Z(z)=p\,e^{z},\qquad z<0.\]</div>
<p>\(z\ge0\) 时：\(-X<0\le z\) 恒成立，所以 \(P\{-X\le z\}=1\)；\(P\{X\le z\}=1-e^{-z}\)。代入：</p>
<div class="display-math">\[F_Z(z)=p\cdot1+(1-p)(1-e^{-z})=1-(1-p)e^{-z},\qquad z\ge0.\]</div>
<p>两段分别求导：</p>
<div class="display-math">\[f_Z(z)=\begin{cases}p\,e^{z},&z<0,\\ (1-p)\,e^{-z},&z\ge0.\end{cases}\]</div>
<p>归一化自查：\(\int_{-\infty}^0 pe^z\,dz+\int_0^\infty(1-p)e^{-z}\,dz=p+(1-p)=1\)。</p>
<p><b>机制层：</b>\(Z\) 的密度是两条指数曲线在 0 点拼接，左支权重 \(p\)、右支权重 \(1-p\)。下图画的就是这条“左边一条、右边一条”的密度形状（\(p\) 未知时画成一般形状）。</p>
<figure class="figure"><svg viewBox="0 0 620 240" font-family="system-ui,'Microsoft YaHei','PingFang SC',sans-serif" role="img" aria-label="Z的密度：负半轴上是p乘e的z次方，正半轴上是(1-p)乘e的负z次方">
<text x="310" y="22" text-anchor="middle" font-size="13" fill="#103452" font-weight="bold">Z=XY 的密度：两支指数曲线在 0 处拼接</text>
<line x1="60" y1="120" x2="580" y2="120" stroke="#5b6d7e" stroke-width="1.5"/>
<line x1="320" y1="200" x2="320" y2="30" stroke="#5b6d7e" stroke-width="1.2" stroke-dasharray="5 4"/>
<text x="326" y="196" font-size="12" fill="#5b6d7e">z=0</text>
<text x="70" y="112" font-size="11" fill="#5b6d7e">z→−∞</text>
<text x="545" y="112" font-size="11" fill="#5b6d7e">z→+∞</text>
<path d="M60,118 C140,117 220,104 268,78 C296,62 314,50 320,46" fill="none" stroke="#2f5f9e" stroke-width="2.2"/>
<path d="M320,66 C350,88 400,108 450,115 C500,118 545,119 580,119" fill="none" stroke="#b45309" stroke-width="2.2"/>
<circle cx="320" cy="46" r="3.5" fill="#2f5f9e"/><circle cx="320" cy="66" r="3.5" fill="#b45309"/>
<text x="240" y="40" font-size="12" fill="#2f5f9e" text-anchor="middle">左支：f_Z=pe^z（z&lt;0，高度 p）</text>
<text x="440" y="88" font-size="12" fill="#b45309" text-anchor="middle">右支：f_Z=(1−p)e^{−z}（z≥0，高度 1−p）</text>
<text x="310" y="228" text-anchor="middle" font-size="12" fill="#5b6d7e">Y=−1 贡献左支（概率 p），Y=1 贡献右支（概率 1−p）</text>
</svg><figcaption>这张图回答“\(Z\) 的密度长什么样”：负半轴是 \(pe^z\)、正半轴是 \((1-p)e^{-z}\)，两支在 \(z=0\) 处可能不等高——等高（都是 \(\frac12\) 权重）正是第（Ⅱ）问 \(p=\frac12\) 的几何含义。</figcaption></figure>
<p>（Ⅱ）协方差定义是 \(\operatorname{Cov}(X,Z)=E(XZ)-E(X)E(Z)\)。先化简：\(XZ=X\cdot XY=X^2Y\)，且 \(Z=XY\)。利用 \(X\perp Y\)（独立则期望可拆开乘）：</p>
<div class="display-math">\[\begin{aligned}\operatorname{Cov}(X,Z)&=E(X^2Y)-E(X)\,E(XY)\\&=E(X^2)E(Y)-E(X)\cdot E(X)\,E(Y)\\&=\bigl[E(X^2)-(E X)^2\bigr]E(Y)=D(X)\,E(Y).\end{aligned}\]</div>
<p>代入 \(D(X)=1\)、\(E(Y)=(-1)p+1\cdot(1-p)=1-2p\)：</p>
<div class="display-math">\[\operatorname{Cov}(X,Z)=1\cdot(1-2p)=1-2p.\]</div>
<p>不相关要求协方差为 0，解 \(1-2p=0\) 得 \(p=\dfrac12\)。此时 \(E(Y)=0\)，\(Z\) 的密度左右对称。</p>
<p>（Ⅲ）判独立要用定义：找一对事件检验 \(P(A_1A_2)\stackrel{?}{=}P(A_1)P(A_2)\)。取 \(A_1=\{X\le1\}\) 和 \(A_2=\{Z\le-1\}\)。</p>
<p>\(A_2\) 翻译：\(Z=XY\le-1\)，因为 \(X>0\)，必须 \(Y=-1\) 且 \(-X\le-1\) 即 \(X\ge1\)，所以 \(A_2=\{Y=-1,\ X\ge1\}\)。于是交集里 \(X\) 要同时 \(\le1\) 和 \(\ge1\)：</p>
<div class="display-math">\[P(A_1A_2)=P\{X\le1,\ X\ge1,\ Y=-1\}=P\{X=1\}\cdot p=0,\]</div>
<p>因为 \(X\) 是连续型，\(P(X=1)=0\)。但两边缘概率都为正：</p>
<div class="display-math">\[P(A_1)=1-e^{-1}>0,\qquad P(A_2)=p\,P\{X\ge1\}=p\,e^{-1}>0\quad(0<p<1).\]</div>
<p>乘积 \(P(A_1)P(A_2)>0=P(A_1A_2)\)，乘积公式破功——\(X\) 与 \(Z\) <b>不相互独立</b>（对任意 \(p\in(0,1)\) 都成立，当然包括 \(p=\frac12\)）。</p>
<p><b>解后反思：</b>这题是“不相关 \(\not\Rightarrow\) 独立”的标准反例。机制很直白：\(Z\le-1\) 藏着 \(Y=-1\) 这个离散信息，而 \(X\le1\) 是连续事件——知道 \(Z\) 很负，反过来能锁定 \(Y=-1\)，两个变量互相“打听”对方的消息，这就是不独立的样子。第（Ⅱ）问的技巧是把协方差一路化简成 \(D(X)E(Y)\)，省掉了对 \(Z\) 单独求矩。</p>
<p><b>易错边界：</b>① \(z<0\) 时 \(P\{-X\le z\}\) 要写成 \(P\{X\ge -z\}=e^{z}\)，不是 \(P\{X\le -z\}\)——负号方向是本题第一坑；② 第（Ⅲ）问即使 \(p=\frac12\)（不相关）也不独立，“不相关”和“独立”是两回事；③ \(P(X=1)=0\) 这种“单点概率为零”是连续型的特权，离散型不能这么用。</p></div></div>'''

CARD_2022 = r'''<div class="exam-card" id="q-2022-10"><span class="tag">2022 数三 · 选择第 10 题 · 完整真题 · 手册·主题一 Part B·联合分布表</span>
<div class="exam-q"><p class="exam-meta"><b>考点：</b>二维联合分布表 · 边缘分布 · 事件独立性 · 协方差　<b>方法：</b>事件翻译成格子 → 独立性列方程解 \(b\) → 归一化解 \(a\) → 逐格算 \(E(XY)\)</p>
<p><b>题目：</b>设二维随机变量 \((X,Y)\) 的概率分布为</p>
<table class="exam-table"><thead><tr><th></th><th>\(Y=0\)</th><th>\(Y=1\)</th><th>\(Y=2\)</th></tr></thead><tbody>
<tr><td style="font-weight:700">\(X=-1\)</td><td>0.1</td><td>0.1</td><td>\(b\)</td></tr>
<tr><td style="font-weight:700">\(X=1\)</td><td>\(a\)</td><td>0.1</td><td>0.1</td></tr>
</tbody></table>
<p>若事件 \(\{\max\{X,Y\}=2\}\) 与事件 \(\{\min\{X,Y\}=1\}\) 相互独立，则 \(\mathrm{Cov}(X,Y)=\)（　）</p>
<p>A. \(-0.6\)　B. \(-0.36\)　C. \(0\)　D. \(0.48\)</p>
<p class="small-note">先看懂表：行标题是 \(X\) 的取值（\(-1,1\)），列标题是 \(Y\) 的取值（\(0,1,2\)），每个格子里的数就是联合概率 \(P\{X=x,Y=y\}\)。把同一行的格子加起来得到 \(X\) 的边缘分布（不管 \(Y\) 取什么），同一列加起来得到 \(Y\) 的边缘分布。</p></div>
<div class="exam-a">
<p><b>思路：</b>独立性 \(P(AB)=P(A)P(B)\) 是本题唯一的方程来源。关键是把两个事件翻译成表格里的格子：\(\max=2\) 因为 \(X\) 只能取 \(-1,1\)，只可能是 \(Y=2\) 那一整列；\(\min=1\) 要求 \(X=1\) 且 \(Y\ge1\)，是右下两格。交集恰好是 \((X,Y)=(1,2)\) 那一格。先用独立性解出 \(b\)，再用“所有格子概率和为 1”解出 \(a\)，最后逐格算协方差。</p>
<p><b>完整解答：</b>记 \(A=\{\max\{X,Y\}=2\}\)，\(B=\{\min\{X,Y\}=1\}\)。</p>
<p><b>第 1 步：三个概率各翻译成格子。</b>\(A\)：\(X\in\{-1,1\}\) 都不可能等于 2，所以 \(\max=2\) 当且仅当 \(Y=2\)（\(X\) 取什么都行），\(P(A)=P\{Y=2\}=b+0.1\)（第 3 列两格之和）。\(B\)：\(\min=1\) 要求两数都 \(\ge1\) 且至少一个等于 1；\(X=-1\) 时 \(\min=-1\)，所以必须 \(X=1\)，再要求 \(Y\ge1\)：\(Y=1\) 或 \(Y=2\) 都满足，\(P(B)=0.1+0.1=0.2\)。交集 \(A\cap B=\{X=1,Y=2\}\)（这一格 \(\max=2\)、\(\min=1\) 同时成立），\(P(AB)=0.1\)。</p>
<p><b>第 2 步：独立性列方程。</b>\(P(AB)=P(A)P(B)\)：</p>
<div class="display-math">\[0.1=(b+0.1)\times0.2\quad\Rightarrow\quad b+0.1=0.5\quad\Rightarrow\quad b=0.4.\]</div>
<p><b>第 3 步：归一化解 \(a\)。</b>六个格子概率之和必须是 1：</p>
<div class="display-math">\[(0.1+0.1+0.4)+(a+0.1+0.1)=1\quad\Rightarrow\quad 0.8+a=1\quad\Rightarrow\quad a=0.2.\]</div>
<p><b>第 4 步：边缘分布 → 期望。</b>行和（\(X\) 的边缘）：\(P(X=-1)=0.6\)，\(P(X=1)=0.4\)；列和（\(Y\) 的边缘）：\(P(Y=0)=0.3\)，\(P(Y=1)=0.2\)，\(P(Y=2)=0.5\)。公式→代入→结果：</p>
<div class="display-math">\[E(X)=(-1)\times0.6+1\times0.4=-0.2,\qquad E(Y)=0\times0.3+1\times0.2+2\times0.5=1.2.\]</div>
<p>\(E(XY)\) 逐格累加（每格贡献 \(x\cdot y\cdot p_{ij}\)，\(x=0\) 或 \(y=0\) 的格子贡献为 0）：</p>
<div class="display-math">\[\begin{aligned}E(XY)&=(-1)(1)(0.1)+(-1)(2)(0.4)+(1)(1)(0.1)+(1)(2)(0.1)\\&=-0.1-0.8+0.1+0.2=-0.6.\end{aligned}\]</div>
<p>协方差公式 \(\operatorname{Cov}(X,Y)=E(XY)-E(X)E(Y)\)，代入：</p>
<div class="display-math">\[\operatorname{Cov}(X,Y)=-0.6-(-0.2)\times1.2=-0.6+0.24=-0.36.\]</div>
<p>选 <b>B</b>。</p>
<p><b>解后反思：</b>这题的分工很清楚：独立性只负责把 \(b\) 钉死，归一化负责把 \(a\) 钉死，剩下的全是体力活——边缘分布求期望、逐格求 \(E(XY)\)。容易丢分的地方是 \(P(A)\)：\(\{\max=2\}\) 是 \(Y=2\) 的整列 \(b+0.1=0.5\)，不是只有 \((1,2)\) 那一格 0.1。</p>
<p><b>易错边界：</b>① \(\{\min=1\}\) 含 \((1,1)\) 和 \((1,2)\) 两格，漏掉 \((1,1)\) 会把 \(P(B)\) 算成 0.1；② \(E(XY)\) 里 \((-1,2)\) 那格贡献 \((-1)\times2\times0.4=-0.8\)，符号和系数都容易错；③ 求出 \(b,a\) 后先别急着算协方差，检查一遍六格之和是否等于 1。</p></div></div>'''

CARD_2024 = r'''<div class="exam-card" id="q-2024-10"><span class="tag">2024 数三 · 选择第 10 题 · 完整真题 · 手册·主题一 Part B·函数分布</span>
<div class="exam-q"><p class="exam-meta"><b>考点：</b>指数分布 · 无记忆性 · 二维函数分布（绝对值差）　<b>方法：</b>无记忆性给直觉 → 分布函数验证（对称性减半 + 累次积分）</p>
<p><b>题目：</b>设随机变量 \(X,Y\) 相互独立，且均服从参数为 \(\lambda\) 的指数分布，令 \(Z=|X-Y|\)，则下列随机变量与 \(Z\) 同分布的是（　）</p>
<p>A. \(X+Y\)　B. \(\dfrac{X+Y}{2}\)　C. \(2X\)　D. \(X\)</p></div>
<div class="exam-a">
<p><b>思路：</b>先押答案再验证。把 \(X,Y\) 想成两台各自到点就响的闹钟，\(|X-Y|\) 是“晚响的那台比早响的那台多等的时间”。指数分布有<b>无记忆性</b>：不管已经等了多久，剩下还要等的时间分布还是原来那个 \(E(\lambda)\)。早响时刻一到，晚响那台的剩余等待时间仍是 \(E(\lambda)\)——所以直觉上 \(|X-Y|\) 就该和 \(X\) 同分布，选 D。下面用分布函数把这个直觉验算一遍。</p>
<p><b>无记忆性是什么：</b>指数分布满足 \(P(X&gt;t+s\mid X&gt;t)=P(X&gt;s)=e^{-\lambda s}\)——“已经等了 \(t\)”这条信息不改变“还要再等 \(s\)”的概率。它是“剩余寿命分布与已活多久无关”的数学说法。</p>
<p><b>完整解答（分布函数验证）：</b>\(X,Y\) 独立同分布 \(E(\lambda)\)，联合密度 \(f(x,y)=\lambda^2e^{-\lambda(x+y)}\ (x&gt;0,y&gt;0)\)。\(Z=|X-Y|\ge0\)，所以 \(z&lt;0\) 时 \(F_Z(z)=0\)。当 \(z\ge0\) 时：</p>
<div class="display-math">\[F_Z(z)=P\{|X-Y|\le z\}=P\{-z\le X-Y\le z\}.\]</div>
<p>因为 \(X,Y\) 同分布，\(X-Y\) 的分布关于 0 对称（交换 \(X,Y\) 得 \(Y-X=-(X-Y)\) 同分布），所以</p>
<div class="display-math">\[P\{-z\le X-Y\le z\}=2P\{0\le X-Y\le z\}.\]</div>
<p>把概率写成二重积分，先固定 \(y\)，让 \(x\) 从 \(y\) 跑到 \(y+z\)（条件 \(0\le x-y\le z\) 正好给出这个区间）：</p>
<div class="display-math">\[P\{0\le X-Y\le z\}=\int_0^{+\infty}\lambda e^{-\lambda y}\,dy\int_y^{y+z}\lambda e^{-\lambda x}\,dx.\]</div>
<p>内层积分公式→代入→结果：\(\int_y^{y+z}\lambda e^{-\lambda x}dx=\bigl[-e^{-\lambda x}\bigr]_y^{y+z}=e^{-\lambda y}-e^{-\lambda(y+z)}=e^{-\lambda y}(1-e^{-\lambda z})\)。代回外层：</p>
<div class="display-math">\[\begin{aligned}P\{0\le X-Y\le z\}&=\int_0^{+\infty}\lambda e^{-\lambda y}\cdot e^{-\lambda y}(1-e^{-\lambda z})\,dy\\&=(1-e^{-\lambda z})\int_0^{+\infty}\lambda e^{-2\lambda y}\,dy\\&=(1-e^{-\lambda z})\cdot\frac12.\end{aligned}\]</div>
<p>（最后一步：\(\int_0^\infty\lambda e^{-2\lambda y}dy=\bigl[-\frac12e^{-2\lambda y}\bigr]_0^\infty=\frac12\)。）所以</p>
<div class="display-math">\[F_Z(z)=2\cdot\frac12(1-e^{-\lambda z})=1-e^{-\lambda z},\qquad z\ge0,\]</div>
<p>这正是参数 \(\lambda\) 的指数分布的分布函数——\(Z\sim E(\lambda)\)，与 \(X\) 同分布。选 <b>D</b>。</p>
<p><b>排除其他选项：</b>\(X+Y\) 是两个指数变量之和，密度是 \(\lambda^2te^{-\lambda t}\)（在 0 处等于 0、均值 \(2/\lambda\)），不是指数分布；\(\frac{X+Y}{2}\) 同样不是；\(2X\sim E(\lambda/2)\)，均值 \(2/\lambda\)。只有 \(X\) 自己保持 \(E(\lambda)\)。</p>
<p><b>解后反思：</b>这题值得记住的不是答案，是机制：指数分布的“剩余等待时间分布不变”让“两台闹钟的时间差”恰好还是指数分布。验证时对称性把积分区域减半，是本题省力的关键一步。</p>
<p><b>易错边界：</b>① \(|X-Y|\) 是“差的绝对值”，不是“和的绝对值”——别把被积函数写成 \(e^{-\lambda(x+y)}\) 以外的东西；② 对称性 \(P(-z\le X-Y\le z)=2P(0\le X-Y\le z)\) 只在 \(X,Y\) 同分布时成立；③ \(z&lt;0\) 时 \(F_Z(z)=0\)，不能对一切 \(z\) 套 \(1-e^{-\lambda z}\)。</p></div></div>'''

CARD_2026 = r'''<div class="exam-card" id="q-2026-8"><span class="tag">2026 数三 · 选择第 8 题 · 完整真题 · 手册·主题一 Part B·区域概率</span>
<div class="exam-q"><p class="exam-meta"><b>考点：</b>联合密度 · 区域概率（双曲线边界）· 分布函数复用　<b>方法：</b>条件化 → 内层用边缘分布函数 \(F(1/x)\) → 外层积出 \((1+x)^{-3}\)</p>
<p><b>题目：</b>设随机变量 \(X\) 和 \(Y\) 独立同分布，\(X\) 的概率密度为 \(f(x)=\begin{cases}\dfrac{1}{(1+x)^{2}},&x\gt0,\\0,&x\le0,\end{cases}\) 则 \(P\{XY\le1\}=\)（　）</p>
<p>A. \(\dfrac34\)　B. \(\dfrac12\)　C. \(\dfrac13\)　D. \(\dfrac16\)</p></div>
<div class="exam-a">
<p><b>思路：</b>独立同分布意味着联合密度就是两个一元密度相乘：\(f(x,y)=\dfrac{1}{(1+x)^2(1+y)^2}\ (x&gt;0,y&gt;0)\)。事件 \(XY\le1\) 在第一象限是双曲线 \(y=\dfrac1x\) 下方的无界区域。最顺的算法是“先固定 \(X=x\)，问 \(Y\) 要满足什么”——这时内层概率直接就是 \(Y\) 的分布函数在 \(1/x\) 处的值，外层只剩一个一元积分。</p>
<p><b>完整解答：</b>先备工具：\(X\) 的分布函数（公式 \(F(t)=\int_0^t f(x)\,dx\)，代入密度）：</p>
<div class="display-math">\[F_X(t)=\int_0^t\frac{dx}{(1+x)^2}=\Bigl[-\frac{1}{1+x}\Bigr]_0^t=1-\frac{1}{1+t}=\frac{t}{1+t},\qquad t&gt;0.\]</div>
<p>（自查密度归一：\(F_X(+\infty)=1\)，合法。）</p>
<p>条件化：固定 \(X=x\)，事件 \(XY\le1\) 因为 \(x&gt;0\)，两边除以 \(x\) 不等号方向不变，等价于 \(Y\le\dfrac1x\)。所以</p>
<div class="display-math">\[P\{XY\le1\}=\int_0^{+\infty}f_X(x)\,P\{Y\le\tfrac1x\}\,dx=\int_0^{+\infty}\frac{1}{(1+x)^2}\,F_Y\!\left(\tfrac1x\right)dx.\]</div>
<p>同分布故 \(F_Y=F_X\)，代入 \(F_X(t)=\dfrac{t}{1+t}\)（取 \(t=\dfrac1x\)）：</p>
<div class="display-math">\[F_X\!\left(\tfrac1x\right)=\frac{1/x}{1+1/x}=\frac{1}{x+1}.\]</div>
<p>于是被积函数凑成一个干净的幂函数：</p>
<div class="display-math">\[P\{XY\le1\}=\int_0^{+\infty}\frac{1}{(1+x)^2}\cdot\frac{1}{x+1}\,dx=\int_0^{+\infty}\frac{dx}{(1+x)^3}.\]</div>
<p>外层积分公式→代入→结果：</p>
<div class="display-math">\[\int_0^{+\infty}(1+x)^{-3}dx=\Bigl[-\frac{1}{2(1+x)^2}\Bigr]_0^{+\infty}=0-\Bigl(-\frac12\Bigr)=\frac12.\]</div>
<p>选 <b>B</b>。</p>
<p><b>机制层：</b>这题的概率一半来自“运气”——换个角度看，\(F_X(t)=\dfrac{t}{1+t}\) 意味着 \(P(X\le t)=\dfrac{t}{1+t}\)，而条件化之后内层给出的恰好是 \(\dfrac{1}{1+x}\)，和外层密度 \(\dfrac{1}{(1+x)^2}\) 相乘正好凑成 \((1+x)^{-3}\)，积分天然可算。这种“内层用分布函数、外层用密度”的结构是连续×连续函数分布题的通用打法。</p>
<figure class="figure"><svg viewBox="0 0 560 300" font-family="system-ui,'Microsoft YaHei','PingFang SC',sans-serif" role="img" aria-label="第一象限中双曲线y等于1/x下方的阴影区域即XY小于等于1">
<text x="280" y="24" text-anchor="middle" font-size="13" fill="#103452" font-weight="bold">{XY≤1} = 双曲线 y=1/x 下方的无界区域</text>
<line x1="60" y1="260" x2="530" y2="260" stroke="#5b6d7e" stroke-width="1.5"/>
<line x1="60" y1="260" x2="60" y2="30" stroke="#5b6d7e" stroke-width="1.5"/>
<text x="524" y="278" font-size="12" fill="#5b6d7e">x</text>
<text x="48" y="38" font-size="12" fill="#5b6d7e">y</text>
<path d="M60,260 L60,40 L530,260 Z" fill="none"/>
<path d="M110,210 C140,190 170,172 200,160 C250,140 320,128 420,121 C460,119 500,118 525,117" fill="none" stroke="#2f5f9e" stroke-width="2.2"/>
<path d="M60,260 L110,210 C140,190 170,172 200,160 C250,140 320,128 420,121 C460,119 500,118 525,117 L525,260 Z" fill="#dbe9f2" fill-opacity="0.6"/>
<line x1="200" y1="160" x2="200" y2="260" stroke="#92400e" stroke-width="1.2" stroke-dasharray="5 4"/>
<circle cx="200" cy="160" r="3" fill="#92400e"/>
<text x="196" y="276" font-size="11" fill="#92400e" text-anchor="middle">x=2</text>
<text x="290" y="200" font-size="12" fill="#1d4e79">阴影：y 从 0 到 1/x</text>
<text x="330" y="140" font-size="12" fill="#2f5f9e">y=1/x（即 xy=1）</text>
<text x="330" y="250" font-size="11" fill="#5b6d7e">区域向右无限延伸，但概率有限（=1/2）</text>
</svg><figcaption>这张图回答“积分区域在哪”：\(XY\le1\) 在第一象限是双曲线 \(y=\frac1x\) 下方的区域，向右无限延伸；固定 \(x\) 时 \(y\) 从 0 积到 \(\frac1x\)，这正是内层积分 \(P(Y\le\frac1x)\) 的几何意义。</figcaption></figure>
<p><b>解后反思：</b>看到“乘积不超过常数”先翻译成双曲线区域，再按“固定一个、另一个被夹出上限”的套路写累次积分。这里上限 \(\frac1x\) 喂给分布函数 \(F\) 后恰好化简，是题目设计的“顺手”——考场上要敢于把内层概率直接写成 \(F(\frac1x)\)，而不是硬展开二重积分。</p>
<p><b>易错边界：</b>① 区域是无界的（\(x&gt;1\) 时 \(\frac1x&lt;1\) 仍有一条细长尾巴），别误当成 \(0\le x\le1\) 的有限方块；② \(XY\le1\) 的边界是双曲线不是直线 \(x+y=1\)，上限是 \(\frac1x\) 不是 \(1-x\)；③ 内层积分别忘了乘外层密度 \(f_X(x)\)，只积 \(F_Y(1/x)\) 会漏一层。</p></div></div>'''

# ---------- 组装 ----------
parts = []

HEAD = '''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>概率论满分手册 · 习题册</title>
<link rel="stylesheet" href="vendor/katex/katex.min.css">
<script defer src="vendor/katex/katex.min.js"></script>
<script defer src="vendor/katex/auto-render.min.js"></script>
<link rel="stylesheet" href="assets/css/book.css">
<style>
body{font-size:15.5px;line-height:1.8}
.book{max-width:1100px;padding:44px 64px 90px}
.exam-q{background:var(--soft);border:1px solid var(--line);border-left:4px solid #4a6fa5;border-radius:0 8px 8px 0;padding:12px 18px;margin:12px 0 0}
.exam-q p{margin:6px 0}
.exam-a{padding:8px 4px 0}
.exam-a p{margin:9px 0}
.exam-a ul{margin:8px 0;padding-left:24px}
.exam-meta{font-size:13.5px;color:var(--muted);margin:2px 0 8px}
.exam-meta b{color:#4a6fa5}
.exam-table{font-size:14px;max-width:460px;margin:14px auto}
.exam-table td{text-align:center}
.small-note{font-size:13.5px;color:var(--muted)}
figure.figure svg{max-width:760px}
.back-link{display:inline-block;margin:6px 0 10px;font-weight:700}
</style></head><body><main class="book">
<header>
<p class="eyebrow">PROBABILITY &amp; STATISTICS · EXERCISE BOOK</p>
<h1>概率论满分手册 · 习题册</h1>
<p class="lead">本册与《概率论满分手册》配套使用：每道题的标签标注真题出处（年份 · 题号 · 题型）与对应手册章节，卡内「考点 / 方法」告诉你回手册哪一节找机制讲解；「思路 → 完整解答 → 解后反思 → 易错边界」按做题顺序排。只做电脑端阅读。</p>
<p><a class="back-link" href="概率论满分手册-手机版.html">← 返回《概率论满分手册》手机版</a></p>
</header>
<h2 id="ex-rv">一维随机变量</h2>
<p class="small-note">本章对应手册主题一 Part A（一维分布）、主题二（数字特征）、主题三（极限定理·泊松近似）。</p>
'''

MID = '''
<h2 id="ex-joint">多维随机变量（二维）</h2>
<p class="small-note">本章对应手册主题一 Part B（多维随机变量：联合 / 边缘 / 条件 / 独立 / 函数分布）。</p>
'''

TAIL = '''
</main><script>window.addEventListener('load',()=>{if(window.renderMathInElement)renderMathInElement(document.body,{delimiters:[{left:'\\\\(',right:'\\\\)',display:false},{left:'\\\\[',right:'\\\\]',display:true}],throwOnError:false,ignoredTags:['script','noscript','style','textarea','pre','code','option','button'],strict:false});});</script></body></html>'''

# 一维章（按年份排序）
rv_cards = []
rv_cards.append(CARD_2018)                                   # 2018 选择7
rv_cards.append(CARD_2019)                                   # 2019 填空14
rv_cards.append(stick(rv[4], 'q-2020-14', '主题一·一维分布 + 主题二·期望'))  # 2020 填空14
rv_cards.append(add_answer(stick(rv[5], 'q-2023-8', '主题一·常见分布 + 主题二·期望'), 'C（\\(E(|X-EX|)=\\frac{2}{e}\\)）'))
rv_cards.append(stick(rv[0], 'q-2023-22', '主题一·分布函数与函数的分布'))
rv_cards.append(add_answer(stick(rv[6], 'q-2024-8', '主题一·密度 + 主题二·中心矩'), 'B（\\(E(X-EX)^3=0\\)）'))
rv_cards.append(CARD_2025)                                   # 2025 选择9

# 多维章（按年份排序：2016迁移, 2017新, 2019新, 2020迁移, 2022新, 2024新, 2026新）
jt_cards = []
jt_cards.append(stick(jt[0], 'q-2016-22', '主题一 Part B·多维'))
jt_cards.append(CARD_2017)
jt_cards.append(CARD_2019J)
# 2020 解答22：迁移 + 考点/方法标签前移归一
c2020 = jt[1]
c2020 = c2020.replace('<div class="exam-card exam-stick">', '<div class="exam-card" id="q-2020-22">', 1)
c2020 = c2020.replace('</span>', ' · 手册·主题一 Part B + 主题二·相关系数</span>', 1)
c2020 = re.sub(r'<p><b>考点标签：</b>.*?</p>', '', c2020, count=1)
c2020 = re.sub(r'<p><b>方法标签：</b>.*?</p>', '', c2020, count=1)
meta2020 = '<p class="exam-meta"><b>考点：</b>二维联合分布（0-1 变量分布律）· 区域概率 · 协方差与相关系数　<b>方法：</b>几何概型化（概率=面积比）→ 半圆被两直线分三扇形读分布律 → 相关系数标准化</p>'
assert '<div class="exam-q">' in c2020
c2020 = c2020.replace('<div class="exam-q">', '<div class="exam-q">\n' + meta2020, 1)
jt_cards.append(c2020)
jt_cards.append(CARD_2022)
jt_cards.append(CARD_2024)
jt_cards.append(CARD_2026)

doc = HEAD + '\n'.join(rv_cards) + MID + '\n'.join(jt_cards) + TAIL

# ---- 自检 ----
assert doc.count('<div class="exam-card"') == 14, doc.count('<div class="exam-card"')
assert doc.count('</div>') >= doc.count('<div')
for qid in ['q-2018-7','q-2019-14','q-2020-14','q-2023-8','q-2023-22','q-2024-8','q-2025-9',
            'q-2016-22','q-2017-22','q-2019-22','q-2020-22','q-2022-10','q-2024-10','q-2026-8']:
    assert 'id="%s"' % qid in doc, qid
assert 'exam-stick' not in doc
assert '<h2 id="ex-rv">一维随机变量</h2>' in doc
assert '<h2 id="ex-joint">多维随机变量（二维）</h2>' in doc
open(OUT, 'w', encoding='utf-8').write(doc)
print('written:', OUT)
print('bytes:', len(doc.encode('utf-8')))
print('cards:', doc.count('class="exam-card"'))
