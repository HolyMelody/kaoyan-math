# -*- coding: utf-8 -*-
# 生成 _wb_add1.html：ex-moment +3 题，ex-limit +3 题
import io, sys, math
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

OUT = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\_wb_add1.html"

# ---------- SVG 1：q-2001-4 切比雪夫数轴示意 ----------
def svg_chebyshev():
    # 示意密度曲线：y = 150 - 105*exp(-((x-320)/105)^2)，基线 y=150
    W, H = 640, 200
    parts = []
    parts.append(f'<svg viewBox="0 0 {W} {H}" font-family="system-ui,\'Microsoft YaHei\',\'PingFang SC\',sans-serif" role="img" aria-label="Z的密度曲线示意，两条尾巴在绝对值大于6处被切出，尾巴概率和有上界1/12">')
    # 尾部阴影（两段）
    # 左尾：x 40..80 曲线下方面积
    left = []
    for i in range(0, 41):
        x = 40 + i
        y = 150 - 105*math.exp(-((x-320)/105)**2)
        left.append(f'{x},{y:.1f}')
    left_path = 'M40,150 L' + ' L'.join(left) + ' L80,150 Z'
    # 右尾：x 560..600
    right = []
    for i in range(0, 41):
        x = 560 + i
        y = 150 - 105*math.exp(-((x-320)/105)**2)
        right.append(f'{x},{y:.1f}')
    right_path = 'M560,150 L' + ' L'.join(right) + ' L600,150 Z'
    parts.append(f'<path d="{left_path}" fill="#f6c9c9" fill-opacity="0.8"/>')
    parts.append(f'<path d="{right_path}" fill="#f6c9c9" fill-opacity="0.8"/>')
    # 密度曲线
    pts = []
    for i in range(0, 561, 4):
        x = 40 + i
        y = 150 - 105*math.exp(-((x-320)/105)**2)
        pts.append(f'{x},{y:.1f}')
    parts.append(f'<path d="M' + ' L'.join(pts) + '" fill="none" stroke="#4a6fa5" stroke-width="2"/>')
    # 基线
    parts.append('<line x1="40" y1="150" x2="600" y2="150" stroke="#5b6d7e" stroke-width="1.5"/>')
    # 竖直虚线 x=80(-6) 与 x=560(6)
    for x, lab in [(80,'-6'),(560,'6')]:
        parts.append(f'<line x1="{x}" y1="45" x2="{x}" y2="150" stroke="#92400e" stroke-width="1.2" stroke-dasharray="5 4"/>')
        parts.append(f'<text x="{x}" y="172" font-size="13" fill="#7a4a12" text-anchor="middle">{lab}</text>')
    # 均值 0 标记
    parts.append('<line x1="320" y1="60" x2="320" y2="150" stroke="#0b7d78" stroke-width="1.2" stroke-dasharray="3 3"/>')
    parts.append('<text x="320" y="172" font-size="13" fill="#0b7d78" text-anchor="middle">0（均值）</text>')
    # 标注
    parts.append('<text x="60" y="60" font-size="13" fill="#7a4a12" text-anchor="middle">这两条尾巴</text>')
    parts.append('<text x="60" y="78" font-size="12" fill="#7a4a12" text-anchor="middle">概率和 ≤ 1/12</text>')
    parts.append('<text x="580" y="60" font-size="13" fill="#7a4a12" text-anchor="middle">这两条尾巴</text>')
    parts.append('<text x="580" y="78" font-size="12" fill="#7a4a12" text-anchor="middle">概率和 ≤ 1/12</text>')
    parts.append('<text x="320" y="30" font-size="12" fill="#5b6675" text-anchor="middle">Z = X+Y 的分布（形状未知，示意）——切比雪夫只管尾巴，不管中间长什么样</text>')
    parts.append('<text x="60" y="140" font-size="11" fill="#5b6675">|Z−EZ| ≥ ε=6 的部分</text>')
    parts.append('</svg>')
    return ''.join(parts)

# ---------- SVG 2：q-1988-22 二项分布柱 vs 正态曲线 ----------
def svg_binom_normal():
    # x: k -> 50 + k*13 ; y: prob -> 280 - v*1900 ; k 0..45
    def X(k): return 50 + k*13
    def Y(v): return 280 - v*1900
    parts = []
    parts.append('<svg viewBox="0 0 660 340" font-family="system-ui,\'Microsoft YaHei\',\'PingFang SC\',sans-serif" role="img" aria-label="二项分布B(100,0.2)的柱形概率与正态近似曲线，14到30之间阴影区域概率约0.927">')
    # 阴影区域：正态曲线下 14<=k<=30
    shade = []
    k = 14.0
    shade.append(f'{X(14):.1f},{Y(0):.1f}')
    while k <= 30.0001:
        pdf = math.exp(-((k-20)**2)/(2*16)) / (4*math.sqrt(2*math.pi))
        shade.append(f'{X(k):.1f},{Y(pdf):.1f}')
        k += 0.25
    shade.append(f'{X(30):.1f},{Y(0):.1f}')
    parts.append('<path d="M' + ' L'.join(shade) + ' Z" fill="#f6d9b8" fill-opacity="0.85"/>')
    # 二项柱 k=4..36
    for k in range(4, 37):
        pmf = math.comb(100, k) * (0.2**k) * (0.8**(100-k))
        h = pmf * 1900
        x = X(k) - 4.5
        parts.append(f'<rect x="{x:.1f}" y="{280-h:.1f}" width="9" height="{h:.1f}" fill="#b8c9dd" stroke="#4a6fa5" stroke-width="0.6"/>')
    # 正态曲线
    pts = []
    k = 0.0
    while k <= 45.0001:
        pdf = math.exp(-((k-20)**2)/(2*16)) / (4*math.sqrt(2*math.pi))
        pts.append(f'{X(k):.1f},{Y(pdf):.1f}')
        k += 0.5
    parts.append('<path d="M' + ' L'.join(pts) + '" fill="none" stroke="#c1121f" stroke-width="2"/>')
    # 基线与坐标轴
    parts.append('<line x1="40" y1="280" x2="640" y2="280" stroke="#5b6d7e" stroke-width="1.5"/>')
    parts.append('<line x1="50" y1="30" x2="50" y2="280" stroke="#5b6d7e" stroke-width="1.5"/>')
    # μ=20 虚线
    parts.append(f'<line x1="{X(20):.1f}" y1="45" x2="{X(20):.1f}" y2="280" stroke="#92400e" stroke-width="1.2" stroke-dasharray="5 4"/>')
    parts.append(f'<text x="{X(20):.1f}" y="300" font-size="13" fill="#7a4a12" text-anchor="middle">20（均值 np）</text>')
    # 14 与 30 刻度
    for k, lab in [(14,'14'),(30,'30')]:
        parts.append(f'<line x1="{X(k):.1f}" y1="272" x2="{X(k):.1f}" y2="280" stroke="#5b6d7e" stroke-width="1"/>')
        parts.append(f'<text x="{X(k):.1f}" y="300" font-size="12" fill="#33475c" text-anchor="middle">{lab}</text>')
    # 阴影标注
    parts.append(f'<text x="{X(22):.1f}" y="120" font-size="14" fill="#7a4a12" text-anchor="middle" font-weight="bold">≈ 0.927</text>')
    parts.append('<text x="%.1f" y="140" font-size="11" fill="#7a4a12" text-anchor="middle">P{14 ≤ X ≤ 30}</text>' % X(22))
    # 图例
    parts.append('<rect x="470" y="42" width="11" height="11" fill="#b8c9dd" stroke="#4a6fa5" stroke-width="0.6"/>')
    parts.append('<text x="486" y="52" font-size="12" fill="#33475c">二项分布 B(100, 0.2) 的柱形概率</text>')
    parts.append('<line x1="470" y1="72" x2="481" y2="72" stroke="#c1121f" stroke-width="2"/>')
    parts.append('<text x="486" y="76" font-size="12" fill="#33475c">正态近似 N(20, 16) 的密度曲线</text>')
    parts.append('<text x="330" y="330" font-size="12" fill="#5b6675" text-anchor="middle">被盗索赔户数 k（横轴每格约 1 户）</text>')
    parts.append('</svg>')
    return ''.join(parts)

svg1 = svg_chebyshev()
svg2 = svg_binom_normal()

CARDS = r'''
<!-- 插入到 id="ex-moment" 章节末尾（即下一个 h2 之前） -->
<div class="exam-card" id="q-2017-14"><span class="tag">2017 数三 · 填空第 14 题 · 完整真题 · 手册·主题二·数字特征</span>
<div class="exam-q">
<p class="exam-meta"><b>考点：</b>离散型随机变量的分布律、数学期望与方差公式 \(D(X)=E(X^2)-[E(X)]^2\)。　<b>方法：</b>归一性 + \(E(X)=0\) 联立解出两个未知概率 → 先定分布再算二阶矩 → 平方内先平方再乘概率。</p>
<p><b>题目：</b>设随机变量 \(X\) 的概率分布为 \(P\{X=-2\}=\dfrac12\)，\(P\{X=1\}=a\)，\(P\{X=3\}=b\)，若 \(E(X)=0\)，则 \(D(X)=\) ______。</p>
</div>
<div class="exam-a">
<p><b>思路：</b>分布里有两个未知概率 \(a,b\)，题目给了两条信息——所有概率之和为 1（归一性）和期望为 0，联立解出 \(a,b\) 后再算方差。顺序不能反：期望方差公式本身只提供一个方程。</p>
<p><b>完整解答：</b>第一步，两个方程定 \(a,b\)。</p>
<p>归一性（概率总和为 1）：</p>
<div class="display-math">\[\frac12+a+b=1\quad\Rightarrow\quad a+b=\frac12.\]</div>
<p>期望为 0：</p>
<div class="display-math">\[E(X)=(-2)\cdot\frac12+1\cdot a+3\cdot b=-1+a+3b=0\quad\Rightarrow\quad a+3b=1.\]</div>
<p>两式相减得 \(2b=\frac12\)，故 \(b=\frac14\)，回代 \(a+b=\frac12\) 得 \(a=\frac14\)。</p>
<p>第二步，算 \(E(X^2)\)。因为 \(E(X)=0\)，有 \(D(X)=E(X^2)-[E(X)]^2=E(X^2)\)，可以少写一步：</p>
<div class="display-math">\[E(X^2)=(-2)^2\cdot\frac12+1^2\cdot\frac14+3^2\cdot\frac14=2+\frac14+\frac94=\frac92.\]</div>
<p>第三步，得结果：</p>
<div class="display-math">\[D(X)=E(X^2)-[E(X)]^2=\frac92-0=\boxed{\frac92}.\]</div>
<p><b>解后反思：</b>这题的套路是"先定分布、再算数字特征"：期望方差公式只给一条约束，必须先用归一性补齐未知概率，分布完全确定后方差才有唯一值。</p>
<p><b>易错边界：</b>① \(X=3\) 那一项必须乘 \(3b\)，不是 \(b\)；② 算 \(E(X^2)\) 时每一项先平方：\(X=-2\) 的贡献是 \((-2)^2\cdot\frac12=2\)，不是 \(-2\cdot\frac12=-1\)；③ 解出 \(a=b=\frac14\) 后别忘了题目问的是 \(D(X)\)，还要再算一步。</p>
<p><b>变式训练：</b>若把条件 \(E(X)=0\) 换成 \(E(X)=1\)，重新求 \(a,b\) 与 \(D(X)\)。提示：归一性不变，期望方程变为 \(-1+a+3b=1\)，即 \(a+3b=2\)。</p>
</div>
</div>

<div class="exam-card" id="q-2019-8"><span class="tag">2019 数三 · 选择第 8 题 · 完整真题 · 手册·主题二·数字特征</span>
<div class="exam-q">
<p class="exam-meta"><b>考点：</b>正态分布的线性组合、独立变量差的期望与方差、标准化与 \(\Phi\) 函数。　<b>方法：</b>先判断 \(X-Y\) 的分布（正态、均值、方差）→ 标准化 → 把概率写成含 \(\sigma\) 的闭式 → 看 \(\mu,\sigma^2\) 各自是否留下。</p>
<p><b>题目：</b>设随机变量 \(X\) 与 \(Y\) 相互独立，且都服从正态分布 \(N(\mu,\sigma^2)\)，则 \(P\{|X-Y|<1\}\)（　）</p>
<p>A. 与 \(\mu\) 无关，而与 \(\sigma^2\) 有关　B. 与 \(\mu\) 有关，而与 \(\sigma^2\) 无关　C. 与 \(\mu,\sigma^2\) 都有关　D. 与 \(\mu,\sigma^2\) 都无关</p>
</div>
<div class="exam-a">
<p><b>思路：</b>\(X-Y\) 仍是正态变量，它的均值和方差只由 \(\mu,\sigma^2\) 决定；把概率标准化后写成显式表达式，\(\mu\) 是否留下来一目了然。本题不需要算出数值，只需要判断参数依赖关系。</p>
<p><b>完整解答：</b>第一步，求 \(X-Y\) 的分布。正态变量的线性组合仍服从正态分布：</p>
<p>期望：</p>
<div class="display-math">\[E(X-Y)=E(X)-E(Y)=\mu-\mu=0.\]</div>
<p>方差（独立 ⟹ \(\operatorname{Cov}(X,Y)=0\)）：</p>
<div class="display-math">\[D(X-Y)=D(X)+D(Y)-2\operatorname{Cov}(X,Y)=\sigma^2+\sigma^2-0=2\sigma^2.\]</div>
<p>所以 \(X-Y\sim N(0,\,2\sigma^2)\)。</p>
<p>第二步，标准化。令 \(Z=\dfrac{X-Y}{\sqrt2\,\sigma}\)，则 \(Z\sim N(0,1)\)，且</p>
<div class="display-math">\[P\{|X-Y|<1\}=P\left\{\left|\frac{X-Y}{\sqrt2\,\sigma}\right|<\frac{1}{\sqrt2\,\sigma}\right\}=P\{|Z|<a\},\qquad a=\frac{1}{\sqrt2\,\sigma}.\]</div>
<p>第三步，把绝对值概率写成 \(\Phi\)。对称区间上 \(\Phi(-a)=1-\Phi(a)\)，故</p>
<div class="display-math">\[P\{|Z|<a\}=\Phi(a)-\Phi(-a)=\Phi(a)-\bigl[1-\Phi(a)\bigr]=2\Phi(a)-1.\]</div>
<p>合起来：</p>
<div class="display-math">\[P\{|X-Y|<1\}=2\,\Phi\!\left(\frac{1}{\sqrt2\,\sigma}\right)-1.\]</div>
<p>式子里只含 \(\sigma\)，不含 \(\mu\)：与 \(\mu\) 无关，与 \(\sigma^2\) 有关。<b>选 A。</b></p>
<p><b>解后反思：</b>本题的考点不是算概率，而是"这个概率是 \(\mu,\sigma^2\) 的什么函数"。均值相消是关键——同分布正态之差天然以 0 为中心，与位置参数彻底无关。</p>
<p><b>易错边界：</b>① \(D(X-Y)\) 不能写成 \(\sigma^2-\sigma^2=0\)（方差没有减法），也不能漏掉系数 2；② 答案含 \(\sigma\) 不等于"与 \(\sigma^2\) 无关"——\(\sigma\) 和 \(\sigma^2\) 是同一参数的两种写法；③ \(P\{|Z|<a\}=2\Phi(a)-1\) 只对标准正态 \(Z\) 成立，必须先标准化。</p>
<p><b>变式训练：</b>若改为 \(X\sim N(\mu_1,\sigma_1^2)\)、\(Y\sim N(\mu_2,\sigma_2^2)\) 相互独立，\(P\{|X-Y|<1\}\) 与哪些参数有关？提示：均值变为 \(\mu_1-\mu_2\)，不一定为 0，此时四个参数都可能留下。</p>
</div>
</div>

<div class="exam-card" id="q-2025-8"><span class="tag">2025 数三 · 选择第 8 题 · 完整真题 · 手册·主题二·数字特征</span>
<div class="exam-q">
<p class="exam-meta"><b>考点：</b>协方差的双线性性质、不相关 ⟺ 协方差为 0、方差的线性组合公式、相关系数。　<b>方法：</b>把"不相关"翻译成 \(\operatorname{Cov}=0\) 的方程 → 解出 \(\operatorname{Cov}(X,Y)\) → 用同一套双线性规则算目标协方差与方差 → 相除得相关系数。</p>
<p><b>题目：</b>设随机变量 \(X\) 服从正态分布 \(N(-1,1)\)，\(Y\) 服从正态分布 \(N(1,2)\)，若 \(X\) 与 \(X+2Y\) 不相关，则 \(X\) 与 \(X-Y\) 的相关系数为（　）</p>
<p>A. \(\frac13\)　B. \(\frac12\)　C. \(\frac23\)　D. \(\frac34\)</p>
</div>
<div class="exam-a">
<p><b>思路：</b>"不相关"就是 \(\operatorname{Cov}(X,X+2Y)=0\)，展开后是关于 \(\operatorname{Cov}(X,Y)\) 的一元一次方程；解出后用同样的展开规则算 \(\operatorname{Cov}(X,X-Y)\) 和 \(D(X-Y)\)。全程不需要联合分布，均值 \(-1,1\) 是干扰信息。</p>
<p><b>完整解答：</b>第一步，读出方差。记号 \(N(\mu,\sigma^2)\) 的第二个参数就是方差：</p>
<div class="display-math">\[D(X)=1,\qquad D(Y)=2.\]</div>
<p>第二步，用"不相关"列方程。协方差对每个位置都是线性的（可加、常数可提出）：</p>
<div class="display-math">\[\operatorname{Cov}(X,X+2Y)=\operatorname{Cov}(X,X)+2\operatorname{Cov}(X,Y)=D(X)+2\operatorname{Cov}(X,Y).\]</div>
<p>不相关 ⟺ 协方差为 0，所以</p>
<div class="display-math">\[1+2\operatorname{Cov}(X,Y)=0\quad\Rightarrow\quad \operatorname{Cov}(X,Y)=-\frac12.\]</div>
<p>第三步，用同一套规则算目标两量：</p>
<div class="display-math">\[\operatorname{Cov}(X,X-Y)=D(X)-\operatorname{Cov}(X,Y)=1-\Bigl(-\frac12\Bigr)=\frac32.\]</div>
<div class="display-math">\[D(X-Y)=D(X)+D(Y)-2\operatorname{Cov}(X,Y)=1+2-2\Bigl(-\frac12\Bigr)=1+2+1=4.\]</div>
<p>第四步，相关系数：</p>
<div class="display-math">\[\rho(X,X-Y)=\frac{\operatorname{Cov}(X,X-Y)}{\sqrt{D(X)}\,\sqrt{D(X-Y)}}=\frac{3/2}{\sqrt{1\cdot4}}=\frac{3/2}{2}=\frac34.\]</div>
<p><b>选 D。</b></p>
<p><b>解后反思：</b>这题的机关是"不相关"给出的不是 \(X\) 与 \(Y\) 的关系，而是 \(X\) 与 \(X+2Y\) 的关系——展开后恰好把 \(\operatorname{Cov}(X,Y)\) 解出来。协方差的双线性是贯穿全程的唯一工具，均值信息一次都用不到。</p>
<p><b>易错边界：</b>① 把"不相关"当"独立"去套正态分布的可加性——不相关只给 \(\operatorname{Cov}=0\) 这一条；② \(D(X-Y)\) 写成 \(D(X)+D(Y)=3\) 是漏项：本题 \(-2\operatorname{Cov}(X,Y)=+1\) 不为零；③ 把 \(N(1,2)\) 的 2 当标准差会误取 \(D(Y)=4\)。</p>
<p><b>变式训练：</b>若条件改为 "\(X\) 与 \(X-Y\) 不相关"，能否求出 \(\rho(X,X+Y)\)？提示：先由 \(\operatorname{Cov}(X,X-Y)=0\) 求 \(\operatorname{Cov}(X,Y)\)，再算 \(\operatorname{Cov}(X,X+Y)\) 与 \(D(X+Y)\)。</p>
</div>
</div>
'''

LIMIT_CARDS = r'''
<!-- 插入到 id="ex-limit" 章节末尾（即下一个 h2 之前） -->
<div class="exam-card" id="q-2001-4"><span class="tag">2001 数三 · 填空第 4 题 · 完整真题 · 手册·主题三·极限定理</span>
<div class="exam-q">
<p class="exam-meta"><b>考点：</b>切比雪夫不等式、协方差与相关系数的换算、和的期望与方差公式。　<b>方法：</b>把 \(X+Y\) 看成新变量 \(Z\) → 先求 \(E(Z),D(Z)\)（协方差从相关系数反解）→ 验证 \(|X+Y|=|Z-E(Z)|\) 形式 → 代入 \(\varepsilon=6\)。</p>
<p><b>题目：</b>设随机变量 \(X\) 和 \(Y\) 的数学期望分别为 \(-2\) 和 \(2\)，方差分别为 \(1\) 和 \(4\)，而相关系数为 \(-0.5\)，则根据切比雪夫不等式 \(P\{|X+Y|\ge6\}\le\) ______。</p>
</div>
<div class="exam-a">
<p><b>思路：</b>切比雪夫不等式管的是"随机变量离其期望超过 \(\varepsilon\) 的概率"，所以先把 \(X+Y\) 当作新变量 \(Z\)，算出它的期望与方差。这里 \(E(Z)=0\) 恰好让 \(|X+Y|=|Z-E(Z)|\)，可以直接套公式。</p>
<p><b>完整解答：</b>第一步，写出切比雪夫不等式（对任何分布都成立，只给上界）：</p>
<div class="display-math">\[P\{|Z-E(Z)|\ge\varepsilon\}\le\frac{D(Z)}{\varepsilon^2},\qquad \varepsilon&gt;0.\]</div>
<p>第二步，求 \(Z=X+Y\) 的期望与方差。</p>
<p>期望：</p>
<div class="display-math">\[E(Z)=E(X)+E(Y)=-2+2=0,\]</div>
<p>于是 \(|X+Y|=|Z-0|=|Z-E(Z)|\)，形式正好对齐不等式。</p>
<p>由相关系数定义 \(\rho(X,Y)=\dfrac{\operatorname{Cov}(X,Y)}{\sqrt{D(X)}\,\sqrt{D(Y)}}\) 反解协方差：</p>
<div class="display-math">\[\operatorname{Cov}(X,Y)=\rho\sqrt{D(X)}\sqrt{D(Y)}=(-0.5)\times\sqrt1\times\sqrt4=(-0.5)\times1\times2=-1.\]</div>
<p>方差（\(X,Y\) 不独立，必须带协方差项）：</p>
<div class="display-math">\[D(Z)=D(X)+D(Y)+2\operatorname{Cov}(X,Y)=1+4+2\times(-1)=3.\]</div>
<p>第三步，代入 \(\varepsilon=6\)：</p>
<div class="display-math">\[P\{|X+Y|\ge6\}\le\frac{D(Z)}{6^2}=\frac{3}{36}=\boxed{\frac1{12}}.\]</div>
<figure class="figure">SVG1<figcaption>这张图回答"切比雪夫到底管哪一段"：\(Z=X+Y\) 的分布形状未知（图中只是示意），不等式只保证离均值超过 \(\varepsilon=6\) 的两条尾巴概率和不超过 \(D(Z)/\varepsilon^2=3/36=\frac1{12}\)，中间多宽、多高一概不管。</figcaption></figure>
<p><b>解后反思：</b>本题是"切比雪夫 + 数字特征"的合体：不等式本身只要一个方差，但方差里藏着协方差，协方差又要从相关系数倒推——三步环环相扣。与 1989 年第 5 题对比：那题直接给 \(\varepsilon=3\sigma\)，本题要先把 \(X+Y\) 加工成标准形式。</p>
<p><b>易错边界：</b>① \(D(X+Y)\ne D(X)+D(Y)=5\)：只有独立时才能直接相加，本题相关系数 \(-0.5\ne0\)，必须加 \(2\operatorname{Cov}(X,Y)=-2\)；② 相关系数符号不能丢：\(\rho=-0.5\) 使协方差为负，\(D(Z)=3\) 而不是 7；③ 切比雪夫给的是"\(\le\)"上界不是精确概率，答 \(\frac1{12}\)。</p>
<p><b>变式训练：</b>若相关系数改为 \(+0.5\)，上界变成多少？提示：协方差变 \(+1\)，\(D(Z)=1+4+2=7\)，上界 \(\frac7{36}\)——负相关反而让和更集中、尾巴更轻。</p>
</div>
</div>

<div class="exam-card" id="q-1996-21"><span class="tag">1996 数三 · 解答第 21 题 · 完整真题 · 手册·主题三·极限定理</span>
<div class="exam-q">
<p class="exam-meta"><b>考点：</b>列维-林德伯格中心极限定理（独立同分布版）、随机变量函数的期望与方差、样本均值结构识别。　<b>方法：</b>把 \(X_i^2\) 视为新变量 \(Y_i\) → 验证仍 iid → 算 \(E(Y_i),D(Y_i)\) → 套 CLT 写出近似正态的期望与方差参数。</p>
<p><b>题目：</b>假设 \(X_1,X_2,\cdots,X_n\) 是来自总体 \(X\) 的简单随机样本。已知 \(E(X^k)=\alpha_k\ (k=1,2,3,4)\)。证明：当 \(n\) 充分大时，随机变量 \(Z_n=\dfrac1n\sum_{i=1}^n X_i^2\) 近似服从正态分布，并指出其分布参数。（本题满分 6 分）</p>
</div>
<div class="exam-a">
<p><b>思路：</b>\(Z_n\) 看起来是 \(X_i\) 的"平方平均"，但把 \(Y_i=X_i^2\) 当作新随机变量，它就是普通的样本均值 \(\bar Y\)，直接套中心极限定理。要证的只是 \(Y_i\) 的期望与方差存在并算出来——题目给到四阶矩正是为此。</p>
<p><b>完整解答：</b>第一步，换元。令 \(Y_i=X_i^2\ (i=1,\ldots,n)\)。独立同分布随机变量的函数仍独立同分布，所以 \(Y_1,\ldots,Y_n\) iid，且</p>
<div class="display-math">\[Z_n=\frac1n\sum_{i=1}^n Y_i=\bar Y.\]</div>
<p>第二步，算 \(Y_i\) 的一、二阶矩。</p>
<p>一阶矩：</p>
<div class="display-math">\[E(Y_i)=E(X_i^2)=\alpha_2\qquad(\text{用到 }k=2\text{ 的矩}).\]</div>
<p>二阶矩与方差（用到 \(k=4\) 的矩）：</p>
<div class="display-math">\[E(Y_i^2)=E(X_i^4)=\alpha_4,\qquad D(Y_i)=E(Y_i^2)-[E(Y_i)]^2=\alpha_4-\alpha_2^2.\]</div>
<p>第三步，套用列维-林德伯格中心极限定理。iid 且方差存在时，</p>
<div class="display-math">\[\frac{\bar Y-E(Y_1)}{\sqrt{D(Y_1)/n}}=\frac{Z_n-\alpha_2}{\sqrt{(\alpha_4-\alpha_2^2)/n}}\ \xrightarrow{d}\ N(0,1)\quad(n\to\infty),\]</div>
<p>也就是说当 \(n\) 充分大时</p>
<div class="display-math">\[Z_n\ \text{近似服从}\ N\!\left(\alpha_2,\ \frac{\alpha_4-\alpha_2^2}{n}\right),\]</div>
<p>即近似正态分布的参数为：期望 \(\alpha_2\)，方差 \(\dfrac{\alpha_4-\alpha_2^2}{n}\)。证毕。</p>
<p><b>解后反思：</b>本质是"识别样本均值结构"：\(Z_n\) 不是 \(X\) 的样本均值，而是 \(X^2\) 的样本均值。期望取 \(\alpha_2\)、方差取 \(\alpha_4-\alpha_2^2\)，两个下标正好对应"平方"带来的阶数提升。若 \(\alpha_4=\alpha_2^2\) 则方差为 0，正态退化为常数——一般情形不必展开。</p>
<p><b>易错边界：</b>① \(D(Z_n)\) 别写成 \(\dfrac{\alpha_4-\alpha_2^2}{n^2}\)：\(n\) 个独立项方差相加再除以 \(n^2\)，约掉一个 \(n\) 剩 \(\frac1n\)；② 题目要求"指出分布参数"，只答"近似正态"不得满分；③ 题设给到 \(k\le4\) 的矩不是装饰——\(\alpha_4\) 正是 \(D(X_i^2)\) 存在的前提。</p>
<p><b>变式训练：</b>若改问 \(W_n=\dfrac1n\sum_{i=1}^n X_i\)（不平方），近似分布参数是什么？提示：\(E(X_i)=\alpha_1\)，\(D(X_i)=\alpha_2-\alpha_1^2\)，得 \(W_n\approx N\bigl(\alpha_1,\,(\alpha_2-\alpha_1^2)/n\bigr)\)。</p>
</div>
</div>

<div class="exam-card" id="q-1988-22"><span class="tag">1988 数三 · 解答第 22 题 · 完整真题 · 手册·主题三·极限定理</span>
<div class="exam-q">
<p class="exam-meta"><b>考点：</b>二项分布的定义与数字特征、棣莫佛-拉普拉斯定理（二项分布的正态近似）、标准正态分布函数 \(\Phi\) 的对称性。　<b>方法：</b>实际问题建成 \(B(n,p)\) → 算 \(np\) 与 \(np(1-p)\) → 标准化 \(\dfrac{X-np}{\sqrt{np(1-p)}}\approx N(0,1)\) → 区间概率化为 \(\Phi\) 值之差。</p>
<p><b>题目：</b>某保险公司多年统计资料表明，在索赔户中被盗索赔户占 \(20\%\)。以 \(X\) 表示在随意抽查的 100 个索赔户中因被盗向保险公司索赔的户数。(1) 写出 \(X\) 的概率分布；(2) 利用棣莫佛—拉普拉斯定理，求出被盗索赔户不少于 14 户且不多于 30 户的概率的近似值。〔附表〕\(\Phi(x)\) 是标准正态分布函数：\(\Phi(0)=0.5\)，\(\Phi(0.5)=0.692\)，\(\Phi(1)=0.841\)，\(\Phi(1.5)=0.933\)，\(\Phi(2)=0.977\)，\(\Phi(2.5)=0.994\)，\(\Phi(3)=0.999\)。</p>
</div>
<div class="exam-a">
<p><b>思路：</b>"每户是否被盗"是 100 次独立重复试验，\(X\) 必为二项分布；\(n=100\) 足够大，用棣拉定理把它近似成正态，剩下就是标准化查表。先建模、再近似、后查表，三步分明。</p>
<p><b>完整解答：</b>第一步（第 1 问），建模。每个索赔户被盗的概率 \(p=0.2\)，各户相互独立，故 \(X\sim B(100,\,0.2)\)，分布律为</p>
<div class="display-math">\[P\{X=k\}=C_{100}^{k}\,(0.2)^k(0.8)^{100-k},\qquad k=0,1,\ldots,100.\]</div>
<p>第二步，算正态近似的参数。二项分布的期望与方差：</p>
<div class="display-math">\[E(X)=np=100\times0.2=20,\qquad D(X)=np(1-p)=100\times0.2\times0.8=16,\quad \sqrt{D(X)}=4.\]</div>
<p>棣莫佛—拉普拉斯定理：当 \(n\) 较大时</p>
<div class="display-math">\[\frac{X-np}{\sqrt{np(1-p)}}\approx N(0,1),\]</div>
<p>即 \(X\) 近似服从 \(N(20,\,4^2)\)。</p>
<p>第三步，标准化求概率。"不少于 14 户且不多于 30 户"即闭区间 \(14\le X\le30\)：</p>
<div class="display-math">\[P\{14\le X\le30\}=P\left\{\frac{14-20}{4}\le\frac{X-20}{4}\le\frac{30-20}{4}\right\}=P\left\{-1.5\le Z\le2.5\right\},\]</div>
<p>其中 \(Z\approx N(0,1)\)。利用对称性 \(\Phi(-x)=1-\Phi(x)\)：</p>
<div class="display-math">\[P\{-1.5\le Z\le2.5\}=\Phi(2.5)-\Phi(-1.5)=\Phi(2.5)-\bigl[1-\Phi(1.5)\bigr]=0.994-(1-0.933)=0.927.\]</div>
<figure class="figure">SVG2<figcaption>这张图回答"正态近似在画什么"：浅色柱是二项分布 \(B(100,0.2)\) 的真实概率（只画了中间一段），红色曲线是正态近似 \(N(20,16)\)——柱子在 \(n\) 大时紧贴曲线；橙色阴影就是要求的区间概率，面积约 \(0.927\)。</figcaption></figure>
<p><b>解后反思：</b>棣拉定理是中心极限定理在二项分布上的特例：\(np\) 是均值、\(np(1-p)\) 是方差，标准化分母 \(\sqrt{np(1-p)}=4\)。本题与 2001 年第 19 题是同一套路的两道真题——一个给"正态近似求概率"，一个给"由概率反求箱数"。</p>
<p><b>易错边界：</b>① 方差是 \(np(1-p)=16\) 不是 \(np=20\)，标准化分母是 \(\sqrt{16}=4\)；② \(\Phi\) 表只有正参数，\(\Phi(-1.5)\) 必须用 \(\Phi(-x)=1-\Phi(x)\) 化归；③ "不少于 14 且不多于 30"是含端点的闭区间，标准化端点 \(-1.5\) 与 \(2.5\) 都要保留。</p>
<p><b>变式训练：</b>若改为求 \(P\{X\ge14\}\) 的近似值，怎么标准化？提示：\(P\{X\ge14\}\approx P\{Z\ge-1.5\}=1-\Phi(-1.5)=\Phi(1.5)=0.933\)。</p>
</div>
</div>
'''

LIMIT_CARDS = LIMIT_CARDS.replace('SVG1', svg1).replace('SVG2', svg2)

frag = '<!-- ================================================================\n'
frag += '     _wb_add1.html 习题册补充片段（由用户手动合并进 概率论满分手册-习题册.html）\n'
frag += '     A 段 → ex-moment 章末；B 段 → ex-limit 章末\n'
frag += '     ================================================================ -->\n\n'
frag += CARDS + '\n' + LIMIT_CARDS

with io.open(OUT, 'w', encoding='utf-8') as f:
    f.write(frag)
print('written', OUT, 'bytes:', len(frag.encode('utf-8')))
print('cards:', frag.count('exam-card'))
