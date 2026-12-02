# Math-master 概率论与数理统计（AI 易读版）

> 由 10 个 tex 源文件转换，先知识后习题，公式保留 LaTeX。

> 图：正文插图已渲染到 `assets/figs/` 并按原位引用；TikZ 绘图以 ```tikz 代码块保留源码，坐标、节点文字与连接方向都在源码中，可据此重建图形。
> 读图笔记的数值取自图上标注；若与同页正文公式冲突，以正文为准。

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\exercise\1-random-events-and-probability\random-events-and-probability.tex`

## 排列组合

排列公式：$A_n^m=\dfrac{n!}{(n-m)!}$。

组合公式：$C_n^m=\dfrac{n!}{(n-m)!m!}$。

### 捆绑法

要求某些元素必须在一起。

**例题：**$ABCDEF$六个人排队，要求$AB$必须在一起，问有多少种排法。

解：排法就是排列的问题。首先$AB$在一起，要么是$AB$要么是$BA$，也是一种排列，有$A_2^2$种。

然后将$AB$看作一个整体与$CDEF$进行排列，一共五个元素，进行全排列：$A_5^5$。

因为是按步骤来的，所以使用乘法：$A_2^2\cdot A_5^5=120$。

### 插空法

要求某些元素不能相邻。

**例题：**要对6个唱歌和4个舞蹈节目进行排列，要求两个舞蹈节目不能相邻，求多少种排法。

解：由于是对舞蹈进行限制，所以对唱歌的序列没有特别的限制，第一步先对唱歌进行全排列$A_6^6$。

第二步对舞蹈进行排列，由于舞蹈之间不能相邻，所以舞蹈节目必然是在两个唱歌节目之间进行插孔排序的，而唱歌6个节目一共7个空，所以排列$A_7^4$。

由于是步骤，所以乘法：$A_6^6\cdot A_7^4$。

### 插板法

与插空法类似，但是是组合进行归类，而不是排序。

**例题：**将8个完全相同的球放入三个不同的盒子，要求每个盒子至少有一个球，求一共有多少种放法。

解：相当于在七个空插入两个板。即$C_7^2=21$。

## 随机事件概率

是基本事件关系的概率运算。

**例题：**已知事件$A$和$B$相互独立，$P(A)=a$，$P(B)=b$，如果事件$C$必然导致$AB$同时发生，则求$ABC$都不发生的概率。

解：首先必须理解题目的意思，并将其抽象为具体的计算式子。

$ABC$都不发生就是$A$不发生且$B$不发生且$C$不发生，用式子表达就是$\overline{A}\overline{B}\overline{C}$。

然后是分析事件$C$必然导致$AB$同时发生，$AB$同时发生就是$AB$，即$AB$比$C$的范围大，$C\subset AB$，$\overline{AB}\subset\overline{C}$，$\therefore\overline{ABC}=\overline{AB}\cap\overline{C}=\overline{AB}$。

又事件$AB$相互独立。$P(\overline{AB})=P(\overline{A})P(\overline{B})=(1-a)(1-b)$。

## 古典概型

### 定义法

### 随机分配

将$n$个质点分配倒$N$个容器中：

## 独立性

**例题：**射手对同一目标独立地进行4次射击。若至少命中一次的概率为$\dfrac{15}{16}$，则求该射手对同一目标独立地进行4次射击中至少没命中一次的概率。

解：这个题目其实就是四重伯努利试验，彼此之间的概率都是独立的。令每一次命中的概率为$p$，则该次未命中的概率为$1-p$。

若至少命中一次的概率为$\dfrac{15}{16}$，则其对立事件全部不命中的概率为$1-\dfrac{15}{16}=\dfrac{1}{16}$，则$(1-p)^4=\dfrac{1}{16}$，则得到每次命中概率$p=\dfrac{1}{2}$。

求该射手对同一目标独立地进行4次射击中至少没命中一次的概率，则其对立事件为每次命中，其概率为$\left(\dfrac{1}{2}\right)^4=\dfrac{1}{16}$，则至少没命中一次的概率为$1-\dfrac{1}{16}=\dfrac{15}{16}$。

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\exercise\2-random-variables-and-distribution\random-variables-and-distribution.tex`

分布函数变量区域左闭右开，概率密度则不要求。

## 分布概念

### 分布函数存在性

分布函数的充要条件是：

- $F(x)$单调不减。
- $\lim\limits_{x\to-\infty}F(x)=0$。
- $\lim\limits_{x\to+\infty}F(x)=1$。
- $F(x)$右连续。

这也是下面的计算需要考虑的性质。

**例题：**设随机变量$X$的分布函数$F(x)$，判断$F(ax)$、$F(x^2+1)$、$F(x^3-1)$、$F(\vert X\vert)$是否可以做出分布函数。

解：逐个分析$F(g(x))$中的$g(x)$走向。

$\lim\limits_{x\to+\infty}F(ax)=a\lim\limits_{x\to+\infty}F(x)=a$，不满足。

由于$x^2+1$在$x\to-\infty$的趋向为$+\infty$而不是$-\infty$，$\lim\limits_{x\to-\infty}F(x^2+1)=\lim\limits_{x\to+\infty}F(x^2+1)=\lim\limits_{x\to-\infty}F(x)=1\neq0$，不满足。

$F(x^3-1)$满足分布函数的四个条件，$g(x)=x^3-1$在两边趋向与原函数一致。

$F(\vert x\vert)$的$g(x)=\vert x\vert$在$x\to-\infty$的趋向为$+\infty$而不是$-\infty$，不满足$\lim\limits_{x\to-\infty}F(x)=0$，不满足。

### 分布函数计算

这里所说的分布函数都是不定式，需要利用分布函数性质来换算。

**例题：**随机变量$X$的概率密度函数$f(x)$满足$f(1+x)=f(1-x)$，且$\int_1^2f(x)\,\textrm{d}x=0.3$，则求分布函数$F(0)$的值。

解：已知$f(1+x)=f(1-x)$，所以$f(x)$关于$x=1$对称。所以$\int_1^{+\infty}f(x)\,\textrm{d}x=\int_1^{-\infty}f(x)\,\textrm{d}x=\dfrac{1}{2}$。

所以$\int_1^2f(x)\,\textrm{d}x=\int_0^1f(x)\,\textrm{d}x=0.3$。

$F(0)=\int_{-\infty}^0f(x)\,\textrm{d}x=1-\int_0^{+\infty}f(x)\,\textrm{d}x=1-\int_1^{+\infty}f(x)\,\textrm{d}x-\int_0^1f(x)\,\textrm{d}x=0.2$。

### 概率密度存在性

分布函数的充要条件是：

- $f(x)\geqslant0$。
- $\int_{-\infty}^{+\infty}f(x)\,\textrm{d}x=1$。

**例题：**随机变量$X$的概率密度函数$f(x)$，判断$f(2x)$、$f(2-x)$是否可以作出概率密度函数。

解：$\int_{-\infty}^{+\infty}f(2x)\,\textrm{d}x=\dfrac{1}{2}\int_{-\infty}^{+\infty}f(2x)\,\textrm{d}(2x)=\dfrac{1}{2}\neq1$，不满足。

$\int_{-\infty}^{+\infty}f(2-x)\,\textrm{d}x=-\int_{-\infty}^{+\infty}f(2-x)\,\textrm{d}(2-x)$，令$2-x=t$，则$x\to-\infty$时$t\to+\infty$，$x\to+\infty$时$t\to-\infty$，$=-\int_{+\infty}^{-\infty}f(t)\,\textrm{d}t=\int_{-\infty}^{+\infty}f(t)\,\textrm{d}t=1$。

### 概率密度计算

**例题：**随机变量$X$的分布函数和概率密度函数为$F(x)$，$f(x)$，求$-X$的分布函数和概率密度。

解：已知$F(x)=P{X\leqslant x}$，则$F'(-x)={-X\leqslant x}$，即$F'(-x)=P{X\geqslant-x}=1-P{X\leqslant-x}=1-F(-x)$。

对$F'(-x)$进行求导：$[1-F(-x)]'=f(-x)$。

**例题：**随机变量$X$的概率密度为$f(x)$，求随机变量$2X+3$的概率密度函数。

解：设$Y=2X+3$，所以$Y$的分布函数$F_Y(y)$为$F_Y(x)=P{Y\leqslant x}=P{2X+3\leqslant x}=P\left{X\leqslant\dfrac{x-3}{2}\right}=\int_{-\infty}^{\frac{t-3}{2}}f(x)\,\textrm{d}x$。

所以其概率密度为$f_Y(x)=(\int_{-\infty}^{\frac{x-3}{2}}f(x)\,\textrm{d}x)'=\dfrac{1}{2}f\left(\dfrac{x-3}{2}\right)$。

## 一维随机变量

### 一维随机变量分布

#### 二项分布

$P{X=k}=C_n^kp^k(1-p)^{n-k}$（$k=0,1,\cdots,n$，$0<p<1$），$X\sim B(n,p)$。

**例题：**已知随机变量$X$的概率密度为$f(x)=\left{\begin{array}{ll}
    2x, & 0<x<1 \\
    0, \text{其他}
\end{array}\right.$，$Y$表示对$X$进行3次独立重复试验中出现事件$\left{X\leqslant\dfrac{1}{2}\right}$，求$P{Y=2}$。

解：已知对$X$进行独立重复试验，表示这个进行的是伯努利试验，从而$Y\sim B(n,p)$。又是3次，所以$Y\sim B(3,p)$。

只用求出这个$p$即$\left{X\leqslant\dfrac{1}{2}\right}$的概率就可以了。又已知$f(x)$。

$\therefore p=\left{X\leqslant\dfrac{1}{2}\right}=\int_0^\frac{1}{2}2x\,\textrm{d}x=\dfrac{1}{4}$。$\therefore P{Y=2}=B\left(3,\dfrac{1}{4}\right)=\dfrac{9}{64}$。

#### 泊松分布

$P{X=k}=\dfrac{\lambda^k}{k!}e^{-\lambda}$（$k=0,1,\cdots,n$，$\lambda>0$），$X\sim P(\lambda)$。

**例题：**设一本书的各页印刷错误的个数$X$服从泊松分布。已知只有一个和只有两个印刷错误的页数相同，则随机抽查的4页中无印刷错误的概率$p$为？

解：$\because P{X=1}=P{X=2}$，$\therefore\dfrac{\lambda^1}{1!}e^{-\lambda}=\dfrac{\lambda^2}{2!}e^{-\lambda}$，$\lambda=2$。

由于随机抽四页类似于伯努利试验是相互独立的，所以随机抽4页都无错误的概率为$[P{X=0}]^4=e^{-8}$。

#### 几何分布

$P{X=k}=(1-p)^{k-1}p$（$k=0,1,\cdots,n$，$0<p<1$），$X\sim G(p)$。

**例题：**袋中有8个球，其中3个白球5个黑球，现在任意从中取出4个球，若四个球中有2个黑球和2个白球则试验停止，否则将其放回袋中重新抽取直到满足条件，用$X$表示试验次数，则求$P{X=k}$。

解：由题目的停止，则说明这个题目的概率是服从几何分布的，最重要的就是求出单次满足事件概率$p$。

根据组合和乘法原理，$p=\dfrac{C_3^2C_5^2}{C_8^4}=\dfrac{3}{7}$。

则$P{X=k}=\left(\dfrac{4}{7}\right)^{k-1}\cdot\dfrac{3}{7}$。

**例题：**已知随机变量$X$的概率密度为$f(x)=\left{\begin{array}{ll}
    2^{-x}\ln2, & x>0 \\
    0, \text{其他}
\end{array}\right.$，对$X$进行独立重复观测，直到第2个大于3的观测值出现时停止，记$Y$为观测次数，求$Y$的概率分布。

解：由题目直到就停止，知道$Y\sim G(p)$。

又$p=P{X\geqslant3}=\int_3^{+\infty}2^{-x}\ln2\,\textrm{d}x=\dfrac{1}{8}$

这是对几何分布的变形，首先进行$k$次试验，第$k$次成功，所以要乘$p$，而因为是第2个成功，所以前面的$k-1$次中有$k-2$次失败和一次成功，所以一共$p^2(1-k)^{k-2}$。因为前面的成功的一次在$k-1$中任意一个地方就可以了，所以一共有$k-1$中可能性，要考虑到排列，所以还要乘$(k-1)$。

$\therefore P{Y=k}=(k-1)\left(\dfrac{1}{8}\right)^2\cdot\left(\dfrac{7}{8}\right)^{k-2}$。

#### 均匀分布

$f(x)=\left{\begin{array}{ll}
    \dfrac{1}{b-a}, & a<x<b \\
    0, & \text{其他}
\end{array}\right.$，$F(x)=\left{\begin{array}{ll}
    0, & x<a \\
    \dfrac{x-a}{b-a}, & a\leqslant x<b \\
    1, & x\geqslant b
\end{array}\right.$，$X\sim U(a,b)$。

**例题：**已知随机变量$X\sim U(a,b)$（$a>0$）且$P{0<X<3}=\dfrac{1}{4}$，$P{X>4}=\dfrac{1}{2}$，求$X$的概率密度以及$P{1<X<5}$。

解：$\because P{X>4}=\dfrac{1}{2}$，4在其区间中点上，$\dfrac{a+b}{2}=4$。

$\because P{0<X<3}=\dfrac{1}{4}$，$3$若在$a$左边则概率为0，所以必然在右边。

$\therefore P{a<X<3}=\dfrac{1}{4}$，$P{<3X<4}=1-\dfrac{1}{4}-\dfrac{1}{2}=\dfrac{1}{4}$，$\dfrac{4-3}{b-a}=\dfrac{1}{4}$。

解得$a=2$，$b=6$，$X\sim U(2,6)=f(x)=\left{\begin{array}{ll}
    \dfrac{1}{4}, & 2<x<6 \\
    0, & \text{其他}
\end{array}\right.$。

$P{1<X<5}=\dfrac{5-2}{6-2}=\dfrac{3}{4}$。

**例题：**已知随机变量$X$在区间$[0,1]$上服从均匀分布，在$X=x$（$0<x<1$）的条件下随机变量$Y$在区间$[0,x]$上服从均匀分布。

(1)$(X,Y)$的概率密度。

解：$X$在区间$[0,1]$上服从均匀分布，则$X\sim f_X(x)=\left{\begin{array}{ll}
    1, & 0\leqslant x\leqslant1 \\
    0, & \text{其他}
\end{array}\right.$。

$Y$在$X=x$下均匀分布，则$f_{Y|X}(y|x)=\left{\begin{array}{ll}
    \dfrac{1}{x}, & 0<y<x<1 \\
    0, & \text{其他}
\end{array}\right.$。

$(X,Y)$联合概率=条件概率×边缘概率。

即$f(x,y)=f_{Y|X}(y|x)f_X(x)=\left{\begin{array}{ll}
    \dfrac{1}{x}, & 0<y<x<1 \\
    0, & \text{其他}
\end{array}\right.$。

(2)$Y$的概率密度。

解：首先求$Y$的边缘概率密度，就需要积$X$。然后求$y$的区间，$XY$的联合区间是横坐标$[0,1]$到纵坐标$[0,1]$的下三角形，则$y\in[0,1]$。

然后求$Y$就在联合概率密度所规定的区间中画一条$y=y_0$的线，从左先交到的是$y=x$，所以下限就是$y$，后交的是$x=1$，所以上限为1。最后将$y$的联合分布函数放在中间，得到$f_Y(y)=\left{\begin{array}{ll}
    \displaystyle{\int_y^1\dfrac{1}{x}\textrm{d}x}=-\ln y, & 0<y<x<1 \\
    0, & \text{其他}
\end{array}\right.$。

(3)概率$P{X+Y>1}$。

解：求$P{X+Y>1}$就是求一个区间的概率值，即$P{(X,Y)\in G}=\iint\limits_Gf(x,y)\,\textrm{d}x\textrm{d}y$。

```tikz
\draw[-latex](-0.25,0) -- (1.25,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black](1,0) -- (0,1) node[left]{$1$};
\draw[black](1,1) -- (1,0) node[below]{$1$};
\draw[black](0,0) -- (1,1);
\draw[black, densely dashed](0.5,0.5) -- (0.5,0) node[below]{$\dfrac{1}{2}$};
\filldraw [fill=gray!20] (0.5,0.5) -- (1,1) -- (1,0) -- (0.5,0.5);
\draw[black](0.8,0.5) node{$D$};
\draw[black, densely dashed](0.6,0) -- (0.6,1) node[above]{$y=y_0$};
```

    所以$P{X+Y>1}=\iint\limits_D\dfrac{1}{x}\textrm{d}\sigma$，$D=x+y>1\cap0<y<x<1$。$\iint\limits_D\dfrac{1}{x}\,\textrm{d}\sigma=\int_\frac{1}{2}^1\textrm{d}x\int_{1-x}^x\dfrac{1}{x}\textrm{d}y=1-\ln2$。

#### 指数分布

$f(x)=\left{\begin{array}{ll}
    \lambda e^{-\lambda x}, & x>0 \\
    0, & \text{其他}
\end{array}\right.$，$F(x)=\left{\begin{array}{ll}
    1-e^{-\lambda x}, & x\geqslant0 \\
    0, & x<0 \\
\end{array}\right.$，$X\sim E(\lambda)$。

**例题：**已知随机变量$X\sim E(1)$，$a$为常数且大于0，求$P{X\leqslant a+1|X>a}$。

解：$P{X\leqslant a+1|X>a}=\dfrac{P{a<X\leqslant a+1}}{P{X>a}}=\dfrac{\int_a^{a+1}e^{-x}\,\textrm{d}x}{\int_a^{+\infty}e^{-x}\,\textrm{d}x}=1-\dfrac{1}{e}$。

也可以根据指数分布的无记忆性：$P{X\leqslant a+1|X>a}=1-P{X>a+1|X>a}=1-P{X>1}=P{X\leqslant1}=F(1)=1-\dfrac{1}{e}$。

**例题：**随机变量$X$服从参数为1的指数分布，求$P{3>X>2|X>1}$。

已知$F(X<x)=1-e^{-\lambda x}$，则$F(X>x)=e^{-\lambda x}$。且$2<X<3\cap 1<X=2<X<3$。

则$P{3>X>2|X>1}=\dfrac{P{3>X>2}}{P{X>1}}=\dfrac{P{X>2}-P{X>3}}{P{X>1}}=\dfrac{e^{-2}-e^{-3}}{e^{-1}}=e^{-1}-e^{-2}$。

#### 正态分布

$f(x)=\dfrac{1}{\sqrt{2\pi}\sigma}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$（$-\infty<x<+\infty$，$-\infty<\mu<+\infty$，$\sigma>0$），$X\sim N(\mu,\sigma^2)$。

**例题：**已知随机变量$X\sim N(0,1)$，对给定的$\alpha$（$0<\alpha>1$），数$\mu_\alpha$满足$P{X>\mu_\alpha}=\alpha$，若$P{\vert X\vert<x}=\alpha$，求$x$。

解：$P{X>\mu_\alpha}=\alpha$即表示$\mu_\alpha$为标准正态分布的上$\alpha$分位点。

又$P{\vert X\vert<x}=\alpha$，即$-x<X<x$的面积为$\alpha$，所以两边的面积各为$\dfrac{1-\alpha}{2}$，$P{X<x}=P{X>x}=\dfrac{1-\alpha}{2}$。

$\because$面积为$\alpha$的下标为$\alpha$，$\therefore$面积为$\dfrac{1-\alpha}{2}$的下标为$\dfrac{1-\alpha}{2}$，$x=\mu_\frac{1-\alpha}{2}$。

### 一维随机变量函数分布

**例题：**随机变量$X$服从$U(0,2)$，求随机变量$Y=X^2$在$(0,4)$内的概率分布密度$f_Y(y)$。

解：求概率分布密度函数，可以求出其积分概率分布函数，$F_Y(y)=P{Y\leqslant y}=P{X^2\leqslant y}=P{-\sqrt{y}\leqslant X\leqslant\sqrt{y}}$，又$X\sim U(0,2)$，所以$f(x)=\dfrac{1}{2}$。

则概率分布函数就是概率密度的积分，此时已经将$Y$变为了关于$X$的积分，$=\int_{-\sqrt{y}}^{\sqrt{y}}f(x)\,\textrm{d}x=$$\displaystyle{2\int_0^{\sqrt{y}}\dfrac{1}{2}\,\textrm{d}x}=\dfrac{\sqrt{y}}{2}$。即$F_Y(y)=\dfrac{\sqrt{y}}{2}$。

则$f_Y(y)=F'_Y(y)=\dfrac{1}{4\sqrt{y}}$。

## 二维随机变量

使用定义法则直接用二重积分的分布函数来求，使用卷积公式则使用概率密度。

### 二维离散型随机变量

### 二维连续型随机变量

有两种主要方法，一个是分布函数法，一个是卷积公式法。如果给出联合概率密度使用分布函数法，如果给出边缘概率密度使用卷积公式法。

#### 联合概率

##### 联合概率密度

 \leavevmode 

利用联合概率函数来计算，有两种方式，一种是以概率形式，一种是以积分形式。

**例题：**已知二维随机变量$(X_1,X_2)$的概率密度函数$f_1(x_1,x_2)$，求$Y_1=2X_1$，$Y_2=\dfrac{1}{3}X_2$的联合概率密度$f_2(y_1,y_2)$。

解：概率形式：设$F_2(y_1,y_2)=P{Y_1\leqslant y_1,Y_2\leqslant y_2}=P{2X_1\leqslant y_1,\dfrac{1}{3}X_2\leqslant y_2}=P{X_1\leqslant\dfrac{y_1}{2},X_2\leqslant3y_2}=F_1(\dfrac{y_1}{2},3y_2)$。所以$f_2(y_1,y_2)=\dfrac{3}{2}f_1(\dfrac{y_1}{2},3y_2)$。

积分形式：已知$\int_{-\infty}^{+\infty}\textrm{d}x_1\int_{-\infty}^{+\infty}f(x_1,x_2)\,\textrm{d}x_2=1$，将$x_1=\dfrac{y_1}{2}$，$x_2=3y_2$代入$\int_{-\infty}^{+\infty}\textrm{d}(\dfrac{y_1}{2})\int_{-\infty}^{+\infty}f(\dfrac{y_1}{2},3y_2)\,\textrm{d}(3y_2)=1$，$\dfrac{3}{2}\int_{-\infty}^{+\infty}\textrm{d}y_1\int_{-\infty}^{+\infty}f(\dfrac{y_1}{2},3y_2)\,\textrm{d}y_2=1$，所以$f_2(y_1,y_2)=\dfrac{3}{2}f_1(\dfrac{y_1}{2},3y_2)$。

##### 联合概率函数

 \leavevmode 

已知联合概率密度，可以求概率函数，通过二重积分的方式，图像面积即是概率。

**例题：**已知概率密度为$f(x,y)=\left{\begin{array}{ll}
    6, & 0<x^2<y<x<1 \\
    0, & \text{其他}
\end{array}\right.$，\\求$P\left{X>\dfrac{1}{2}\right}$，$P\left{Y<\dfrac{1}{2}\right}$。

解：

```tikz
\begin{scope}
\clip(0.5,0)rectangle(1,1);
\draw[black, thick, smooth, domain=0:1,fill=gray!20] plot (\x, {\x*\x});
\end{scope}
\draw[black, thick, smooth, domain=0:1] plot (\x, {\x*\x});
\draw[black, thick, smooth, domain=0:1] plot (\x, {\x});
\draw[black, thick](1/2,1) -- (1/2,0) node[below]{$\frac{1}{2}$};
\draw[-latex](0,0) -- (1.25,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black, thick](1,1) -- (0,1) node[left]{$1$};
\draw[black, thick](1,1) -- (1,0) node[below]{$1$};
\filldraw[black] (0.25,0.75) node{$y=x$};
\filldraw[black] (0.75,0.25) node{$y=x^2$};
```

```tikz
\begin{scope}
\clip(0,0)rectangle(1,0.5);
\draw[black, thick, smooth, domain=0:1,fill=gray!20] plot (\x, {\x*\x});
\end{scope}
\draw[black, thick, smooth, domain=0:1] plot (\x, {\x*\x});
\draw[black, thick, smooth, domain=0:1] plot (\x, {\x});
\draw[black, thick](1,1/2) -- (0,1/2) node[left]{$\frac{1}{2}$};
\draw[-latex](0,0) -- (1.25,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black, thick](1,1) -- (0,1) node[left]{$1$};
\draw[black, thick](1,1) -- (1,0) node[below]{$1$};
\filldraw[black] (0.25,0.75) node{$y=x$};
\filldraw[black] (0.75,0.25) node{$y=x^2$};
```

$P\left{X>\dfrac{1}{2}\right}=\displaystyle{6\int_{\frac{1}{2}}^1\textrm{d}x\int_{x^2}^x\textrm{d}y=6\int_{\frac{1}{2}}^1(x-x^2)\textrm{d}x=6\left(\dfrac{1}{2}x^2-\dfrac{1}{3}x^3\right)\bigg\vert_{\frac{1}{2}}^1=\dfrac{1}{2}}$。

$P\left{Y<\dfrac{1}{2}\right}=\displaystyle{6\int^{\frac{1}{2}}_0\textrm{d}y\int_y^{\sqrt{y}}\textrm{d}x=6\int^{\frac{1}{2}}_0(\sqrt{y}-y)\textrm{d}y=\sqrt{2}-\dfrac{3}{4}}$。

#### 边缘概率

##### 边缘概率函数

 \leavevmode 

往往是已知联合概率函数$F(x,y)$求边缘概率函数$F_X(x)$、$F_Y(y)$，需要将联合概率函数中的$x/y\to+\infty$，然后求这个函数的极限值。

**例题：**如果二维随机变量$(X,Y)$的分布函数为$F(x,y)=\\\left{\begin{array}{ll}
    1-e^{-\lambda_1x}-e^{-\lambda_2y}+e^{-\lambda_1x-\lambda_2y-\lambda12\max{x,y}}, & \lambda_1,\lambda_2,\lambda_{12}>0,x>0,y>0 \\
    0, & \text{其他}
\end{array}\right.$，\\求$XY$各自的边缘分布函数。

解：$\lim\limits_{x\to+\infty}\max{x,y}=x=+\infty$，$\lim\limits_{y\to+\infty}\max{x,y}=y=+\infty$。

$F_X(x)=F(x,+\infty)=1-e^{-\lambda_1x}-0+0=1-e^{-\lambda_1x}$，$x>0$，当其他时$=0$。

$F_Y(y)=F(+\infty,y)=1-0-e^{-\lambda_2y}+0=1-e^{-\lambda_2x}$，$y>0$，当其他时$=0$。

##### 边缘概率密度

 \leavevmode 

往往是已知联合概率密度$f(x,y)$求边缘概率密度$f_X(x)$、$f_Y(y)$，需要将联合概率密度对另一个变量进行上下限无穷的一重积分，如果$xy$有上下限的定义域则需要画出图像取交集。

确定上下限时要注意，如果求$x$的边缘分布对$y$积分，表示$x$不动，求$y$的范围，求$y$的则反之。

**例题：**求$f(x,y)=\left{\begin{array}{ll}
    \dfrac{5}{4}(x^2+y), & 0<y<1-x^2 \\
    0, \text{其他}
\end{array}\right.$的边缘概率密度。

    如果求$x$的边缘概率密度，则$y$的取值范围为最底部的0到函数$1-x^2$。如果求$y$的边缘密度，则发现$D$为对称函数，所以可以拆为左右两个部分，$x$的范围是$0$到函数$\sqrt{1-y}$。

```tikz
\draw[black, thick, smooth, domain=-1:1,fill=gray!20] plot (\x, {-\x*\x+1});
\draw[-latex](-1.25,0) -- (1.25,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black](1,-0.15) node{$1$};
\draw[black](-1,-0.15) node{$-1$};
\draw[black](0,1.15) node{$1$};
\draw[black, thick, smooth, domain=-1.1:1.1] plot (\x, {-\x*\x+1});
\draw[black](0.2,0.5) node{$D$};
```

$f_X(x)=\dfrac{5}{4}\int_0^{1-x^2}x^2+y\,\textrm{d}y=\dfrac{5}{4}\left(x^2y+\dfrac{y^2}{2}\right)\bigg\vert_0^{1-x^2}=-\dfrac{5}{8}x^4+\dfrac{5}{8}$。

$f_Y(y)=2\dfrac{5}{4}\int_0^{\sqrt{1-y}}x^2+y\,\textrm{d}x=\dfrac{5}{2}\left(\dfrac{x^3}{3}+yx\right)\bigg\vert_0^{\sqrt{1-y}}=\dfrac{5}{6}(1-y)\sqrt{1-y}+\dfrac{5}{2}y\sqrt{1-y}$。

#### 二维均匀分布

#### 二维正态分布

概率密度为：

{\fontsize{8.2pt}{10pt}$f(x,y)=\dfrac{1}{2\pi\sigma_1\sigma_2\sqrt{1-\rho^2}}\exp\left{-\dfrac{1}{2(1-\rho^2)}\left[\left(\dfrac{x-\mu_1}{\sigma_1}\right)^2-2\rho\left(\dfrac{x-\mu_1}{\sigma_1}\right)\left(\dfrac{y-\mu_2}{\sigma_2}\right)+\left(\dfrac{y-\mu_2}{\sigma_2}\right)^2\right]\right}$}

其中$\mu_1,\mu_2\in R$，$\sigma_1,\sigma_2>0$，$-1<\rho<1$。

##### 正态分布性质

 \leavevmode 

**例题：**$(X,Y)\sim N(\mu_1,\mu_2;\sigma_1^2,\sigma_2^2;0)$，分布函数为$F(x,y)$，已知$F(\mu_1,y)=\dfrac{1}{4}$，求$y$。

解：当$\rho=0$时，$F(X,Y)=\dfrac{1}{2\pi\sigma_1\sigma_2}e^{-\frac{1}{2}\left[\left(\frac{x-\mu_1}{\sigma_1}\right)^2+\left(\frac{y-\mu_2}{\sigma_2}\right)^2\right]}\\=F_X(x)F_Y(y)$，即$XY$相互独立。

$X\sim N(\mu_1,\sigma_1)$，$Y\sim N(\mu_2,\sigma_2)$，$F_X(\mu_1)=P{X\leqslant\mu_1}=\dfrac{1}{2}$。

$F(\mu_1,y)=F_X(\mu_1)F_Y(y)=\dfrac{1}{2}F_Y(y)=\dfrac{1}{4}$，则$F_Y(y)=\dfrac{1}{2}$，即根据性质$y=\mu_2$。

##### 标准正态化

 \leavevmode 

$F(x)=P{X\leqslant x}=P\left{\dfrac{X-\mu}{\sigma}\leqslant\dfrac{x-\mu}{\sigma}\right}=\varPhi\left(\dfrac{x-\mu}{\sigma}\right)$。

即将$XY$的相关系数消去。

**例题：**设随机变量$(X,Y)$的分布函数为$\varPhi(2x+1)\cdot\varPhi(2y-1)$，其中$\varPhi(x)$为标准正态分布函数，求$(X,Y)$的分布函数。

解：由分布函数为$\varPhi(2x+1)\varPhi(2y-1)$是$X$的分布函数和$Y$的分布函数的乘积，所以可知$XY$相互独立。

所以根据标准化公式：$\varPhi(2x+1)\cdot\varPhi(2y-1)=\varPhi\left(\dfrac{x+\dfrac{1}{2}}{\dfrac{1}{2}}\right)\varPhi\left(\dfrac{y-\dfrac{1}{2}}{\dfrac{1}{2}}\right)$。

$\therefore(X,Y)\sim N\left(-\dfrac{1}{2},\dfrac{1}{2};\dfrac{1}{4},\dfrac{1}{4};0\right)$。

### 二维随机变量函数分布

#### 离散型

#### 连续型

可以使用卷积公式法和分布函数法两种。

##### 和的分布

 \leavevmode 

**例题：**随机变量$(X,Y)$的概率密度函数$f(x,y)=\left{\begin{array}{ll}
    e^{-y}, & 0<x<y \\
    0, \text{其他}
\end{array}\right.$，求$P{X+Y\leqslant1}$。

解：根据$X+Y\leqslant1$和$0<x<y$划分区域：

```tikz
\draw[-latex](-0.25,0) -- (1.25,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black](1,-0.15) node{$1$};
\draw[black](1,0) -- (0,1) node[left]{$1$};
\draw[black](0,0) -- (1,1);
\draw[black, densely dashed](0.5,0.5) -- (0.5,0) node[below]{$\dfrac{1}{2}$};
\filldraw [fill=gray!20] (0.5,0.5) -- (0,1) -- (0,0) -- (0.5,0.5);
\draw[black](0.2,0.5) node{$D$};
```

    其中积分区域$D$如图所示，所以$P{X+Y\leqslant1}=\iint\limits_De^{-y}\,\textrm{d}x\textrm{d}y=\int_0^{\frac{1}{2}}\textrm{d}x\int_x^{1-x}e^{-y}\,\textrm{d}y=\int_0^{\frac{1}{2}}(e^{-x}-e^{x-1})\textrm{d}x=1+e^{-1}-2e^{-\frac{1}{2}}$。

##### 差的分布

 \leavevmode 

**例题：**设$X\sim N(\mu,\sigma_1^2)$，$Y\sim N(2\mu,\sigma_2^2)$，$XY$相互独立，已知$P{X-Y\geqslant1}=\dfrac{1}{2}$，求$\mu$。

解：若$X\sim N(\mu,\sigma_1^2)$，$Y\sim N(2\mu,\sigma_2^2)$，则$X-Y\sim(-\mu,\sigma_1^2-\sigma_2^2)$。则$X-Y$的均值为$-\mu$，即其图像的对称轴为$-\mu$。

又$P{X-Y\geqslant1}=\dfrac{1}{2}$，则$X-Y$在$1$这里均分，则对称轴为$1$，即$\mu=-1$。

#### 混合型

使用全概率公式根据离散变量进行概率拆分。

**例题：**设随机变量$X_1$和$X_2$相互独立，已知$X_1\sim B\left(1,\dfrac{3}{4}\right)$，$X_2$的分布函数为$F(x)$，求$Y=X_1+X_2$的分布函数$F_Y(y)$。

解：已知$X_1\sim B\left(1,\dfrac{3}{4}\right)$，$X_2$的分布函数为$F(x)$，则$Y$为混合型。

则$P{X_1=0}=C_1^0\dfrac{3}{4}^0\dfrac{1}{4}^1=\dfrac{1}{4}$，$P{X_1=1}=C_1^1\dfrac{3}{4}^1\dfrac{1}{4}^0=\dfrac{3}{4}$。

$F_Y(y)=P{X_1+X_2\leqslant y}=P{X_1+X_2\leqslant y|X_1=0}P{X_1=0}+P{X_1+X_2\leqslant y|X_1=1}P{X_1=1}=P{X_2\leqslant y|X_1=0}P{X_1=0}+P{1+X_2\leqslant y|X_1=1}P{X_1=1}$，由相互独立性$=\dfrac{1}{4}\cdot P{X_2\leqslant y}+\dfrac{3}{4}\cdot P{X_2\leqslant y-1}$。

根据分布函数定义，则$F_Y(y)=\dfrac{1}{4}\cdot F(y)+\dfrac{3}{4}\cdot F(y-1)$。

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\exercise\3-digital-features\digital-features.tex`

## 一维随机变量数字特征

### 数学期望

#### 离散型随机变量

##### 分布律变换

 \leavevmode 

可以根据随机变量分布律的形式拟合出已知的离散型随机变量分布，从而得到已知的期望。

**例题：**设随机变量$X$的分布律为$P{X=k}=\dfrac{1}{2^kk!(\sqrt{e}-1)}$，$k=1,2,\cdots$，求$EX$。

解：查看分布律中含有$k!$的形式，所以可以考虑转换为泊松分布。泊松分布的标准形式是$\dfrac{\lambda^k}{k!}e^{-\lambda}$。

$P{X=k}=\dfrac{1}{2^kk!(\sqrt{e}-1)}=\dfrac{\sqrt{e}}{\sqrt{e}-1}\dfrac{\left(\frac{1}{2}\right)^k}{k!}e^{-\frac{1}{2}}$，$X\sim\dfrac{\sqrt{e}}{\sqrt{e}-1}P\left(\dfrac{1}{2}\right)$。

$\therefore EX=\dfrac{\sqrt{e}}{2\sqrt{e}-2}$。

##### 定义

 \leavevmode 

对于已知$E(X)$和$X$的分布，要求$E(f(x))$的值，此时很难拟合到已知分布律，所以就需要按照离散随机变量的期望定义来计算。注意虽然$f(x)$对于$x$是变化了，但是对应的概率是不变的。

**例题：**已知$X\sim P(\lambda)$，求$E(X)E\left(\dfrac{1}{1+X}\right)$。

解：已知$X\sim P(\lambda)$，则$E(X)=\lambda$。而$E\left(\dfrac{1}{1+X}\right)$无法通过拟合求出，所以就要用到期望的定义。

$E(X)E\left(\dfrac{1}{1+X}\right)=\lambda\cdot\sum\limits_{k=0}^\infty\dfrac{1}{1+k}\dfrac{\lambda^k}{k!}e^{-\lambda}=\lambda\cdot\sum\limits_{k=0}^\infty\dfrac{\lambda^k}{(k+1)!}e^{-\lambda}=\sum\limits_{k=0}^\infty\dfrac{\lambda^{k+1}}{(k+1)!}e^{-\lambda}\\=\sum\limits_{i=1}^\infty\dfrac{\lambda^i}{i!}e^{-\lambda}=\sum\limits_{i=0}^\infty\dfrac{\lambda^i}{i!}e^{-\lambda}-\dfrac{\lambda^0}{0!}e^{-\lambda}=1-e^{-\lambda}$。（$\sum\limits_{i=0}^\infty\dfrac{\lambda^i}{i!}e^{-\lambda}$为概率和等于1）

#### 连续型随机变量

基本上都是以$\int_{-\infty}^{+\infty}f(x)x\,\textrm{d}x$的变式进行计算。

##### 概率密度

 \leavevmode 

给出$X$概率密度。

**例题：**连续型随机变量$X$的概率密度为$f(x)=\dfrac{1}{\pi(1+x^2)}$（$-\infty<x<+\infty$），求$EX$。

解：$EX=\int_{-\infty}^{+\infty}xf(x)\,\textrm{d}x=\int_{-\infty}^{+\infty}x\dfrac{1}{\pi(1+x^2)}\textrm{d}x=\dfrac{1}{2\pi}\int_{-\infty}^{+\infty}\dfrac{\textrm{d}(1+x^2)}{1+x^2}=\dfrac{1}{2pi}\ln(^1+x^2)|_{-\infty}^{+\infty}$。发散，所以不存在。

##### 概率密度函数

 \leavevmode 

给出$X$概率密度与$X$的相关函数。

**例题：**连续型随机变量$X$的概率密度为$f(x)=\dfrac{1}{\pi(1+x^2)}$（$-\infty<x<+\infty$），求$E(\min{\vert X\vert,1})$。

解：$E(\min{\vert X\vert,1})=\displaystyle{\int_{-\infty}^{+\infty}}\min{\vert x\vert,1}\dfrac{1}{\pi(1+x^2)}\textrm{d}x=\dfrac{2}{\pi}\int_0^{+\infty}\min{x,1}$\$\dfrac{1}{1+x^2}\textrm{d}x=\dfrac{2}{\pi}\displaystyle{\int_0^1}x\dfrac{1}{1+x^2}\textrm{d}x+\dfrac{2}{\pi}\int_1^{+\infty}1\cdot\dfrac{1}{1+x^2}\textrm{d}x=\dfrac{1}{\pi}\ln(1+x^2)|_0^1+\dfrac{2}{\pi}\arctan x|_1^{+\infty}$\$=\dfrac{1}{\pi}\ln2+\dfrac{1}{2}$。

##### 分布函数

 \leavevmode 

给出$X$分布与$X$的相关函数。

**例题：**随机变量$X\sim N(0,1)$，求$E[(X-2)^2e^{2X}]$。

解：$E[(X-2)^2e^{2X}]=\int_{-\infty}^{+\infty}(x-2)^2e^{2x}\dfrac{1}{\sqrt{2\pi}}e^{-\frac{x^2}{2}}\,\textrm{d}x\\=e^2\int_{-\infty}^{+\infty}(x-2)^2\dfrac{1}{\sqrt{2\pi}}e^{-\frac{(x-2)^2}{2}}\,\textrm{d}x=e^2\int_{-\infty}^{+\infty}t^2\dfrac{1}{\sqrt{2\pi}}e^{-\frac{t^2}{2}}\,\textrm{d}t=e^2E(t^2)=e^2[DX+(EX)^2]=e^2(1+0^2)=e^2$。

#### 抽象概率密度

主要是判断概率密度函数和期望之间的关系。期望的积分形式中的上下限与期望值无关，即如果改变期望的积分上下限那么其期望值是不确定的，只有概率密度变化才能算出具体的值。

**例题：**设随机变量$X$的概率密度函数为$f(x)$，$E(X)=a$，判断$\int_{-\infty}^{+\infty}xf(x+a)\,\textrm{d}x=0$，$\int_{-\infty}^axf(x)\,\textrm{d}x=\dfrac{1}{2}$。

解：由于$E(X)=a$，则$\int_{-\infty}^{+\infty}xf(x)\,\textrm{d}x=a$。

对于$\int_{-\infty}^{+\infty}xf(x+a)\,\textrm{d}x=0$，令$x+a=t$，$x=t-a$，所以代入$\int_{-\infty}^{+\infty}(t-a)f(t)\,\textrm{d}(t-a)=\int_{-\infty}^{+\infty}tf(t)\,\textrm{d}t-a\int_{-\infty}^{+\infty}f(t)\,\textrm{d}t=a-a=0$，所以成立。

对于$\int_{-\infty}^axf(x)\,\textrm{d}x=\dfrac{1}{2}$，其上下限变化，相当于积分值面积的底长是不确定的，$a$表示的是平均面积，这根底长的一半无关，所以不成立。

### 方差

#### 方差关系

**例题：**相互独立的随机变量$X_1,X_2,\cdots,X_n$具有相同的方差$\sigma^2>0$，设$\overline{X}=\dfrac{1}{n}\sum\limits_{i=1}^nX_i$，求$D(X_1-\overline{X})$。

解：由题已知$DX_i=\sigma_2$。

$D(X_1-\overline{X})=D\left(X_1-\dfrac{1}{n}\sum\limits_{i=1}^nX_i\right)=D\left(\dfrac{n-1}{n}X_1-\dfrac{1}{n}\sum\limits_{i=2}^nX_i\right)=\left(\dfrac{n-1}{n}\right)^2\\DX_1+\dfrac{1}{n^2}\sum\limits_{i=2}^nDX_i=\dfrac{n^2-2n+1}{n^2}\sigma^2+\dfrac{n-1}{n^2}\sigma^2=\dfrac{n-1}{n}\sigma^2$。

#### 期望关系

**例题：**已知随机变量$X_1$，$X_2$相互独立，且都服从正态分布$N(\mu,\sigma^2)$（$\sigma>0$），求$D(X_1X_2)$。

解：$X_1$，$X_2$服从$N(\mu,\sigma^2)$，则$EX_1=EX_2=\mu$。

$D(X_1X_2)=E[(X_1X_2)^2]-[E(X_1X_2)]^2=E(X_1^2X_2^2)-(EX_1EX_2)^2$。

若$X_1$，$X_2$相互独立则$X_1^2$，$X_2^2$相互独立，则$=EX_1^2EX_2^2-\mu^4$。

又$EX_1^2=EX_2^2=DX_1+(EX_1)^2=DX_2+(EX_2)^2=\sigma^2+\mu^2$。

$(\sigma^2+\mu^2)^2-\mu^4=\sigma^4+2\sigma^2\mu^2$。

### 切比雪夫不等式

$P{\vert X-EX\vert\leqslant\epsilon}\leqslant\dfrac{DX}{\epsilon^2}$或$P{\vert X-EX\vert<\epsilon}\geqslant1-\dfrac{DX}{\epsilon^2}$。

## 二维随机变量数字特征

### 协方差

$Cov(X,Y)=E(XY)-E(X)E(Y)$。

#### 性质

**例题：**已知$XY$的相关系数$\rho_{XY}\neq0$，设$Z=aX+b$，$ab$为常数，则求出$\rho_{XY}=\rho_{YZ}$成立的充要条件。

解：由于$Cov(Y,Z)=Cov(Y,aX+b)=aCov(Y,X)=aCov(X,Y)$，$DZ=D(aX+b)=a^2Dx$。

$\rho_{YZ}=\dfrac{Cov(Y,Z)}{\sqrt{DY}\sqrt{DZ}}=\dfrac{aCov(X,Y)}{\sqrt{DY}\sqrt{a^2DX}}=\dfrac{a}{\vert a\vert}\rho_{XY}$，所以相等的条件是$\dfrac{a}{\vert a\vert}=1$，即$a>0$。

**例题：**设随机变量$X_1,X_2,\cdots,X_n$独立同分布，且方差$\sigma^2>0$，$Y_1=\sum\limits_{i=2}^nX_i$和$Y_2=\sum\limits_{j=1}^{n-1}X_j$，求$Y_1$和$Y_n$的协方差$Cov(Y_1,Y_n)$。

解：$\because Y_1=\sum\limits_{i=2}^nX_i$，$Y_2=\sum\limits_{j=1}^{n-1}X_j$，$DX_i=\sigma^2$。

## 独立性与相关性

独立范围小于不相关范围。所以我们一般先用数字特征判断相关性再用分布判断独立性。

$Cov(X,Y)=E(XY)-EXEY\left{\begin{array}{l}
    \neq0\Leftrightarrow XY\text{相关}\Rightarrow X\text{与}Y\text{不独立} \\
    =0\Leftrightarrow XY\text{不相关，分布}\left{\begin{array}{l}
        XY\text{独立} \\
        XY\text{不独立} \\
    \end{array}\right.
\end{array}\right.$

且如果服从二维正态分布，则$XY$独立与不相关等价。

### 独立性

通过分布来确定独立性。如独立条件是$f(x,y)=f_X(x)f_Y(y)$，$P{X=x_i,Y=y_j}=P{X=x_i}P{Y=y_j}$。

### 相关性

通过数字特征来判断相关性。如不相关性条件是$\rho_{XY}=0$、$Cov(X,Y)=0$、$E(XY)=EXEY$、$D(X\pm Y)=DX+DY$。

## 切比雪夫不等式

切比雪夫不等式用于估算随机变量在区间的概率，证明收敛性问题。

### 区间概率

常用变式$P{\vert Z-EZ\vert\geqslant\epsilon}\leqslant\dfrac{DZ}{\epsilon^2}$或$P{\vert Z-EZ\vert<\epsilon}\geqslant1-\dfrac{DZ}{\epsilon^2}$，$Z=f(X)$。

**例题：**已知随机变量$XY$，$EX=EY=2$、$DX=1$、$DY=4$，$\rho_{XY}=0.5$，估计概率$P{\vert X-Y\vert\geqslant6}$。

解：已知$\rho_{XY}=0.5=\dfrac{Cov(X,Y)}{\sqrt{DX}\sqrt{DY}}=\dfrac{Cov(X,Y)}{2}$，$Cov(X,Y)=1=E(XY)-EXEY$，$E(XY)=5$。

令$X-Y=Z$，$EZ=EX-EY=0$，$DZ=DX+DY-2Cov(X,Y)=1+4-2=3$。

取$\epsilon=6$，由切比雪夫不等式得$P{\vert X-Y\vert\geqslant6}=P{\vert Z-0\vert\geqslant6}\leqslant\dfrac{DZ}{\epsilon^2}=\dfrac{3}{6^2}=\dfrac{1}{12}$。

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\exercise\4-law-of-large-numbers-and-central-limit-theorem\law-of-large-numbers-and-central-limit-theorem.tex`

## 大数定律

## 中心极限定理

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\exercise\5-mathematical-statistics\mathematical-statistics.tex`

## 统计量

利用期望和方差等数学特征之间的关系进行计算统计量，往往以$\sum\limits_{i=1}^nX_i$或类似的形式。

**例题：**已知总体$X$的期望为$EX=0$，方差$DX=\sigma^2$。从总体抽取容量为$n$的简单随机样本，其均值和方差分别为$\overline{X}$，$S^2$。记$S_k^2=\dfrac{n}{k}\overline{X}^2+\dfrac{1}{k}S^2$（$k=1,2,3,4$），则()。

$A.E(S_1^2)=\sigma^2$$B.E(S_2^2)=\sigma^2$

$C.E(S_3^2)=\sigma^2$$D.E(S_4^2)=\sigma^2$

解：$E(S_k^2)=E\left(\dfrac{n}{k}\overline{X}^2+\dfrac{1}{k}S^2\right)=\dfrac{n}{k}E\overline{X}^2+\dfrac{1}{k}E(S^2)=\dfrac{n}{k}((E\overline{X})^2+D\overline{X})+\dfrac{1}{k}E(S^2)=\dfrac{n}{k}\left(0+\dfrac{\sigma^2}{n}\right)+\dfrac{1}{k}\sigma^2=\dfrac{2\sigma^2}{k}$，$\therefore k=2$。

**例题：**设$X_i$为来自总体$E(\lambda)$（$\lambda>0$）的简单随机样本，记统计量$T=\dfrac{1}{n}\sum\limits_{i=1}^nX_i^2$，求$ET$。

解：$ET=E\dfrac{1}{n}\sum\limits_{i=1}^nX_i^2=\dfrac{1}{n}\sum\limits_{i=1}^nEX_i^2=\dfrac{1}{n}\sum\limits_{i=1}^n(DX_i+E^2X_i)=\dfrac{1}{n}\sum\limits_{i=1}^n\left(\dfrac{1}{\lambda^2}+\dfrac{1}{\lambda^2}\right)\\=\dfrac{1}{n}\cdot\dfrac{2n}{\lambda^2}=\dfrac{2}{\lambda^2}$。

**例题：**设$X_i$为来自总体$X$的简单随机样本，而$X\sim B\left(1,\dfrac{1}{2}\right)$。记$\overline{X}=\dfrac{1}{n}\sum\limits_{i=1}^nX_i$，求$P\left{\overline{X}=\dfrac{k}{n}\right}$。（$0\leqslant k\leqslant n$）

解：$\because X\sim B\left(1,\dfrac{1}{2}\right)$，$\therefore\sum\limits_{i=1}^nX_i\sim B\left(n,\dfrac{1}{2}\right)$。

$P\left{\overline{X}=\dfrac{k}{n}\right}=P\left{\dfrac{1}{n}\sum\limits_{i=1}^nX_i=\dfrac{k}{n}\right}=P\left{\sum\limits_{i=1}^nX_i=k\right}=C_n^k\left(\dfrac{1}{2}\right)^k\left(\dfrac{1}{2}\right)^{n-k}\\=C_n^k\cdot\left(\dfrac{1}{2}\right)^n$。

## 三大分布

### \texorpdfstring{$\chi^2$分布

{}}

**例题：**设$X_1,X_2,X_3,X_4$是来自正态总体$N(0,4)$的简单随机样本，记$X=a(X_1-2X_2)^2+b(3X_3-4X_4)^2$。求$X$服从$\chi^2$分布下的参数与自由度。

解：若$X_1,X_2,X_3,X_4$同一个正态分布，所以$EX_1=EX_2=EX_3=EX_4=0$，$DX_1=DX_2=DX_3=DX_4=4$。

$E(X_1-2X_2)=EX_1-2EX_2=0$，$D(X_1-2X_2)=DX_1-4DX_2=20$。

$\therefore X_1-2X_2\sim N(0,20)$，同理$3X_3-4X_4\sim N(0,100)$。

对其标准化：$\dfrac{X_1-2X_2-0}{\sqrt{20}}\sim N(0,1)$，$\dfrac{3X_3-4X_4-0}{\sqrt{100}}\sim N(0,1)$。

若要让$X$满足$\chi^2$分布，则要将$a(X_1-2X_2)^2+b(3X_3-4X_4)^2$两项标准化。

$\therefore\dfrac{(X_1-2X_2)^2}{20}+\dfrac{(3X_3-4X_4)^2}{100}\sim\chi^2(2)$，所以$a=\dfrac{1}{20}$，$b=\dfrac{1}{100}$。

### \texorpdfstring{$t$分布

{}}

**例题：**设$X_1,X_2,\cdots,X_8$是来自正态总体$N(0,3^2)$的简单随机样本，则统计量$Y=\dfrac{X_1+X_2+X_3+X_4}{\sqrt{X_5^2+X_6^2+X_7^2+X_8^2}}$服从什么分布？

解：$\because X_1,\cdots,X_8\sim N(0,9)$，$\therefore X_1+X_2+X_3+X_4\sim N(0,36)$。

$\therefore\dfrac{X_1+X_2+X_3+X_4-0}{6}\sim N(0,1)$。

$\dfrac{X_5^2+X_6^2+X_7^2+X_8^2}{9}=\left(\dfrac{X_5-0}{3}\right)^2+\left(\dfrac{X_6-0}{3}\right)^2+\left(\dfrac{X_7-0}{3}\right)^2+\left(\dfrac{X_8-0}{3}\right)^2$\$\sim\chi^2(4)$

$\therefore\dfrac{\dfrac{X_1+X_2+X_3+X_4-0}{6}}{\sqrt{\dfrac{X_5^2+X_6^2+X_7^2+X_8^2}{9}/4}}=\dfrac{X_1+X_2+X_3+X_4}{\sqrt{X_5^2+X_6^2+X_7^2+X_8^2}}\sim t(4)$。

### \texorpdfstring{$F$分布

{}}

**例题：**设$X_1,X_2,\cdots,X_15$是来自正态总体$N(0,3^2)$的简单随机样本，则统计量$Y=\dfrac{X_1^2+X_2^2+\cdots+X_{10}^2}{2X_{11}^2+X_{12}^2+\cdots+X_{15}^2}$服从什么分布？

解：$\because\dfrac{X_i-0}{3}\sim N(0,1)$，$\left(\dfrac{X_i-0}{3}\right)^2=\dfrac{x_i^2}{9}\sim\chi^2(1)$。

$\therefore\dfrac{X_1^2+X_2^2+\cdots+X_{10}^2}{9}\sim\chi^2(10)$，$\dfrac{X_{11}^2+X_{12}^2+\cdots+X_{15}^2}{9}\sim\chi^2(5)$。

$\therefore\dfrac{\dfrac{X_1^2+X_2^2+\cdots+X_{10}^2}{9}/10}{\dfrac{X_{11}^2+X_{12}^2+\cdots+X_{15}^2}{9}/5}=\dfrac{X_1^2+X_2^2+\cdots+X_{10}^2}{2X_{11}^2+X_{12}^2+\cdots+X_{15}^2}=Y\sim F(10,5)$。

**例题：**已知$(X,Y)$的概率分布函数为$f(x,y)=\dfrac{1}{2\pi}e^{-\frac{1}{2}(x^2+y^2-2y+1)}$，$x,y\in R$，求$\dfrac{X^2}{(Y-1)^2}$的分布。

解：$f(x,y)=\dfrac{1}{2\pi}e^{-\frac{1}{2}(x^2+y^2-2y+1)}=\dfrac{1}{2\pi}e^{-\frac{1}{2}(x^2+(y-1)^2)}$，所以根据二维正态分布的形式，得到$(X,Y)\sim(0,1;1,1;0)$。

即$X\sim\varPhi(x)$，$Y-1\sim\varPhi(x)$，$\therefore X^2\sim\chi^2(1)$，$(Y-1)^2\sim\chi^2(1)$，$\therefore\dfrac{X^2}{(Y-1)^2}\sim F(1,1)$。

### 函数分布

**例题：**设随机变量$X\sim t(n)$，$Y\sim F(1,n)$，常数$C$使得$P{X>C}=0.6$，求$P{Y>C^2}$。

解：$X\sim t(n)$，则$X=\dfrac{X_1}{\sqrt{Y_1/n}}\sim t(n)$，其中$X_1\sim N(0,1)$，$Y_1\sim\chi^2(n)$。

$\therefore X^2=\dfrac{X_1^2}{Y_1/n}=\dfrac{X_1^2/1}{Y_1/n}\sim\dfrac{\chi^2(1)/1}{\chi^2(n)/n}=F(1,n)$。

又$P{Y>C^2}=1-P{Y\leqslant C^2}$。$P{X^2>C^2}=1-P{X^2\leqslant C^2}$。

又$P{X^2\leqslant C^2}=P{-C\leqslant X\leqslant C}$，根据偶函数性质$=0.2$。

$\therefore P{X^2>C^2}=0.8$。

## 参数估计

### 矩估计

基本方法就是$EX=\dfrac{1}{n}\sum\limits_{i=1}^nX_i$。

如果只有一个参数就使用一阶矩，如果有两个参数就使用二阶矩，一般不会超过两个未知数。

即$EX=\dfrac{1}{n}\sum\limits_{i=1}^nX_i=\overline{X}=\hat{\mu}$，$EX^2=\dfrac{1}{n}\sum\limits_{i=1}^nX_i^2=\hat{\sigma}^2+\hat{\mu}^2$。

$\hat{\sigma}^2=EX^2-(EX)^2=\dfrac{1}{n}\sum\limits_{i=1}^nX_i^2-\overline{X}^2=\dfrac{1}{n}\sum\limits_{i=1}^n(X_i-\overline{X})^2$。

#### 一阶矩

#### 二阶矩

**例题：**设$X_i$为来自区间$[-a,a]$上均匀分布的总体$X$的简单随机样本，求$a$的矩估计量。

解：首先矩估计就是$E(X^k)=\dfrac{1}{n}\sum\limits_{i=1}^nX_i^k$。

又对于均匀分布$X_i\sim U(-a,a)$，$EX=\dfrac{a+b}{2}=0$，$DX=\dfrac{(b-a)^2}{12}=\dfrac{a^2}{3}$。

所以$EX$不含有$a$，使用二阶矩$EX^2=DX+E^2X=\dfrac{a^2}{3}=\dfrac{1}{n}\sum\limits_{i=1}^nX_i^2$。

解得$a=\sqrt{\dfrac{3}{n}\sum\limits_{i=1}^nX_i^2}$。

### 最大似然估计

步骤：写出概率函数或密度函数；写出似然函数（代入观测值$x_i$并连乘）；两边取对数；求导数并令为0求出表达式。

#### 离散型

**例题：**设总体$X$的概率分布为：

| $X$ | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| $P$ | $\theta^2$ | $2\theta(1-\theta)$ | $\theta^2$ | $1-2\theta$ |
 

其中$\theta\int\left(0,\dfrac{1}{2}\right)$为未知参数，从总体$X$中抽取容量为8的一组样本，其样本值为3，1，3，0，3，1，2，3。求$\theta$的最大似然估计值。

解：

根据样本值，可以得出：

| $X$ | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| 次数 | 1 | 2 | 1 | 4 |
 

将所有的概率相乘：$L(\theta)l=(1-2\theta)^4[2\theta(1-\theta)]^2\cdot\theta^2\cdot\theta^2=4\theta^6(1-\theta)^2(1-2\theta)^4$。

对其求对数：$\ln L(\theta)=\ln4+6\ln\theta+2\ln(1-\theta)+4\ln(1-2\theta)$。

对其求导：$\dfrac{\textrm{d}\ln L(\theta)}{\textrm{d}\theta}=\dfrac{6}{\theta}-\dfrac{2}{1-\theta}-\dfrac{8}{1-2\theta}=0$。解得$\theta=\dfrac{7\pm\sqrt{13}}{12}$。

$0<\theta<\dfrac{1}{2}$，舍去正值，得到$\hat{\theta}=\dfrac{7-\sqrt{13}}{12}$。

#### 连续型

**例题：**设随机变量$X$在区间$[0,\theta]$上服从均匀分布，$X_1,X_2,\cdots,X_n$是来自$X$的简单随机样本，求$\theta$的最大似然估计量$\hat{\theta}$

解：$X\sim U(0,\theta)$，$f(x)=\left{\begin{array}{ll}
    \dfrac{1}{\theta}, & 0<x<\theta \\
    0, & \text{其他}
\end{array}\right.$，$L(\theta)=\left{\begin{array}{ll}
    \dfrac{1}{\theta^n}, & 0<x_i<\theta \\
    0, & \text{其他}
\end{array}\right.$。

求$\hat{\theta}$即求$L(\theta)$的最大值，$\theta$的最小值。又必然$0<x_i<\theta$。

所以$\hat{\theta}=\max x_i$，即$\theta$的最大似然估计为$\max\limits_{1\leqslant i\leqslant n}X_i$。

（取最大值而不是最小值是因为为保证所有$x_i$都在定义域上，$0<x_i<\theta$，所以要求$\theta>\max x_i$）

**例题：**设$X_1,X_2,\cdots X_n$是来自总体$X$的简单随机样本，$X$的概率密度函数$f(x)=\dfrac{1}{2\lambda}e^{-\frac{\vert x\vert}{\lambda}}$，$x\in R$，$\lambda>0$，求$\lambda$的最大似然估计量$\hat{\lambda}$。

解：$\because f(x)=\dfrac{1}{2\lambda}e^{-\frac{\vert x\vert}{\lambda}}$，$\therefore L(\lambda)=\prod\limits_{i=1}^n\dfrac{1}{2\lambda}e^{-\frac{\vert x\vert}{\lambda}}=\left(\dfrac{1}{2\lambda}\right)^ne^{-\frac{1}{\lambda}\sum\limits_{i=1}^n\vert x_i\vert}$。

$\ln L(\lambda)=-n\ln2-n\ln\lambda-\dfrac{1}{\lambda}\sum\limits_{i=1}^n\vert x_i\vert$，$\dfrac{\textrm{d}\ln L(\lambda)}{\textrm{d}\lambda}=-\dfrac{n}{\lambda}+\dfrac{1}{\lambda^2}\sum\limits_{i=1}^n\vert x_i\vert$。

令$\dfrac{\textrm{d}\ln L(\lambda)}{\textrm{d}\lambda}=0$，则$\dfrac{n}{\lambda}=\dfrac{1}{\lambda^2}\sum\limits_{i=1}^n\vert x_i\vert$，解得$\lambda=\dfrac{1}{n}\sum\limits_{i=1}^n\vert x_i\vert$。

即$\hat{\lambda}=\dfrac{1}{n}\sum\limits_{i=1}^n\vert X_i\vert$。

## 估计量评价标准

### 无偏性

$E\hat{\theta}=\theta$。

### 有效性

$D\hat{\theta_1}<D\hat{\theta_2}$。

### 一致性

## 置信区间

### 方差已知

**例题：**一批零件的长度服从正态分布$N(\mu,\sigma^2)$，其中$\mu,\sigma^2$均未知。现从中随机抽取16个零件，测得样本均值$\overline{x}=20cm$，样本标准差为$s=1cm$，求$\mu$的置信水平为0.90的置信区间。

解：$\sigma$未知，所以使用$s$来求置信空间。

置信空间为$(\overline{X}-t_\frac{\alpha}{2}(n-1)\dfrac{S}{\sqrt{n}},\overline{X}+t_\frac{\alpha}{2}(n-1)\dfrac{S}{\sqrt{n}})$。

已知$\overline{x}=20$，$s=1$，$n=16$，$\alpha=1-0.90=0.1$。

所以置信空间为$\left(20-\dfrac{1}{4}t_{0.05}(15),20+\dfrac{1}{4}t_{0.05}(15)\right)$。

### 方差未知

**例题：**设某群人的年龄$X\sim N(\mu,\sigma^2)$，随机了解到五个人的年龄：39，54，61，72，59，求均值$\mu$的置信度为$0.95$的置信区间。

解：由于$\sigma$未知，所以使用样本方差，$\dfrac{\overline{X}-\mu}{S/\sqrt{n}}\sim t(n-1)$。

其中置信区间为$\left(\overline{X}-\dfrac{S}{\sqrt{n}}t_{0.025}(n-1),\overline{X}+\dfrac{S}{\sqrt{n}}t_{0.025}(n-1)\right)$。

又$\overline{x}=\dfrac{1}{5}(39+54+61+72+59)=57$，$S=\sqrt{\dfrac{1}{n-1}\sum\limits_{i=1}^5(x_i-\overline{x})}=12$。

其中$t_{0.025}(n-1)=t_{0.025}(4)=2.7764$，所以代入得到$(42.13,71,87)$。

## 假设检验

**例题：**设考试成绩服从正态分布，随机抽取36位考生成绩，平均分为66.5分，标准差为15分。在显著性水平0.05下是否可以认为这次考试的平均水平为70分。

解：首先提出假设$H_0:\mu=70$，$H_1:\mu\neq70$。

将$X$使用样本标准差进行标准化：$T=\dfrac{\overline{X}-\mu}{S/\sqrt{n}}\sim t(n-1)$。

给定显著性水平$0.05$，写出拒绝域$T<-t_{\frac{\alpha}{2}}(n-1)$或$T>t_{\frac{\alpha}{2}}(n-1)$。

代入计算统计量，$\vert T\vert=\left\vert\dfrac{\overline{X}-\mu}{S/\sqrt{n}}\right\vert=\left\vert\dfrac{66.5-70}{15/6}\right\vert=1.4$。

又$t_{\frac{\alpha}{2}}(n-1)=t_{0.05}(35)=2.0301>1.4$不在拒绝域内，所以接受原假设。

即可以认为平均水平为70分。

**例题：**设$X_1,X_2,\cdots,X_{36}$是取自正态总体$N(\mu,0.04)$的简单随机样本，其中$\mu$为未知参数，即$\overline{X}=\dfrac{1}{36}\sum\limits_{i=1}^{36}X_i$，若对于检验问题$H_0:\mu\leqslant0.5$，$H_1:\mu>0.5$在显著性水平$\alpha=0.05$，取得检验拒绝域$D={(x_1,x_2,\cdots,x_{36}):\overline{x}>C}$，求$C$。

解：当$H_0$成立，则$X\sim N(0.5,0.04)$，$\overline{X}\sim N(0.5,0.04\div36)=N\left(\dfrac{1}{2},\dfrac{1}{900}\right)$。

$\alpha=0.05=P{$拒绝$H_0|H_0$成立$}=P{\overline{X}>C}=1-P{\overline{X}\leqslant C}=1-\varPhi((C-0.5)\times30)=1-\varPhi(30C-15)$。

$\therefore\varPhi(30C-15)=0.95=\varPhi(1.645)$，即$30C-15=1.645$，$C=0.5548$。

**例题：**已知某机器生产出来的零件长度$X$（单位：$cm$）服从正态分布$N(\mu,\delta^2)$，现从中随意抽取容量为16的一个样本，测得样本均值$\overline{x}=10$，样本方差$s^2=0.16$，$t_{0.025}(15)=2.132$。

(1)求总体均值$\mu$置信水平为0.95的置信区间。

(2)在显著性水平$0.05$下检验假设$H_0:\mu=9.7$，$H_1:\mu\neq9.7$。

(1)解：根据公式直接解出置信空间$(10-0.1t_{0.025}(15),10+0.1t_{0.025}(15))=(9.7868,10.2132)$。

(2)解：根据假设$H_0$，得到拒绝域$(-\infty,9.4868]\cup[9.9132,+\infty)$。

又$\overline{X}=10$在拒绝域$[9.9132,+\infty)$上，所以假设$H_0$拒绝。

## 两类错误

**例题：**假定$X$是连续型随机变量，$U$是对$X$的一次观测值，关于其概率密度$f(x)$有如下假设：

$H_0:f(x)=\left{\begin{array}{ll}
    \dfrac{1}{2}, & 0\leqslant x\leqslant2 \\
    0, & \text{其他}
\end{array}\right.$，$H_1:f(x)=\left{\begin{array}{ll}
    \dfrac{x}{2}, & 0\leqslant x\leqslant2 \\
    0, & \text{其他}
\end{array}\right.$。

检验规则：当事件$V=\left{U>\dfrac{3}{2}\right}$出现时，否定假设$H_0$，接受$H_1$，求犯第一类错误概率和第二类错误概率$\alpha\beta$。

解：$\alpha=P\left{U>\dfrac{3}{2}\bigg|H_0\right}=\displaystyle{\int_\frac{3}{2}^2\dfrac{1}{2}\,\textrm{d}x=\dfrac{1}{4}}$。

$\beta=P\left{U\leqslant\dfrac{3}{2}\bigg|H_1\right}=\displaystyle{\int_0^{\frac{3}{2}}\dfrac{x}{2}\,\textrm{d}x=\dfrac{9}{16}}$。

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\knowledge\1-random-events-and-probability\random-events-and-probability.tex`

## 基本概念

### 随机试验

\textcolor{violet}{**定义：**}满足三个条件的就是随机试验：

- 试验可以在相同的条件下重复进行。
- 试验所以可能结果都是明确可知，且不止一个。
- 每次试验的结果事先不确定。

随机试验也称为**试验**，并用$E_1,E_2,\cdots$来表示。

### 随机事件

\textcolor{violet}{**定义：**}一次试验中可能出现也可能补出现的结果称为**随机事件**，简称**事件**，并用大写字母$A,B,\cdots$来表示。

必然事件\textcolor{violet}{**定义：**}每次试验中一定发生的事件，记为$\Omega$。

不可能事件\textcolor{violet}{**定义：**}每次试验中一定不发生的事件，记为$\varnothing$。

### 样本空间

随机试验的每一个不可再分的可能结果称为**样本点**，记为$\omega$，样本点的全体组成的集合称为**样本空间**或**基本事件空间**，记为$\Omega$，即$\Omega={\omega}$。

由一个样本点构成的事件称为**基本事件**。

随机事件$A$总是由若干个基本事件构成，即$A$是$\Omega$的子集。

样本点的个数就是基本事件的个数。

## 事件

### 关系

若事件$A$发生必然导致事件$B$发生，则称事件$B$**包含**事件$A$（或$A$被$B$包含），记为$A\subset B$。

如果$A\subset B$且$B\subset A$，则称事件$AB$**相等**，记为$A=B$，$AB$是由完全相同的一些试验结果构成，是同一事件表面上看来两个不同说法。

若事件在事件$A$与$B$同时发生，则称为事件$A$与$B$的**积**或**交**，记为$A\cap B$或$AB$。

有限个事件$A_1,A_2,\cdots,A_n$同时发生的事件为事件$A_1,A_2,\cdots,A_n$的积或交，记为$\bigcap\limits_{i=1}^nA_i$或$\bigcap\limits_{i=1}^\infty A_i$。

若$AB\neq\varnothing$，则称事件$AB$**相容**，否则**互不相容**或**互斥**。如果一些事件中任意两个事件都互斥，则这些事件**两两互斥**，简称互斥。

事件$AB$至少有一个发生的事件称为事件$AB$的**和**或**并**，记为$A\cup B$。

有限个事件$A_1,A_2,\cdots,A_n$至少有一个发生的事件为事件$A_1,A_2,\cdots,A_n$的和或并，记为$\bigcup\limits_{i=1}^nA_i$或$\bigcup\limits_{i=1}^\infty A_i$。

事件$A$发生而事件$B$不发生的事件为事件$AB$的**差**，记为$A-B$。

事件$A$不发生的事件为事件$A$的**逆事件**或**对立事件**，记为$\overline{A}$。

若$\bigcup\limits_{i=1}^nA_i$或$\bigcup\limits_{i=1}^\infty A_i=\Omega$，$A_iA_j=\varnothing$（对一切的$i\neq j$，$i,j=1,2,3,\cdots,n,\cdots$），则称有限个事件$A_1,A_2,\cdots,A_n$构成一个**完备事件组**。

### 运算

定义可知：$A-B=A-AB=A\overline{B}$，$B=\overline{A}$等价于$AB=\varnothing$且$A\cup B=\Omega$。

- 吸收律：若$A\subset B$，则$A\cup B=B$，$A\cap B=A$。
- 交换律：$A\cup B=B\cup A$，$A\cap B=B\cap A$。
- 结合律：$(A\cup B)\cup C=A\cup(B\cup C)$，$(A\cap B)\cap C=A\cap(B\cap C)$。
- 分配律：$A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$，$A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$，$A\cap(B-C)=(A\cap B)-(A\cap C)$。
- 对偶律（德·摩根律）：$\overline{A\cup B}=\overline{A}\cap\overline{B}$，$\overline{A\cap B}=\overline{A}\cup\overline{B}$。（长杠变短杠，开口换方向）

**例题：**判断$A-(B-C)=(A-B)\cup C$是否成立。

解：$\because A-B=A\overline{B}$，$\therefore A-(B-C)=A-B\overline{C}=A\overline{B\overline{C}}=A(\overline{B}\cup C)=A\overline{B}\cup AC=(A-B)\cup AC\neq (A-B)\cup C$。

## 概率

### 定义

- 描述性定义：将随机事件$A$发生的可能性大小的度量（非负）称为事件$A$发生的概率，记为$P(A)$。
- 统计性定义：在相同条件下做重复试验，事件$A$出现的次数$k$和总的试验次数$n$之比$\dfrac{k}{n}$，称为事件$A$在这$n$次试验中出现的**频率**，当$n$充分大时，频率将稳定与某常数$p$附近，$n$越大频率偏离这个常数$p$的可能性越小，这个常数$p$就是事件$A$的概率。
- 公理化定义：设随机试验的样本空间为$\Omega$，如果对每一个事件$A$都有一个确定的实数$P(A)$，且事件函数$P(\cdot)$满足：\ding{172}非负性：$P(A)\geqslant0$；\ding{173}规范性：$P(\Omega)=1$；\ding{174}可列可加性：对于任意个互不相容事件$A_1,A_2,\cdots,A_n$有$P(\bigcup\limits_{i=1}^\infty A_i)=\sum\limits_{i=1}^nP(A_i)$，则称$P(\cdot)$为概率，$P(A)$为事件$A$的概率。

### 概率类型

#### 古典概型

\textcolor{violet}{**定义：**}样本空间满足：\ding{172}只有有限个样本点（基本事件）；\ding{173}每个样本点（基本事件）发生的可能性一样（等可能）。

若古典概型的基本事件总数为$n$，事件$A$包含$k$个基本事件，也称为有利于$A$的基本事件为$k$个，则$A$的概率为$P(A)=\dfrac{k}{n}=\dfrac{\text{事件}A\text{所含基本事件的个数}}{\text{基本事件总数}}$，这个概率就是$A$的**古典概率**。

古典概型的关键是计数，常用的方法有三种：

- 列举法（直接查数法）：基本事件为数不多使用。
- 集合对应法：\begin{enumerate}
- 加法原理：完成一件事有$n$类方法，第一类方法中有$m_1$类方法，第二类办法有$m_2$中方法，$\cdots$，第$n$类方法中有$m_n$类方法，所以完成此事共有$\sum\limits_{i=1}^nm_i$种方法。
- 乘法原理：完成一件事情有$n$个步骤，第一步有$m_1$种方法，第二步有$m_2$种方法，$\cdots$，第$n$步有$m_n$种方法，则完成此事共有$\prod\limits_{i=1}^nm_i$种方法。
- 排列：从$n$种不同的元素种取出$m\leqslant n$个元素，并按照一定顺序排成一列，称为排列，所有排列的个数称为排列数，记为$A_n^m=n(n-1)(n-2)\cdots(n-m+1)=\dfrac{n!}{(n-m)!}$，当$m=n$时，$A_m^n=n!$称为**全排列**。
- 组合：从$n$种不同的元素种取出$m\leqslant n$个元素，并组成一组，称为组合，所有组合的个数称为组合数，记为$C_n^m=\dfrac{A_n^m}{m!}=\dfrac{n!}{(n-m)!m!}$。

- 逆数法：先求$\overline{A}$中的基本事件数$n_{\overline{A}}$，将基本事件总数$n$减去$n_{\overline{A}}$得$A$中的基本事件数。常用于计算含有“至少”字样的事件的概率。

问题常见类型：

- 直接用定义求概率。
- 随机分配或随机占位。将$n$个可辨质点是随机分配到$N$个盒子中。若每盒最多可容纳一个质点，则一共有$P_N^n$种分法；若每盒可以容纳任意多个质点，则一共有$N^n$种分法。
- 简单随机抽样。设$\Omega={\omega_1,\omega_2,\cdots,\omega_N}$含有$N$个元素，称$\Omega$为总体。各元素被抽到的可能性相同。若先后有放回取$n$次，则有$N^n$种抽法；若先后无放回取$n$次，则有$P_N^n$种抽法；若任取$n$个，则有$C_N^n$种抽法。

**例题：**5人共钓到3条鱼，每条鱼每个人钓到的可能性相同，求：

(1)3条鱼由不同人钓到的概率。

(2)有1人钓到两条鱼的概率。

(3)3条鱼由同一个人钓到的概率。

由题目可知这是一个随机分配的问题，总基本事件数为$5^3$。

对于鱼而言没有明确的区分说明，所以这个就是个组合问题。

(1)解：令第一个事件为$A$，因为每条鱼由不同的人钓到，即5人中恰有3人各钓到鱼，所以组合一共有$C_5^3$种，即从5个人取3个人有这么多种的取法。这3个人需要钓到3条鱼，因为鱼是可辩的，所以每组有$P_3^3$种分配方法。则$P(A)=\dfrac{C_5^3P_3^3}{5^3}$。

(2)解：令第二个事件为$B$，若一个人钓到两条，即从3条中任意选2，即$C_3^2$，又是5个人中的一个人完成的，所以$C_5^1$，所以有一个人钓到2条鱼共有$C_3^2C_5^1$种可能，此时还有一条鱼可以被其他4个人钓到，所以还要乘4。则$P(B)=\dfrac{C_3^2C_5^14}{5^3}$。

(3)解：令第三个事件为$C$，若一个人钓到三条，所以只有一种选法，然后有5个人可能钓到3条，所以是$C_5^1$，则$P(C)=\dfrac{C_5^1}{5^3}$。

#### 几何概型

\textcolor{violet}{**定义：**}\ding{172}样本空间$\Omega$是一个可度量的有界区域；\ding{173}每个样本点发生的可能性都是一样，即样本点落入$\Omega$的某一可度量的子区域$S$的可能性大小与$S$的几何度量成正比，而与$S$的位置与形状无关。

在几何概型随机试验中，若$S_A$是样本空间$\Omega$的一个可度量的子区域，则事件$A={\text{样本落入区域}S_A}$的概率为$P(A)=\dfrac{S_A\text{的几何度量}}{\Omega\text{的几何度量}}$，这个概率就是$A$的**几何概率**。

古典概型的基本事件有限，而几何概型的基本事件无限且可几何度量。

### 性质

- 有界性：对于任一事件$A$，有$0\leqslant P(A)\leqslant1$，且$P(\varnothing)=0$，$P(\Omega)=1$。（$P(A)=0$不能推出$A=\varnothing$，同样$P(A)=1$不能推出$A=\Omega$）
- 单调性：设$AB$为两个事件，若$A\subset B$，则$P(B-A)=P(B)-P(A)$，$P(B)\geqslant P(A)$。

### 公式

- 逆事件概率公式：对于任一事件$A$，有$P(\overline{A})=1-P(A)$。
- 加法公式：对于任意两个事件$AB$，有$P(A\cup B)=P(A)+P(B)-P(AB)$；对于三个事件$ABC$，$P(A\cup B\cup C)=P(A)+P(B)+P(C)-P(AB)-P(AC)-P(BC)+P(ABC)$；对于四个事件$ABCD$，$P(A\cup B\cup C\cup D)=P(A)+P(B)+P(C)+P(D)-P(AB)-P(AC)-P(AD)-P(BC)-P(BD)-P(CD)+P(ABC)+P(ABD)+P(ACD)+P(BCD)-P(ABCD)$；若$A_1,A_2,\cdots,A_n$两两互不相容，则$P(A_1\cup A_2\cup\cdots\cup A_n)=P(A_1)+P(A_2)+\cdots+P(A_n)$。
- 减法公式：$P(A-B)=P(A)-P(AB)=P(A\omega)-P(AB)=P(A\overline{B})$。
- 条件概率公式：对于任意两个事件$AB$，若$P(A)>0$，我们称在已知事件$A$发生的条件下，事件$B$发生的概率为**条件概率**，记为$P(B|A)=\dfrac{P(AB)}{P(A)}$。$P(\overline{B}|A)=1-P(B|A)$，$P(B-C|A)=P(B|A)-P(BC|A)$。
- 乘法公式：若$P(A)>0$，则$P(AB)=P(A)P(B|A)$。一般而言，对于$n>2$，$P(A_1A_2\cdots A_{n-1})>0$，则$P(A_1A_2\cdots A_{n-1})=P(A_1)P(A_2|A_1)P(A_3|A_1A_2)$\$\cdots P(A_n|A_1A_2\cdots A_{n-1})$。（$A_i$的顺序不定）
- 全概率公式：若$\bigcup\limits_{i=1}^nA_i=\Omega$，$A_iA_j=\varnothing$（$i\neq j$，$i,j=1,2,\cdots,n$），$P(A_i)>0$，则对任一事件$B$，有$B=\bigcup\limits_{i=1}^nA_iB$，$P(B)=\sum\limits_{i=1}^nP(A_i)P(B|A_i)$。$P(B)=P(B\Omega)=P(B(\bigcup\limits_{i=1}^nA_i))=P(\bigcup\limits_{i=1}^nBA_i)=\sum\limits_{i=1}^nP(BA_i)=\sum\limits_{i=1}^nP(A_i)P(B|A_i)$。
- 贝叶斯公式：若$\bigcup\limits_{i=1}^nA_i=\Omega$，$A_iA_j=\varnothing$（$i\neq j$，$i,j=1,2,\cdots,n$），$P(A_i)>0$，则对任一事件$B$，有$P(A_i|B)=\dfrac{P(A_iB)}{P(B)}=\dfrac{P(A_i)P(B|A_i)}{\sum\limits_{i=1}^nP(A_i)P(B|A_i)}$。

全概率公式是由因知果，而贝叶斯公式是执果索因。

**例题：**若随机事件$AB$同时发生，$C$也必然发生，且下列选项一定成立的是()。

$A.P(C)<P(A)+P(B)-1$$B.P(C)\geqslant P(A)+P(B)-1$

$C.P(C)=P(AB)$$D.P(C)=P(A\cup B)$

解：$AB$同时发生，$C$也必然发生则说明$AB$这个事件是包含于$C$的，所以$AB$同时发生才能发生$C$，但是反之不一定成立，$AB\subset C$，$P(AB)\leqslant P(C)$。

又$P(A\cup B)=P(A)+P(B)-P(AB)$，$P(AB)=P(A)+P(B)-P(A\cup B)\leqslant P(C)$。

又$P(A\cup B)\leqslant1$，则$P(A)+P(B)-1\leqslant P(C)$。$B$成立。

**例题：**已知$P(\overline{A})=0.3$，$P(B)=0.4$，$P(A\overline{B})=0.5$，求$P(B|A\cup\overline{B})$。

解：$P(B|A\cup\overline{B})=\dfrac{P(B(A\cup\overline{B}))}{P(A\cup\overline{B})}=\dfrac{P(BA\cup B\overline{B})}{P(A)+P(\overline{B})-P(A\overline{B})}$。

$P(A)=1-P(\overline{A})=0.7$，$P(\overline{B})=1-P(B)=0.6$，$P(A\overline{B})=P(A)-P(AB)$，$\therefore P(AB)=P(A)-P(A\overline{B})=0.2$。

$\therefore =\dfrac{0.2}{0.7+0.6-0.5}=0.25$。

**例题：**每箱产品有10件，次品数从0到2都是等可能的，开箱检查时，任取1件。

(1)求抽到是正品的概率。

(2)若检测出次品就拒收，假如检验有误差，将1件正品误认为次品的概率为2%，1件次品被漏查认为是正品的概率是5%，求该箱产品通过验收的概率。

(1)解：已知次品数从0到2都是等可能的，从而令有0件次品为$A_0$，有1件次品为$A_1$，有2件次品为$A_2$，事件出现的概率都是$\dfrac{1}{3}$。

设取到正品的事件为$B_1$，发生概率为对应次品情况下取到正品的可能性，根据全概率公式：$P(B_1)=\sum\limits_{i=0}^2P(A_i)P(B_1|A_i)=\dfrac{1}{3}\cdot1+\dfrac{1}{3}\cdot\dfrac{9}{10}+\dfrac{1}{3}\cdot\dfrac{8}{10}=0.9$。

(2)解：取出一件商品只有两个事件，是正品$B_1$或是次品$\overline{B_1}$。

令通过验收的概率为$B$，则分为两种情况，一种是抽出正品被认为是正品的情况，一种是抽出次品被认为是正品的情况，即根据全概率公式：$P(B)=P(B_1)P(B|B_1)+P(\overline{B_1})P(B|\overline{B_1})=0.9\cdot(1-2%)+0.1\cdot5%=0.887$。

**例题：**假设有两批数量相同的零件，已知有一批产品全部合格，另一批产品有25%不合格。从两批产品中任取1件，经检验是正品，放回原处，并在原所在批次再取1件，求这次产品是次品的概率。

解：首先因为是两堆零件。第一次抽到的零件合格，可能是100%的一堆，也可能是75%的一堆。这个概率是等可能的。

令$H_i$为第一次从第$i$批中取零件，则$P(H_1)=\dfrac{1}{2}=P(H_2)$。

令取到正品为$A$，第1批取到正品概率$P(A|H_1)=1$，第2批$P(A|H_2)=\dfrac{3}{4}$。

根据全概率公式取到正品：$P(A)=P(H_1)P(A|H_1)+P(H_2)P(A|H_2)=\dfrac{7}{8}$。

又已经检测到了是正品，即$A$已经发生了，后面说的将产品放回原位再从原位抽一件零件检测判断是否为次品，即表示已知$A$发生求是$H_1$或$H_2$的可能性，再求是次品的可能性。利用贝叶斯公式计算。

抽到正品原批次是$H_1$概率：$P(H_1|A)=\dfrac{P(H_1A)}{P(A)}=\dfrac{P(H_1)P(A|H_1)}{P(A)}=\dfrac{4}{7}$。

抽到正品原批次是$H_2$概率：$P(H_1|A)=1-\dfrac{4}{7}=\dfrac{3}{7}$。

令$C_i$为第二次从第$i$批取零件，则$P(C_1)=P(H_1|A)=\dfrac{4}{7}$，$P(C_2)=\dfrac{3}{7}$。

此时产品是次品的概率为$P(\overline{A})=P(C_1)P(\overline{A}|C_1)+P(C_2)P(\overline{A}|C_2)=$\$\dfrac{4}{7}\cdot0+\dfrac{3}{7}\cdot\dfrac{1}{4}=\dfrac{3}{28}$。

## 独立性

### 事件独立性

- 描述性定义（直观性定义）：设$AB$为两个事件，如果其中任何一个事件发生的概率不受另外一个事件发生与否的影响，则称事件$A$与$B$**相互独立**。设$A_1,A_2,\cdots,A_n$是$n\geqslant2$个事件，如果其中任何一个或几个事件发生的概率都不受其余的某一个或几个事件发生与否的影响，则称事件$A_1,A_2,\cdots,A_n$**相互独立**。
- 数学定义：设$AB$为两个事件，如果$P(AB)=P(A)P(B)$，则称事件$A$与事件$B$**相互独立**，简称$A$与$B$**独立**。如$P(A|B)=\dfrac{P(AB)}{P(B)}=\dfrac{P(A)P(B)}{P(B)}=P(A)$。

设$A_1,A_2,\cdots,A_n$为$n\leqslant2$个事件，若堆其中任意有限个事件$A_{k1},A_{k2},\cdots,$\$A_{kk}$（$2\leqslant k\leqslant n$），有$P(A_{k1}A_{k2}\cdots A(kk))=P(A_{k1}A_{k2}\cdots A_{kk})$，则称这$n$个事件$A_1,A_2,\cdots,A_n$为$n\leqslant2$相互独立。

如$n=3$，若$P(A_1A_2)=P(A_1)P(A_2)$，$P(A_1A_3)=P(A_1)P(A_3)$，$P(A_2A_3)=P(A_2)P(A_3)$，$P(A_1A_2A_3)=P(A_1)P(A_2)P(A_3)$，则称事件$A_1,A_2,A_3$相互独立。若没有最后一个式子则只能称其两两独立。

**例题：**设$AB$是任意两个事件，其中$P(A)\in(0,1)$，证明$P(B|A)=P(B|\overline{A})$是事件$AB$相互独立的充要条件。

证明：先证必要性，即$AB$独立，则$P(AB)=P(A)P(B)$，$P(B|A)=P(B)$，同理$P(B|\overline{A})=P(B)$，所以必要性成立。

然后证明充分性，若$P(B|A)=\dfrac{P(AB)}{P(A)}=\dfrac{P(\overline{A}B)}{P(\overline{A})}=P(B|\overline{A})$。

根据减法公式，$\dfrac{P(AB)}{P(A)}=\dfrac{P(B)-P(AB)}{1-P(A)}$，使用交叉相乘得到$P(A)(P(B)-P(AB))=P(AB)(1-P(A))$，解得$P(AB)=P(A)P(B)$。从而充分性成立。

\textcolor{aqua}{**定理：**}若$AB$独立，则$\overline{A}B$、$A\overline{B}$、$\overline{AB}$也独立。

**例题：**将一枚硬币独立地掷两次，设$A_1=${掷第一次出现正面}，$A_2=${掷第二次出现正面}，$A_3=${正反面各出现一次}，$A_4=${出现正面两次}，则事件()。

$A.A_1,A_2,A_3$相互独立$B.A_2,A_3,A_4$相互独立

$C.A_1,A_2,A_3$两两独立$D.A_2,A_3,A_4$两两独立

解：已知一共只有四种情况：{正，正}、{正，反}、{反，正}、{反，反}。

则$P(A_1)=\dfrac{1}{2}$，$P(A_2)=\dfrac{1}{2}$，$P(A_3)=\dfrac{1}{2}$，$P(A_4)=\dfrac{1}{4}$。

对于$P(A_1A_2)=\dfrac{1}{4}=P(A_1)P(A_2)$，$P(A_1A_3)=\dfrac{1}{4}=P(A_1A_3)$，$P(A_2A_3)=\dfrac{1}{4}=P(A_2A_3)$，$P(A_1A_2A_3)=0\neq P(A_1A_2A_3)$。所以C。

### \texorpdfstring{$n$重伯努利试验

{}}

独立试验\textcolor{violet}{**定义：**}称试验$E_1,E_2,\cdots,E_n$为相互独立的，如果分别于各个试验相联系的任意$n$个事件之间相互独立。

独立重复试验\textcolor{violet}{**定义：**}独立表示与各试验相联系的事件之间相互独立，其中重复表示每个事件在各次试验中出现的概率不便。

伯努利试验\textcolor{violet}{**定义：**}只针对失败、成功两种对立结果的试验，将伯努利试验重复进行$n$次，就是**$n$重伯努利试验**。

在计算伯努利试验概率的时候不仅要考虑每一类情况（出现几次）的次数，还有考虑其组合情况，即将多个情况的$C_n^mp^j$相加。

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\knowledge\2-random-variables-and-distribution\random-variables-and-distribution.tex`

## 一维随机变量

### 随机变量概念

\textcolor{violet}{**定义：**}随机变量就是其值会随机而定的变量。设随机试验$E$的样本空间$\Omega={\omega}$，如果对每一个$\omega$都有唯一的实数$X(\omega)$与之对应，并且对任意实数$x$，${\omega|X(\omega)\leqslant x,\omega\in\Omega}$是随机事件，则称定义在$\Omega$上的实值单值函数$X(\omega)$为**随机变量**，记为随机变量$X$。

### 分布函数

#### 概念

\textcolor{violet}{**定义：**}设$X$为随机变量，$x$为任意实数，称函数$F(x)=P{X\leqslant x}$（$x\in R$且取遍所有实数）为随机变量$X$的分布函数，或称$X$服从分布$F(x)$，记为$X\sim F(x)$。（随着$x$从$-\infty$到$+\infty$，$X(\omega)$到$\varnothing$到$\Omega$）

#### 性质

同样是分布函数的充要条件：

- $F(x)$是$x$的单调不减函数，即对任意实数$x_1<x_2$，有$F(x_1)\leqslant F(x_2)$。
- $F(x)$是$x$的右连续函数，即对任意$x_0\in R$，有$\lim\limits_{x\to x_0^+}F(x)=F(x_0+0)=F(x_0)$。（左空心右实心）
- $F(-\infty)=\lim\limits_{x\to-\infty}F(x)=0$，$F(+\infty)=\lim\limits_{x\to+\infty}F(x)=1$。

#### 应用

- $P{X\leqslant a}=F(a)$。
- $P{X<a}=F(a-0)$。是指分布函数下该点左极限的概率值。
- $P(X=a)=F(a)-F(a-0)$。$\because P{X\leqslant a}=P{X<a\cup X=a}=P{X<a}+P{X=a}$，$\therefore P{X=a}=P{X\leqslant a}-P{X<a}=F(a)-F(a-0)$。

## 一维离散型随机变量

\textcolor{violet}{**定义：**}若随机变量$X$只可能取有限个或可列各值$x_1,x_2,\cdots$，则称$X$为离散型随机变量。

### 分布律

\textcolor{violet}{**定义：**}$P{X=x_i}=p_i$，$i=1,2,\cdots$为$X$的**分布列**、**分布律**或**概率分布**，记为$X\sim p_i$。

概率分布常用表格或矩阵表示：

| $X$ | $x_1$ | $x_2$ | $\cdots$ |
| --- | --- | --- | --- |
| $P$ | $p_1$ | $p_2$ | $\cdots$ |
\,或$X\sim\left(\begin{array}{ccc}
    x_1 & x_2 & \cdots \\
    p_1 & p_2 & \cdots
\end{array}\right)$。

### 性质

数列${p_i}$是离散型随机变量的概率分布的充要条件是$p_i\geqslant0$（$i=1,2,\cdots$）且$\sum\limits_{i=1}^np_i=1$。

设离散型随机变量$X$的概率分布为$P{X=x_i}=p_i$，则$X$的分布函数$F(x)=P{X\leqslant x}=\sum\limits_{x_i\leqslant x}P{X=x_i}$，即离散型随机变量的分布律函数是一个左实右空的阶梯形函数。

$P{X=x_i}=P{X\leqslant x_i}-P{X<x_i}=F(x_i)-F(x_i-0)$，即某点的概率值为该点分布律值减去该点左极限的分布律值。

对实数轴上的任一集合$B$有$P{X\in B}=\sum\limits_{x_i\in B}P{X=x_i}$，特别地$P{a<X\leqslant b}=P{X\leqslant b}-P{X\leqslant a}=F(b)-F(a)$。

### 分布

#### 0-1分布

\textcolor{violet}{**定义：**}若$X$的概率分布为$X\sim\left(\begin{array}{cc}
    1 & 0 \\
    p & 1-p
\end{array}\right)$，即$P{X=1}=p$，$P{X=0}=1-p$，则称$X$服从参数为$p$的0-1分布，记为$X\sim B(1,p)$（$0<p<1$）。

0-1分布基于一次伯努利试验，$X$也称为伯努利计数变量。

#### 二项分布

\textcolor{violet}{**定义：**}如果$X$的概率分布为$P{X=k}=C_n^kp^k(1-p)^{n-k}$（$k=0,1,\cdots,n$，$0<p<1$），则称$X$服从参数为$(n,p)$的**二项分布**，记为$X\sim B(n,p)$。

二项分布基于$n$重伯努利试验。

二项分布的分布律计算，总共进行试验$n$次，已知成功的概率为$p$，若成功了$k$次，则$k$次成功概率为$p^k$，则失败次数为$n-k$，从而$n-k$失败概率为$(1-p)^{n-k}$，因为$n$次试验都是相互独立的，所以将成功的概率与失败的概率乘在一起。又在$n$次中成功$k$次就可以了，进行排列，所以还乘上$C_n^k$。

#### 泊松分布

\textcolor{violet}{**定义：**}如果$X$的概率分布为$P{X=k}=\dfrac{\lambda^k}{k!}e^{-\lambda}$（$k=0,1,\cdots,n$，$\lambda>0$），则称$X$服从参数为$\lambda$的**泊松分布**，记为$X\sim P(\lambda)$。

泊松分布基于某场合某单位时间内源源不断的质点来流的个数$X=k$，$\lambda$代表质点流动到来的强度。也可以代表稀有事件发生的概率。

#### 泊松定理

\textcolor{aqua}{**定理：**}设$X\sim B(n,p)$，当$n$较大，$p$较小时，近似$X\sim P(np)$。

即$P{X=k}=C_n^kp^k(1-p)^{n-k}\approx\dfrac{(np)^ke^{-np}}{k!}$。

#### 几何分布

\textcolor{violet}{**定义：**}如果$X$的概率分布为$P{X=k}=(1-p)^{k-1}p$（$k=0,1,\cdots,n$，$0<p<1$），则称$X$服从参数为$p$的**几何分布**，记为$X\sim G(p)$。

几何分布与几何无关，代表的是$n$重伯努利试验首次成功就停止试验，试验次数可以为无穷。设$X$表示伯努利试验中事件$A$首次放生所需要的试验次数，则$X\sim G(p)$，其中$p=P(A)$。

从而根据意义，几何分布要求前$k-1$次都失败，从而概率为$(1-p)^{k-1}$，最后一次成功，所以再乘上$p$。

#### 超几何分布

\textcolor{violet}{**定义：**}如果$X$的概率分布为$P{X=k}=\dfrac{C_M^kC_{N-M}^{n-k}}{C_N^n}$（$\max{0,n-N+M}\leqslant k\leqslant\min{MM,n}$，$M,N,n$为正整数且$M\leqslant N$，$n\leqslant N$，$k$为整数），则称$X$服从参数为$(n,N,M)$的**超几何分布**，记为$X\sim H(n,N,M)$。

超几何分布考的可能性很小，事件数就是古典概型的一个特例。

如有$N$件产品，其中$M$件正品，从而$N-M$件次品，任取$n$个，则取出$k$件正品的概率就是超几何分布。

### 分布函数

设$X$为随机变量，$x$为任意实数，函数$F(x)=P{X\leqslant x}$，$(-\infty<x<+\infty)$称为$X$的离散随机变量分布函数。

- $F(x)$是一个不减函数，随着$x$增大逐渐累积。
- $P{a<X\leqslant b}=F(b)-F(a)$。（$a$处被减掉了所以是空心的）
- $0\leqslant F(x)\leqslant1$，$F(-\infty)=0$，$F(+\infty)=1$。
- $P(X=k)=P(X\leqslant k)-P(X<k)$。
- $F(x)$是右连续。

通过性质四可有由离散型变量的分布函数推出离散型随机变量的分布律。

### 应用

**例题：**已知随机变量$X$的概率分布为：

| $X$ | 1 | 2 | 3 |
| --- | --- | --- | --- |
| $P{X=k}$ | $\theta^2$ | $2\theta(1-\theta)$ | $(1-\theta)^2$ |
 

且$P{X\geqslant2}=\dfrac{3}{4}$，求未知参数$\theta$与$X$的分布函数$F(x)$。

解：$\because P{X\geqslant2}=\dfrac{3}{4}$，$\therefore 2\theta(1-\theta)+(1-\theta)^2=\dfrac{3}{4}$，解得$\theta=\dfrac{1}{2}$，$-\dfrac{1}{2}$舍。

## 一维连续型随机变量

\textcolor{violet}{**定义：**}若随机变量$X$的分布函数可以表示为$F(x)=\int_{-\infty}^xf(t)\,\textrm{d}t$（$x\in R$且取遍所有实数），其中$f(x)$是非负可积函数，则$X$为**连续型随机变量**。

### 概率密度

\textcolor{violet}{**定义：**}若对于随机变量$X$的分布函数$F(x)$存在非负可积函数$f(x)$使得对于任意实数$x$都有$F(x)=\int_{-\infty}^xf(t)\,\textrm{d}t$，则$f(x)$称为$X$的**概率密度函数**，简称**概率密度**，记为$X\sim f(x)$。

### 性质

- 改变$f(x)$有限各点的值$f(x)$仍是概率密度（因为单个点没有面积）。且$P(X=a)=0$。
- $f(x)$为某一随机变量$X$的概率密度的充分必要条件：$f(x)\geqslant0$，且\$\int_{-\infty}^{+\infty}f(x)\,\textrm{d}x=1$。
- 若$X$为连续型随机变量，$X\sim f(x)$，则对任意实数$c$有$P{X=c}=0$。
- 对实数轴上的任一集合$B$有$P{X\in B}=\int\limits_Bf(x)\,\textrm{d}x$，特别地$P{a<X<b}=P{a\leqslant X<b}=P{a<X\leqslant b}=P{a\leqslant X\leqslant b}=\int_a^bf(x)\,\textrm{d}x=F(b)-F(a)$。

### 分布

#### 均匀分布

\textcolor{violet}{**定义：**}如果$X$的概率密度或分布函数分别为$f(x)=\left{\begin{array}{ll}
    \dfrac{1}{b-a}, & a<x<b \\
    0, & \text{其他}
\end{array}\right.$，$F(x)=\left{\begin{array}{ll}
    0, & x<a \\
    \dfrac{x-a}{b-a}, & a\leqslant x<b \\
    1, & x\geqslant b
\end{array}\right.$，则称$X$在区间$(a,b)$上服从**均匀分布**，记为$X\sim U(a,b)$。

```tikz
\draw[-latex](-2,0) -- (2,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black](-2,0) -- (-1,0) node[below]{$a$};
\draw[black](2,0) -- (1,0) node[below]{$b$};
\draw[black ](-1,0.6) -- (1,0.6);
\draw[black, densely dashed](-1,0.6) -- (-1,0);
\draw[black, densely dashed](1,0.6) -- (1,0);
\filldraw[black] (-1,1) node{$\dfrac{1}{b-a}$};
\filldraw[black] (0.5,1) node{$f(x)$};
```

```tikz
\draw[-latex](-2,0) -- (2,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black](-2,0) -- (-1,0) node[below]{$a$};
\draw[black](2,1) -- (1,1) node[below]{$b$};
\draw[black](1,1) -- (-1,0);
\filldraw[black] (-0.5,1) node{$F(x)$};
```

几何概型在一维情况下就是几何分布。

若$X$在区间$I$上的任一子区间取值的概率与该子区间的长度成正比，则$X\sim U(a,b)$。

#### 指数分布

\textcolor{violet}{**定义：**}如果$X$的概率密度或分布函数分别为$f(x)=\left{\begin{array}{ll}
    \lambda e^{-\lambda x}, & x>0 \\
    0, & \text{其他}
\end{array}\right.$，$F(x)=\left{\begin{array}{ll}
    1-e^{-\lambda x}, & x\geqslant0 \\
    0, & x<0 \\
\end{array}\right.$，则称$X$在区间$(a,b)$上服从参数为$\lambda$的**指数分布**，记为$X\sim E(\lambda)$。

```tikz
\draw[-latex](-0.25,0) -- (2,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black, thick, domain=0:2] plot (\x,{pow(e,-\x)});
\filldraw[black] (1,1) node{$f(x)$};
```

```tikz
\draw[-latex](-0.25,0) -- (2,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black, densely dashed](2,1) -- (0,1) node[left]{$1$};
\draw[black, thick, domain=0:2] plot (\x,{1-pow(e,-\x)});
\filldraw[black] (0.25,1.25) node{$F(x)$};
```

指数分布中$\lambda$代表失效率，往往用来代表一个事物毁坏的过程，如灯泡毁坏。

无记忆性\textcolor{aqua}{**定理：**}若$X\sim E(\lambda)$，则$P{X>s+t|X>s}=P{X>t}=e^{-\lambda t}$。

即在指数分布下事情发生的概率与前面所经过的时间无关，如果$T$是某一元件的寿命，已知元件使用了$t$小时，它总共使用至少$s+t$小时的条件概率，与从开始使用时算起它使用至少$s$小时的概率相等。

证明：$P{X>s+t|X>s}=\dfrac{P{X>s+t}}{P{X>s}}=\dfrac{1-P{X\leqslant s+t}}{1-P{X\leqslant s}}$

$=\dfrac{1-F(s+t)}{1-F(x)}=\dfrac{1-(1-e^{-\lambda(s+t)})}{1-(1-e^{-\lambda s})}=\dfrac{e^{-\lambda(s+t)}}{e^{-\lambda s}}=e^{-\lambda t}=1-(1-e^{-\lambda t})$

$=1-F(t)=1-P{X\leqslant t}=P{X>t}$。

#### 正态分布

\textcolor{violet}{**定义：**}如果$X$的概率密度为$f(x)=\dfrac{1}{\sqrt{2\pi}\sigma}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$（$-\infty<x<+\infty$，$-\infty<\mu<+\infty$，$\sigma>0$），则称$X$服从参数为$(\mu,\sigma^2)$的**正态分布**，称$X$为**正态变量**，记为$X\sim N(\mu,\sigma^2)$。

$f(x)$的图形关于$x=\mu$对称，即$f(\mu-x)=f(\mu+x)$，并在$x=\mu$处有唯一最大值$f(\mu)=\dfrac{1}{\sqrt{2\pi}\sigma}$。$\mu-\sigma$和$\mu+\sigma$为拐点。

```tikz
\draw[-latex](-2,0) -- (2,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,1.25) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black, thick, domain=-2:2] plot (\x,{pow(e,-\x*\x/2)});
\draw[black, densely dashed](-1,0.65) -- (-1,0) node[below]{$\mu-\sigma$};
\draw[black, densely dashed](1,0.65) -- (1,0) node[below]{$\mu+\sigma$};
\draw[black, densely dashed](0,1) -- (-1,1) node[left]{$\dfrac{1}{\sqrt{2\pi}\sigma}$};
\filldraw[black] (0.35,0.25) node{$x=\mu$};
\filldraw[black] (1,1) node{$f(x)$};
```

当$\mu=0$，$\sigma=1$时的正态分布$N(0,1)=\dfrac{1}{\sqrt{2\pi}}e^{-\frac{x^2}{2}}$为**标准正态分布**，记为$\varPhi(x)$，$\varPhi(x)$为偶函数，$\varPhi(0)=\dfrac{1}{2}$，$\varPhi(-x)=1-\varPhi(x)$。

若$X\sim N(0,1)$，$P{X>\mu_\alpha}=\alpha$，则称$\mu_\alpha$为标准正态分布的**上侧$\alpha$分位数/上$\alpha$分位点**。

若$X\sim N(\mu,\sigma^2)$，则

- $F(x)=P{X\leqslant x}=P\left{\dfrac{X-\mu}{\sigma}\leqslant\dfrac{x-\mu}{\sigma}\right}=\varPhi\left(\dfrac{x-\mu}{\sigma}\right)$。（标准化）
- $F(\mu-x)+F(\mu+x)=1$。
- $P{a<X<b}=\varPhi\left(\dfrac{b-\mu}{\sigma}\right)-\varPhi\left(\dfrac{a-\mu}{\sigma}\right)$。（标准化得到）
- $aX+b\sim N(a\mu+b,a^2\theta^2)$（$a\neq0$）。

### 应用

**例题：**已知随机变量$X$的概率密度为$\left{\begin{array}{ll}
    Ax, & 1<x<2 \\
    B, & 2\leqslant x<3 \\
    0, & \text{其他}
\end{array}\right.$，且$P{1<X<2}=P{2<X<3}$，求常数$AB$，分布函数$F(x)$以及概率$P{2<X<4}$。

解：由于归一性$\int_{-\infty}^{+\infty}f(x)\,\textrm{d}x=1$，$\therefore\int_1^2Ax\,\textrm{d}x+\int_2^2B\,\textrm{d}x=1$。

$\therefore\dfrac{3}{2}A+B=1$。又$P{1<X<2}=P{2<X<3}$。

$\therefore\int_1^2Ax\,\textrm{d}x=\int_2^3B\,\textrm{d}x$，即$\therefore\int_1^2Ax\,\textrm{d}x=\int_2^2B\,\textrm{d}x=\dfrac{1}{2}$，$A=\dfrac{1}{3}$，$B=\dfrac{1}{2}$。

$f(x)=\left{\begin{array}{ll}
    \dfrac{1}{3}x, & 1<x<2  \\
    \dfrac{1}{2}, & 2\leqslant x<3 \\
    0, & \text{其他}
\end{array}\right.$，$\because F(x)=\int_{-\infty}^xf(t)\,\textrm{d}t$。

$\therefore F(x)=\left{\begin{array}{ll}
    0, & x<1 \\
    \int_1^x\dfrac{1}{3}t\,\textrm{d}t=\dfrac{x^2}{6}-\dfrac{1}{6}, & 1\leqslant x<2  \\
    \int_1^2\dfrac{1}{3}x\,\textrm{d}x+\int_2^x\dfrac{1}{2}\,\textrm{d}x=\dfrac{1}{2}x-\dfrac{1}{2}, & 2\leqslant x<3 \\
    1, & x\geqslant3
\end{array}\right.$

## 一维随机变量函数分布

设$X$为随机变量，函数$y=g(x)$，则以随机变量$X$作为自变量的函数$Y=g(X)$也是随机变量，称为**随机变量$X$的函数**。

如$Y=aX^2+bX^+c$等等。

### 离散型

设$X$为离散型随机变量，其概率分布为$p_i=P{X=x_i}$（$i=1,2,\cdots$），则$X$的函数$Y=g(X)$也是离散型随机变量，其概率分布为$P{Y=g(x_i)}=p_i$（$i=1,2,\cdots$）。

即$Y\sim\left(\begin{array}{ccc}
    g(x_1) & g(x_2) & \cdots \\
    p_1 & p_2 & \cdots
\end{array}\right)$。

若有若干个$g(x_i)$相同，则合并为一项，并将对应概率相加作为$Y$取$g(x_i)$的概率。

离散型一维随机变量函数分布单独考的可能性很低。

**例题：**设$X$是仅可能取6个值的离散型随机变量，分布为：

| X | -2 | -1 | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- |
| P | 0.05 | 0.15 | 0.20 | 0.25 | 0.20 | 0.15 |
 

求$Y=2X+1$，$Z=X^2$的概率分布。

因为$Y=2X+1$是线性的，所以改变$X$变为$Y$，所对应的$P$不变：

| Y | -3 | -1 | 1 | 3 | 5 | 7 |
| --- | --- | --- | --- | --- | --- | --- |
| P | 0.05 | 0.15 | 0.20 | 0.25 | 0.20 | 0.15 |
 

对于$Z=X^2$是一个平方，导致$Z$的值有些是一样的，所以概率合在一起：

| Z | 0 | 1 | 4 | 9 |
| --- | --- | --- | --- | --- |
| P | 0.20 | 0.40 | 0.25 | 0.15 |

### 连续性

设$X$为离散型随机变量，其分布函数、概率密度为$F_X(x)$与$f_X(x)$，随机变量$Y=g(X)$也是$X$的函数，则$Y$的分布函数或概率密度可用分布函数法得到$F_Y(y)=P{Y\leqslant y}=P{g(X)\leqslant y}=\int_{g(X)\leqslant y}f_X(x)\,\textrm{d}x$。

若$F_Y(y)$连续，且除有限个点外，$F_Y'(y)$存在且连续，$Y$的概率密度为$f_Y(y)=F_Y'(y)$。

首先已知$X$的概率密度函数为$f_X(x)$，分布函数为$F_X(x)$，已知$Y=g(X)$，即$Y$对$X$的映射关系。现在要求$Y$的概率规律，即要求$Y$的概率密度$f_Y(y)$与分布函数$F_Y(y)$。

先求分布函数$F_Y(y)=P{Y\leqslant y}=P{g(X)\leqslant y}$，然后用$y$来表示$X$，这是连续性随机变量函数分布的重点。

即$X$在以$y$表示的一个区间上，$X\in I_y$，所以解得$Y$分布函数$\int_{I_y}f_X(x)\,\textrm{d}x$。

**例题：**设随机变量$X$的概率密度为$f_X(x)=\left{\begin{array}{ll}
    1+x, & -1\leqslant x<0 \\
    1-x, & 0\leqslant x\leqslant1 \\
    0, & \text{其他}
\end{array}\right.$，求随机变量$Y=X^2+1$的分布函数。

解：求随机变量$Y=X^2+1$的分布函数即求$F_Y(y)=P{Y\leqslant y}=P{X^2+1\leqslant y}$。即将$X^2+1$与$y$的概率关系解出，即求曲线$X^2+1$与直线$y$的关系。

根据$X$的概率密度函数，所以只有$x\in [-1,1]$才有正概率，其他区间概率为0，即不能取，将$Y$的取值范围划在$[-1,1]$中。

又由$f_X(x)$的关系知道$Y$的函数，是在$[-1,1]$的属于$[1,2]$的抛物线。

当$y<1$时，$Y=X^2+1>1$恒成立，所以$X^2+1\leqslant y$不可能发生，概率为0，所以$F_Y(y)=0$。

当$y>2$时，$Y=X^2+1$在$X\in[-1,1]$时$Y\in[1,2]$，所以$X^2+1\leqslant y$必然成立，所以所以$F_Y(y)=1$。

当$1<y<2$时，解出$X^2+1\leqslant y$为$X=\pm\sqrt{y-1}$，所以$F_Y(y)=P{-\sqrt{y-1}\leqslant X\leqslant\sqrt{y-1}}=\int_{-\sqrt{y-1}}^{\sqrt{y-1}}f(x)\,\textrm{d}x=\int_{-\sqrt{y-1}}^01+x\,\textrm{d}x+\int_0^{\sqrt{y-1}}1-x\,\textrm{d}x=2\sqrt{y-1}-y+1$。

## 多维随机变量

### 概念

多维随机变量\textcolor{violet}{**定义：**}如果$X_1,X_2,\cdots,X_n$是定义在同一个样本空间上的$n$个随机变量，则称$(X_1,X_2,\cdots,X_n)$为**$n$维随机变量**或**$n$维随机向量**，$X_i$为第$i$个分量。

当$n=2$时，$(X,Y)$为**二维随机变量/二维随机向量**。

### 联合分布函数

\textcolor{violet}{**定义：**}对任意$n$个实数$x_1,x_2,\cdots,x_n$称为$n$元函数$F(x_1,x_2,\cdots,x_n)=P{X_1\leqslant x_1,X_2\leqslant x_2,\cdots,X_n\leqslant x_n}$为$n$为随机变量$(X_1,X_2,\cdots,X_n)$的**联合分布函数**。

当$n=2$时对任意的实数$xy$称二元函数$F(x,y)=P{X\leqslant x,Y\leqslant y}$为二维随机变量$(X,Y)$的**联合分布函数**，简称**分布函数**，记为$(X,Y)\sim F(x,y)$。

性质：

- 单调性：$F(x,y)$是$xy$的单调不减函数。
- 右连续性：$F(x,y)$在右边连续。
- 有界性：当$x$或$y$趋向负无穷时值为0，当$x$和$y$趋向正无穷时值为1。
- 非负性：对任意$x_1<x_2$，$y_1<y_2$有$P{x_1<X\leqslant x_2,y_1<Y\leqslant y_2}=F(x_2,y_2)-F(x_2,y_1)-F(x_1,y_2)+F(x_1,y_1)\geqslant0$。（由定义画图可知）

### 边缘分布函数

\textcolor{violet}{**定义：**}设二维随机变量$(X,Y)$的联合分布函数为$F(x,y)$，随机变量$X,Y$的分布函数$F_X(x)$与$F_Y(y)$分别称$(X,Y)$关于$X$与关于$Y$的**边缘分布函数**。

$F_X(x)=P{X\leqslant x}=P{X\leqslant x,Y<+\infty}=\lim\limits_{y\to+\infty}P{X\leqslant x,Y\leqslant y}=\lim\limits_{y\to+\infty}F(x,y)=F(x,+\infty)$。同理$F_Y(y)=F(+\infty,y)$。

求边缘分布函数的口诀：求谁不积谁，不积先定限，限内画条线，先交写下限，后交写上限。

即若求$x$则积$y$，然后根据$f(x,y)$联合概率密度的图形求$x$的取值区间。然后在$f(x,y)$联合概率密度共同的取值区间内画一条水平的线$y=y_0$（若求$y$）或垂直的线$x=x_0$（若求$x$），则从左到右从下到上先与所画线相交的区间边缘的线就是边缘概率密度的下限，后面相交的就是上限。最后将被积函数的联合概率密度加到中间就是最后的边缘分布函数。

### 条件分布函数

\textcolor{violet}{**定义：**}对于二维随机变量$(X，Y)$，可以考虑在其中一个随机变量取得可能的固定值的条件下，另一随机变量的概率分布，这样得到的$X$或$Y$的概率分布叫做**条件概率分布**，**简称条件分布**。

\textcolor{aqua}{**定理：**}条件概率密度=$\dfrac{\text{联合概率密度}}{\text{边缘概率密度}}$。

## 二维离散型随机变量

\textcolor{violet}{**定义：**}若二维随机变量$(X,Y)$只能取有限或可列对值$(x_1,y_1),(x_2,y_2),\cdots$则称$(X,Y)$为**二维离散型随机变量**。

### 联合分布律

\textcolor{violet}{**定义：**}$p_{ij}=P{X=x_i,Y=y_j}$，$i,j=1,2,\cdots$为$(X,Y)$的**分布律**或随机变量$X$和$Y$的**联合分布律**，记为$(X,Y)\sim p_{ij}$。

数列${p_{ij}}$，$i,j=1,2,\cdots$是某一二维离散型随机变量的概率分布的充要条件是$p_{ij}\geqslant0$，$\sum\limits_{i=1}^\infty\sum\limits_{j=1}^\infty p_{ij}=1$。

\textcolor{violet}{**定义：**}若$p_{ij}$，$i,j=1,2,\cdots$为$(X,Y)$的概率分布，则$(X,Y)$的**联合分布函数**为$F(x,y)=P{X\leqslant x,Y\leqslant y}=\sum\limits_{x_i\leqslant x}\sum\limits_{y_j\leqslant y}p_{ij}$。

联合分布函数是以$(x,y)$为定点的左下角平面上$(X,Y)$所有可能取值的概率的和。

设$G$是平面上某个区域，则$P{(X,Y)\in G}=\sum\limits_{(x_i,y_j)\in G}p_{ij}$。

### 边缘分布律

\textcolor{violet}{**定义：**}对于同一个$x$值的所有$y$取值的概率的和，就是该$x$值的**边缘分布律**。同理对于同一个$y$值的所有$x$取值的概率的和，就是该$y$值的**边缘分布律**。

即$p_{i\cdot}=P{X=x_i}=\sum\limits_{j=1}^\infty P{X=x_i,Y=y_j}=\sum\limits_{j=1}^\infty p_{ij}$（$i=1,2,\cdots$）。

$p_{\cdot j}=P{Y=y_i}=\sum\limits_{i=1}^\infty P{X=x_i,Y=y_j}=\sum\limits_{i=1}^\infty p_{ij}$（$j=1,2,\cdots$）。

### 条件分布律

条件分布律类比随机事件概率中的条件概率。

\textcolor{violet}{**定义：**}如果$(X,Y)\sim p_{ij}$（$i,j=1,2,\cdots$），对固定的$j$，如果$p_{\cdot j}=P{Y=y_j}>0$，则称$P{X=x_i|Y=y_j}=\dfrac{P{X=x_i,Y=y_j}}{P{Y=y_j}}=\dfrac{p_{ij}}{p_{\cdot j}}$（$i=1,2,\cdots$）为$X$在$Y=y_j$条件下的**条件分布**。

同理\textcolor{violet}{**定义：**}$Y$在$X=x_i$条件下的**条件分布**为$P{Y=y_j|X=x_i}=\dfrac{p_{ij}}{p_{i\cdot}}$（$j=1,2,\cdots$）。

## 二维连续型随机变量

\textcolor{violet}{**定义：**}如果二维随机变量$(X,Y)$的联合分布函数$F(x,y)$可表示为$F(x,y)=\int_{-\infty}^x\int_{-\infty}^yf(u,v)\,\textrm{d}u\textrm{d}v$，（$(x,y)\int R^2$），其中$f(x,y)$为非负可积函数，则称$(X,Y)$为**二维连续型随机变量**，$f(x,y)$为$(X,Y)$的**概率密度**，记为$(X,Y)\sim f(x,y)$。

二元函数$f(x,y)$是概率密度的充要条件$f(x,y)\geqslant0$，$\int_{-\infty}^{+\infty}\int_{-\infty}^{+\infty}f(x,y)\,\textrm{d}x\textrm{d}y$\$=1$。

改变$f(x,y)$有限个点值（仍取非负值），$f(x,y)$仍是概率密度。

### 联合概率密度

\textcolor{violet}{**定义：**}设$(X,Y)$的联合分布函数为$F(x,y)$，概率密度为$f(x,y)$，则

- $F(x,y)$为$(x,y)$的二元连续函数，且$F(x,y)=P{X\leqslant x,Y\leqslant y}=\int_{-\infty}^x\int_{-\infty}^xf(u,v)\,\textrm{d}u\textrm{d}v$。
- 设$G$为平面上某个区域，则$P{(X,Y)\in G}=\iint\limits_Gf(x,y)\,\textrm{d}x\textrm{d}y$。
- 若$f(x,y)$在点$(x,y)$处连续，则$\dfrac{\partial^2F(x,y)}{\partial x\partial y}=f(x,y)$。
- 若$F(x,y)$连续可导，则$(X,Y)$是连续型随机变量，则$\dfrac{\partial^2F(x,y)}{\partial x\partial y}$是其概率密度。

### 边缘概率密度

\textcolor{violet}{**定义：**}设$(X,Y)\sim f(x,y)$，则$X$的边缘分布函数为$P{X\leqslant x}=F_X(x)=F(-\infty,x)=\int_{-\infty}^x\left[\int_{-\infty}^{+\infty}f(u,v)\,\textrm{d}v\right]\textrm{d}u$，所以$X$为连续型随机变量，其概率密度$f_X(x)=\int_{-\infty}^{+\infty}f(x,y)\,\textrm{d}y$，称$f_X(x)$为$(X,Y)$关于$X$的**边缘概率密度**。同理$Y$也为连续型随机变量，关于$Y$的边缘分布函数为$P{Y\leqslant y}=F_Y(y)=\int_{-\infty}^y[\int_{-\infty}^{+\infty}f(x,y)\,\textrm{d}x]\textrm{d}y$，其概率密度为$f_Y(y)=\int_{-\infty}^{+\infty}f(x,y)\,\textrm{d}x$。

联合概率密度决定边缘概率密度，所以相同联合概率密度的拥有同样边缘概率密度。

### 条件概率密度

\textcolor{violet}{**定义：**}设$(X,Y)\sim f(x,y)$，边缘概率密度$f_X(x)>0$，则称$f_{Y|X}(y|x)=\dfrac{f(x,y)}{f_X(x)}$为$Y$在$X=x$条件下的**条件概率密度**。同理$X$在$Y=y$条件下的条件概率密度为$f_{X|Y}(x|y)=\dfrac{f(x,y)}{f_Y(y)}$。

若$f_X(x)>0$，$f_Y(y)>0$，则有概率密度乘法公式$f(x,y)=f_X(x)f_{Y|X}(y|x)=f_Y(y)f_{X|Y}(x|y)$。

如果$XY$独立，则$f(x,y)=f(x)f(y)$，此时条件概率密度就等于边缘概率密度。

\textcolor{violet}{**定义：**}$Y$在$X=x$条件下的**条件分布函数**为$F_{Y|X}(y|x)=\int_{-\infty}^yf_{Y|X}(y|x)\,\textrm{d}y=\displaystyle{\int_{-\infty}^y\dfrac{f(x,y)}{f_X(x)}\textrm{d}y}$，同理$X$在$Y=y$条件下的条件分布函数为$F_{X|Y}(x|y)=$\$\int_{-\infty}^xf_{X|Y}(x|y)\,\textrm{d}x=\displaystyle{\int_{-\infty}^x\dfrac{f(x,y)}{f_Y(y)}}\textrm{d}x$。

### 二维均匀分布

\textcolor{violet}{**定义：**}若$(X,Y)$的概率密度为$f(x,y)=\left{\begin{array}{ll}
    \dfrac{1}{S_D}, & (x,y)\in D \\
    0, & \text{其他}
\end{array}\right.$，$S_D$为区域$D$的面积，则称$(X,Y)$在平面有界区域$D$上服从**均匀分布**。

二维均匀分布就是几何概型的二维情况。

### 二维正态分布

\textcolor{violet}{**定义：**}若$(X,Y)$的概率密度为：

{\fontsize{8.2pt}{10pt}$f(x,y)=\dfrac{1}{2\pi\sigma_1\sigma_2\sqrt{1-\rho^2}}\exp\left{-\dfrac{1}{2(1-\rho^2)}\left[\left(\dfrac{x-\mu_1}{\sigma_1}\right)^2-2\rho\left(\dfrac{x-\mu_1}{\sigma_1}\right)\left(\dfrac{y-\mu_2}{\sigma_2}\right)+\left(\dfrac{y-\mu_2}{\sigma_2}\right)^2\right]\right}$}

其中$\mu_1,\mu_2\in R$，$\sigma_1,\sigma_2>0$，$-1<\rho<1$，则称$(X,Y)$服从参数为$\mu_1,\mu_2,\sigma_1^2,\sigma_2^2,\rho$的**二维正态分布**，记为$(X,Y)\sim N(\mu_1,\mu_2;\sigma_1^2,\sigma_2^2;\rho)$。此时：

- $X\sim N(\mu_1,\sigma_1^2)$，$Y\sim N(\mu_2,\sigma_2^2)$，$\rho$为$X$与$Y$的相关系数，即$\rho=\dfrac{Cov(X,Y)}{\sqrt{DX}\sqrt{DY}}=\dfrac{Cov(X,Y)}{\sigma_1\sigma_2}$。
- $X,Y$的条件分布都是正态分布。
- $aX\pm bY$（$a\neq0$或$b\neq0$）服从正态分布$N(a\mu_1\pm b\mu_2,a^2\sigma_1^2+b^2\sigma_2^2)$。
- $XY$相互独立的充要条件是$XY$不相关，即$\rho=0$。

## 随机变量独立性

### 概念

\textcolor{violet}{**定义：**}设随机变量$X,Y$的联合分布函数为$F(x,y)$，边缘分布函数为$F_X(x)$，$F_Y(y)$，若对任意实数$x$，$y$，有$P{X\leqslant x,Y\leqslant y}=P{X\leqslant x}P{Y\leqslant y}$，即$F(x,y)=F_X(x)F_Y(y)$，则称随机变量$X$和$Y$相互独立。即对于离散型随机变量$P{X=x_i,Y=y_j}=P{X=x_i}P{Y=y_j}$。对于连续型随机变量$f(x,y)=f_X(x)f_Y(y)$。

### 充要条件

若$X,Y$独立，则

- 对于二维离散型随机变量，$p_{ij}=p_{i\cdot}\cdot p_{\cdot j}$。
- 对于二维连续型随机变量，$f(x,y)=f_X(x)\cdot f_Y(y)$。
- 对于二维随机变量，$F(x,y)=F_X(x)\cdot F_Y(y)$。（联合分布函数等于各自边缘函数乘积）

### 性质

若$X,Y$独立，则$f(X)$与$g(Y)$也相互独立。

若对所有$x_1,x_2,\cdots,x_n$有$F(x_1,x_2,\cdots,x_n)=F_{X_1}(x_1)F_{X_2}(x_2)\cdots F_{X_n}(x_n)$，则$X_1,X_2,\cdots,X_n$相互独立。

若$X_1,X_2,\cdots,X_n$相互独立，其中任意$k$个随机变量也相互独立。

若$X_1,X_2,\cdots,X_n$相互独立，则其各自的函数$g_1(X_1)g_2(X_2)\cdots g_n(X_n)$也相互独立。

### 独立同分布运算

若$XY$相互独立，则：

- 若$X\sim B(n,p)$，$Y\sim B(m,p)$，则$X+Y\sim B(n+m,p)$。
- 若$X\sim P(\lambda_1)$，$Y\sim P(\lambda_2)$，则$X+Y\sim P(\lambda_1+\lambda_2)$。
- 若$X\sim N(\mu_1,\sigma_1^2)$，$Y\sim N(\mu_2,\sigma_2^2)$，则$X+Y\sim N(\mu_1+\mu_2,\sigma_1^2+\sigma_2^2)$，$X-Y\sim N(\mu_1-\mu_2,\sigma_1^2+\sigma_2^2)$。

## 二维随机变量函数分布

\textcolor{violet}{**定义：**}设$X,Y$为随机变量，$g(x,y)$为二元函数，则以随机变量$X,Y$作为变量的函数$U=g(X,Y)$也是随机变量，称为**随机变量$X,Y$的函数**。

### 离散型

对于(离散型，离散型)随机变量函数分布也是离散型。

**例题：**将两封信投入3个信箱，设$X_1,X_2$分别表示第一个和第二个信箱投进的信的数量。

(1)$(X_1,X_2)$的联合分布，边缘分布并判断其独立性。

(2)在条件$X_2=1$下，$X_1$的条件分布。

(3)随机变量$Y_1=X_1+X_2$和$Y_2=X_1-X_2$的分布。

(1)解：因为该题目是二维离散型随机变量，所以分析：

| \diagbox{$x_1$}{$x_2$} | 0 | 1 | 2 | $X_1$边缘 |
| --- | --- | --- | --- | --- |
| 0 | 1/9 | 2/9 | 1/9 | 4/9 |
| 1 | 2/9 | 2/9 | 0 | 4/9 |
| 2 | 1/9 | 0 | 0 | 1/9 |
| $X_2$边缘 | 4/9 | 4/9 | 1/9 | 1 |
 

从而联合分布就是表格最中心的部分，边缘分布就是两边。

如$p_{11}=\dfrac{1}{9}\neq p_{1\cdot}p_{\cdot1}=\dfrac{4}{9}\dfrac{4}{9}=\dfrac{16}{81}$。所以$X_1X_2$不独立。

(2)解：$P{X_1=0|X_2=1}=\dfrac{P{X_1=0,X_2=1}}{P{X_2=1}}=\dfrac{p_{01}}{p_{\cdot1}}=\dfrac{2/9}{4/9}=\dfrac{1}{2}$。

$P{X_1=1|X_2=1}=\dfrac{P{X_1=1,X_2=1}}{P{X_2=1}}=\dfrac{p_{11}}{p_{\cdot1}}=\dfrac{2/9}{4/9}=\dfrac{1}{2}$。

$P{X_1=2|X_2=1}=\dfrac{P{X_1=2,X_2=1}}{P{X_2=1}}=\dfrac{p_{21}}{p_{\cdot1}}=\dfrac{0}{4/9}=0$。

(3)解：根据表格，$Y_1=X_1+X_2$的可能取值为0，1，2。

即$Y_1$的概率分布为$Y_1\sim\left(\begin{array}{ccc}
    0 & 1 & 2 \\
    \dfrac{1}{9} & \dfrac{4}{9} & \dfrac{4}{9}
\end{array}\right)$。

$Y_2=X_1-X_2$的可能取值为-2，-1，0，1，2.

$Y_2$的概率分布为$Y_2\sim\left(\begin{array}{ccccc}
    -2 & -1 & 0 & 1 & 2 \\
    \dfrac{1}{9} & \dfrac{2}{9} & \dfrac{1}{3} & \dfrac{2}{9} & \dfrac{1}{9}
\end{array}\right)$。

### 连续型

对于(连续型，连续型)随机变量函数分布也是连续型。可以采用分布函数法和卷积公式。

设$(X,Y)$的概率密度为$f(x,y)$，$Z=g(x,y)$，则$Z$的分布函数为$F_Z(z)=P(Z\leqslant z)=P(g(X,Y)\leqslant z)=\iint\limits_{g(x,y)\leqslant z}f(x,y)\,\textrm{d}x\textrm{d}y$，若$Z$仍然为联系型随机变量，则$Z$的概率密度为$f_Z(z)=F_Z'(z)$。

#### 和的分布

\textcolor{aqua}{**定理：**}设$(X,Y)\sim f(x,y)$，则$Z=X+Y$的概率密度为$f_Z(z)=\int_{-\infty}^{+\infty}f(x,z-x)\,\textrm{d}x=\int_{-\infty}^{+\infty}f(z-y,y)\,\textrm{d}y$。

证明：利用定义法$F_Z(z)=P{Z\leqslant z}=P{X+Y\leqslant z}=\iint\limits_Df(x,y)\,\textrm{d}x\textrm{d}y$，$D=x+y\leqslant z$。

$=\int_{-\infty}^{+\infty}\textrm{d}x\int_{-\infty}^{z-x}f(x,y)\,\textrm{d}y$。又$f_Z(z)=F_Z'(z)$，$=(\int_{-\infty}^{+\infty}\textrm{d}x\int_{-\infty}^{z-x}f(x,y)\,\textrm{d}y)'_z$。

$=\int_{-\infty}^{+\infty}(\int_{-\infty}^{z-x}f(x,y)\,\textrm{d}y)'_z\textrm{d}x=\int_{-\infty}^{+\infty}f(x,z-x)\,\textrm{d}x$

#### 差的分布

\textcolor{aqua}{**定理：**}设$(X,Y)\sim f(x,y)$，则$Z=X-Y$的概率密度为$f_Z(z)=\int_{-\infty}^{+\infty}f(x,x-z)\,\textrm{d}x=\int_{-\infty}^{+\infty}f(z+y,y)\,\textrm{d}y$。

#### 积的分布

\textcolor{aqua}{**定理：**}设$(X,Y)\sim f(x,y)$，则$Z=XY$的概率密度为$f_Z(z)=\displaystyle{\int_{-\infty}^{+\infty}}\dfrac{1}{\vert x\vert}$\$f\left(x,\dfrac{z}{x}\right)\,\textrm{d}x=\displaystyle{\int_{-\infty}^{+\infty}}\dfrac{1}{\vert y\vert}f\left(\dfrac{z}{y},y\right)\,\textrm{d}y$。

#### 商的分布

\textcolor{aqua}{**定理：**}设$(X,Y)\sim f(x,y)$，则$Z=\dfrac{X}{Y}$的概率密度为$f_Z(z)=\displaystyle{\int_{-\infty}^{+\infty}}\vert y\vert f(yz,z)$\$\,\textrm{d}y$。

这里不积$y$只积$x$，因为$x=zy$，所以积分简单从而只积$x$。

#### 最值的分布

需要根据最值的定义得到$XY$的概率分布。设$(X,Y)$的联合分布函数为$F(x,y)$，$XY$的分布函数分别为$F_X(x)$和$F_Y(y)$，则$Z=\max(X,Y)$的分布函数为$F_{max}(z)=P{\max(X,Y)\leqslant z}=P{X\leqslant z,Y\leqslant z}=F(z,z)$，$Z=\min(X,Y)$的分布函数为$F_{min}(z)=P{\min(X,Y)\leqslant z}=P{(X\leqslant z)\cup(Y\leqslant z)}=P{X\leqslant z}+P{Y\leqslant z}-P{X\leqslant z,Y\leqslant z}=F_X(z)+F_Y(z)-F(z,z)$。

如$P{\min(X,Y)\geqslant 1}=P{X\geqslant1,Y\geqslant1}=P{X\geqslant1}P{Y\geqslant1}$。

#### 卷积公式

积谁不换谁，换完求偏导。

当$XY$相互独立时，对于联合概率密度就能变成边缘概率密度的乘积，得到卷积公式\textcolor{violet}{**定义：**}

$f_Z(z)=\int_{-\infty}^{+\infty}f_X(x)f_Y(z-x)\,\textrm{d}x=\int_{-\infty}^{+\infty}f_X(z-y)f_Y(y)\,\textrm{d}y$。

$f_Z(z)=\int_{-\infty}^{+\infty}f_X(x)f_Y(x-z)\,\textrm{d}y=\int_{-\infty}^{+\infty}f_X(y+z)f_Y(y)\,\textrm{d}x$。

$f_Z(z)=\displaystyle{\int_{-\infty}^{+\infty}}\dfrac{1}{\vert x\vert}f_X(x)f_Y\left(\dfrac{z}{x}\right)\,\textrm{d}x=\displaystyle{\int_{-\infty}^{+\infty}}\dfrac{1}{\vert y\vert}f_X\left(\dfrac{z}{y}\right)f_Y(y)\,\textrm{d}y$。

$f_Z(z)=\int_{-\infty}^{+\infty}f_X(zy)f_Y(y)\,\textrm{d}y$。

**例题：**设随机变量$X,Y$相互独立，其概率密度分别为

$f_X(x)=\left{\begin{array}{ll}
    e^{-x}, & x>0 \\
    0, & \text{其他}
\end{array}\right.$，$f_Y(y)=\left{\begin{array}{ll}
    2y, & 0<y<1 \\
    0, & \text{其他}
\end{array}\right.$，

(1)求$(X,Y)$概率密度。

(2)求$Z=X+Y$的概率密度。

(1)解：因为$X,Y$相互独立，所以$f(X,Y)=f_X(x)\cdot f_Y(y)$。

$\therefore f(X,Y)=\left{\begin{array}{ll}
    2e^{-x}y, & x>0\cap0<y<1 \\
    0, & \text{其他}
\end{array}\right.$。

(2)解：

第一种方法是分布函数法，即使用定义来解决随机变量函数分布。

$F_Z(z)=P{Z\leqslant z}=P{X+Y\leqslant z}$。$XY$的联合分布图形是一个高为1长无穷的长方形。利用直线$x=x_0$与定义区间与$y\leqslant -x+z$对$z$进行范围讨论。

若$z<0$，$X+Y\leqslant z$不可能，即$D$与$y\leqslant-x+z$交集为空，所以$F_Z(z)=0$。

若$0\leqslant z<1$，则$y\leqslant -x+z$与区间相交于$(0,z)$和$(z,0)$，利用直线$x=x_0$对区间求积分$xy$上下限，$F_Z(z)=\int_0^z\textrm{d}x\int_0^{z-x}2e^{-x}y\,\textrm{d}y=z^2-2z-2e^{-z}+2$。

若$z>1$，则$y\leqslant -x+z$与区间交集是一个梯形，若先积$y$后积$x$，积分区间要分为两个部分来计算，所以改变积分顺序，先积$y$再积$x$，用$y=y_0$来计算积分上下限得到$F_Z(z)=\int_0^1\textrm{d}y\int_0^{z-y}2e^{-x}y\,\textrm{d}x=1-2e^{-z}$。

$\therefore f_Z(z)=F_Z'(z)=\left{\begin{array}{ll}
    2z+2e^{-z}-2, & 0<z<1 \\
    2e^{-z}, & z>1 \\
    0, & **其他**
\end{array}\right.$。（等号在哪里无所谓）

第二种方法是卷积公式法。$f_Z(z)=\int_{-\infty}^{+\infty}f(x,z-x)\,\textrm{d}x=\int_{-\infty}^{+\infty}f_X(x)f_Y(z-x)\,\textrm{d}x$，现在已知$f_X(x)$，所以只用求$f_Y(z-x)$。

$\therefore f_Y(z-x)=\left{\begin{array}{ll}
    2(z-x), & 0<z-x<1 \\
    0, & **其他**
\end{array}\right.$。

$f_X(x)f_Y(z-x)=\left{\begin{array}{ll}
    2e^{-x}(z-x), & 0<x<z<x+1 \\
    0, & \text{其他}
\end{array}\right.$，所得的区域是梯形。

当$z<0$，则$z=z_0$与图形区间无交集，所以$f_Z(z)=0$。

当$0<z<1$时，$f_Z(z)=\int_0^z2e^{-x}(z-x)\,\textrm{d}x=2z+2e^{-z}-2$。

当$z>1$时，$f_Z(z)=\int_{z-1}^z2e^{-x}(z-x)\,\textrm{d}x=2e^{-z}$。

**例题：**设二维随机变量$(X,Y)$在矩形区域$D={(x,y)|0\leqslant x\leqslant 2,0\leqslant y\leqslant 1}$上服从均匀分布，求边长为$X$和$Y$的矩形面积$Z$的概率密度。

解：$(X,Y)$在矩形区域$D$服从均匀分布，$\therefore f(x,y)=\left{\begin{array}{ll}
    \dfrac{1}{2}, & (x,y)\in D \\
    0, & \text{其他}
\end{array}\right.$。

根据区间：$0\leqslant x\leqslant2$，$0\leqslant\dfrac{z}{x}=y\leqslant1$，$0\leqslant z\leqslant x\leqslant2$，所以区域就是底2高2的下三角。

又$Z=XY\sim f_Z(z)=\displaystyle{\int_{-\infty}^{+\infty}\dfrac{1}{\vert x\vert}f\left(x,\dfrac{z}{x}\right)\,\textrm{d}x}$，且$f\left(x,\dfrac{z}{x}\right)=\dfrac{1}{2}$。

当$0<z<2$时，$f_Z(z)=\displaystyle{\int_z^2}\dfrac{1}{x}\dfrac{1}{2}\,\textrm{d}x=\dfrac{1}{2}(\ln2-\ln z)$。

即$f_Z(z)=\left{\begin{array}{ll}
    \dfrac{1}{2}(\ln2-\ln z), & 0<z<2 \\
    0, & \text{其他}
\end{array}\right.$。

### 混合型

对于(离散型，连续型)随机变量函数分布是连续型。可以采用全概率公式。

即使用全集分解思想解决，若$A$是离散型随机变量，$B$是连续型随机变量，则$P(B)=P(B\Omega)=P(BA_1\cup BA_2\cup\cdots)=P(BA_1)+P(BA_2)\cdots=P(A_1)P(B|A_1)+P(A_2)P(B|A_2)+\cdots$。这就是全概率公式。

设$X$的分布律为$P{X=x_i}=P_i$，$Y$为连续型随机变量，$Z=g(X,Y)$，则$Z$的分布函数为$F_Z(z)=P{Z\leqslant z}=P{g(X,Y)\leqslant z}=\sum\limits_iP{X=x_i}P{g(X,Y)\leqslant z|X=x_i}=\sum\limits_iP_iP{g(x_i,Y)\leqslant z}$。

**例题：**设随机变量$X$与$Y$相互独立，其中$X$概率分布为$\left(\begin{array}{cc}
    1 & 2 \\
    0.3 & 0.7
\end{array}\right)$，而$Y$的概率密度为$f(y)$，求随机变量$U=X+Y$的概率密度$g(u)$。

解：$G(u)=P{U\leqslant u}=P{X+Y\leqslant u}$。

$=P{X+Y\leqslant u,\Omega}=P{X+Y\leqslant u,{X=1}\cup{X=2}}=P{(X+Y\leqslant u,X=1)\cup(X+Y\leqslant u,X=2)}=P{X+Y\leqslant u,X=1}+P{X+Y\leqslant u,X=2}=P(X=1)P{X+Y\leqslant u|X=1}+P(X=2)P{X+Y\leqslant u|X=2}=0.3P{Y\leqslant u-1|X=1}+0.7P{Y\leqslant u-2|X=2}$，又$XY$相互独立，所以$X$的条件不影响$Y$的概率，$=P{Y\leqslant u-1}+P{Y\leqslant u-2}=0.3F_Y(u-1)+0.7F_Y(u-2)$。

$g(u)=G'(u)=0.3f_Y(u-1)\cdot1+0.7f_Y(u-2)\cdot1$。

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\knowledge\3-digital-features\digital-features.tex`

有时候研究随机变量，其是没有具体的概率分布的，而对于这种类型我们只用研究其数学特征就可以了。

## 一维随机变量数字特征

### 数学期望

#### 概念

设$X$是随机变量，$Y$是$X$的函数，$Y=g(X)$。

\textcolor{violet}{**定义：**}若$X$是离散型随机变量，其分布列为$p_i=P{X=x_i}$（$i=1,2,\cdots$），若级数$\sum\limits_{i=1}^\infty x_ip_i$绝对收敛，则称随机变量$X$的数学期望存在，并将级数和$\sum\limits_{i=1}^\infty x_ip_i$称为随机变量$X$的**数学期望**，记为$E(X)$或$EX$，即$EX=\sum\limits_{i=1}^\infty x_ip_i$，否则$X$数学期望不存在。（数学期望实际上是一种加权的合理平均值）

若级数$\sum\limits_{i=1}^\infty g(x_i)p_i$也绝对收敛，则称$Y=g(X)$的数学期望$E[g(X)]$存在，且$E[g(X)]=\sum\limits_{i=1}^\infty g(x_i)p_i$，否则$g(X)$的数学期望不存在。

\textcolor{violet}{**定义：**}若$X$是连续型随机变量，其概率密度为$f(x)$。若积分$\int_{-\infty}^{+\infty}xf(x)\,\textrm{d}x$绝对收敛，则称$X$的数学期望存在，且$EX=\int_{-\infty}^{+\infty}xf(x)\,\textrm{d}x$，否则$X$的数学期望不存在。

若积分$\int_{-\infty}^{+\infty}g(x)f(x)\,\textrm{d}x$绝对收敛，则称$g(X)$的数学期望存在，$E[g(X)]=\int_{-\infty}^{+\infty}g(x)f(x)\,\textrm{d}x$，否则$g(X)$的数学期望不存在。

#### 性质

- 对任意常数$a_i$和随机变量$X_i$（$i=1,2,\cdots,n$）有$E\left(\sum\limits_{i=1}^na_iX_i\right)=\sum\limits_{i=1}^na_iEX_i$，其中$Ec=c$，$E(aX+c)=aEX+c$，$E(X\pm Y)=EX\pm EY$。
- 若$XY$相互独立，则$E(XY)=EX\cdot EY$，$E[g_1(X),g_2(Y)]=E[g_1(X)]\cdot E[g_2(Y)]$，一般若$X_1,X_2,\cdots,X_n$相互独立，则$E\left(\prod\limits_{i=1}^nX_i\right)=\prod\limits_{i=1}^nEX_i$，$E\left[\prod\limits_{i=1}^ng_i(X_i)\right]=\prod\limits_{i=1}^nE[g_i(X_i)]$。

### 方差标准差

#### 概念

\textcolor{violet}{**定义：**}设$X$是随机变量，若$E[(X-EX)^2]$存在，则称$E[(X-EX)^2]$为$X$的**方差**，记为$D(X)$或$DX$，即$DX=E[(X-EX)^2]=E(X^2)-(EX)^2=EX^2-E^2X$。称$\sqrt{DX}$为$X$的**标准差**或**均方差**，记为$\sigma(X)$，称随机变量$X^*=\dfrac{X-EX}{\sqrt{DX}}$为$X$的**标准化随机变量**，此时$EX^*=0$，$DX^*=1$。

当$X$为离散型随机变量时$D(X)=\sum\limits_{i=1}^\infty[x_i-E(X)]^2p_i$，当$X$为连续型随机变量时$D(X)=\int_{-\infty}^{+\infty}[x-E(X)]^2f(x)\,\textrm{d}x$。

#### 性质

- $DX\geqslant0$，$E(X^2)=DX+(EX)^2\geqslant(EX)^2$。
- $Dc=0$。
- $D(aX+b)=a^2DX$。
- $D(X\pm Y)=DX+DY\pm2Cov(X,Y)=DX+DY\pm2E[(X-EX)(Y-EY)]$。
- 若$XY$相互独立，则$D(aX\pm bY)=a^2DX+b^2DY$，一般若$X_1,X_2,\cdots,X_n$相互独立，$g_i(x)$为关于$x$的连续函数，则$D\left(\sum\limits_{i=1}^na_iX_i\right)=\sum\limits_{i=1}^na_i^2DX_i$，$D\left[\sum\limits_{i=1}^ng_i(X_i)\right]=\sum\limits_{i=1}^nD[g_i(X_i)]$。

### 切比雪夫不等式

\textcolor{violet}{**定义：**}若随机变量$X$的方差$DX$存在，则对任意$\epsilon>0$，有$P{\vert X-EX\vert\geqslant\epsilon}\leqslant\dfrac{DX}{\epsilon^2}$或$P{\vert X-EX\vert<\epsilon}\geqslant1-\dfrac{DX}{\epsilon^2}$。

$P{\vert X-EX\vert\geqslant\epsilon}$即代表变量与期望的差距大于某个值的概率，$DX$就是方差，$DX$越小证明波动越小，波动在$\epsilon$外的概率就越小，反之同理，而$\epsilon$越小，则$\dfrac{DX}{\epsilon^2}$越大，则代表$X$靠近期望$EX$的概率越大，反之同理。

证明：若$X$是连续型随机变量，令$\vert X-EX\vert\geqslant\epsilon=D$，则$P{\vert X-EX\vert\geqslant\epsilon}=\int\limits_Df(x)\,\textrm{d}x$，又该区间上$\vert X-EX\vert\geqslant\epsilon$，$\therefore\dfrac{(X-EX)^2}{\epsilon^2}\geqslant 1$。

$\displaystyle{\int\limits_Df(x)\,\textrm{d}x\leqslant\int\limits_D\dfrac{(X-EX)^2}{\epsilon^2}f(x)\,\textrm{d}x\leqslant\int_{-\infty}^{+\infty}\dfrac{(X-EX)^2}{\epsilon^2}f(x)\,\textrm{d}x}$

$=\displaystyle{\dfrac{1}{\epsilon^2}\int_{-\infty}^{+\infty}(X-EX)^2f(x)\,\textrm{d}x}=\dfrac{DX}{\epsilon^2}$。

可以用于估算随机变量在某范围中取值的概率，也可以证明某些收敛性问题（如数学统计章节中的一致性）。

**例题：**设$XY$为随机变量，数学期望都是2，方差分别为1和4，相关系数为0.5，尝试估计估计概率$P{\vert X-Y\vert\geqslant6}$。

解：令$Z=X-Y$，$\therefore EZ=E(X-Y)=EX-EY=2-2=0$，所以$P{\vert X-Y\vert\geqslant6}=P{\vert X-Y-0\vert\geqslant6}=P{\vert Z-EZ\vert\geqslant6}\leqslant\dfrac{DZ}{6^2}=\dfrac{3}{36}=\dfrac{1}{2}$。

### 常用分布数字特征

    
| <{}|m{220pt}<{}|c|c|}
        
        分布 | 分布列$p_i$或概率密度$f(x)$ | 期望 | 方差 |
| --- | --- | --- | --- |
| 0-1分布$B(1,p)$ | $P{X=k}=p^k(1-p)^{1-k}$，$k=0,1$ | $p$ | $p(1-p)$ |
| 二项分布$B(n,p)$ | $P{X=k}=C_n^kp^k(1-p)^{n-k}$，$k=0,\cdots,n$ | $np$ | $np(1-p)$ |
| 泊松分布$P(\lambda)$ | $P{X=k}=\dfrac{\lambda^k}{k!}e^{-\lambda}$，$k=0,\cdots$ | $\lambda$ | $\lambda$ |
| 几何分布$G(p)$ | $P{X=k}=(1-p)^{k-1}$，$p,k=1,\cdots$ | $\dfrac{1}{p}$ | $\dfrac{1-p}{p^2}$ |
| 正态分布$N(\mu,\sigma^2)$ | $f(x)=\dfrac{1}{\sqrt{2\pi}\sigma}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$，$x\in R$ | $\mu$ | $\sigma^2$ |
| 均匀分布$U(a,b)$ | $f(x)=\dfrac{1}{b-a}$，$a<x<b$ | $\dfrac{a+b}{2}$ | $\dfrac{(b-a)^2}{12}$ |
| 指数分布$E(\lambda)$ | $f(x)=\lambda e^{-\lambda x}$，$x>0$ | $\dfrac{1}{\lambda}$ | $\dfrac{1}{\lambda^2}$ |

## 二维随机变量数字特征

### 数学期望

\textcolor{violet}{**定义：**}若$XY$为随机变量，$g(X,Y)$为$XY$的函数，如果$(X,Y)$为离散型随机变量，其联合分布为$p_{ij}=P{X=x_i,Y=y_i}$（$i,j=1,2,\cdots$），若级数$\sum\limits_i\sum\limits_jg(x_i,y_j)p_{ij}$绝对收敛，则$E[g(X,Y)]=\sum\limits_i\sum\limits_jg(x_i,y_j)p_{ij}$；如果$(X,Y)$为连续型随机变量，其概率密度为$f(x,y)$，若积分$\int_{-\infty}^{+\infty}\int_{-\infty}^{+\infty}g(x,y)f(x,y)\,\textrm{d}x\textrm{d}y$绝对收敛，则定义$E[g(X,Y)]=\int_{-\infty}^{+\infty}\int_{-\infty}^{+\infty}g(x,y)f(x,y)\,\textrm{d}x\textrm{d}y$。

### 协方差相关系数

#### 概念

\textcolor{violet}{**定义：**}若随机变量$XY$的方差存在且$DX>0$，$DY>0$，则称$E[(X-EX)(Y-EY)]$为随机变量$X$与$Y$的**协方差**，记为$Cov(X,Y)$，即$Cov(X,Y)=E[(X-EX)(Y-EY)]=E(XY-XEY-YEX+EXEY)=E(XY)-EX\cdot EY$。

其中$E(XY)=\left{\begin{array}{l}
    \sum\limits_i\sum\limits_jx_iy_jP{X=x_i,Y=y_j} \\
    \int_{-\infty}^{+\infty}\int_{-\infty}^{+\infty}xyf(x,y)\,\textrm{d}x\textrm{d}y
\end{array}\right.$。

从定义来看，方差$DX$就是自己的协方差$Cov(X,X)$。

协方差也可以标准化，已知$X^*=\dfrac{X-EX}{\sqrt{DX}}$，$Y^*=\dfrac{Y-EY}{\sqrt{DY}}$，则$Cov(X^*,Y^*)\\=Cov(\dfrac{X-EX}{\sqrt{DX}},\dfrac{Y-EY}{\sqrt{DY}})=\dfrac{Cov(X-EX,Y-EY)}{\sqrt{DX}\sqrt{DY}}\\=\dfrac{Cov(X,Y)-Cov(X,EY)-Cov(EX,Y)+Cov(EX,EY)}{\sqrt{DX}\sqrt{DY}}=\dfrac{Cov(X,Y)}{\sqrt{DXDY}}$。

\textcolor{violet}{**定义：**}$\rho_{XY}=\dfrac{Cov(X,Y)}{\sqrt{DX}\sqrt{DY}}$为随机变量$XY$的**相关系数**。若$\rho_{XY}=0$，则$XY$不相干，否则相关。

相关系数是描述随机变量$XY$之间的线性关系，绝对值越靠近1则越线性相关。相关系数为0不代表没有其之间没有关系，也可能存在非线性关系。

#### 性质

- 对称性：$Cov(X,Y)=Cov(Y,X)$，$\rho_{XY}=\rho_{YX}$，$Cov(X,X)=DX$，$\rho_{XX}=1$。
- 线性性：$Cov(X,c)=0$，$Cov(aX+b,Y)=aCov(X,Y)$，$Cov(X_1+X_2,Y)=Cov(X_1,Y)+Cov(X_2,Y)$。一般$Cov\left(\sum\limits_{i=1}^na_iX_i,Y\right)=\sum\limits_{i=1}^nCov(X_i,Y)$。
- 若$XY$相互独立，则$Cov(X,Y)=0$。$D(\sum X)=\sum DX$。
- $D(X\pm Y)=DX+DY\pm2Cov(X,Y)$。
- 相关系数有界性：$\vert\rho_{XY}\vert\leqslant1$。
- 线性关系下的相关系数：若$Y=aX+b$，则$\rho_{XY}=\left{\begin{array}{ll}
        1, & a>0 \\
        -1, & a<0
    \end{array}\right.$。

**例题：**设随机变量$XY$的概率分布分别为：

    
| <{}|m{40pt}<{}m{40pt}<{}}
        
        $X$ | 0 | 1 |
| --- | --- | --- |
| $P$ | 1/3 | 2/3 |

    
| <{}|m{40pt}<{}m{40pt}<{}m{40pt}<{}}
        
        $Y$ | -1 | 0 | 1 |
| --- | --- | --- | --- |
| $P$ | 1/3 | 1/3 | 1/3 |

且$P{X^2=Y^2}=1$。

(1)求随机变量$(X,Y)$的概率分布。

(2)求$Z=XY$的概率分布。

(3)求$XY$的相关系数$\rho_{XY}$。

(1)解：根据已知的题目条件可以知道对应的边缘概率分布：

    
| \diagbox{$X$}{$Y$} | -1 | 0 | 1 | $X$边缘 |
| --- | --- | --- | --- | --- |
| 0 |  |  |  | 1/3 |
| 1 |  |  |  | 2/3 |
| $Y$边缘 | 1/3 | 1/3 | 1/3 | 1 |

又$P{X^2=Y^2}=1$，所以$P{X^2\neq Y^2}=0$，所以$X=\pm Y$，解得：

    
| \diagbox{$X$}{$Y$} | -1 | 0 | 1 | $X$边缘 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1/3 | 0 | 1/3 |
| 1 | 1/3 | 0 | 1/3 | 2/3 |
| $Y$边缘 | 1/3 | 1/3 | 1/3 | 1 |

(2)解：$Z=XY$的可能取值为-1，0，1。所以根据表格：

$P{Z=-1}=P{X=1,Y=-1}=\dfrac{1}{3}$。

$P{Z=1}=P{X=1,Y=1}=\dfrac{1}{3}$。

$P{Z=0}=1-P{Z=1}-P{Z=-1}=\dfrac{1}{3}$。

(3)解：$\rho=\dfrac{Cov(X,Y)}{\sqrt{DX}\sqrt{DY}}=\dfrac{EXY-EXEY}{\sqrt{DX}\sqrt{DY}}=0$。

## 独立性与相关性

相关性是线性相关性。

- 独立则一定不相关，但是不相关不一定独立。
- 如果相关则一定不独立。
- 如果$(X,Y)$服从二维正态分布，则$XY$独立与$XY$不相关是充要条件。

### 分布判断独立性

都是通过分布情况判断独立性：

- $F(x,y)=F_X(x)\cdot F_Y(y)$。
- $f(x,y)=f_X(x)\cdot f_Y(y)$。
- $P{X=x_i,Y=y_j}=P{X=x_i}\cdot P{Y=y_j}$。

### 数字特征判断相关性

通过相关系数$\rho_{XY}$来判断是否存在线性相关性。

$\rho_{XY}=0\Leftrightarrow Cov(X,Y)=0\Leftrightarrow E(XY)=EX\cdot EY\Leftrightarrow D(X\pm Y)=DX+DY$。

### 基本判别流程

当讨论随机变量$XY$的相关性独立性时：

- 计算$Cov(X,Y)=E(XY)-EXEY$判断是否为0。
- 当$Cov(X,Y)\neq0$时则$XY$相关不独立。
- 当$Cov(X,Y)=0$时则$XY$不相关。
- 若$P(XY)=P(X)P(Y)$则$XY$不相关但独立，否则不相关不独立。

**例题：**设随机变量$X$的概率密度为$f(x)=\dfrac{1}{2}e^{-\vert x\vert}$，$x\in(-\infty,+\infty)$。证明$X$与$\vert X\vert$不相关且不独立。

解：$Cov(X,Y)=EXY-EXEY=EX\vert X\vert-EXE\vert X\vert$。

其中$EX=\displaystyle{\int_{-\infty}^{+\infty}}x\cdot\dfrac{1}{2}e^{-\vert x\vert}\,\textrm{d}x=0$，$EXY=\displaystyle{\int_{-\infty}^{+\infty}}x\cdot\dfrac{1}{2}e^{-\vert x\vert}\vert x\vert\,\textrm{d}x=0$。

$\therefore\rho_{XY}=0$，从而$XY$不相关。

令$X\leqslant a$，则$P{X\leqslant a}$。而$P{\vert X\vert\leqslant a}=P{-a\leqslant X\leqslant a}<P{X\leqslant a}$。

$\therefore P{X\leqslant a,\vert X\vert\leqslant a}=P{\vert X\vert\leqslant a}$，又$P{X\leqslant a}<1$。

$\therefore P{X\leqslant a,\vert X\vert\leqslant a}\neq P{\vert X\vert\leqslant a}\cdot P{\vert X\vert\leqslant a}$，所以不独立。

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\knowledge\4-law-of-large-numbers-and-central-limit-theorem\law-of-large-numbers-and-central-limit-theorem.tex`

这些定理与定律是针对极大量数据的概率分析，是概率论向数理统计的过渡。

大数定律与中心定理成立的首要条件都是独立同分布且数学期望存在。

大数定律用于表示实验均值逼近期望，中心极限定理表示独立同分布的变量逼近正态分布。

## 依概率收敛

\textcolor{violet}{**定义：**}设随机变量$X$与随机变量序列${X_n}$（$n=1,2,3\cdots$），如果对任意的$\epsilon>0$，有$\lim\limits_{n\to\infty}P{\vert X_n-X\vert\geqslant\epsilon}=0$或$\lim\limits_{n\to\infty}P{\vert X_n-X\vert<\epsilon}=1$，则称随机变量序列${X_n}$**依概率收敛于随机变量$X$**，记为$\lim\limits_{n\to\infty}X_n=X(P)$或$X_n\overset{P}{\rightarrow}X(n\to\infty)$。

即在某项后面的全部项全部落在区域内的概率为1。（不是严格的极限，可能存在超过范围的点，但是不影响后面的点在区域内）

通常使用伯努利试验类似的频率来估计概率，从而来极限逼近真实概率，但是进行试验时很可能不凑巧出现了概率很小的情况从而破坏了试验的概率随着频率变大而逼近真实概率，所以这种就是依概率收敛。比如抛硬币试验概率：$\dfrac{6}{10}$，$\dfrac{16}{20}$，$\dfrac{21}{40}$，其中$\dfrac{15}{20}$就是一个特殊的情况，但是不影响后面的收敛。

## 大数定律

在满足一定的条件下，大数定律均为$\dfrac{1}{n}\sum\limits_{i=1}^nX_i\overset{P}{\rightarrow}E\left(\dfrac{1}{n}\sum\limits_{i=1}^nX_i\right)$。

所以大数定律一般是考定律成立条件与结论正确性。

### 切比雪夫大数定律

\textcolor{violet}{**定义：**}假设随机变量序列${X_n}$（$n=1,2,3\cdots$）是**相互独立**的（不一定同分布），若期望$EX$存在，且方差$DX_i$（$i\geqslant1$）**存在且一致有上界**，即存在常数$C$，使得$DX_i\leqslant C$对一切$i\geqslant1$均成立，则$\forall\epsilon>0$，$\lim\limits_{n\to\infty}P\left{\left\vert\dfrac{1}{n}\sum\limits_{i=1}^nX_i-\dfrac{1}{n}\sum\limits_{i=1}^nEX_i\right\vert<\epsilon\right}=1$，${X_n}$服从大数定律：$\dfrac{1}{n}\sum\limits_{i=1}^nX_i\overset{P}{\longrightarrow}\dfrac{1}{n}\sum\limits_{i=1}^nEX_i$。即$\overline{X}\overset{P}{\rightarrow}E\overline{X}$。

即均值收敛于期望的均值。

证明：$E\left(\dfrac{1}{n}\sum\limits_{i=1}^nX_i\right)=\dfrac{1}{n}\sum\limits_{i=1}^nEX_i$，又$X_i$不相关，则$Cov(X_i,X_j)=0$。

则$D\left(\dfrac{1}{n}\sum\limits_{i=1}^nX_i\right)=\dfrac{1}{n^2}\sum\limits_{i=1}^nDX_i\leqslant\dfrac{nC}{n^2}=\dfrac{C}{n}$。

又根据切比雪夫不等式$1\geqslant\lim\limits_{n\to\infty}P\left{\left\vert\dfrac{1}{n}\sum\limits_{i=1}^nX_i-\dfrac{1}{n}\sum\limits_{i=1}^nEX_i\right\vert<\epsilon\right}\geqslant1-\dfrac{D\left(\dfrac{1}{n}\sum_{i=1}^nX_i\right)}{\epsilon^2}\geqslant1-\dfrac{C}{n\epsilon^2}\xrightarrow{n\to+\infty}1$。

根据夹逼定理$\lim\limits_{n\to\infty}P\left{\left\vert\dfrac{1}{n}\sum\limits_{i=1}^nX_i-\dfrac{1}{n}\sum\limits_{i=1}^nEX_i\right\vert<\epsilon\right}$=1。

**例题：**设$X_1,X_2,\cdots,X_n,\cdots$为相互独立的随机变量序列，$X_n$服从参数为$n$的指数分布（$n\leqslant1$），则下列随机变量序列中不服从切比雪夫大数定律的是()。

$A.X_1,\dfrac{1}{2}X_2,\cdots,\dfrac{1}{n}X_n,\cdots$$B.X_1,X_2,\cdots,X_n,\cdots$

$C.X_1,2X_2,\cdots,nX_n,\cdots$$D.X_1,2^2X_2,\cdots,n^2X_n,\cdots$

解：切比雪夫大数定律要求有两点，一个是随机变量序列有解，一个是方差存在上界，即$DX_i\leqslant C$。因为题目说明相互独立，所以只用考虑方差上界。

$\because X_n\sim E(n)$，$\therefore EX_n=\dfrac{1}{n}$，$DX_n=\dfrac{1}{n^2}$。

对于$A$，$D\left(\dfrac{1}{n}X_n\right)=\dfrac{1}{n^2}DX_n=\dfrac{1}{n^4}\leqslant1$。对于$B$，$DX_n=\dfrac{1}{n^2}\leqslant1$。

对于$C$，$D(nX_n)=n^2\dfrac{1}{n^2}=1$，对于$D$，$D(n^2X_n)=n^4\dfrac{1}{n^2}=n^2\overset{n\to\infty}{\longrightarrow}\infty$。

所以选择$D$。

### 伯努利大数定律

\textcolor{violet}{**定义：**}假设$\mu_n$是$n$重伯努利试验中事件$A$发生的次数，在每次试验中事件$A$发生的概率为$p$（$0<p<1$），则$\dfrac{\mu_n}{n}\overset{P}{\longrightarrow}p$，即对任意的$\epsilon>0$，有$\lim\limits_{n\to\infty}P\left{\left\vert\dfrac{\mu_n}{n}-p\right\vert<\epsilon\right}=\lim\limits_{n\to\infty}P\left{\left\vert\dfrac{1}{n}\sum\limits_{i=1}^nX_i-\dfrac{1}{n}\sum\limits_{i=1}^nEX_i\right\vert<\epsilon\right}=\lim\limits_{n\to\infty}P\\\left{\left\vert\dfrac{1}{n}\sum\limits_{i=1}^nX_i-\dfrac{1}{n}\sum\limits_{i=1}^nEX_i\right\vert<\epsilon\right}=1$。

可以看作通过$n$重伯努利试验，一个事件的试验概率$\dfrac{\mu_n}{n}$会逼近一个固定的事件概率$p$。

证明：$n$重伯努利试验，则$\mu_n\sim B(n,p)$，$E_{\mu_n}=np$，$D_{\mu_n}=np(1-p)$。

则$E\left(\dfrac{\mu_n}{n}\right)=p$，$D\left(\dfrac{\mu_n}{n}\right)=\dfrac{p(1-p)}{n}$。

切比雪夫不等式：$\forall\epsilon>0$，$1\geqslant P{\vert\dfrac{\mu_n}{n}-p\vert<\epsilon}\geqslant1-\dfrac{p(1-p)}{n\epsilon^2}\xrightarrow{n\to+\infty}1$。

根据夹逼定理$\lim\limits_{n\to\infty}P\left{\left\vert\dfrac{\mu_n}{n}-p\right\vert<\epsilon\right}=1$。

### 辛钦大数定律

辛钦大数定律类似切比雪夫大数定律的特殊化，将序列约束为同分布。（但是对方差没有要求，所以不能按切比雪夫定律的证明来做）

\textcolor{violet}{**定义：**}假设随机变量序列${X_n}$（$n=1,2,3\cdots$）是**相互独立**的**同分布**的，如果$EX_i=\mu$（$i=1,2,\cdots$）**存在**，则$\dfrac{1}{n}\sum\limits_{i=1}^nX_i\overset{P}{\longrightarrow}\mu$，即对任意的$\epsilon>0$有$\lim\limits_{n\to\infty}P\left{\left\vert\dfrac{1}{n}\sum\limits_{i=1}^nX_i-\mu\right\vert<\epsilon\right}=1$。也可以转换为即$\overline{X}\overset{P}{\rightarrow}E\overline{X}$。

即能用平均数可以来逼近期望。

**例题：**假设随机变量序列$X_1,X_2,\cdots,X_n,\cdots$相互独立，根据辛钦大数定律，当$n\to\infty$时，$\dfrac{1}{n}\sum\limits_{i=1}^nX_i$依概率收敛于数学期望，只要${X_n}$()。

$A.$有相同的数学期望$B.$服从同一离散型分布

$C.$服从同一泊松分布$D.$服从同一连续型分布

解：辛钦大数定律要求三点：随机变量序列独立、拥有同样分布、期望存在。

已知题目表示变量相互独立，所以只用证明有同样分布、有期望就可以。

对于$BD$而言满足是有分布的，但是此时不一定有期望，所以$BD$不行。

对于$A$有相同期望，只要求有期望就可以了，相同期望不一定同一分布。

对于$D$服从同一分布，且泊松分布期望存在。

**例题：**将一枚骰子重复投掷$n$次，当$n\to\infty$时，$n$次掷出的点数的算术平均值$\overline{X}$依概率收敛于何值？

解：根据题目，投掷是独立事件，发生概率是离散的同一分布，且期望存在$=\dfrac{1}{6}\sum\limits_{i=1}^6i=3.5$，所以使用辛钦大数定律。

所以根据辛钦大数定律$\overline{X_n}\overset{P}{\rightarrow}E\overline{X_n}=EX_i=3.5$。

## 中心极限定理

中心极限定理总结来看均为：若$X_i$独立同分布于某一分布$F$，则$\sum\limits_{i=1}^nX_i\overset{n\to\infty}{\sim}N(n\mu,n\sigma^2)$。

即无论什么分布的事件在次数无限大的情况下近乎正态分布。

$n$一般大于10以上即可使用中心极限定理。

### 列维-林德伯格定理

\textcolor{violet}{**定义：**}假设${X_n}$是独立分布的随机变量序列，若$EX_i=\mu$，$DX_i=\sigma^2>0$（$i=1,2,\cdots$）存在，则对任意的实数$x$，有$\lim\limits_{n\to\infty}P\left{\dfrac{\sum\limits_{i=1}^nX_i-n\mu}{\sqrt{n}\sigma}\leqslant x\right}=\dfrac{1}{\sqrt{2}\pi}\int_{-\infty}^xe^{-\frac{t^2}{2}}\,\textrm{d}t=\varPhi(x)$。（正态分布标准化）

定理要求：独立、同分布、期望方差存在。

$\dfrac{\sum\limits_{i=1}^nX_i-n\mu}{\sqrt{n}\sigma}\sim N(0,1)$，$\sum\limits_{i=1}^nX_i\sim N(n\mu,n\sigma^2)$。

**例题：**已知手套是使用寿命服从指数分布，单位为小时，且平均寿命为20小时。若一个人需要带手套进行工作，发现手套坏了就立刻换新继续工作，为保证该工人有95%的把握能工作2000小时，求应该为其准备手套的副数。

解：题目中需要为其准备手套，且所有使用寿命加在一起大于2000的概率为95%。这个问题是概率分布的和的问题，所以使用列维-林德伯格定理。

假设第$i$副手套的使用寿命为$X_i$，则$X_i\sim E(\lambda)$，又平均寿命为$20$小时，则$E(X_i)=\dfrac{1}{\lambda}=20$，即$\lambda=\dfrac{1}{20}$，$D(X_i)=\dfrac{1}{\lambda^2}=400$。

又根据中心极限定理，$\sum\limits_{i=1}^nX_i\sim N(n\mu,n\sigma^2)=N(20n,400n)$，

保证该工人有95%的把握能工作2000小时，则$P{\sum\limits_{i=1}^nX_i\geqslant2000}\approx0.95$，则标准化$P\left{\dfrac{\sum X_i-20n}{20\sqrt{n}}\geqslant\dfrac{2000-20n}{\sqrt{20\sqrt{n}}}\right}\approx0.95$，$1-P\left{Z<\dfrac{100-n}{\sqrt{n}}\right}\approx0.95$，$Z=\dfrac{\sum X_i-20n}{20\sqrt{n}}\sim N(0,1)$，即$\varPhi(\dfrac{100-n}{\sqrt{n}})\approx0.05$，查表，$\dfrac{n-100}{\sqrt{n}}\approx1.64$，$n\approx118$。

### 棣莫弗-拉普拉斯定理

或简称拉普拉斯中心极限定理。是列维-林德伯格定理的特殊情况。

\textcolor{violet}{**定义：**}假设随机变量$Y_n\sim B(n,p)$（$0<p<1$，$n\geqslant1$），则对任意实数$x$，有$\lim\limits_{n\to\infty}P\left{\dfrac{Y_n-np}{\sqrt{np(1-p)}}\leqslant x\right}=\dfrac{1}{\sqrt{pi}}\int_{-\infty}^xe^{-\frac{t^2}{2}}\,\textrm{d}t=\varPhi(x)$。

$\dfrac{Y_n-np}{\sqrt{np(1-p)}}\sim N(0,1)$，$X\sim N[np,np(1-p)]$。即二项分布的极限分布是正态分布。其中正态分布的期望和方差就是二项分布的期望和方差。

**例题：**生产线生产的产品成箱包装，每箱质量是随机的。假设每箱平均钟50千克，标准差为5，若用载重为5吨的汽车承运，试用中心极限定理说明每辆汽车最多可以装多少箱才能保证不超载的概率大于0.977。（$\varPhi(2)=0.977$）

解：设$X_i$为第$i$箱质量，所以$EX_i=50$，$DX_i=25$。

记$T_n=\sum\limits_{i=1}^nX_i$，$ET_n=50n$，$DT_n=25n$。

根据中心极限定理得到：$P{T_n\leqslant5000}=P\left{\dfrac{T_n-50n}{5\sqrt{n}}\leqslant\dfrac{5000-50n}{5\sqrt{n}}\right}\approx\varPhi\left(\dfrac{5000-50n}{5\sqrt{n}}\right)>0.977=\varPhi(2)$。

即$\dfrac{5000-50n}{5\sqrt{n}}\geqslant2$，即$n\leqslant98$，即选98。

> 源文件：`Math-master\probability-theory-and-mathematical-statistics\knowledge\5-mathematical-statistics\mathematical-statistics.tex`

## 总体与样本

### 总体定义

\textcolor{violet}{**定义：**}研究对象的全体称为**总体**，组成总体的每一个元素称为**个体**。

### 样本

#### 定义

\textcolor{violet}{**定义：**}$n$个相互独立且域总体$X$有相同概率分布的随机变量$X_1,X_2,\cdots,X_n$所组成的整体$(X_1,X_2,\cdots,X_n)$称为来自总体$X$，容量为$n$个一个**简单随机样本**，简称**样本**。一次抽样结果的$n$个具体值$(x_1,x_2,\cdots,x_n)$称为来自样本$X_1,X_2,\cdots,X_n$的一个**观测值**或**样本值**。

在概率论中称为独立同分布，而在数理统计就称为简单随机样本。

#### 分布

对于容量为$n$的样本$X_1,X_2,\cdots,X_n$有如下定理：假设总体$X$的分布函数为$F(x)$（概率密度为$f(x)$，或概率分布为$p_i=P{X=x_i}$），则$(X_1,X_2,\cdots,X_n)$的分布函数为$F(x_1,x_2,\cdots,x_n)=\prod\limits_{i=1}^nF(x_i)$。

对于离散型随机变量联合分布：$F(X_1=x_1,X_2=x_2,\cdots,X_n=x_n)=\prod\limits_{i=1}^nP{X_i=x_i}$。

对于连续型随机变量联合概率密度：$f(x_1,x_2,\cdots,x_n)=\prod\limits_{i=1}^nf(x_i)$。

## 统计量与分布

### 统计量

设$X_1,X_2,\cdots,X_n$来自总体$X$的一个样本，$g(x_1,x_2,\cdots,x_n)$为$n$元函数，若$g$中不含有任何未知参数，则称$g(X_1,X_2,\cdots,X_n)$为样本$X_1,X_2,\cdots,X_n$的一个**统计量**。若$(x_1,x_2,\cdots,x_n)$为样本值，则称$g(x_1,x_2,\cdots,x_n)$为$g(X_1,X_2,\cdots,X_n)$的**观测值**。

### 常用统计量

- 样本均值：$\overline{X}=\dfrac{1}{n}\sum\limits_{i=1}^nX_i$。
- 样本方差：$S^2=\dfrac{1}{n-1}\sum\limits_{i=1}^n(X_i-\overline{X})^2$。
- 样本标准差：$S=\sqrt{\dfrac{1}{n-1}\sum\limits_{i=1}^n(X_i-\overline{X})^2}$。
- 样本$k$阶（原点）矩：$A_k=\dfrac{1}{n}\sum\limits_{i=1}^nX_i^k$（$k=1,2,\cdots$）。
- 样本$k$中心矩：$B_k=\dfrac{1}{n}\sum\limits_{i=1}^n(X_i-\overline{X})^k$（$k=1,2,\cdots$）。

### 顺序统计量

#### 概念

将样本$X_1,X_2,\cdots,X_n$的$n$个观测量按其值从小到大的顺序排列，得到$X_{(1)}\leqslant X_{(2)}\leqslant\cdots\leqslant X_{(n)}$。

随机变量$X_{(k)}$（$k=1,2,\cdots,n$）称为**第$k$顺序统计量**，其中$X_{(1)}$是最小顺序统计量，而$X_{(n)}$是最大顺序统计量。

$X_{(n)}$的分布函数为$F_{(n)}(x)=[F(x)]^n$，概率密度为$f_{(n)}(x)=n[F(x)]^{n-1}f(x)$。

证明：$F_{(n)}(x)=P{X_{(n)}\leqslant x}=P{\max{x_1,\cdots,x_n}\leqslant x}=P{x_1\leqslant x,\cdots,x_n\leqslant x}=P{x_1\leqslant x}\cdots P{x_n\leqslant x}=F_{(1)}(x)\cdots F_{(n)}(x)=[F(x)]^n$。

$X_{(1)}$的分布函数为$F_{(1)}(x)=1-[1-F(x)]^n$，概率密度为$f_{(1)}(x)=n[1-F(x)]^{n-1}f(x)$。

证明：$F_{(1)}(x)=P{X_{(1)}\leqslant x}=P{\min{x_1,\cdots,x_n}\leqslant x}=1-P{\min{x_1,\cdots$\$,x_n}>x}=1-P{x_1>x,\cdots,x_n>x}=1-P{x_1>x}\cdots P{x_n>x}=1-[1-P{x_1\leqslant x}]\cdots[1-P{x_n\leqslant x}]=1-[1-F_{(1)}(x)]\cdots[1-F_{(n)}(x)]=1-[1-F(x)]^n$。

#### 性质

设总体$X$的期望$EX=\mu$，方差$DX=\sigma^2$，样本$X_1,X_2,\cdots,X_n$取自$X$，$\overline{X}$和$S^2$分别为样本的均值和方差，则：

- $EX_i=\mu$。
- $DX_i=\sigma^2$。
- $E\overline{X}=EX=\mu$。
- $D\overline{X}=D\left(\dfrac{1}{n}\sum\limits_{i=1}^nx_i\right)=\dfrac{1}{n^2}n\sigma^2=\dfrac{1}{n}DX=\dfrac{\sigma^2}{n}$。
- $E(S^2)=E\left(\dfrac{1}{n-1}\sum\limits_{i=1}^n(x_i-\overline{x})^2\right)=E\left(\dfrac{1}{n-1}\sum\limits_{i=1}^n(x_i^2-2x_i\overline{x}+\overline{x}^2)\right)=$\$E\left(\dfrac{1}{n-1}\left(\sum\limits_{i=1}^nx_i^2-2\overline{x}\cdot\sum\limits_{i=1}^nx_i+n\overline{x}^2\right)\right)=E\left(\dfrac{1}{n-1}\left(\sum\limits_{i=1}^nx_i^2-n\overline{x}^2\right)\right)=$\$\dfrac{1}{n-1}E\left(\sum\limits_{i=1}^nx_i^2-n\overline{x}^2\right)=\dfrac{1}{n-1}\left(\sum\limits_{i=1}^nEx_i^2-nE\overline{x}^2\right)=\dfrac{n}{n-1}[(Ex_i)^2+Dx_i-(E\overline{x})^2-D\overline{x}]=\dfrac{n}{n-1}\left(\mu^2+\sigma^2-\mu^2-\dfrac{\sigma^2}{n}\right)=DX=\sigma^2$。

### 三大分布

#### \texorpdfstring{$\chi^2$分布

{}}

##### 概念

 \leavevmode 

\textcolor{violet}{**定义：**}若随机变量$X_1,X_2,\cdots,X_n$相互独立，且都服从标准正态分布，则随机变量$X=\sum\limits_{i=1}^nX_i^2$服从自由度为$n$的$\chi^2$分布，记为$X\sim\chi^2(n)$，特别地$X_i^2\sim\chi^2(1)$。

对给定的$\alpha$（$0<\alpha<1$）称满足$P{\chi^2>\chi_\alpha^2(n)}=\int_{\chi_\alpha^2(n)}^{+\infty}f(x)\,\textrm{d}x=\alpha$的$\chi_\alpha^2(n)$为$\chi^2(n)$分布的**上$\alpha$分位点**。

```tikz
\draw[-latex](-0.25,0) -- (3,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,3) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[red, thick, domain=0.125:3] plot (\x,{pow(\x,-0.5)*pow(e,-\x*\x/2)});
\filldraw[black] (0.5,2.75) node{$n=1$};
\draw[brown, thick, domain=0.125:3] plot (\x,{pow(e,-\x*\x/2)});
\filldraw[black] (0.5,1.125) node{$n=2$};
\draw[blue, thick, domain=0:3] plot (\x,{pow(\x,0.5)*pow(e,-\x*\x/2)});
\filldraw[black] (0.6,0.45) node{$n=3$};
\draw[purple, thick, domain=0:3] plot (\x,{pow(\x,4)*pow(e,-\x*\x/2)/5});
\filldraw[black] (2,0.55) node{$n=10$};
\filldraw[black] (0.25,3) node{$f(x)$};
```

```tikz
\draw[-latex](-0.25,0) -- (3,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,3) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[black, thick, domain=0:3] plot (\x,{pow(\x,2)*pow(e,-\x*\x/2)});
\filldraw[black] (1.7,0.25) node{$\chi_a^2(n)$};
\filldraw [fill=gray!20] (2,0) -- (2,0.5) --  plot [domain=2:3,smooth] (\x,{pow(\x,2)*pow(e,-\x*\x/2)}) -- (3,0) -- (2,0);
\filldraw[black] (0.25,3) node{$f(x)$};
\filldraw[black] (2.25,0.2) node{$\alpha$};
```

##### 性质

 \leavevmode 

- 若$X_1\sim\chi^2(n_1)$，$X_2\sim\chi^2(n_2)$，$X_1X_2$相互独立，则$X_1+X_2\sim\chi^2(n_1+n_2)$。一般，若$X_i\sim\chi^2(n_i)$（$i=1,2,\cdots,m$），$X_1,X_2,\cdots,X_m$相互独立，则$\sum\limits_{i=1}^mX_i\sim\chi^2\left(\sum\limits_{i=1}^mn_i\right)$。
- 若$X\sim\chi^2(n)$，则$EX=n$，$DX=2n$。

#### \texorpdfstring{$t$分布

{}}

##### 概念

 \leavevmode 

也称为学生分布。

若随机变量$X\sim N(0,1)$，$Y\sim\chi^2(n)$，$XY$相互独立，则随机变量$t=\dfrac{X}{\sqrt{Y/n}}$服从自由度为$n$的$t$分布，记为$t\sim t(n)$。

当$t\to\infty$时，$t$分布就是标准正态分布。其是偶函数，所以$Et=0$。

t分布用于根据小样本来估计呈正态分布且方差未知的总体的均值。

```tikz
\draw[-latex](-2,0) -- (2,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,3) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[brown, thick, domain=-2:2] plot (\x,{pow(e,-\x*\x/2)/pow(6, -0.5)});
\filldraw[black] (0.75,2.5) node{$n=+\infty$};
\draw[orange, thick, domain=-2:2] plot (\x,{pow(e,-\x*\x/2)/pow(4, -0.5)});
\filldraw[black] (0.75,2) node{$n=2$};
\draw[red, thick, domain=-2:2] plot (\x,{pow(e,-\x*\x/2)/pow(3, -0.5)});
\filldraw[black] (0.5,1) node{$n=1$};
\filldraw[black] (0.25,3) node{$f(x)$};
\filldraw[black] (2,0.2) node{$\alpha$};
```

##### 性质

 \leavevmode 

由$t$分布的概率密度$f(x)$图形的对称性可知$P{t>-t_\alpha(n)}=P{t>t_{1-\alpha}(n)}$，所以$t_{1-\alpha}(n)=-t_\alpha(n)$。

#### \texorpdfstring{$F$分布

{}}

##### 概念

 \leavevmode 

若随机变量$X\sim\chi^2(n_1)$，$Y\sim\chi^2(n_2)$，且$X$与$Y$相互独立，则$F=\dfrac{X/n_1}{Y/n_2}$服从自由度为$(n_1,n_2)$的$F$分布，记为$F\sim F(n_1,n_2)$，其中$n_1$为第一自由度，$n_2$为第二自由度。

```tikz
\draw[-latex](-0.25,0) -- (3,0) node[below]{$x$};
\draw[-latex](0,-0.25) -- (0,2) node[above]{$y$};
\filldraw[black] (0,0) node[below]{$O$};
\draw[green, thick, domain=0.1:3] plot (\x,{pow(\x,4)*pow(e,-\x*\x/2)/pow(\x,2)*pow(e,-\x*\x/2)});
\filldraw[black] (2,0.55) node{$n_1=10,n_2=6$};
\draw[cyan, thick, domain=0.1:3] plot (\x,{pow(\x,4)*pow(e,-\x*\x/2)/pow(\x,3)*pow(e,-\x*\x/2)*4});
\filldraw[black] (1.5,2) node{$n_1=10,n_2=\infty$};
\filldraw[black] (0.25,2) node{$f(x)$};
```

##### 性质

 \leavevmode 

- 若$F\sim F(n_1,n_2)$，则$\dfrac{1}{F}\sim F(n_2,n_1)$。
- $F_{1-\alpha}(n_1,n_2)=\dfrac{1}{F_\alpha}(n_2,n_1)$。

证明性质二：记$F\sim F(n_2,n_1)$。

$\therefore P{F>F_\alpha(n_2,n_1)}=\alpha$，$P{F\leqslant F_\alpha(n_2,n_1)}=1-\alpha$。

取倒数：$P\left{\dfrac{1}{F}\geqslant\dfrac{1}{F_\alpha(n_2,n_1)}\right}=1-\alpha$。

又根据性质1：$\dfrac{1}{F}\sim F(n_1,n_2)$，$P{\dfrac{1}{F}\geqslant F_{1-\alpha}(n_1,n_2)}=1-\alpha$。

即$F_{1-\alpha}(n_1,n_2)=\dfrac{1}{F_\alpha}(n_2,n_1)$。

### 正态总体下结论

设$X_1,X_2,\cdots,X_n$是来自正态总体$N(\mu,\sigma^2)$的一个样本，$\overline{X}=\sum\limits_{i=1}^nX_i$，$S^2=\dfrac{1}{n-1}\sum\limits_{i=1}^n(X_i-\overline{X})^2$分别是样本的均值和方差，则：

- $\overline{X}\sim N\left(\mu,\dfrac{\sigma^2}{n}\right)$，即$\dfrac{\overline{X}-\mu}{\sigma/\sqrt{n}}=\dfrac{\sqrt{n}(\overline{X}-\mu)}{\sigma}\sim N(0,1)$。
- $\dfrac{1}{\sigma^2}\sum\limits_{i=1}^n(X_i-\mu)^2\sim\chi^2(n)$。
- $\dfrac{(n-1)S^2}{\sigma^2}=\sum\limits_{i=1}^n\left(\dfrac{X_i-\overline{X}}{\sigma}\right)^2\sim\chi^2(n-1)$（$\mu$未知时，在2中用$\overline{X}$代替$\mu$）。
- $\overline{X}$与$S^2$相互独立，$\dfrac{\sqrt{n}(\overline{X}-\mu)}{S}\sim t(n-1)$（$\sigma$未知时在1中用$S$代替$\sigma$）。进一步有$\dfrac{n(\overline{X}-\mu)^2}{S^2}\sim F(1,n-1)$。

设$X_1,X_2,\cdots,X_m$是来自正态总体$N(\mu_1,\sigma_1^2)$的一个样本，设$Y_1,Y_2,\cdots,Y_n$是来自正态总体$N(\mu_2,\sigma_2^2)$的一个样本，$X_i$和$Y_i$相互独立，$\overline{X}=\dfrac{1}{m}\sum\limits_{i=1}^mX_i$、$\overline{Y}=\dfrac{1}{n}\sum\limits_{i=1}^nY_i$、$S_1^2=\dfrac{1}{m-1}\sum\limits_{i=1}^m(X_i-\overline{X})^2$、$S_2^2=\dfrac{1}{n-1}\sum\limits_{i=1}^n(Y_i-\overline{Y})^2$分别是样本$X_i$、$Y_i$的均值和方差，$S_w=\dfrac{1}{m+n-2}[(m-1)S_1^2+(n-1)S_2^2]=\dfrac{1}{m+n-2}[\sum\limits_{i=1}^m(X_i-\overline{X})^2+\sum\limits_{i=1}^n(Y_i-\overline{Y})^2]$，则：

- $\dfrac{(\overline{X}-\overline{Y})-(\mu_1-\mu_2)}{\sqrt{\dfrac{\sigma_1^2}{m}+\dfrac{\sigma_2^2}{n}}}\sim N(0,1)$。（根据期望和方差性质）
- $\dfrac{S_1^2/\sigma_1^2}{S_2^2/\sigma_2^2}=\dfrac{S_1^2}{S_2^2}\cdot\dfrac{\sigma_2^2}{\sigma_1^2}\sim F(m-1,n-1)$。
- 当$\sigma_1^2=\sigma_2^2$时，$\dfrac{(\overline{X}-\overline{Y})-(\mu_1-\mu_2)}{S_w\sqrt{\dfrac{1}{m}+\dfrac{1}{n}}}\sim t(m+n-2)$。

## 参数点估计

### 概念

\textcolor{violet}{**定义：**}设总体$X$的分布函数为$F(x;\theta)$，其中$\theta$为一个未知参数，$X_1,X_2,\cdots,$\$X_n$是取自总体$X$的一个样本。由样本构造一个适当的统计量$\hat{\theta}(X_1,X_2,\cdots,X_n)$作为参数$\theta$的估计，称统计量$\hat{\theta}(X_1,X_2,\cdots,X_n)$为$\theta$的**估计量**，一般记为$\hat{\theta}=\hat{\theta}(X_1,X_2,\cdots,X_n)$。

如果$x_1,x_2,\cdots,x_n$是样本的一个观察值，将其代入估计量$\hat{\theta}$中得到值$\hat{\theta}(x_1,$\$x_2,\cdots,x_n)$，并且此值作为未知参数$\theta$的参数值，统计值称这个值为未知参数$\theta$的**估计值**。

建立一个适当的统计量作为未知参数$\theta$的估计量并以相应的观察值作为未知参数估计值的问题，就是参数$\theta$的**点估计问题**。

### 方法

#### 矩估计法

使用替换思想，用样本距来估计总体距。

- 写出总体$k$阶矩$\mu_k=E(X^k)$，其中$\mu$含有参数$\theta$。
- 写出样本$k$阶矩$A_k=\dfrac{1}{n}\sum\limits_{i=1}^nX^k$，$A_k$只与样本有关。
- 令总体$k$阶矩=样本$k$阶矩，即$E(X^k)=\dfrac{1}{n}\sum\limits_{i=1}^nX^k$，就得到了$\theta$的方程。

**例题：**来自总体的$X$的简单随机样本$X_1,X_2,\cdots,X_n$，总体$X$的概率分布为$X\sim\left(\begin{array}{ccc}
    -1 & 0 & 2 \\
    2\theta & \theta & 1-3\theta
\end{array}\right)$，其中$0<\theta<\dfrac{1}{3}$，求参数$\theta$的矩估计量。

解：令$\overline{X}=EX$，即$\dfrac{1}{n}\sum\limits_{i=1}^nX_i=(-1)2\theta+0\theta+2(1-3\theta)=2-8\theta$。

所以$\hat{\theta}=\dfrac{2-\overline{X}}{8}$。

**例题：**来自总体的$X$的概率密度为$f(x)=\left{\begin{array}{ll}
    (1+\theta)x^\theta, & 0<x<1 \\
    0, & \text{其他}
\end{array}\right.$，其中$\theta>-1$为未知参数，设$X_1,X_2,\cdots,X_n$为来自总体$X$的样本容量为$n$的简单随机样本，求$\theta$的矩估计量。

解：令$\overline{X}=EX$，$EX=\int_{-\infty}^{+\infty}xf(x)\,\textrm{d}x=\int_0^1x(1+\theta)x^\theta\,\textrm{d}x=(1+\theta)\dfrac{x^{\theta+2}}{\theta+2}\bigg|_0^1=\dfrac{1+\theta}{2+\theta}$。

解得$\hat{\theta}=\dfrac{2\overline{X}-1}{1-\overline{X}}$。

#### 最大似然估计

##### 定义

 \leavevmode 

对未知参数$\theta$进行估计时，在该参数可能取值的范围$I$内选取，使得样本获得次观测值$x_1,x_2,\cdots,x_n$的概率最大的参数值$\hat{\theta}$作为$\theta$的估计，这样的$\hat{\theta}$最有利于$x_1,x_2,\cdots,x_n$的出现。

设总体$X$是离散型，其概率分布为$P{X=x}=p(x;\theta)$，$\theta\in I$，$\theta$为未知参数，$X_1,X_2\cdots,X_n$为$X$的一个样本，则$X_1,X_2,\cdots,X_n$取值为$x_1,x_2,\cdots,x_n$的概率为$P{X_1=x_1,X_2=x_2,\cdots,X_n=x_n}=\prod\limits_{i=1}^nP{X_i=x_i}=\prod\limits_{i=1}^np(x_i;\theta)$。显然这个概率值为$\theta$的函数，记为$L(\theta)=L(x_1,x_2,\cdots,x_n;\theta)=\prod\limits_{i=1}^np(x_i;\theta)$。称$L(\theta)$为样本的**似然函数**。

\textcolor{violet}{**定义：**}若存在$\hat{\theta}\in I$，使得$L(x_1,x_2,\cdots,x_n;\hat{\theta})=\max\limits_{\theta\in I}L(x_1,x_2,\cdots,x_n;\theta)$，则称$\hat{\theta}=\hat{\theta}(x_1,x_2,\cdots,x_n)$为参数$\theta$的**最大似然估计**，对应的统计量$\hat{\theta}(X_1,X_2,\cdots,X_n)$称为参数$\theta$的**最大似然估计量**。

同理若总体$X$为连续型随机变量，其概率密度为$f(x;\theta)$，$\theta\in I$，则样本的**似然函数**为$L(\theta)=L(x_1,x_2,\cdots,x_n;\theta)=\prod\limits_{i=1}^nf(x_i;\theta)$.

\textcolor{violet}{**定义：**}若存在$\hat{\theta}\in I$，使得$L(x_1,x_2,\cdots,x_n)=\max\limits_{\theta\in I}\prod\limits_{i=1}^nf(x_i;\theta)$，则称$\hat{\theta}=\hat{\theta}(x_1,x_2,\cdots,x_n)$为参数$\theta$的**最大似然估计**，对应的统计量$\hat{\theta}(X_1,X_2,\cdots,X_n)$称为参数$\theta$的**最大似然估计量**。

##### 步骤

 \leavevmode 

- 写出样本的似然函数。$L(\theta)=L(x_1,x_2,\cdots,x_n;\theta_1,\theta_2,\cdots,\theta_k)=\prod\limits_{i=1}^np(x_i;\theta_1,$\$\theta_2,\cdots,\theta_k)$或$\prod\limits_{i=1}^nf(x_i;\theta_1,\theta_2,\cdots,\theta_k)$。
- 如果$p(x;\theta_1,\theta_2,\cdots,\theta_k)$或$f(x;\theta_1,\theta_2,\cdots,\theta_k)$关于$\theta_i$可微，则令$\dfrac{\partial L(\theta)}{\partial\theta_i}=0$或$\dfrac{\partial\ln L(\theta)}{\partial\theta_i}=0$。由于$L(\theta)$是乘积形式，且$\ln x$单调增，所以$L(\theta)$域$\ln L(\theta)$在同一$\theta$处取极值，所以更多采用后面一种对数似然方程组来解。求得$\theta_i$的最大似然估计量为$\hat{\theta}=\hat{\theta}(X_1,X_2,\cdots,X_n)$（$i=1,2,\cdots,k$）。
- 如果$p(x;\theta_1,\theta_2,\cdots,\theta_k)$或$f(x;\theta_1,\theta_2,\cdots,\theta_k)$不可微，或似然方程组无解，则应由定义用其他方法求$\hat{\theta}$，如当$L(\theta)$为$\theta$的单调函数时，$\hat{\theta}$为$\theta$的取值上限或下限。

即将概率密度或概率分布连乘，然后取对数，再求导令其为0解出$\hat{\theta}$。

**例题：**来自总体的$X$的概率密度为$f(x)=\left{\begin{array}{ll}
    (1+\theta)x^\theta, & 0<x<1 \\
    0, & \text{其他}
\end{array}\right.$，其中$\theta>-1$为未知参数，设$X_1,X_2,\cdots,X_n$为来自总体$X$的样本容量为$n$的简单随机样本，求$\theta$的最大似然估计量。

解：这是上面的矩估计的题目的延申。

首先$L(\theta)=(1+\theta)x_1^\theta\cdot(1+\theta)x_2^\theta\cdots=(1+\theta)\cdot\prod\limits_{i=1}^nx_i^\theta$。

取对数$\ln L(\theta)=n\ln(1+\theta)+\theta\sum\limits_{i=1}^n\ln x_i$

对其求导：$\dfrac{\textrm{d}\ln L(\theta)}{\textrm{d}\theta}=\dfrac{n}{1+\theta}+\sum\limits_{i=1}^n\ln x_i=0$，解得$\hat{\theta}=-\dfrac{n}{\sum\limits_{i=1}^n\ln x_i}-1$。

最大似然估计量为$-\dfrac{n}{\sum\limits_{i=1}^n\ln X_i}-1$。

\textcolor{orange}{注意：}估计值用小写$x$，估计量用大写$X$。

### 估计量平均标准

不同的估计法所产生的估计量有所差异，需要有一套标准来评判估计量。

#### 无偏性

\textcolor{violet}{**定义：**}若参数$\theta$的估计量$\hat{\theta}=\hat{\theta}(X_1,X_2,\cdots,X_n)$对一切$n$及$\theta\in I$，有$E\hat{\theta}=\theta$，则称$\hat{\theta}$为$\theta$的**无偏估计量**。

**例题：**设$X_1,X_2,\cdots,X_n$是正态总体$X\sim N(\mu,\sigma^2)$的简单随机样本，为使$D=k\sum\lim\limits_{i=1}^n-1(X_{i+1}-X_i)^2$称为总体方差$\sigma^2$的无偏估计量，求$k$。

解：已知总体方差为$\sigma^2$，所以代入：

$ED=\sigma^2=kE(\sum\lim\limits_{i=1}^{n-1}(X_{i+1}-X_i)^2)=kE(\sum\limits_{i=1}^{n-1}(X_{i+1}^2-2X_iX_{i+1}+X_i^2))$。

已知样本方差$S^2=\dfrac{1}{n-1}\sum\limits_{i=1}^n(X_i-\overline{X})^2=\dfrac{1}{n-1}\left(\sum\limits_{i=1}^nX_i^2-n\overline{X}^2\right)$。所以为什么样本方差要除以$n-1$而不是$n$？可以利用无偏性来证明。

证明：根据方差$DX_i=EX_i^2-E^2X_i$，从而$EX_i^2=DX_i+E^2X_i=\sigma^2+\mu^2$，类似$D\overline{X}=E(\overline{X}^2)-(E\overline{X})^2$，$D\overline{X}=D\left(\dfrac{1}{n}\sum\limits_{i=1}^nX_i\right)=\dfrac{1}{n^2}\sum\limits_{i=1}^nDX_i=\dfrac{1}{n^2}n\sigma^2=\dfrac{\sigma^2}{n}$。

$\therefore E(\overline{X}^2)=D\overline{X}+(E\overline{X})^2=\dfrac{\sigma^2}{n}+\mu^2$。

所以对样本方差求期望：$ES^2=E\left(\dfrac{1}{n-1}\left(\sum\limits_{i=1}^nX_i^2-n\overline{X}^2\right)\right)=\dfrac{1}{n-1}\\\left(\sum\limits_{i=1}^nE(X_i^2)-nE(\overline{X}^2)\right)=\dfrac{1}{n-1}\left(n(\sigma^2+\mu^2)-n\left(\dfrac{\sigma^2}{n}+\mu^2\right)\right)=\sigma^2$。

#### 有效性

也称为最小方差性。只有同样的无偏性才能比较有效性。

\textcolor{violet}{**定义：**}设$\hat{\theta_1}=\hat{\theta_1}(X_1,X_2,\cdots,X_n)$与$\hat{\theta_2}=\hat{\theta_2}(X_1,X_2,\cdots,X_n)$都是$\theta$的无偏估计量，若$D(\hat{\theta_1})<D(\hat{\theta_2})$，则$\hat{\theta_1}$比$\hat{\theta_2}$**有效**。

$EX_i^2=EX_{i+1}^2=(EX_{i+1})^2+DX_{i+1}=\mu^2+\sigma^2$，$2EX_iE_{i+1}=2(EX_i)^2=2\mu^2$。

代入：$=k\sum\limits_{i=1}^{n-1}(2\mu^2+2\sigma^2-2\mu^2)=2k\sigma^2(n-1)=\sigma$。解得$k=\dfrac{1}{2(n-1)}$。

#### 一致性

也称为相合性。

\textcolor{violet}{**定义：**}设$\hat{\theta}=\hat{\theta}(X_1,X_2,\cdots,X_n)$为未知参数$\theta$的估计量，若对任意$\epsilon>0$，有$\lim\limits_{n\to\infty}P{\vert\hat{\theta}-\theta\vert<\epsilon}=1$，即$\hat{\theta}\overset{P}{\longrightarrow}\theta(n\to\infty)$，则称$\hat{\theta}$为$\theta$的**一致估计量**（**相合估计量**）。

## 参数区间估计与假设检验

区间估计和假设检验都是基于小概率事件基本上不可能发生的情况。

### 区间估计

区间估计是根据样本估计总体期望$\mu$所在的区间。有两个参数，一个是区间长度，一个是落入概率。

#### 概念

\textcolor{violet}{**定义：**}已知从总体$X$中取出一部分样本$X_n$，则这些样本的平均值$\overline{X}$不一定等于$X$的期望即应该的平均值$\mu$，但是其之间的差距应该不大，即差距较小的概率较大，从而表示为$P(\vert\overline{X}-\mu\vert<\Delta)=1-\alpha$，$\alpha$为**显著性水平**，其一般是一个较小的正数。而$1-\alpha$称为**置信度**或**置信水平**。

求置信区间的枢轴变量法：

- 找到与待估计参数$\theta$有关的统计量$T$。（$T$一般是$\theta$的点估计）
- 找到一个函数$I=I(T,\theta)$，$T$为已知常量，$\theta$为未知参数，其分布$F$已知（正态、$\chi^2$、$t$、$F$）且与$\theta$无关，则$I$为**枢轴变量**。
- 给定$1-\alpha$，确定$F$上的上$\dfrac{\alpha}{2}$分位数$Z-{\frac{\alpha}{2}}$，上$1-\dfrac{\alpha}{2}$分位数$Z_{1-\frac{\alpha}{2}}$，则$P{Z_{1-\frac{\alpha}{2}}\leqslant I(T,\theta)\leqslant Z_{\frac{\alpha}{2}}=1-\alpha$。
- 求出$(\underline{\theta},\overline{\theta})$是参数$\theta$的置信度为$1-\alpha$的区间估计，则区间$(\underline{\theta},\overline{\theta})$包含参数$\theta$的概率为$1-\alpha$。

#### 正态总体均值的置信空间

##### \texorpdfstring{估计$\mu$而$\sigma$已知

{}} \leavevmode 

假设$X\sim N(\mu,\sigma^2)$（若不服从正态分布就用中心极限定理来解决）。

即$\overline{X}\sim N\left(\mu,\dfrac{\sigma^2}{n}\right)$，规范化后记枢轴变量$\dfrac{\overline{X}-\mu}{\sigma/\sqrt{n}}=U$，则$U\sim N(0,1)$。

又中间面积为$1-\alpha$，得到两端面积$\dfrac{\alpha}{2}$。

得到上$\alpha$分位数$U_\frac{\alpha}{2}$，所以$P\left(\left\vert\dfrac{\overline{X}-\mu}{\sigma/\sqrt{n}}\right\vert\leqslant U_\frac{\alpha}{2}\right)=1-\alpha$。

左边解得$P\left(\overline{X}-\dfrac{\sigma}{\sqrt{n}}U_\frac{\alpha}{2}\leqslant\mu\leqslant\overline{X}+\dfrac{\sigma}{\sqrt{n}}U_\frac{\alpha}{2}\right)=1-\alpha$。

解得$\mu\in[\overline{X}-U_\frac{\alpha}{2}\dfrac{\sigma}{\sqrt{n}},\overline{X}+U_\frac{\alpha}{2}\dfrac{\sigma}{\sqrt{n}}]$。

这个$\mu$所处的区间就是**置信区间**，区间上限就是**置信上限**，区间下限就是**置信下限**。

##### \texorpdfstring{估计$\mu$而$\sigma$未知

{}} \leavevmode 

当$\sigma$未知的时候就无法根据$\sigma$求出置信区间了，所以根据正态总体下的结论，用样本方差$S$代替方差$\sigma$，且$\dfrac{(\overline{X}-\mu)}{S/\sqrt{n}}\sim t(n-1)$。

令枢轴变量$\dfrac{\overline{X}-\mu}{S/\sqrt{n}}=t$，所以$t\sim t(n-1)$。同样$t$分布图形的中间面积$1-\alpha$，则两边面积为$\dfrac{\alpha}{2}$。

可得上$\alpha$分位点$t_\frac{\alpha}{2}(n-1)$，所以$P\left(\left\vert\dfrac{\overline{X}-\mu}{\sigma/\sqrt{n}}\right\vert\leqslant t_\frac{\alpha}{2}(n-1)\right)=1-\alpha$，

左边解得$P\left(\overline{X}-\dfrac{S}{\sqrt{n}}t_\frac{\alpha}{2}(n-1)\leqslant\mu\leqslant\overline{X}+\dfrac{S}{\sqrt{n}}t_\frac{\alpha}{2}(n-1)\right)=1-\alpha$。

解得$\mu\in[\overline{X}-t_\frac{\alpha}{2}(n-1)\dfrac{S}{\sqrt{n}},\overline{X}+t_\frac{\alpha}{2}(n-1)\dfrac{S}{\sqrt{n}}]$。

##### \texorpdfstring{估计$\sigma^2$而$\mu$已知

{}} \leavevmode 

由于需要利用$\mu$来估计$\sigma^2$，所以令枢轴变量$\chi=\dfrac{1}{\sigma^2}\sum\limits_{i=1}^n(X_i-\mu)^2\sim\chi^2(n)$。

所以$P\left(\chi^2_{1-\frac{\alpha}{2}}(n)\leqslant\dfrac{1}{\sigma^2}\sum\limits_{i=1}^n(X_i-\mu)^2\leqslant\chi^2_\frac{\alpha}{2}(n)\right)=1-\alpha$，由于$\chi^2$分布的图形是不对称的，所以上下限都需要单独查出。

解得$\sigma^2\in\left[\dfrac{\sum\limits_{i=1}^n(X_i-\mu)^2}{\chi^2_\frac{\alpha}{2}(n)},\dfrac{\sum\limits_{i=1}^n(X_i-\mu)^2}{\chi^2_{1-\frac{\alpha}{2}}(n)}\right]$。

##### \texorpdfstring{估计$\sigma^2$而$\mu$未知

{}} \leavevmode 

由于$\mu$未知，所以不可用了，使用$\overline{X}$替换$\mu$。令枢轴变量$\chi=\dfrac{(n-1)S^2}{\sigma^2}=\dfrac{1}{\sigma^2}\sum\limits_{i=1}^n(X_i-\overline{X})^2\sim\chi^2(n-1)$。

同理解得$\left[\dfrac{(n-1)S^2}{\chi^2_{\frac{\alpha}{2}}(n-1)},\dfrac{(n-1)S^2}{\chi^2_{1-\frac{\alpha}{2}}(n-1)}\right]$。

从而得到基本置信空间公式：

| 参数 | 条件 | 置信区间 |
| --- | --- | --- |
| $\mu$ | $\sigma$已知 | $\left[\overline{X}-\dfrac{\sigma}{\sqrt{n}}U_{\frac{\alpha}{2}},\overline{X}+\dfrac{\sigma}{\sqrt{n}}U_{\frac{\alpha}{2}}\right]$ |
|  | $\sigma$未知 | $\left[\overline{X}-\dfrac{S}{\sqrt{n}}t_{\frac{\alpha}{2}}(n-1),\overline{X}+\dfrac{S}{\sqrt{n}}t_{\frac{\alpha}{2}}(n-1)\right]$ |
| $\sigma$ | $\mu$已知 | $\sigma^2\in\left[\dfrac{\sum\limits_{i=1}^n(X_i-\mu)^2}{\chi^2_\frac{\alpha}{2}(n)},\dfrac{\sum\limits_{i=1}^n(X_i-\mu)^2}{\chi^2_{1-\frac{\alpha}{2}}(n)}\right]$ |
|  | $\mu$未知 | $\left[\dfrac{(n-1)S^2}{\chi^2_{\frac{\alpha}{2}}(n-1)},\dfrac{(n-1)S^2}{\chi^2_{1-\frac{\alpha}{2}}(n-1)}\right]$ |

### 假设检验

已经有了对期望$\mu$的假设，对这个假设进行检验。若所处的区间在拒绝域中，就拒绝原假设。

#### 思想

已经有了假设样本期望为$\mu=\mu_0$。则$P(\vert\overline{X}-\mu_0\vert<\Delta)=1-\alpha$，所以取对立事件$P(\vert\overline{X}-\mu_0\vert\geqslant\Delta)=\alpha$，这是一个小概率事件。若对这个小概率事件发生了，则否定原假设。

若$\sigma$已知，则$\Delta=Z_\frac{\alpha}{2}\dfrac{\sigma}{\sqrt{n}}$，则区间$(-\infty,\mu_0-\Delta]\cup[\mu_0+\Delta,+\infty)$称为**拒绝域**，即小概率发生的区间。

若$\sigma$未知，则$\Delta=t_\frac{\alpha}{2}(n-1)\dfrac{S}{\sqrt{n}}$，拒绝域一样。

设$\theta$为总体位置参数，$\theta_0$为已知常数，则假设检验类型：

| 类型 | $H_0$ | $H_1$ |  |
| --- | --- | --- | --- |
| 双边检验 | $\theta=\theta_0$ | $\theta\neq\theta_0$ |  |
| 单边检验 | 右边 | $\theta\leqslant\theta_0$ | $\theta>\theta_0$ |
|  | 左边 | $\theta\geqslant\theta_0$ | $\theta<\theta_0$ |
 

假设检验步骤：

- 根据问题要求提出原假设$H_0$和备择假设$H_1$。
- 根据假设和条件确定检验统计量，在$H_0$成立的条件下确定其分布。
- 给定显著性水平$\alpha$，在$H_0$成立的条件下根据$P{H_0\text{为真，拒绝}H_0}\leqslant\alpha$确定拒绝域和临界点。
- 由样本值计算出检验统计量值，若该值落入拒绝域，则拒绝$H_0$，否则接受$H_0$。

#### 正态总体下的六大检验与拒绝域

    \scalebox{0.77}{
    
| 检验参数 | 条件 | 原假设$H_0$ | 备择假设$H_1$ | 检验法与统计量 | 拒绝域 |
| --- | --- | --- | --- | --- | --- |
| $\mu$ | $\sigma=\sigma_0$ | $\mu=\mu_0$ | $\mu\neq\mu_0$ | \multirow{3}{*}{\tabincell{c}{$U$检验 |  |
| $U=\dfrac{\overline{X}-\mu_0}{\sigma_0/\sqrt{n}}\sim N(0,1)$}} | $\vert u\vert\geqslant u_{\frac{\alpha}{2}}$ |  |  |  |  |
|  |  | $\mu\leqslant\mu_0$ | $\mu>\mu_0$ |  | $u\geqslant u_\alpha$ |
|  |  | $\mu\geqslant\mu_0$ | $\mu<\mu_0$ |  | $u\leqslant u_\alpha$ |
|  | $\sigma$未知 | $\mu=\mu_0$ | $\mu\neq\mu_0$ | \multirow{3}{*}{\tabincell{c}{$T$检验 |  |
| $U=\dfrac{\overline{X}-\mu_0}{S/\sqrt{n}}\sim t(n-1)$}} | $\vert t\vert\geqslant t_{\frac{\alpha}{2}}(n-1)$ |  |  |  |  |
|  |  | $\mu\leqslant\mu_0$ | $\mu>\mu_0$ |  | $t\geqslant t_\alpha(n-1)$ |
|  |  | $\mu\geqslant\mu_0$ | $\mu<\mu_0$ |  | $t\leqslant t_\alpha(n-1)$ |
| $\sigma^2$ | $\mu$已知 | $\sigma^2=\sigma^2_0$ | $\sigma^2\neq\sigma^2_0$ | \multirow{3}{*}{\tabincell{c}{$\chi^2$检验 |  |
| $\chi^2=\dfrac{\sum\limits_{i=1}^n(X_i-\mu)^2}{\sigma^2_0}\sim\chi^2(n)$}} | \tabincell{c}{$\chi^2\leqslant\chi^2_{1-\frac{\alpha}{2}}(n)$ |  |  |  |  |
| $\chi^2\geqslant\chi^2_{\frac{\alpha}{2}}(n)$} |  |  |  |  |  |
|  |  | $\sigma^2\leqslant\sigma^2_0$ | $\sigma^2>\sigma^2_0$ |  | $\chi^2\geqslant\chi^2_\alpha(n)$ |
|  |  | $\sigma^2\geqslant\sigma^2_0$ | $\sigma^2<\sigma^2_0$ |  | $\chi^2\leqslant\chi^2_{1-\alpha}(n)$ |
|  | $\mu$未知 | $\sigma^2=\sigma^2_0$ | $\sigma^2\neq\sigma^2_0$ | \multirow{3}{*}{\tabincell{c}{$\chi^2$检验 |  |
| $\chi^2=\dfrac{(n-1)S^2}{\sigma_0^2}\sim\chi^2(n-1)$}} | \tabincell{c}{$\chi^2\leqslant\chi^2_{1-\frac{\alpha}{2}}(n-1)$ |  |  |  |  |
| $\chi^2\geqslant\chi^2_{\frac{\alpha}{2}}(n-1)$} |  |  |  |  |  |
|  |  | $\sigma^2\leqslant\sigma^2_0$ | $\sigma^2>\sigma^2_0$ |  | $\chi^2\geqslant\chi^2_\alpha(n-1)$ |
|  |  | $\sigma^2\geqslant\sigma^2_0$ | $\sigma^2<\sigma^2_0$ |  | $\chi^2\leqslant\chi^2_{1-\alpha}(n-1)$ |

    }

### 两类错误

显著性水平$\alpha$实际上是犯第一类错误的概率的上界。

{
    
| 类型 | 第一类错误 | 第二类错误 |
| --- | --- | --- |
| 含义 | 若$H_0$为真，否定$H_0$（弃真） | 若$H_0$为假，接受$H_0$（存伪） |
| 发生概率 | $\alpha=P{\text{拒绝}H_0|H_0\text{为真}}$ | \tabincell{c}{$\beta=P{\text{接受}H_0|H_0\text{为假}}$ |
| $=P{\text{接受}H_0|H_1\text{为真}}$} |  |  |
| 说明 | \tabincell{c}{仅控制犯第一类错误的概率 |  |
| 的检验称为显著性检验， |  |  |
| 概率为显著性水平} | \tabincell{c}{当样本容量固定， |  |
| 则$\alpha$和$\beta$中任意一个减少， |  |  |
| 则另一个必然增大， |  |  |
| 若要同时增大， |  |  |
| 则只能增大样本容量} |  |  |

}
