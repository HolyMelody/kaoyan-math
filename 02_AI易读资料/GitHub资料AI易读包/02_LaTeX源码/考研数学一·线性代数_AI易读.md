# Math-master 线性代数（AI 易读版）

> 由 12 个 tex 源文件转换，先知识后习题，公式保留 LaTeX。

> 图：正文插图已渲染到 `assets/figs/` 并按原位引用；TikZ 绘图以 ```tikz 代码块保留源码，坐标、节点文字与连接方向都在源码中，可据此重建图形。
> 读图笔记的数值取自图上标注；若与同页正文公式冲突，以正文为准。

> 源文件：`Math-master\linear-algebra\exercise\1-determinant\determinant.tex`

## 逆序

逆序一般只会考一个数列的逆序数，一般以自然数从小到大为标准次序。

对于逆序数的计算一般是数，假设一共有$n$项，则需要依次从$i$向后判断各项与当前项的大小，最后相加。

### 有穷排列

对于给出几个数字的有限排列，只需要直接计算即可。

**例题：**求2413的逆序数。

解：2的逆序有21一个。4的逆序与41、43两个。1无逆序数，所以一共逆序数为3。

### 无穷排列

**例题：**求$13\cdots(2n-1)(2n)(2n-2)\cdots2$的逆序数。

解：这个序列分为两个部分，第一个是前面的$13\cdots(2n-1)$部分，这个部分无逆序。

第二个部分是后面的$(2n)(2n-2)\cdots2$，这个序列是全部逆序的，所以考虑其第二个内部一共有$n$个数，从前往后依次有$n,(n-1),\cdots,1$个逆序，所以逆序数为$\dfrac{n(n-1)}{2}$。

然后是考虑第二个部分对于第一个部分的逆序。$2n-2$对$2n-1$产生一个逆序，到最后的2对前面的$3\cdots(2n-1)$都产生了逆序一共$n-1$个，所以一共$\dfrac{n(n-1)}{2}$个逆序。

所以最后一共加起来与$n(n-1)$个逆序。

## 因式项

需要求出带有某些因子的因式项，其实就是对顺序的排列组合，若已经给出某些因式，则因式项的其他因子就必须是其他数值。

且还要考虑因式项的正负号，即选择的值序列的逆序数。

**例题：**写出四阶行列式中含有$a_{11}a_{23}$的因式项。

解：因为是四阶行列式，且含有$a_{11}a_{23}$，所以余下来的$a_{3?}$和$a_{4?}$中的$?$只有2和4可选。

若是$a_{11}a_{23}a_{32}a_{44}$，则列坐标序列为$1324$，从而逆序数为1，所以该项为$-a_{11}a_{23}a_{32}a_{44}$。

若是$a_{11}a_{23}a_{34}a_{42}$，则列坐标序列为$1342$，从而逆序数为2，所以该项为$a_{11}a_{23}a_{34}a_{42}$。

$\therefore\,-a_{11}a_{23}a_{32}a_{44}+a_{11}a_{23}a_{34}a_{42}$。

## 行列式

包含直接计算行列式的值和已知行列式值计算参数值两种体型，基本上求解方式一致。

证明行列式值与计算行列式值的题型不同的是，其行列式的值是固定给出的，一方面虽然约束了解题思路，一方面也给出了解题的方向，需要结果与给定值“靠近”。

### 基本行列式与计算

#### 主对角线行列式

$\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
     & \ddots & \cdots & a_{2n} \\
     & & \ddots & \vdots  \\
     & & & a_{nn}
\end{array}\right|=
\left|\begin{array}{cccc}
    a_{11} & & & \\
    a_{21} & \ddots & & \\
    \vdots & \cdots & \ddots &  \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|=
\left|\begin{array}{cccc}
    a_{11} & & & \\
     & \ddots & & \\
     & & \ddots &  \\
     & & & a_{nn}
\end{array}\right|=a_{11}\cdots a_{nn}$

#### 副对角线行列式

$\left|\begin{array}{cccc}
    & & & a_{1n} \\
    & & \begin{turn}{80}$\ddots$\end{turn} & a_{2n} \\
    &  \begin{turn}{80}$\ddots$\end{turn} & \cdots & \vdots  \\
   a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|=
\left|\begin{array}{cccc}
   a_{11} & a_{12} & \cdots & a_{1n} \\
   a_{21} & \cdots & \begin{turn}{80}$\ddots$\end{turn} & \\
   \vdots & \begin{turn}{80}$\ddots$\end{turn} & & \\
   a_{n1} & & &
\end{array}\right|=
\left|\begin{array}{cccc}
    & & & a_{1n} \\
    & & \begin{turn}{80}$\ddots$\end{turn} & \\
    & \begin{turn}{80}$\ddots$\end{turn} & & \\
   a_{n1} & & &
\end{array}\right|=(-1)^{\frac{n(n-1)}{2}}a_{1n}\cdots a_{n1}$

#### 范德蒙德行列式

$\left|\begin{array}{cccc}
    1 & 1 & \cdots & 1 \\
    a_1 & a_2  & \cdots & a_n \\
    \cdots & \cdots & \vdots & \cdots \\
    a_1^{n-1} & a_2^{n-1} & \cdots & a_n^{n-1} \\
\end{array}\right|=\prod\limits_{1\leqslant j<i\leqslant n}(a_i-a_j)$

**例题：**求$\left|\begin{array}{cccc}
    1 & 2 & 3 & 4 \\
    1 & 2^2  & 3^2 & 4^2 \\
    1 & 2^3  & 3^3 & 4^3 \\
    9 & 8 & 7 & 6
\end{array}\right|$。

解：这个式子非常像范德蒙德行列式，但是差一行1。所以我们要把最后一行变为同样值。可以观察得到第四行加最后一行为10，所以

$=\left|\begin{array}{cccc}
    1 & 2 & 3 & 4 \\
    1 & 2^2  & 3^2 & 4^2 \\
    1 & 2^3  & 3^3 & 4^3 \\
    10 & 10 & 10 & 10
\end{array}\right|=10\times(-1)^3\left|\begin{array}{cccc}
    1 & 1 & 1 & 1 \\
    1 & 2 & 3 & 4 \\
    1 & 2^2  & 3^2 & 4^2 \\
    1 & 2^3  & 3^3 & 4^3
\end{array}\right|=-10\times2\times3\times2=-120$。

#### 分块行列式

也称为拉普拉斯展开式，设$A$为$m$阶矩阵，$B$为$n$阶矩阵：

$\left|\begin{array}{cc}
    A & O \\
    O & B
\end{array}\right|=
\left|\begin{array}{cc}
    A & * \\
    O & B
\end{array}\right|=
\left|\begin{array}{cc}
    A & O \\
    * & B
\end{array}\right|=\vert A\vert\cdot\vert B\vert$。

$\left|\begin{array}{cc}
    O & A \\
    B & O
\end{array}\right|=
\left|\begin{array}{cc}
    * & A \\
    B & O
\end{array}\right|=
\left|\begin{array}{cc}
    O & A \\
    B & *
\end{array}\right|=(-1)^{mn}\vert A\vert\cdot\vert B\vert$。

#### 爪形行列式

$\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    a_{21} & \ddots & & \\
    \vdots & & \ddots &  \\
    a_{n1} & & & a_{nn}
\end{array}\right|$，$
\left|\begin{array}{cccc}
    a_{11} & & & a_{1n} \\
    a_{21} & & \begin{turn}{80}$\ddots$\end{turn} & \\
    \vdots & \begin{turn}{80}$\ddots$\end{turn} & &  \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|$，$
\left|\begin{array}{cccc}
    a_{11} & & & a_{1n} \\
     & \ddots & & a_{2n} \\
     & & \ddots & \vdots \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|$，

$
\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
     & & \begin{turn}{80}$\ddots$\end{turn} & a_{2n} \\
     & \begin{turn}{80}$\ddots$\end{turn} & & \vdots \\
    a_{n1} & & & a_{nn}
\end{array}\right|$。低阶直接进行展开，高阶需要使用递推法。

#### 异爪形行列式

每种爪形行列式都能变为三种异爪形行列式，如$\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    a_{21} & \ddots & & \\
    \vdots & & \ddots &  \\
    a_{n1} & & & a_{nn}
\end{array}\right|$：

$\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    a_{21} & \ddots & & \\
     & \ddots & \ddots &  \\
     & & \ddots & a_{nn}
\end{array}\right|$，$\left|\begin{array}{cccc}
    a_{11} & a_{12} & & \\
    a_{21} & \ddots & \ddots & \\
    \vdots & & \ddots & \ddots \\
    a_{n1} & & & a_{nn}
\end{array}\right|$，$\left|\begin{array}{cccc}
    a_{11} & a_{12} & & \\
    a_{21} & \ddots & \ddots & \\
     & \ddots & \ddots & \ddots \\
     & & \ddots & a_{nn}
\end{array}\right|$。

基本方法是用斜着的数消去平的数，从而让异爪形行列式变为三角行列式。

**例题：**计算$\left|\begin{array}{cccc}
    1 & 1 & 1 & 1 \\
    1 & 2 & 0 & 0 \\
    1 & 0 & 3 & 0 \\
    1 & 0 & 0 & 4
\end{array}\right|$。

解：各行提取斜对角线数$=2\times3\times4\left|\begin{array}{cccc}
    1 & 1 & 1 & 1 \\
    \dfrac{1}{2} & 0 & 0 & 0 \\
    \dfrac{1}{3} & 0 & 1 & 0 \\
    \dfrac{1}{4} & 0 & 0 & 1
\end{array}\right|=\left|\begin{array}{cccc}
    -\dfrac{1}{12} & 0 & 0 & 0 \\
    \dfrac{1}{2} & 0 & 0 & 0 \\
    \dfrac{1}{3} & 0 & 1 & 0 \\
    \dfrac{1}{4} & 0 & 0 & 1
\end{array}\right|=-2$。

#### 基本行列式计算

基本的计算方式是对角线法则计算与行列式展开两种方法。若符合基本特殊行列式的可以按照公式。

但是对于一般的高阶行列式而言计算方式如下：

- 通过行列式的对换让一行或一列只有一个元素不为0，进行行列式展开不断降阶，最后变成第三阶的时候使用对角线法则。
- 通过行列式的对换从上往下让行列式变成上三角行列式，对角线相乘就得到结果。

这两种方式可以混合使用，直接展开可以在有足够多的0的情况下使用或阶数较低的情况下使用。

**例题：**计算$\left|\begin{array}{cccccc}
    a & b & 0 & \cdots & 0 & 0 \\
    0 & a & b & \cdots & 0 & 0 \\
    0 & 0 & a & \cdots & 0 & 0 \\
    \vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
    0 & 0 & 0 & \cdots & a & b \\
    b & 0 & 0 & \cdots & 0 & a
\end{array}\right|$。

解：直接按第一列展开：

$=a(-1)^{1+1}\left|\begin{array}{ccccc}
    a & b & \cdots & 0 & 0 \\
    0 & a & \cdots & 0 & 0 \\
    \vdots & \vdots & \ddots & \vdots & \vdots \\
    0 & 0 & \cdots & a & b \\
    0 & 0 & \cdots & 0 & a
\end{array}\right|+b\cdot(-1)^{n+1}\left|\begin{array}{ccccc}
    b & 0 & \cdots & 0 & 0 \\
    a & b & \cdots & 0 & 0 \\
    \vdots & \vdots & \ddots & \vdots & \vdots \\
    0 & 0 & \cdots & b & 0 \\
    0 & 0 & \cdots & a & b \\
\end{array}\right|$

$=a\cdot a^{n-1}+(-1)^{n+1}b\cdot b^{n-1}=a^n+(-1)^{n+1}b^n$。

### 提取公因式

可以提取某一行或某一列的公因式。

**例题：**证明$\left|\begin{array}{ccc}
    a^2 & ab & b^2 \\
    2a & a+b & 2b \\
    1 & 1 & 1
\end{array}\right|=(a-b)^3$。

证明：因为是证明题，而结果是$(a-b)$的变形，所以我们需要不断提取出$a-b$的形式。

$=-\left|\begin{array}{ccc}
    1 & 1 & 1 \\
    2a & a+b & 2b \\
    a^2 & ab & b^2
\end{array}\right|
=-\left|\begin{array}{ccc}
    0 & 0 & 1 \\
    a-b & a-b & 2b \\
    a(a-b) & b(a-b) & b^2
\end{array}\right|
=-(a-b)^2\left|\begin{array}{ccc}
    0 & 0 & 1 \\
    1 & 1 & 2b \\
    a & b & b^2
\end{array}\right|$

$=-(a-b)^2\cdot1\cdot(-1)^{1+3}\left|\begin{array}{cc}
    1 & 1 \\
    a & b
\end{array}\right|=-(a-b)^2(b-a)=(a-b)^3$。

**例题：**证明$\left|\begin{array}{cccc}
    1 & 1 & 1 & 1 \\
    a & b & c & d \\
    a^2 & b^2 & c^2 & d^2 \\
    a^4 & b^4 & c^4 & d^4
\end{array}\right|=(a-b)(a-c)(a-d)(b-c)(b-d)(c-d)(a+b+c+d)$。

证明：这个形式看起来像范德蒙德行列式，但是根据后面的结果，发现这无法通过范德蒙德行列式的公式来计算，所以按照一般方法相减得到因子：

$=\left|\begin{array}{cccc}
    1 & 1 & 1 & 1 \\
    0 & b-a & c-a & d-a \\
    a^2-a^2 & b^2-ab & c^2-ac & d^2-ad \\
    a^4-a^4 & b^4-a^2b^2 & c^4-a^2c^2 & d^4-a^2d^2
\end{array}\right|$

$=\left|\begin{array}{cccc}
    1 & 1 & 1 & 1 \\
    0 & b-a & c-a & d-a \\
    0 & b(b-a) & c(c-a) & d(d-a) \\
    0 & b^2(b+a)(b-a) & c^2(c+a)(c-a) & d^2(d+a)(d-a)
\end{array}\right|$

$=(b-a)(c-a)(d-a)\left|\begin{array}{cccc}
    1 & 1 & 1 & 1 \\
    0 & 1 & 1 & 1 \\
    0 & b & c & d \\
    0 & b^2(b+a) & c^2(c+a) & d^2(d+a)
\end{array}\right|$

$=(b-a)(c-a)(d-a)\cdot 1\cdot(-1)^{1+1}\left|\begin{array}{ccc}
    1 & 1 & 1 \\
    b & c & d \\
    b^2(b+a) & c^2(c+a) & d^2(d+a)
\end{array}\right|$

$=(b-a)(c-a)(d-a)\left|\begin{array}{ccc}
    1 & 1 & 1 \\
    0 & c-b & d-b \\
    0 & c(c^2+ac-ab-b^2) & d(d^2+ad-ab-b^2)
\end{array}\right|$

$=(b-a)(c-a)(d-a)\left|\begin{array}{ccc}
    1 & 1 & 1 \\
    0 & c-b & d-b \\
    0 & c(a+b+c)(c-b) & d(a+b+d)(d-b)
\end{array}\right|$

$=(b-a)(c-a)(d-a)\left|\begin{array}{cc}
    c-b & d-b \\
    c(a+b+c)(c-b) & d(a+b+d)(d-b)
\end{array}\right|$

$=(b-a)(c-a)(d-a)(c-b)(d-b)\left|\begin{array}{cc}
    1 & 1 \\
    c(a+b+c) & d(a+b+d)
\end{array}\right|$

$=(b-a)(c-a)(d-a)(c-b)(d-b)(c(a+b+c)-d(a+b+d))$

$=(b-a)(c-a)(d-a)(c-b)(d-b)(ca+cb+c^2-da-db-d^2)$

$=(b-a)(c-a)(d-a)(c-b)(d-b)(a(c-d)+b(c-d)+(c+d)(c-d))$

$=(b-a)(c-a)(d-a)(c-b)(d-b)(c-d)(a+b+c+d)$。

### 转换三角行列式

通过行变换或列变换将行列式转换三角行列式，然后就可以根据对角线乘积得到结果。

**例题：**计算$\left|\begin{array}{cccc}
    1 & 2 & 3 & 4 \\
    1 & 3 & 4 & 1 \\
    1 & 4 & 1 & 2 \\
    1 & 1 & 2 & 3
\end{array}\right|$。

解：$=\left|\begin{array}{cccc}
    1 & 2 & 3 & 4 \\
    0 & 1 & 1 & -3 \\
    0 & 1 & -3 & 1 \\
    0 & -1 & -1 & -1
\end{array}\right|
=\left|\begin{array}{cccc}
    1 & 2 & 3 & 4 \\
    0 & 1 & 1 & -3 \\
    0 & 0 & -4 & 4 \\
    0 & 0 & 0 & -4
\end{array}\right|=16$。

### 成比例为0

当行列式行列变换后某一行或某一列与另一行或列成比例，则整个行列式值为0。

**例题：**计算$\left|\begin{array}{cccc}
    2 & 1 & 4 & 1 \\
    3 & -1  & 2 & 1 \\
    1 & 2 & 3 & 2 \\
    5 & 0 & 6 & 2 \\
\end{array}\right|$。

解：$=\left|\begin{array}{cccc}
    0 & -3 & -2 & -3 \\
    0 & -7  & -7 & -5 \\
    1 & 2 & 3 & 2 \\
    0 & -10 & -9 & -8 \\
\end{array}\right|=\left|\begin{array}{cccc}
    1 & 2 & 3 & 2 \\
    0 & -3 & -2 & -3 \\
    0 & -7  & -7 & -5 \\
    0 & -10 & -9 & -8 \\
\end{array}\right|=\left|\begin{array}{cccc}
    1 & 2 & 3 & 2 \\
    0 & 3 & 2 & 3 \\
    0 & 7  & 7 & 5 \\
    0 & -10 & -9 & -8 \\
\end{array}\right|$

$=3\left|\begin{array}{cccc}
    1 & 2 & 3 & 2 \\
    0 & 1 & \dfrac{2}{3} & 1 \\
    0 & 7  & 7 & 5 \\
    0 & -10 & -9 & -8 \\
\end{array}\right|
=3\left|\begin{array}{cccc}
    1 & 2 & 3 & 2 \\
    0 & 1 & \dfrac{2}{3} & 1 \\
    0 & 0  & \dfrac{7}{3} & -2 \\
    0 & 0  & -\dfrac{7}{3} & 2 \\
\end{array}\right|=0$。

### 拆项

若行列式某一行或一列是有两个值构成，则可以把其拆开，其他部分行列不变。

**例题：**证明$\left|\begin{array}{ccc}
    ax+by & ay+bz & az+bx \\
    ay+bz & az+bx & ax+by \\
    az+bx & ax+by & ay+bz
\end{array}\right|=(a^3+b^3)\left|\begin{array}{ccc}
    x & y & z \\
    y & z & x \\
    z & x & y
\end{array}\right|$。

证明：首先因为上下因式的系数是$ab$，所以无论怎么样减都无法消去多余的$xy$或$z$得到结果的行列式中只有单个因子的情况，所以只能拆项，从第一个项开始拆：

$=a\left|\begin{array}{ccc}
    x & ay+bz & az+bx \\
    y & az+bx & ax+by \\
    z & ax+by & ay+bz
\end{array}\right|+b\left|\begin{array}{ccc}
    y & ay+bz & az+bx \\
    z & az+bx & ax+by \\
    x & ax+by & ay+bz
\end{array}\right|$

$=a^2\left|\begin{array}{ccc}
    x & ay+bz & z \\
    y & az+bx & x \\
    z & ax+by & y
\end{array}\right|+b^2\left|\begin{array}{ccc}
    y & z & az+bx \\
    z & x & ax+by \\
    x & y & ay+bz
\end{array}\right|=a^3\left|\begin{array}{ccc}
    x & y & z \\
    y & z & x \\
    z & x & y
\end{array}\right|+b^3\left|\begin{array}{ccc}
    y & z & x \\
    z & x & y \\
    x & y & z
\end{array}\right|$

$=a^3\left|\begin{array}{ccc}
    x & y & z \\
    y & z & x \\
    z & x & y
\end{array}\right|+b^3\left|\begin{array}{ccc}
    x & y & z \\
    y & z & x \\
    z & x & y
\end{array}\right|=(a^3+b^3)\left|\begin{array}{ccc}
    x & y & z \\
    y & z & x \\
    z & x & y
\end{array}\right|
$

### 行列乘积为定值

当行列式每一行或每一列相乘都为一个固定的值，可以把每行或每列的公因子提出来来简化计算。

**例题：**计算$\left|\begin{array}{ccc}
    -ab & ac & ae \\
    bd & -cd & de \\
    bf & cf & -ef
\end{array}\right|$。

解：$=adf\left|\begin{array}{ccc}
    -b & c & e \\
    b & -c & e \\
    b & c & -e
\end{array}\right|
=abcdef\left|\begin{array}{ccc}
    -1 & 1 & 1 \\
    1 & -1 & 1 \\
    1 & 1 & -1
\end{array}\right|=4abcdef$。

### 行列加和为定值

当行列式每一行或每一列相加都为一个固定的值，可以把第二行开始的各行都加到第一行或列，再提取公因式，提出后第一行或第一列变为1，再依次对每行或每列进行消去，最终变成对角线行列式。

**例题：**计算$\left|\begin{array}{cccc}
    x & a & \cdots & a \\
    a & x & \cdots & a \\
    \vdots & \vdots & \ddots & \vdots \\
    a & a & \cdots & x \\
\end{array}\right|$。

解：$=\left|\begin{array}{cccc}
    x+(n-1)a & x+(n-1)a & \cdots & x+(n-1)a \\
    a & x & \cdots & a \\
    \vdots & \vdots & \ddots & \vdots \\
    a & a & \cdots & x \\
\end{array}\right|$

$=(x+(n-1)a)\left|\begin{array}{cccc}
    1 & 1 & \cdots & 1 \\
    a & x & \cdots & a \\
    \vdots & \vdots & \ddots & \vdots \\
    a & a & \cdots & x \\
\end{array}\right|=(x+(n-1)a)\left|\begin{array}{cccc}
    1 & 1 & \cdots & 1 \\
     & x-a & &  \\
     & & \ddots & \\
     & & & x-a \\
\end{array}\right|$

$=(x+(n-1)a)(x-a)^{n-1}$。

**例题：**计算$\left|\begin{array}{cccc}
    1+a_1 & a_1 & \cdots & a_1 \\
    a_2 & 1+a_2 & \cdots & a_2 \\
    \vdots & \vdots & \ddots & \vdots \\
    a_n & a_n & \cdots & 1+a_n \\
\end{array}\right|$。

解：$=(1+a_1+a_2+\cdots+a_n)\left|\begin{array}{cccc}
    1 & 1 & \cdots & 1 \\
    a_2 & 1+a_2 & \cdots & a_2 \\
    \vdots & \vdots & \ddots & \vdots \\
    a_n & a_n & \cdots & 1+a_n \\
\end{array}\right|$

$=(1+a_1+a_2+\cdots+a_n)\left|\begin{array}{cccc}
    1 & 0 & \cdots & 0 \\
    a_2 & 1 & \cdots & 0 \\
    \vdots & \vdots & \ddots & \vdots \\
    a_n & 0 & \cdots & 1 \\
\end{array}\right|=(1+a_1+a_2+\cdots+a_n)$。

### 分块行列式

就是分块行列式的拓展，也称为拉普拉斯展开式，当行列式左下角和右上角的矩阵为零矩阵时可以只考虑对角线矩阵的乘积值。

**例题：**计算$\left|\begin{array}{cccc}
    a_1 & 0 & 0 & b_1 \\
    0 & a_2 & b_2 & 0 \\
    0 & b_3 & a_3 & 0 \\
    b_4 & 0 & 0 & a_4
\end{array}\right|$。

$=-\left|\begin{array}{cccc}
    a_1 & b_1 & 0 & 0  \\
    0 & 0 & a_2 & b_2 \\
    0 & 0 & b_3 & a_3 \\
    b_4 & a_4 & 0 & 0
\end{array}\right|=\left|\begin{array}{cccc}
    a_1 & b_1 & 0 & 0  \\
    b_4 & a_4 & 0 & 0 \\
    0 & 0 & b_3 & a_3 \\
    0 & 0 & a_2 & b_2
\end{array}\right|=\left|\begin{array}{cc}
    a_1 & b_1 \\
    b_4 & a_4
\end{array}\right|\left|\begin{array}{cc}
    b_3 & a_3 \\
    a_2 & b_2
\end{array}\right|=(a_1a_4-b_1b_4)(a_2a_3-b_2b_3)$。

### 递推法

当行列式一共有$n$项，很多时候都需要使用到递推法，递推法也一般与其他方法共同使用。

**例题：**计算$\left|\begin{array}{cccccc}
    2 & -1 & 0 & \cdots & 0 & 0  \\
    -1 & 2 & -1 & \cdots & 0 & 0 \\
    0 & -1 & 2 & \cdots & 0 & 0 \\
    \vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
    0 & 0 & 0 & \cdots & 2 & -1 \\
    0 & 0 & 0 & \cdots & -1 & 2
\end{array}\right|_{n\times n}$

解：这是一个爪形行列式，然而无法通过斜的数数据来消去平的数据，考虑将所有列都加到第一列：

$D_n=\left|\begin{array}{cccccc}
    1 & -1 & 0 & \cdots & 0 & 0  \\
    0 & 2 & -1 & \cdots & 0 & 0 \\
    0 & -1 & 2 & \cdots & 0 & 0 \\
    \vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
    0 & 0 & 0 & \cdots & 2 & -1 \\
    1 & 0 & 0 & \cdots & -1 & 2
\end{array}\right|=1\cdot(-1)^{1+1}\left|\begin{array}{ccccc}
    2 & -1 & \cdots & 0 & 0 \\
    -1 & 2 & \cdots & 0 & 0 \\
    \vdots & \vdots & \ddots & \vdots & \vdots \\
    0 & 0 & \cdots & 2 & -1 \\
    0 & 0 & \cdots & -1 & 2
\end{array}\right|$

$+1\cdot(-1)^{n+1}\left|\begin{array}{cccccc}
    -1 & 0 & \cdots & 0 & 0  \\
    2 & -1 & \cdots & 0 & 0 \\
    -1 & 2 & \ddots & 0 & 0 \\
    \vdots & \vdots & \cdots & \ddots & \vdots \\
    0 & 0 & \cdots & 2 & -1
\end{array}\right|=D_{n-1}+1\cdot(-1)^{n+1}(-1)^{n-1}$

$\therefore D_n=D_{n-1}+1$。这就是本题目的递推式。$D_n=D_1+n-1=2+n-1=1+n$。

\textcolor{orange}{注意：}对于爪形和异爪形行列式的递推时，只能从爪尖开始消（行列式展开），不能从爪根部消，否则就不能保证爪的形状。

**例题：**计算$\left|\begin{array}{ccccccc}
    a & & & & & b \\
    & \ddots  & & & \begin{turn}{80}$\ddots$\end{turn} & \\
     & & a & b \\
     & & c & d \\
     & \begin{turn}{80}$\ddots$\end{turn} & & & \ddots \\
    c & & & & & d
\end{array}\right|_{2n\times 2n}$。

解：将其$2n$行不断与$2n-1\cdots2$行对换，再将其$2n$列不断与$2n-1\cdots2$列对换，一共对换$2(2n-2)$次，一定是一个偶数：

$=\left|\begin{array}{cccccccc}
    a & b & 0 & & & \cdots & & 0 \\
    c & d & 0 & & & \cdots & & 0 \\
    0 & 0 & a & & & & & b \\
    \vdots & \vdots & \vdots & \ddots & & & \begin{turn}{80}$\ddots$\end{turn} & \\
    \vdots & \vdots & \vdots & & a & b \\
    \vdots & \vdots & \vdots & & c & d \\
    \vdots & \vdots & \vdots & \begin{turn}{80}$\ddots$\end{turn} & & & \ddots \\
    0 & 0 & c & & & & & d
\end{array}\right|_{2n\times 2n}$，根据分块行列式的计算方式：

$D_{2n}=D_2D_{2(n-1)}=(ad-bc)D_{2(n-1)}$，所以不断递推可以得到结果为$(ad-bc)^n$。

### 矩阵乘积

## 代数余子式

已知某一行或列展开就是每一行或列的元素乘对应的代数余子式，就可以得到整个矩阵的值。若是求某一行或某一列的代数余子式的值，将其系数代入矩阵求就可以了。

**例题：**设$D=\left|\begin{array}{cccc}
    3 & 1 & -1 & 2 \\
    -5 & 1 & 3 & -4 \\
    2 & 0 & 1 & -1 \\
    1 & -5 & 3 &-3
\end{array}\right|$，$D$的$(i,j)$元的代数余子式设为$A_{ij}$，求$A_{31}+3A_{32}-2A_{33}+2A_{34}$。

解：$A_{31}+3A_{32}-2A_{33}+2A_{34}=\left|\begin{array}{cccc}
    3 & 1 & -1 & 2 \\
    -5 & 1 & 3 & -4 \\
    1 & 3 & -2 & 2 \\
    1 & -5 & 3 &-3
\end{array}\right|
=\left|\begin{array}{cccc}
    1 & 3 & -2 & 2 \\
    0 & 8 & -5 & 5 \\
    0 & 0 & 3 & -4 \\
    0 & 0 & 0 & 1
\end{array}\right|=24$。

> 源文件：`Math-master\linear-algebra\exercise\2-matrix\matrix.tex`

## 矩阵幂

### 对应成比例

因为矩阵运算不满足交换率但是满足结合率，且一行矩阵乘一列矩阵的乘积为一个数，所以可以推出矩阵的幂的运算方法。

这个方法要求$r(A)=1$，即对应成比例。

令$A$为$n$阶方阵，将$A$拆为$A=(a_1,a_2,\cdots,a_n)^T(b_1,b_2,\cdots,b_n)=\alpha^T\beta$，所以$A^n=\alpha^T\beta\alpha^T\beta\cdots\alpha^T\beta$，利用结合率：$\alpha^T(\beta\alpha^T)(\beta\cdots\alpha^T)\beta$，中间一共$n-1$个$\beta\alpha^T$，$\beta\alpha^T$是一个数，即$A^n=(\beta\alpha^T)^{n-1}\alpha^T\beta=(\beta\alpha^T)^{n-1}A$。

**例题：**$A=\left(\begin{array}{ccc}
    1 & 2 & 3 \\
    -2 & -4 & -6 \\
    3 & 6 & 9
\end{array}\right)$，求$A^n$。

解：$A=(1,-2,3)^T(1,2,3)$，所以$A^n=((1,2,3)(1,-2,3)^T)^n(1,-2,3)^T(1,2,3)$

$=6^{n-1}A$。

若矩阵$A$的行与列都成比例，则$A^n=[tr(A)]^{n-1}A$，$[tr(A)]=\sum a_{ii}$，即矩阵迹为对角线元素值之和。

### 试算归纳

对$A$进行试算，如$A^2$，若$A^k$是一个数量阵，那么计算$A^n$就只用找规律就可以了。

**例题：**$A=\left(\begin{array}{cccc}
    1 & -1 & -1 & -1 \\
    -1 & 1 & -1 & -1 \\
    -1 & -1 & 1 & -1 \\
    -1 & -1 & -1 & 1 \\
\end{array}\right)$，求$A^n$（$n\geqslant2$）。

解：通过计算得知$A^2=4E$，这是一个数量阵。

$\therefore A^n=\left{\begin{array}{lcl}
    4^kE, & & n=2k \\
    4^kA, & & n=2k+1
\end{array}\right.$。

### 行列结合

将一个矩阵拆成$\alpha\beta^T$的形式，其中都是列向量，从而进行幂运算可以进行结合$\beta^T\alpha$为一个常数。

**例题：**设$\alpha=(1,3,-2)^T$，$\beta=(2,0,0)^T$，$A=\alpha\beta^T$，求$A^3$。

解：$\because\beta^T\alpha=[2,0,0][1,3,-2]^T=2$，$\therefore A^3=(\alpha\beta^T)(\alpha\beta^T)(\alpha\beta^T)=\alpha(\beta^T\alpha)$\$(\beta^T\alpha)\beta^T=4\alpha\beta^T=4A$。

### 拆分矩阵

将$A^n$拆分为两个矩阵$A^n=(B+C)^n$，其中$BC$应该是可逆的，即$BC=CB$，所以一般有一个是$E$。

**例题：**$A=\left(\begin{array}{ccc}
    1 & 1 & 0 \\
    0 & 1 & 1 \\
    0 & 0 & 1
\end{array}\right)$，求$A^n$。

解：$A=E+B=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right)+\left(\begin{array}{ccc}
    0 & 1 & 0 \\
    0 & 0 & 1 \\
    0 & 0 & 0
\end{array}\right)$。

$\therefore A^n=(E+B)^n=C_n^0E^n+C_n^1E^{n-1}B+C_n^2E^{n-2}B^2+\cdots$。

又$B^2=\left(\begin{array}{ccc}
    0 & 1 & 0 \\
    0 & 0 & 1 \\
    0 & 0 & 0
\end{array}\right)\left(\begin{array}{ccc}
    0 & 1 & 0 \\
    0 & 0 & 1 \\
    0 & 0 & 0
\end{array}\right)=\left(\begin{array}{ccc}
    0 & 0 & 1 \\
    0 & 0 & 0 \\
    0 & 0 & 0
\end{array}\right)$。

$B^3=B^2B=\left(\begin{array}{ccc}
    0 & 0 & 1 \\
    0 & 0 & 0 \\
    0 & 0 & 0
\end{array}\right)\left(\begin{array}{ccc}
    0 & 1 & 0 \\
    0 & 0 & 1 \\
    0 & 0 & 0
\end{array}\right)=\left(\begin{array}{ccc}
    0 & 0 & 0 \\
    0 & 0 & 0 \\
    0 & 0 & 0
\end{array}\right)=O$。

$\therefore B^4=B^5=\cdots=O$。

$\therefore A^n=(E+B)^n=C_n^0E^n+C_n^1E^{n-1}B+C_n^2E^{n-2}B^2$。

$=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right)+n\left(\begin{array}{ccc}
    0 & 1 & 0 \\
    0 & 0 & 1 \\
    0 & 0 & 0
\end{array}\right)+\dfrac{n(n-1)}{2}\left(\begin{array}{ccc}
    0 & 0 & 1 \\
    0 & 0 & 0 \\
    0 & 0 & 0
\end{array}\right)$

### 分块矩阵

$\left[\begin{array}{cc}
    A & O \\
    O & B
\end{array}\right]^n=\left[\begin{array}{cc}
    A^n & O \\
    O & B^n
\end{array}\right]$。

## 初等变换

若$A$和$B$等价，求一个可逆矩阵$P$，使得$PA=B$。只用右乘$P=BA^{-1}$。

需要根据逻辑上的计算还原出左乘的初等矩阵。

**例题：**$A=\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    -1 & -1 & 1 \\
    0 & 2 & -4
\end{array}\right)$，$B=\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    0 & -1 & 2 \\
    0 & 0 & 0
\end{array}\right)$，当$A\sim B$时，求$P$使得$PA=B$。.

解：目标是将$A$变为$B$，所以第一步将第一列的第二行的-1变为0。即将第一行加到第二行。

左乘$E_{21}(1)A=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    1 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right)\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    -1 & -1 & 1 \\
    0 & 2 & -4
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    0 & -1 & 2 \\
    0 & 2 & -4
\end{array}\right)=C$。

然后对第二列进行消，首先将第三行加上第二行的两倍。

$E_{32}(2)C=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    1 & 1 & 0 \\
    0 & 2 & 1
\end{array}\right)\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    0 & -1 & 2 \\
    0 & 2 & -4
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    1 & -1 & 2 \\
    0 & 0 & 0
\end{array}\right)=B$。

$\therefore E_{32}(2)E_{21}(1)A=B$。

$P=E_{32}(2)E_{21}(1)=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 2 & 1
\end{array}\right)\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    1 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    1 & 1 & 0 \\
    2 & 2 & 1
\end{array}\right)$。

## 逆矩阵

### 定义法

找出一个矩阵$B$，使得$AB=E$，则$A$可逆，$A^{-1}=B$。

**例题：**$A$，$B$均是$n$阶方阵，且$AB=A+B$，证明$A-E$可逆，并求$(A-E)^{-1}$。

解：要证明$A-E$，就要从$AB=A+B$中尽量凑出。

$AB=A+B$变为$AB-B=A$，从而提取$(A-E)B=A$，$(A-E)BA^{-1}=E$。

但是$A^{-1}$是未知的，所以$A-E$的逆矩阵不能用$BA^{-1}$来表示。

$AB-A=B$，所以提出$A(B-E)=B$，即$A(B-E)=B-E+E$，$(A-E)(B-E)=E$，所以$A-E$的逆矩阵就是$B-E$。

### 分解乘积

将$A$分解为若干个可逆矩阵的乘积。若$A=BC$，$B$，$C$可逆，则$A$可逆，且$A^{-1}=C^{-1}B^{-1}$。同理$(ABC)^{-1}=C^{-1}B^{-1}A^{-1}$。

**例题：**设$A$，$B$为同阶可逆方阵，且$A^{-1}+B^{-1}$可逆，求$(A+B)^{-1}$。

解：已知$A^{-1}+B^{-1}$可以用来表示其他式子，需要求$A+B$的逆，则需要将$A+B$转为其逆。

$\because A+B=A(E+A^{-1}B)=A(B^{-1}+A^{-1})B$。

$\therefore (A+B)^{-1}=B^{-1}(B^{-1}+A^{-1})^{-1}A^{-1}$。

### 初等变换

$\left[A\vdots E\right]\overset{r}{\sim}\left[E\vdots A^{-1}\right]$，$\left[\begin{array}{c}
    A \\
    E
\end{array}\right]\overset{c}{\sim}\left[\begin{array}{c}
    E \\
    A^{-1}
\end{array}\right]$。

### 分块矩阵

基于拉普拉斯展开式。

对于一些分块矩阵的逆，若$A$，$B$都可逆，则：$\left[\begin{array}{cc}
    A & O \\
    O & B
\end{array}\right]^{-1}=\left[\begin{array}{cc}
    A^{-1} & O \\
    O & B^{-1}
\end{array}\right]$，$\left[\begin{array}{cc}
    O & A \\
    B & O
\end{array}\right]^{-1}=\left[\begin{array}{cc}
    O & B^{-1} \\
    A^{-1} & O
\end{array}\right]$。

**例题：**已知$A=\left(\begin{array}{cc}
    B & O \\
    D & C
\end{array}\right)$，其中$B$为$r\times r$可逆矩阵，$C$为$s\times s$可逆矩阵，求$A^{-1}$。

解：$\because\vert A\vert=\left|\begin{array}{cc}
    B & O \\
    D & C
\end{array}\right|=\vert B\vert\vert C\vert\neq0$，所以$A$可逆，设$A^{-1}=\left(\begin{array}{cc}
    X & Y \\
    Z & W
\end{array}\right)$。

$AA^{-1}=\left(\begin{array}{cc}
    E_r & O \\
    O & E_s
\end{array}\right)=E_{r+s}$。即$\left(\begin{array}{cc}
    BX & BY \\
    DX+CZ & DY+CW
\end{array}\right)=E_{r+s}$。

$\therefore\left{\begin{array}{l}
    BX=E \\
    BY=O \\
    DX+CZ=O \\
    DY+CW=E
\end{array}\right.$，$\left{\begin{array}{ll}
    B^{-1}BX=B^{-1}, & X=B^{-1}\\
    B^{-1}BY=O, & Y=O \\
    CZ=-DX=-DB^{-1}, & Z=-C^{-1}DB^{-1} \\
    CW=E, & W=C^{-1}
\end{array}\right.$。

$\therefore A^{-1}=\left(\begin{array}{cc}
    B^{-1} & O \\
    -C^{-1}DB^{-1} & C^{-1}
\end{array}\right)$。

当分块矩阵为三角矩阵时，对角线为原方块矩阵的逆矩阵，非0的一角为原矩阵，再左乘同行的逆矩阵，右乘同列的逆矩阵。

$\therefore A=\left(\begin{array}{cc}
    B & D \\
    O & C
\end{array}\right)$，$A^{-1}=\left(\begin{array}{cc}
    B^{-1} & -B^{-1}DC^{-1} \\
    O & C^{-1}
\end{array}\right)$。

当分块矩阵为副对角矩阵时，对角线为对角方块矩阵的逆矩阵，非0的一角为原矩阵，再左乘同行的逆矩阵，右乘同列的逆矩阵。

$\therefore A=\left(\begin{array}{cc}
    O & B \\
    C & D
\end{array}\right)$，$A^{-1}=\left(\begin{array}{cc}
    -C^{-1}DB^{-1} & C^{-1} \\
    B^{-1} & O
\end{array}\right)$。

$\therefore A=\left(\begin{array}{cc}
    D & B \\
    C & O
\end{array}\right)$，$A^{-1}=\left(\begin{array}{cc}
    O & C^{-1} \\
    B^{-1} & -C^{-1}DB^{-1}
\end{array}\right)$。

$A=\left(\begin{array}{ccc}
    A_1 \\
     & \ddots \\
     & & A_n
\end{array}\right)$，$A^{-1}=\left(\begin{array}{ccc}
    A_1^{-1} \\
     & \ddots \\
     & & A_n^{-1}
\end{array}\right)$。

$A=\left(\begin{array}{ccc}
     & & A_1 \\
     & \ddots \\
    A_n
\end{array}\right)$，$A^{-1}=\left(\begin{array}{ccc}
    & & A_n^{-1} \\
    & \begin{turn}{80}$\ddots$\end{turn} \\
   A_1^{-1}
\end{array}\right)$。

**例题：**已知矩阵$A$的伴随矩阵$A^*=\left[\begin{array}{cccc}
    4 & -2 & 0 & 0 \\
    -3 & 1 & 0 & 0 \\
    0 & 0 & -4 & 0 \\
    0 & 0 & 0 & -1
\end{array}\right]$，求$A$。

解：由于$A^{-1}=\dfrac{A^*}{\vert A\vert}$，所以$A=\vert A\vert(A^*)^{-1}$。已知$A^*$可知$(A^*)^{-1}$，所以重点就是求$\vert A\vert$。

又$\vert A^*\vert=\vert A\vert^{n-1}$，$\vert A^*\vert=-8$，$\vert A\vert=-2$。

所以根据分块矩阵的逆运算，可以得到$(A^*)^{-1}=\left[\begin{array}{cccc}
    -\dfrac{1}{2} & -1 & 0 & 0 \\
    -\dfrac{3}{2} & -2 & 0 & 0 \\
    0 & 0 & -\dfrac{1}{4} & 0 \\
    0 & 0 & 0 & -1
\end{array}\right]$。

所以$A=\left[\begin{array}{cccc}
    1 & 2 & 0 & 0 \\
    3 & 4 & 0 & 0 \\
    0 & 0 & \dfrac{1}{2} & 0 \\
    0 & 0 & 0 & 2
\end{array}\right]$。

## 伴随矩阵

伴随矩阵一般只会计算三阶以及以下。

伴随矩阵和逆矩阵往往共同参与运算，并有许多公式。

- $(A^*)^{-1}=\dfrac{A}{\vert A\vert}$。
- $\vert A^*\vert=\vert A\vert^{n-1}$。
- $(A^*)^*=\vert A\vert^{n-2}A$。

证明关系式一，由于$A^*=\vert A\vert A^{-1}$，$(A^*)^{-1}=(\vert A\vert A^{-1})^{-1}=\dfrac{1}{\vert A\vert}(A^{-1})^{-1}=\dfrac{1}{\vert A\vert}A$。

证明关系式二，对$A^*=\vert A\vert A^{-1}$两边取行列式，得到$\vert A^*\vert=\vert\vert A\vert A^{-1}\vert=\vert A\vert^n\vert A^{-1}\vert=\dfrac{\vert A\vert^n}{\vert A\vert}=\vert A\vert^{n-1}=\dfrac{1}{\vert A^{-1}\vert^{n-1}}$。

证明关系式三，对$(A^*)^*=(A^*)^{-1}\vert A^*\vert=(\vert A\vert A^{-1})^{-1}\vert A\vert^{n-1}=\vert A\vert^{-1}A\vert A\vert^{n-1}=\vert A\vert^{n-2}A$。

## 方阵行列式

### 两项积商

- $\vert A^T\vert=\vert A\vert$。
- $\vert A^{-1}\vert=\dfrac{1}{\vert A\vert}$。
- $\vert\lambda A\vert=\lambda^n\vert A\vert$。
- $\vert AB\vert=\vert A\vert\cdot\vert B\vert=\vert BA\vert$。
- $\vert A^*\vert=\vert A\vert^{n-1}$。

因为两项积商比较简单，所以基本上会变换$A$和$B$，让其变为转置或逆矩阵。

### 两项和差

两项和差需要将方阵拆分为向量组的形式，然后根据矩阵与行列式的运算法则进行运算。（注意其中的差别）

**例题：**设四阶方阵$A=[\alpha,\gamma_2,\gamma_3,\gamma_4]$，$B=[\beta,\gamma_2,\gamma_3,\gamma_4]$，其中$\alpha$、$\beta$、$\gamma_i$均为四维向量，且$\vert A\vert=5$，$\vert B\vert=-\dfrac{1}{2}$，求$\vert A+2B\vert$。

解：$=\vert[\alpha,\gamma_2,\gamma_3,\gamma_4]+2[\beta,\gamma_2,\gamma_3,\gamma_4]\vert=\vert[\alpha+2\beta,3\gamma_2,3\gamma_3,3\gamma_4]\vert=27\vert[\alpha+2\beta,\gamma_2,\gamma_3,\gamma_4]\vert=27\vert[\alpha,\gamma_2,\gamma_3,\gamma_4]\vert+54\vert[\beta,\gamma_2,\gamma_3,\gamma_4]\vert=27(\vert A\vert+2\vert B\vert)=108$。

## 矩阵方程

含有未知矩阵的方程就是矩阵方程，需要将方程进行恒等变形，化为$AX=B$、$XA=B$或$AXB=C$的形式。

若$A$、$B$可逆，且可以分别得到$X=A^{-1}B$，$X=BA^{-1}$，$X=A^{-1}CB^{-1}$。

### 直接化简

**例题：**设3阶方阵$A$，$B$满足$A^{-1}BA=6A+BA$，且$A=\left(\begin{array}{ccc}
    \dfrac{1}{3} & 0 & 0 \\
    0 & \dfrac{1}{4} & 0 \\
    0 & 0 & \dfrac{1}{5}
\end{array}\right)$，求$B$。

解：$A^{-1}BA=(6E+B)A$，$A^{-1}B=6E+B$，$A^{-1}B-B=6E$，$(A^{-1}-E)B=6E$。

$\therefore B=6(A^{-1}-E)^{-1}$。

### 凑目标式

有时候直接化简非常麻烦，因为所求的式子很复杂，甚至出现结果不能得到的情况。

**例题：**已知$AB=A+B$，其中$B=\left[\begin{array}{ccc}
    1 & 1 & 0 \\
    1 & 1 & 0 \\
    0 & 0 & 2
\end{array}\right]$，求$(A-E)^{-1}$。

解：已知$AB=A+B$，求$A-E$，则向目标计算。

$AB-B=A$，即$(A-E)B=A$，$(A-E)^{-1}=BA^{-1}$。因为$A$未知，所以要消去$A$。

根据$AB=A+B$，得到$AB-A=B$，即$A(B-E)=B$，$A^{-1}=(B-E)B^{-1}$。

$(A-E)^{-1}=BA^{-1}=B(B-E)B^{-1}$，然后就不知道接下来怎么办了。

我们很希望$BB^{-1}$在一起消掉，但是无论如何操作都无法完成。但是也可以通过此得到解题的启示，按$(A-E)(B-E)$去凑。

回到$(A-E)B=A$，去凑$B-E$，先尝试两边减去$E$，得到$(A-E)B-E=A-E$，正好左移右项$(A-E)(B-E)=E$，解得$(A-E)^{-1}=B-E$。

即$=\left[\begin{array}{ccc}
    0 & 1 & 0 \\
    1 & 0 & 0 \\
    0 & 0 & 1
\end{array}\right]$。

## 矩阵秩

### 未知参数

已知一个矩阵的秩，求其矩阵中的参数。需要将矩阵简化，使得最下面的一行除了参数没有别的非零常数。

**例题：**已知$A=\left[\begin{array}{cccc}
    1 & 1 & a & 4 \\
    1 & 0 & 2 & a \\
    -1 & a & 1 & 0
\end{array}\right]$，$r(A)=3$，求$A$。

解：首先对$A$化简：$A=\left[\begin{array}{cccc}
    1 & 1 & a & 4 \\
    0 & 1 & a-2 & 4-a \\
    0 & 0 & (a+1)(3-a) & a(a-3)
\end{array}\right]$，若$r(A)=3$，则$(a+1)(3-a)$与$a(a-3)$不全为0，所以$a\neq3$。

### 矩阵运算

给出几个矩阵，进行矩阵运算求出对应的秩。

$r(kA)=r(A)$。

$r(AB)\leqslant\min{r(A),r(B)}$。当且仅当$AB$满秩等号成立。

$r(A+B)\leqslant r(A|B)\leqslant r(A)+r(B)$。

$r(A^*)=\left{\begin{array}{l}
    n, r(A)=n \\
    1, r(A)=n-1 \\
    0, r(A)<n-1
\end{array}\right.$。

**例题：**已知$A=\left[\begin{array}{cccc}
    1 & 2 & 3 & 4 \\
    2 & 3 & 4 & 5 \\
    3 & 4 & 5 & 6 \\
    4 & 5 & 6 & 7
\end{array}\right]$，$B=\left[\begin{array}{cccc}
    0 & 1 & -1 & 2 \\
    0 & -1 & 2 & 3 \\
    0 & 0 & 1 & 4 \\
    0 & 0 & 0 & 2
\end{array}\right]$，求$r(AB+2A)$。

解：$r(AB+2A)=r(A(B+2E))$。又$B+2E=\left[\begin{array}{cccc}
    2 & 1 & -1 & 2 \\
    0 & 1 & 2 & 3 \\
    0 & 0 & 3 & 4 \\
    0 & 0 & 0 & 4
\end{array}\right]$，$r(B+2E)=4$。

又$A=\left[\begin{array}{cccc}
    1 & 2 & 3 & 4 \\
    2 & 3 & 4 & 5 \\
    3 & 4 & 5 & 6 \\
    4 & 5 & 6 & 7
\end{array}\right]=\left[\begin{array}{cccc}
    1 & 2 & 3 & 4 \\
    1 & 1 & 1 & 1 \\
    1 & 1 & 1 & 1 \\
    1 & 1 & 1 & 1
\end{array}\right]=\left[\begin{array}{cccc}
    1 & 2 & 3 & 4 \\
    0 & -1 & -2 & -3 \\
    0 & 0 & 0 & 0 \\
    0 & 0 & 0 & 0
\end{array}\right]$。

所以$r(A)=2$，$r(AB+2A)=\min{r(A),r(B+2E)}=2$。

## 矩阵等价

其实求等价矩阵就是判定其秩是否相等。

### 行列式变换

注意如果携带参数，要保证乘除的参数式子不为0。

### 行列式

只有矩阵可逆，即满秩时行列式才不为0，否则为0。

> 源文件：`Math-master\linear-algebra\exercise\3-vector\vector.tex`

## 线性相关性

使用行列式不等于$0$的方法最方便，但是有时候行列不同就不能这么做了。

### 初等运算

多用于选择题，给出$n$维线性无关向量，判断向量组是否线性无关。如果向量组初等运算为0就代表线性相关。

**例题：**已知$n$维向量$\alpha_1$，$\alpha_2$，$\alpha_3$线性无关，则判断线性相关性：$\alpha_1+\alpha_2$，$\alpha_2-\alpha_3$，$\alpha_3+\alpha_1$。

解：$\alpha_1+\alpha_2$与$\alpha_2-\alpha_3$，共同出现了$\alpha_2$，首先要消掉$\alpha_2$，所以相减得到$\alpha_1+\alpha_3$，然后发现跟后面的$\alpha_3+\alpha_1$一样，所以直接一减得到0，表示线性相关。

### 定义法

基本是证明题，若证明$\alpha$、$\beta$线性无关，则令$k_1\alpha+k_2\beta=0$，判断$k_i$的值，如果只有零解则代表$k$矩阵为满秩，从而线性无关。

#### 代入重组

若要求线性相关的式子由其他向量构成，则将式子代入表示目标式子。

**例题：**设$\alpha_1$，$\alpha_2$，$\beta_1$，$\beta_2$，$\beta_3$都是$n$维向量，$n\geqslant3$，且$\beta_1=\alpha_1+\alpha_2$，$\beta_2=\alpha_1-2\alpha_2$，$\beta_3=3\alpha+1+2\alpha_2$，证明向量组$\beta_1$，$\beta_2$，$\beta_3$线性相关。

证明：若存在$k_1,k_2,k_3$使得$k_1\beta_1+k_2\beta_2+k_3\beta_3=0$。

代入$\alpha$表示$\beta$的式子：$k_1(\alpha_1+\alpha_2)+k_2(\alpha_1-2\alpha_2)+k_3(3\alpha_1+2\alpha_2)=0$。

$\therefore(k_1+k_2+3k_3)\alpha_1+(k_1-2k_2+2k_3)\alpha_2=0$。

$\therefore k_1+k_2+3k_3=0$，且$k_1-2k_2+2k_3=0$即可。

而未知数的个数大于方程个数，所以有无穷多解，从而必然有非零解，从而$\beta_1$，$\beta_2$，$\beta_3$线性相关。

#### 同乘

若要求线性相关的式子存在一定的乘积关系，则可以用同乘一步步消去系数。

**例题：**设$A$是$n$阶矩阵，若存在正整数$k$，使得线性方程组$A^kx=0$有解向量$\alpha$，且$A^{k-1}\alpha\neq0$，证明向量组$\alpha,A\alpha,\cdots,A^{k-1}\alpha$线性无关。

证明：假设$\alpha,A\alpha,\cdots,A^{k-1}\alpha$线性相关，则设存在系数$\lambda_1,\lambda_2,\cdots,\lambda_k$使得$\lambda_1\alpha+\lambda_2A\alpha+\cdots+\lambda_kA^{k-1}\alpha=0$。

$\because A^kx=0$的解为$\alpha$，$\therefore A^k\alpha=0$，$\therefore\cdots=A^{k+2}\alpha=A^{k+1}\alpha=A^k\alpha=0$。

左乘$A^{k-1}$，得到$\lambda_1A^{k-1}\alpha+\lambda_2A^k\alpha+\cdots+\lambda_kA^{2k-2}\alpha=\lambda_1A^{k-1}\alpha=0$。

$\because A^{k-1}\alpha\neq0$，$\therefore\lambda_1=0$，消去$\lambda_1$：$\lambda_2A\alpha+\lambda_3A^2\alpha+\cdots+\lambda_kA^{k-1}\alpha=0$。

左乘$A^{k-2}$，得到$\lambda_2A^{k-1}\alpha+\lambda_3A^k\alpha+\cdots+\lambda_kA^{2k-3}\alpha=\lambda_2A^{k-1}\alpha=0$。

$\because A^{k-1}\alpha\neq0$，$\therefore\lambda_2=0$，消去$\lambda_2$：$\lambda_3A^2\alpha+\lambda_4A^3\alpha+\cdots+\lambda_kA^{k-1}\alpha=0$。

同理依次左乘$A^n$，所以$\lambda_1=\lambda_2=\cdots=\lambda_k=0$，所以$\alpha,A\alpha,\cdots,A^{k-1}\alpha$线性无关。

### 行列式

对向量的线性相关性可以从其向量组组成的行列式来计算，若行列式值为0则线性相关，若行列式值不为0则线性无关。

注意这里容易失根。要仔细找出所有为0的因式，不要随便降低阶数。

**例题：**设$a_1,a_2,\cdots,a_s$是$s$个互不相同的数，探究$s$个$n$维列向量$\alpha_i=[1,a_i,a_i^a,\cdots,a_i^{n-1}]^T$（$i=1,2,\cdots,s$）的线性相关性。

解：当$s>n$时，有$n$个方程$s$个未知数，所以必然存在自由变量，从而必然线性相关性。

当$s=n$时，$\vert\alpha_1 \alpha_2 \cdots \alpha_n\vert=\left|\begin{array}{cccc}
    1 & 1 & \cdots & 1 \\
    a_1 & a_2 & \cdots & a_n \\
    \vdots & \vdots & \ddots & \vdots \\
    a_1^{n-1} & a_2^{n-1} & \cdots & a_n^{n-1}
\end{array}\right|=\prod\limits_{1\leqslant j\leqslant i\leqslant n}(a_i-a_j)\neq0$。所以线性无关。

当$s<n$时，对方程矩阵切割保留方形的$s$个$=\left|\begin{array}{cccc}
    1 & 1 & \cdots & 1 \\
    a_1 & a_2 & \cdots & a_n \\
    \vdots & \vdots & \ddots & \vdots \\
    a_1^{n-1} & a_2^{n-1} & \cdots & a_n^{n-1} \\
    \vdots & \vdots & \vdots & \vdots
\end{array}\right|$，上面因为范德蒙德行列式已经不等于0，即上面的方阵线性无关，原来无关延长无关，所以整个方程都线性无关。

综上当$s>n$时线性相关，$s\leqslant n$时线性无关。

### 矩阵秩

当向量的个数与维数不同时就不能使用行列式去分析，而只能用矩阵的秩来分析。当矩阵满秩则线性无关，当矩阵降秩则线性相关。

当谈到多个向量是否线性相关时可以将向量组组成矩阵，判断其秩。满秩就是线性无关，降秩就是线性相关。

当谈到一个向量是否能被其他向量线性表出时，要将这些向量全部组成一起，判断能否被其他向量表出的向量放在最右边，然后判断增广矩阵的秩。

- 若$r(\alpha_1,\alpha_2,\cdots)\neq r(\alpha_1,\alpha_2,\cdots,\beta)$，则$\beta$无法被$\alpha$线性表出。
- 若$r(\alpha_1,\alpha_2,\cdots)=r(\alpha_1,\alpha_2,\cdots,\beta)<r$，则$\beta$可以被$\alpha$无穷线性表出。表达式为基础解系。
- 若$r(\alpha_1,\alpha_2,\cdots)=r(\alpha_1,\alpha_2,\cdots,\beta)=r$，则$\beta$可以被$\alpha$惟一线性表出。表达式为将矩阵化为单位矩阵后$\beta$所在就是$\alpha$的系数。

**例题：**已知$\alpha_1=(1,2,1)^T$，$\alpha_2(2,3,a)^T$，$\alpha_3=(1,a+2,-2)^T$，$\beta=(1,3,0)^T$，若$\beta$可以由$\alpha_1$、$\alpha_2$，$\alpha_3$线性表示，且表示法不唯一，求$a$。

解：设$x_1\alpha_1+x_2\alpha_2+x_2\alpha_3=\beta$，由$\beta$可以由$\alpha_1$、$\alpha_2$，$\alpha_3$线性表示，且表示法不唯一可知$Ax=\beta$有无穷解，即$r(A)=r(A|B)<3$。

$=[\alpha_1,\alpha_2,\alpha_3|\beta]=\left[\begin{array}{cccc}
    1 & 2 & 1 & 1 \\
    2 & 3 & a+2 & 3 \\
    1 & a & -2 & 0
\end{array}\right]=\left[\begin{array}{cccc}
    1 & 2 & 1 & 1 \\
    0 & -1 & a & 1 \\
    0 & 0 & a^2-2a-3 & a-3
\end{array}\right]$。

$\therefore a=3$。

## 线性表出

### 极大线性无关组

极大线性无关组一般与向量组秩在一起使用。一般解出极大线性无关组与秩，还要用极大线性无关组表示出其余的向量，基本步骤：

- 将向量组拼接为矩阵$A$，对$A$进行初等行变换，化为最简行阶梯形矩阵，确定矩阵秩$r(A)$。
- 在最简行阶梯矩阵中按列找出一个秩为$r(A)$的子矩阵，即在每个台阶上找一列列向量，找$r(A)$列构成一个新矩阵，其就是一个极大线性无关组。
- 将其余向量依次与极大线性无关组进行对比解出表示方法。

\textcolor{orange}{注意：}求向量组的秩可以进行初等变换，包括行变换和列变换。但是求极大线性无关组时最好只使用行变换，因为列变换会改变方程的解。从而解方程组只能做行变换。

### 向量组线性标出

若对于多个向量组成的向量组$B$是否能线性表出向量组$A$（而不是单个向量$\alpha$），把$A$和$B$合并，则若合并后的向量组$C$的秩大于$B$的，那么向量组$B$不能线性表示向量组$A$。

解决方法跟单个向量表出一样，将$B$和$A$合并为增广矩阵，然后进出行变换。

也给出这样的结论，若$B$自身线性相关，则无法线性表出其他矩阵。

**例题：**设向量组$\alpha_1=(1,0,1)^T$、$\alpha_2=(0,1,1)^T$、$\alpha_3=(1,3,5)^T$不能由向量组$\beta_1=(1,1,1)^T$、$\beta_2=(1,2,3)^T$、$\beta_3=(3,4,a)^T$线性表示，求$a$。

解：已知题目，则$(\beta_1,\beta_2,\beta_3)$线性相关。

对其行变换，解得$a=5$。

### 向量线性表示

即要求$\beta$关于$\alpha_i$的线性表出表达式。

基本方法是设$\beta=a\alpha_1+b\alpha_2+\cdots$，然后每行代入求出，不过也可以使用矩阵变换法。

可以同时求多个$\beta$的表示方式，设$\alpha_i$为长度为$h$的列向量，一共有$n$个，组成$A=(\alpha_1,\alpha_2,\cdots,\alpha_n)$，设$\beta_i$为长度为$h$的列向量，一共有$n$个，组成$B=(\beta_1,\beta_2,\cdots,\beta_n)$。

$[A|B]$通过线性变换得到$[E|C]$，则$B=CA$。

**例题：**用$\alpha_1=(1,1,1)^T$、$\alpha_2=(1,2,4)^T$、$\alpha_3=(1,3,9)^T$表示$\beta=(1,1,3)^T$。

解：组成矩阵$\left[\begin{array}{cccc}
    1 & 1 & 1 & 1 \\
    1 & 2 & 3 & 1 \\
    1 & 4 & 9 & 3
\end{array}\right]=\left[\begin{array}{cccc}
    1 & 0 & 0 & 2 \\
    0 & 1 & 0 & -2 \\
    0 & 0 & 1 & 1
\end{array}\right]$，所以$\beta=2\alpha_1-2\alpha_2+\alpha_3$。

## 等价向量组

$r(A)=r(B)=r(A|B)$，所以需要计算三个向量组构成的矩阵的秩就可以了。

**例题：**设向量组$\alpha$：$\alpha_1=[1,0,2]^T$，$\alpha_2=[0,1,1]^T$，$\alpha_3=[2,-1,a+4]^T$，向量组$\beta$：$\beta_1=[1,2,4]^T$，$\beta_2=[1,-1,a+2]^T$，$\beta_3=[3,3,10]^T$。

矩阵$A=\left(\begin{array}{ccc}
    1 & 0 & 2 \\
    0 & 1 & -1 \\
    2 & 1 & a+4
\end{array}\right)$，$B=\left(\begin{array}{ccc}
    1 & 1 & 3 \\
    2 & -1 & 3 \\
    4 & a+2 & 10
\end{array}\right)$。

(1)$AB$是否等价。

(2)向量组$AB$是否等价。

(1)解：化简$A=\left(\begin{array}{ccc}
    1 & 0 & 2 \\
    0 & 1 & -1 \\
    0 & 0 & a+1
\end{array}\right)$，$B=\left(\begin{array}{ccc}
    1 & 3 & 1 \\
    0 & 1 & 1 \\
    0 & 0 & a
\end{array}\right)$

若$a\neq-1$，则$r(A)=3$，且$a\neq0$，则$r(B)=3$，此时$AB$等价。

若$a=-1$，则$r(A)=2$，$r(B)=3$，$AB$不等价。

若$a=0$，则$r(B)=2$，$r(A)=2$，$AB$不等价。

(2)解：因为向量组$\alpha$拼接在一起就是$A$，$\beta$拼接在一起就是$B$，所以$r(\alpha)=r(A)$，$r(\beta)=r(B)$，$r(\alpha|\beta)=r(A|B)$。

将$AB$拼在一起做行变换，得到$(A|B)=\left(\begin{array}{c:c}
    \begin{matrix}
        1 & 0 & 2 \\
        0 & 1 & -1 \\
        0 & 0 & a+1
    \end{matrix}&
    \begin{matrix}
        1 & 1 & 3 \\
        2 & -1 & 3 \\
        0 & a+1 & 1
    \end{matrix}
\end{array}\right)$。

若$a\neq-1\neq0$，则$r(A)=r(B)=r(A|B)$。向量组等价。

若$a=-1$或$a=0$，则$r(A)\neq r(B)$，所以不等价。

## 向量空间

### 基坐标

对于任意向量$\alpha=\xi_ix_i=\eta_iy_i$，$\xi_i$、$\eta_i$为基，$x_i$、$y_i$为向量基$\xi_i$、$\eta_i$下的坐标。

### 过渡矩阵

对于两个基$\eta_i$、$\xi_i$，$\eta_i=\xi_iC$的$C$为$\xi_i$到$\eta_i$的过渡矩阵，该式子为基变换公式。

所以得到$x=Cy$，这个公式为坐标变换公式。

> 源文件：`Math-master\linear-algebra\exercise\4-linear-equations-system\linear-equations-system.tex`

## 基础解系

### 方程求通解

### 通解求通解

题目给出$\xi_i$是$Ax=0$的基础解系，然后判断这几个基础解系的变式是否还能称为基础解系，判断条件就是对这些基础解析进行初等运算（往往是加减），如果最后能凑成0则代表其线性相关，所以不能成为基础解系，否则可以。

如$\xi_1+\xi_2$、$\xi_2+x_3$、$\xi_3+\xi_1$可以成为，因为$(\xi_1+\xi_2)-(\xi_2+x_3)+(\xi_3+\xi_1)=2\xi_1\neq0$，$\xi_1-\xi_2$、$\xi_2-x_3$、$\xi_3-\xi_1$不能成为，因为$(\xi_1-\xi_2)+(\xi_2-x_3)+(\xi_3-\xi_1)=0$。

### 特解求通解

### 通解判断特解

已知特解为方程的一个解，知道通解，所以特解可以由通解线性表出，所以将通解和特解组成增广矩阵进行初等变换（如果是判断多个向量，则可以一起组成），通解矩阵的秩和增广矩阵的秩相同则代表可以线性表出，否则不能。

### 特解判断特解

已知特解，对特解进行初等变换，然后判断这个式子是否还是原方程的特解，可以直接将新式子代入原方程求得结果。

**例题：**已知$\alpha_1$、$\alpha_2$是非齐次线性方程组$Ax=b$的两个不同解，则判断$3\alpha_1-2\alpha_2$是否为原方程的特解。

解：已知$\alpha_1$、$\alpha_2$是非齐次线性方程组$Ax=b$的两个不同解，即$A\alpha_1=b$，$A\alpha_2=b$。

代入$Ax=b$：$A(3\alpha_1-2\alpha_2)=3A\alpha_1-2A\alpha_2=3b-2b=b$，所以成立。

## 反求参数

基本上都是给出方程组有无穷多解：

- 齐次方程组：系数矩阵是降秩的；行列式值为0。
- 非齐次方程组：系数矩阵与增广矩阵秩相同且降秩。

**例题：**已知齐次线性方程组$\left{\begin{array}{l}
    ax_1-3x_2+3x_3=0 \\
    x_1+(a+2)x_2+3x_3=0 \\
    2x_1+x_2-x_3=0
\end{array}\right.$有无穷多解，求参数$a$。

解：使用矩阵比较麻烦，三阶的系数矩阵可以使用行列式。

$\vert A\vert=\left\vert\begin{array}{ccc}
    a & -3 & 3 \\
    1 & a+2 & 3 \\
    2 & 1 & -1 \\
\end{array}\right\vert=\left\vert\begin{array}{ccc}
    a & 0 & 3 \\
    1 & a+5 & 3 \\
    2 & 0 & -1 \\
\end{array}\right\vert=(a+5)(a+6)=0$。

解得$a=-5$或$a=-6$。

## 抽象线性方程

求$Ax=B$的解：

- 求$A$的秩。
- 求$Ax=0$的基础解系。
- 求$Ax=\beta$的一个特解。

### 余子式

**例题：**设$A$为三阶方阵，$A=(a_{ij})_{3\times3}$，且$a_{ij}=A_{ij}$（$i,j=1,2,3$），其中$A_{ij}$为$a_{ij}$的代数余子式，$a_{33}\neq0$，$b=(a_{13},a_{23},a_{33})^T$，求非齐次线性方程组$Ax=b$的解。

解：由于是抽象线性方程，所以必须要充分利用方程和矩阵的性质。题目中给出的主要是代数余子式，由行列式的一行或一列的元素乘上对应的代数余子式可得行列式值的性质：

$b$为第三列元素，乘上对应的代数余子式得行列式值：$b(A_{13},A_{23},A_{33})=a_{13}A_{13}+a_{23}A_{23}=a_{13}^2+a_{23}^2+a_{33}^2\geqslant0$。

又$a_{33}\neq0$，$\therefore b(A_{13},A_{23},A_{33})=\vert A\vert>0$，$r(A)=3$，$Ax=b$解唯一$x=A^{-1}b$。

根据逆矩阵公式$x=A^{-1}b=\dfrac{A^*b}{\vert A\vert}$，且代数余子式乘上非对应元素值都为0。

$=\dfrac{1}{\vert A\vert}\left[\begin{array}{ccc}
    A_{11} & A_{21} & A_{31} \\
    A_{12} & A_{22} & A_{32} \\
    A_{13} & A_{23} & A_{33}
\end{array}\right]\left[\begin{array}{c}
    a_{13} \\
    a_{23} \\
    a_{33}
\end{array}\right]=\dfrac{1}{\vert A\vert}\left[\begin{array}{c}
    0 \\
    0 \\
    \vert A\vert
\end{array}\right]=\left[\begin{array}{c}
    0 \\
    0 \\
    1
\end{array}\right]$。

### 解的方程

**例题：**已知四阶方阵$A=(\alpha_1,\alpha_2,\alpha_3,\alpha_4)$，$\alpha_1,\alpha_2,\alpha_3,\alpha_4$为四维列向量，且$\alpha_2,\alpha_3,\alpha_4$线性无关，若$\alpha_1=2\alpha_2-\alpha_3$，$\beta=\alpha_1+\alpha_2+\alpha_3+\alpha_4$，求$Ax=\beta$的通解。

解：由于$\alpha_2,\alpha_3,\alpha_4$线性无关，$r(A)\geqslant3$，由$\alpha_1=2\alpha_2-\alpha_3$，$r(A)\leqslant3$，所以$r(A)=3$。$s=n-r=4-3=1$，所以解向量为一个。

且$\alpha_1=2\alpha_2-\alpha_3$，整理得$\alpha_1-2\alpha_2+\alpha_3+0\alpha_4=0$，即$[\alpha_1,\alpha_2,\alpha_3,\alpha_4][1,-2,1,0]^T\\=0$，即$[1,-2,1,0]^T$为$Ax=0$的一个通解。

$\beta=\alpha_1+\alpha_2+\alpha_3+\alpha_4$，即$\beta=[\alpha_1,\alpha_2,\alpha_3,\alpha_4][1,1,1,1]^T$，即$[1,1,1,1]^T$为$Ax=\beta$的一个特解。

所以基础解系为$k[1,-2,1,0]^T+[1,1,1,1]$。

**例题：**已知$4\times3$矩阵$A=(\alpha_1,\alpha_2,\alpha_3)$，非齐次线性方程组$Ax=\beta$的通解为$(1,2,-1)^T+k(1,-2,3)^T$，$k$为任意常数，令$B=(\alpha_1,\alpha_2,\alpha_3,\beta+\alpha_3)$，求方程组$By=\alpha_1-\alpha_2$的通解。

解：首先求对应$A$和$B$的秩。由于$A$的通解的自由变量为一个，即$r(A)=3-1=2$。

由于$Ax=\beta$的通解为$(1,2,-1)^T+k(1,-2,3)^T$，所以根据解的结构，前面为$Ax=0$的通解，后面为$Ax=\beta$的一个特解。

即$\alpha_1+2\alpha_2-\alpha_3=\beta$，$\alpha_1-2\alpha_2+3\alpha_3=0$。

然后求$B=(\alpha_1,\alpha_2,\alpha_3,\alpha_1+2\alpha_2)$，通过线性变换可得$B=(\alpha_1,\alpha_2,\alpha_3,0)$，即$r(B)=r(A)=2$。$s=n-r=2$，即$By=\alpha_1-\alpha_2$有两个自由变量。

由于$A$的一个通解为$(1,-2,3)^T$，即$\alpha_1-2\alpha_2+3\alpha_3=0$，$B$的前三行跟$A$一样，所以令最后一行为0，即得到一个通解$(1,-2,3,0)^T$。

然后根据$B=(\alpha_1,\alpha_2,\alpha_3,\alpha_1+2\alpha_2)$，令最后一行不为0，即计算得到另一个通解$(-1,-2,0,1)^T$。

由于$\alpha_1-\alpha_2$很简单就能看出特解为$(1,-1,0,0)^T$。

所以最后通解为$k_1(1,-2,3,0)^T+k_2(-1,-2,0,1)^T+(1,-1,0,0)^T$（$k_1k_2$为任意常数）。

## 公共解

### 联立系数矩阵

如果给出系数矩阵，则即联立两个系数矩阵即得到公共解。

### 基础解系参数计算

如果只给出了基础解系，则令他们相等，并求出参数。

## 同解

> 源文件：`Math-master\linear-algebra\exercise\5-similar\similar.tex`

特征值往往与前面的内容进行混合考察。

## 特征值与特征向量

首先根据$\vert\lambda E-A\vert=0$求出$\lambda$，然后把$\lambda$逐个带入$(\lambda E-A)x=0$，根据齐次方程求解方法进行初等变换求出基础解系。这个基础解系就是当前特征值的特征向量。

### 代数余子式

**例题：**已知$A$是3阶方阵，特征值为1，2，3，求$\vert A\vert$的元素$a_{11},a_{22},a_{33}$的代数余子式$A_{11},A_{22},A_{33}$的和$\sum\limits_{i=1}^3A_{ii}$。

解：首先代数余子式的和$A_{11},A_{22},A_{33}$一般在行列式展开定理中使用，但是这里给出的不是一行或一列的代数余子式，而是主对角线上的代数余子式，这就无法使用代数余子式来表达行列式的值了。

而另一个提到代数余子式的地方就是伴随矩阵$A^*$，所求的正好是伴随矩阵的迹$tr(A^*)=A_{11}+A_{22}+A_{33}$。

又根据特征值性质，特征值的和为矩阵的迹，特征值的积为矩阵行列式的值，所以$tr(A^*)=A_{11}+A_{22}+A_{33}=\lambda_1^*+\lambda_2^*+\lambda_3^*$

$=\sum\limits_{i=1}^3\dfrac{\vert A\vert}{\lambda_i}=\sum\limits_{i=1}^3\dfrac{\lambda_1\lambda_2\lambda_3}{\lambda_i}=\lambda_2\lambda_3+\lambda_1\lambda_3+\lambda_1\lambda_2=2+3+6=11$。

### 特征值

#### 对应特征向量

通过相关式子将逆矩阵转换为原矩阵。同一个向量的逆矩阵的特征值是原矩阵的特征值的倒数。

**例题：**已知$\overrightarrow{\alpha}=(a,1,1)^T$是矩阵$A=\left[\begin{array}{ccc}
    -1 & 2 & 2 \\
    2 & a & -2 \\
    2 & -2 & -1
\end{array}\right]$的逆矩阵的特征向量，则求$\overrightarrow{\alpha}$在矩阵$A$中对应的特征值。

解：由于$\overrightarrow{\alpha}$是$A^{-1}$的特征向量，所以令此时的特征值为$\lambda_0$，则定义$\lambda_0\overrightarrow{\alpha}=A^{-1}\overrightarrow{\alpha}$，$\lambda_0A\overrightarrow{\alpha}=\overrightarrow{\alpha}$。

即$\lambda_0\left[\begin{array}{ccc}
    -1 & 2 & 2 \\
    2 & a & -2 \\
    2 & -2 & -1
\end{array}\right]\left[\begin{array}{c}
    a \\
    1 \\
    1 \\
\end{array}\right]=\left[\begin{array}{c}
    a \\
    1 \\
    1 \\
\end{array}\right]$，即$\lambda_0\left[\begin{array}{ccc}
    -a & 2 & 2 \\
    2a & a & -2 \\
    2a & -2 & -1
\end{array}\right]=\left[\begin{array}{c}
    a \\
    1 \\
    1 \\
\end{array}\right]$。

即根据矩阵代表的是方程组，得到$\lambda_0(4-a)=a$，$\lambda_0(3a-2)=1$，$\lambda_0(2a-3)=1$。

又$\lambda_0\neq0$，$3a-2=2a-3$，$a=-1$，则$\lambda_0=-\dfrac{1}{5}$。

所以矩阵$A$对应的特征值为$-5$。

#### 矩阵关系式

**例题：**已知$A$为3阶矩阵，$A^2+A-2E=0$，$\vert A\vert=-2$，求其特征值。

解：需要求$A$特征值，但是$A$未知，特征向量也未知，如何求？

首先要求特征值，就要首先设出特征方程：$A\xi=\lambda\xi$，$\xi\neq0$。

又$A^2+A-2E=0$，所以代入方程：$(A^2+A-2E)\xi=(\lambda^2+\lambda-2)\xi=0$。

$\because\xi\neq0$，$\lambda^2+\lambda-2=0$，解得$\lambda=-2$或$\lambda=1$。

但是不知道这个特征值各是几重，只知道存在这两种特征值。

又$\vert A\vert=\lambda_1\lambda_2\lambda_3=-2$，所以$\lambda_1=-2$，$\lambda_2=\lambda_3=1$。

### 特征向量

#### 实对称矩阵

使用实对称矩阵性质，给出其他特征向量和特征值，即实对称矩阵的不同特征值的特征向量相互正交（$B^TA=0$）。

**例题：**已知$A$为三阶实对称矩阵，特征值为$1,3，-2$，其中$\alpha_1=(1,2,-2)^T$，$\alpha_2=(4,-1,a)^T$分别属于特征值$\lambda=1$，$\lambda=3$的特征向量。求$A$属于特征值$\lambda=-2$的特征向量。

解：令$A$属于特征值$\lambda=-2$的特征向量为$(x_1,x_2,x_3)^T$。

根据实对称矩阵的正交性质。

$\alpha_1^T\alpha_2=4-2-2a=0$，$\alpha_2^T\alpha_3=4x_1-x_2+ax_3=0$，$\alpha_3^T\alpha_1=x_1+2x_2-2x_3=0$。

$a=1$，$4x_1-x_2+x_3=0$，$x_1+2x_2-2x_3=0$，解得基础解系$(0,1,1)^T$,$\alpha_3=(0,k,k)^T$（$k\neq0$）。

#### 可逆矩阵关系

使用可逆矩阵相似对角化的性质。若$A\sim B$，则$P^{-1}AP=B$。$B$为纯量阵。且$B$的迹为$A$的特征值。$P$为特征向量。

**例题：**已知$P^{-1}AP=\left[\begin{array}{ccc}
    1 \\
     & 1 \\
     & & -1
\end{array}\right]$，$P=(\alpha_1,\alpha_2,\alpha_3)$可逆，求$A$关于特征值$\lambda=1$的特征向量。

解：根据$P^{-1}AP=\Lambda$，所以$P$为特征向量，$1,1,-1$为特征值。

所以$A$关于$\lambda=1$的特征向量为$\alpha_1$或$\alpha_2$。而某一特征值的全部特征向量构成特征向量子空间，所以$\lambda=1$的特征向量为$k_1\alpha_1+k_2\alpha_2$。

#### 抽象型

题目只会给对应的式子，来求对应的特征向量。需要记住特征值的关系式然后与给出的式子上靠拢，不会很复杂。

**例题：**已知$A$为三阶矩阵，且矩阵$A$各行元素之和均为5，则求$A$必然存在的特征向量。

解：由于是抽象型，所以没有实际的数据，就不能求出固定的特征值，$\lambda\xi=A\xi$。

又矩阵$A$各行元素之和均为5，所以转换为方程组：

$\left{\begin{array}{l}
    A_{11}+A_{12}+A_{13}=5 \\
    A_{21}+A_{22}+A_{23}=5 \\
    A_{31}+A_{32}+A_{33}=5
\end{array}\right.$，转为矩阵：$\left[\begin{array}{ccc}
    A_{11} & A_{12} & A_{13} \\
    A_{21} & A_{22} & A_{23} \\
    A_{31} & A_{32} & A_{33}
\end{array}\right]\left[\begin{array}{c}
    1 \\
    1 \\
    1 \\
\end{array}\right]=5\left[\begin{array}{c}
    1 \\
    1 \\
    1 \\
\end{array}\right]$。

即$\xi=(1,1,1)^T$。

### 矩阵

即根据$A=P\Lambda P^{-1}$的特征向量矩阵和特征值矩阵来反求矩阵。

### 行列式值

一般会给出特征值，求$A$的行列式值。

#### 特征方程

题目要求$\vert f(A)-E\vert$的形式，即求$f(A)$的特征值。

**例题：**设$A$为三阶矩阵，已知$-3E+A$不可逆，$\vert2E+A\vert=0$，$(E-A)x=0$有非零解，求$\vert A^*-E\vert$。

解：前三个条件都是为了指明$\vert-3E+A\vert=\vert3E-A\vert=0$，$\vert-2E-A\vert=0$，$\vert E-A\vert=0$，即得到$A$的三个特征值$\lambda_1=3$、$\lambda_2=-2$、$\lambda_3=1$。

求$\vert A^*-E\vert$即求$A^*$的特征值，然后再乘起来，即得到行列式的值。

又$A^{-1}=\dfrac{A^*}{\vert A\vert}$，所以$A^*=\dfrac{\vert A\vert}{A}$。

$\vert A\vert$等于特征值的乘积$-6$，对应的特征值即为$\mu_1=\dfrac{-6}{3}=-2$，$\mu_2=\dfrac{-6}{-2}=3$，$\mu_3=\dfrac{-6}{1}=-6$。

对应$A^*-E$的特征值为$-3$，$2$，$-6$，所以最后的行列式值为$42$。

#### 矩阵函数

题目要求$\vert f(A)\vert$的形式，即求$f(A)$的特征值，然后求其乘积就是矩阵方程的行列式值。

## 相似理论

$P^{-1}AP=\Lambda$，$P$为特征向量组，$\Lambda$为特征值矩阵。

### 判断相似对角化

可以使用相似对角化的四个条件，但是最基本的使用还是$A$有$n$个无关的特征向量$\xi$。

判断以下条件即可相似对角化：

- 实对称矩阵，即所有元素关于主对角线对称。
- 特征值都是实单根，即$n$个不同特征值，不存在重根。
- 特征值存在$t$重根，相同特征值对应$t$个线性无关的特征向量。（如果小于$n$则不相似）

一般都是第三种情况，判断存在重根后要使用$[\lambda E-A]$，然后计算$r(E-A)$，然后$s$自由变量值即无关特征向量值$=n-r$，如果$s=t$则可以相似对角化，如果$s<t$则不可以。

### 反求参数

常用方法：

- 若$A\sim B$，则$\vert A\vert=\vert B\vert$，$r(A)=r(B)$，$tr(A)=tr(B)$，$\lambda_A=\lambda_B$，通过等式计算参数。
- 若$\xi$是$A$属于特征值$\lambda$的特征向量，则有$A\xi=\lambda\xi$，建立若干等式或方程组来计算参数。
- 若$\lambda$是$A$的特征值，则与$\vert\lambda E-A\vert=0$，通过该等式计算参数。

#### 两个矩阵对比

两个矩阵相似的前提是可以相似对角化，如果存在$n$重根而没有$n$个线性无关的特征向量则必然不相似。

**例题：**已知$A=\left(\begin{array}{ccc}
    2 & 0 & 0 \\
    0 & 0 & 1 \\
    0 & 1 & x
\end{array}\right)$，$B=\left(\begin{array}{ccc}
    2 \\
     & y \\
     & & -1
\end{array}\right)$，且$A\sim B$，求参数。

首先可以利用迹相等，则$2+0+x=2+y-1$，行列式值相等，则$-2=-2y$，解得$x=0$，$y=1$。

#### 单矩阵

- 利用$\vert\lambda E-A\vert=0$求出特征值。判断得到$n$阶矩阵有$m$个不同特征值。（$m\leqslant n$）
- 利用$[\lambda E-A]$计算秩。利用$s=n-r$（自由变量的个数=未知数个数-矩阵秩）公式反解出秩$r$，并以此解出未知数。

**例题：**已知矩阵$A=\left[\begin{array}{ccc}
    3 & 1 & 2 \\
    0 & 2 & a \\
    0 & 0 & 3
\end{array}\right]$和对角矩阵相似，求$a$。

解：由于$A$是对角矩阵，所以特征值为其迹$\lambda=(3,2,3)$。特征值有二重根。

已知$A\sim\Lambda$，$\lambda=3$有两个线性无关的特征向量。即$(3E-A)x=0$有两个线性无关的解（自由变量）。即$r(3E-A)=1$。

$3E-A=\left[\begin{array}{ccc}
    0 & -1 & -2 \\
    0 & 1 & -a \\
    0 & 0 & 0
\end{array}\right]=\left[\begin{array}{ccc}
    0 & -1 & -2 \\
    0 & 0 & -a-2 \\
    0 & 0 & 0
\end{array}\right]$，$\therefore a=-2$。

#### 抽象型

首先要计算其特征值，再根据特征值反代特征方程，根据向量的构成判定秩的大小。

**例题：**已知$A=\left(\begin{array}{ccc}
    0 & 0 & 1 \\
    x & 1 & y \\
    1 & 0 & 0
\end{array}\right)$相似于对角矩阵，求$xy$关系式。

解：已知相似，即$P^{-1}AP=\Lambda$，则需要求$A$的特征值和特征向量。

根据特征关系式$\vert E\lambda-A\vert=0$，即$\left\vert\begin{array}{ccc}
    \lambda & 0 & -1 \\
    -x & \lambda-1 & -y \\
    -1 & 0 & \lambda
\end{array}\right\vert=(\lambda-1)(\lambda^2-1)=(\lambda-1)^2(\lambda+1)=0$，即有特征值$\lambda_1=\lambda_2=1$，$\lambda_3=1$。

此时有二重特征值，所以应该有两个线性无关的特征向量，即对于$(E-A)x=0$有两个线性无关的解向量，所以该矩阵的秩为$3-2=1$。

$E-A=\left(\begin{array}{ccc}
    1 & 0 & -1 \\
    -x & 1 & -y \\
    -1 & 0 & 1
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 0 & -1 \\
    0 & 0 & -x-y \\
    0 & 0 & 0
\end{array}\right)$。

所以当$r(E-A)=1$时$x+y=0$。

### 相似矩阵

#### 具体型

$\vert \lambda E-A\vert=0$或$(\lambda E-A)x=0$。

#### 抽象型

定义$A\alpha=\lambda\alpha$。

**例题：**设$A$是三阶矩阵，$\alpha_1,\alpha_2,\alpha_3$是三维线性无关的列向量，且$A\alpha_1=\alpha_2+\alpha_3$，$A\alpha_2=\alpha_1+\alpha_3$，$A\alpha_3=\alpha_1+\alpha_2$，求$A$相似的矩阵。

解：$A\sim\Lambda$，则$P^{-1}AP=\Lambda$。

$A(\alpha_1,\alpha_2,\alpha_3)=(\alpha_2+\alpha_3,\alpha_1+\alpha_3,\alpha_1+\alpha_2)=(\alpha_1,\alpha_2,\alpha_3)\left[\begin{array}{ccc}
    0 & 1 & 1 \\
    1 & 0 & 1 \\
    1 & 1 & 0
\end{array}\right]$。

记$P=(\alpha_1,\alpha_2,\alpha_3)$，$B=\left[\begin{array}{ccc}
    0 & 1 & 1 \\
    1 & 0 & 1 \\
    1 & 1 & 0
\end{array}\right]$。

又$\alpha_1,\alpha_2,\alpha_3$是三维线性无关的列向量，$\therefore\vert\alpha_1,\alpha_2,\alpha_3\vert\neq0$，所以$P$可逆。

$\therefore AP=PB$，$P^{-1}AP=B$，$A\sim B$。

### 特殊矩阵

#### 实对称矩阵

根据实对称矩阵不同特征值的特征向量必然相互正交的性质求解。

一般会给出特征值（全部）和对应的特征向量（部分）。

$Q^{-1}AQ=P$。其中$Q$为特征向量矩阵，一般都是正交的，而$P$为对应的特征值矩阵。

首先要利用不同特征值的特征向量正交的性质，把所有的特征向量都求出来。

然后矩阵$Q$就是所有特征向量的拼合。如果要求原矩阵$A$，则利用$A\xi=\lambda\xi$，推出$AQ=PQ$，从而$A=PQQ^{-1}$。

**例题：**已知$A$是三阶实对称矩阵，若正交矩阵$Q$使得$Q^{-1}AQ=\left[\begin{array}{ccc}
    3 & 0 & 0 \\
    0 & 3 & 0 \\
    0 & 0 & 6
\end{array}\right]$，如果$\alpha_1=(1,0,-1)^T$和$\alpha_2=(0,1,1)^T$是矩阵$A$属于特征值$\lambda=3$的特征向量，求$Q$。

解：首先由正交矩阵就可以知道各特征值正交。令$\alpha_3=(x_1,x_2,x_3)^T$。对应的$\lambda_3=6$。

$\alpha_3^T\alpha_1=x_1-x_3=0$，$\alpha_3^T\alpha_2=x_2+x_3=0$，求$\lambda_3$的特征值，则不如令$x_3=1$，则解得$\alpha_3=(1,-1,1)^T$。

这样$Q=\left[\begin{array}{ccc}
    1 & 0 & 1 \\
    0 & 1 & -1 \\
    -1 & 1 & 1
\end{array}\right]$，还需要将$Q$正交单位化。可知$\alpha_3$根据正交规律求出来，一定是正交的，而$\alpha_1^T\alpha_2=-1\neq0$所以需要正交。

令$\beta_1=\alpha_1=(1,0,-1)^T$，$\beta_2=\alpha_2-\dfrac{<\alpha_2,\beta_1>}{<\beta_1,\beta_1>}\beta_1=(0,1,1)^T+\dfrac{1}{2}(1,0,-1)^T=(\dfrac{1}{2},1,\dfrac{1}{2})^T$。

最后对整个$Q$进行单位化：$\gamma_1=\dfrac{1}{\sqrt{2}}(1,0,-1)^T$，$\gamma_2=\dfrac{1}{\sqrt{6}}(1,2,1)^T$，$\gamma_3=\dfrac{1}{\sqrt{3}}(1,-1,1)^T$。

#### 爪型矩阵

即类似于爪形行列式，且列数较大，不可能直接计算，所以就需要把常数项提出来。

**例题：**设$n$（$n\geqslant2$）阶矩阵$A=\left[\begin{array}{ccccc}
    a & 1 & 1 & \cdots & 1 \\
    1 & a & 1 & \cdots & 1 \\
    1 & 1 & a & \cdots & 1 \\
    \vdots & \vdots & \vdots &  & \vdots \\
    1 & 1 & 1 & \cdots & a
\end{array}\right]$。求可逆矩阵$P$与对角矩阵$\Lambda$，使得$P^{-1}AP=\Lambda$，并求$r(A^*)$。

解：矩阵$A$是个爪形，直接使用$\vert\lambda E-A\vert=0$计算特征值非常复杂，所以对其化简：

$A=\left[\begin{array}{cccc}
    a-1 \\
    & a-1 \\
    & & \cdots \\
    & & & a-1
\end{array}\right]+\left[\begin{array}{cccc}
    1 & 1 & \cdots & 1 \\
    1 & 1 & \cdots & 1 \\
    \vdots & \vdots & & \vdots \\
    1 & 1 & \cdots & 1 \\
\end{array}\right]=(a-1)E+B$。

$\vert\lambda E-B\vert=\left\vert\begin{array}{cccc}
    \lambda-1 & -1 & \cdots & -1 \\
    -1 & \lambda-1 & \cdots & -1 \\
    \vdots & \vdots & & \vdots \\
    -1 & -1 & \cdots & \lambda-1
\end{array}\right\vert=\left\vert\begin{array}{cccc}
    \lambda-n & \lambda-n & \cdots & \lambda-n \\
    -1 & \lambda-1 & \cdots & -1 \\
    \vdots & \vdots & & \vdots \\
    -1 & -1 & \cdots & \lambda-1
\end{array}\right\vert=\left\vert\begin{array}{cccc}
    \lambda-n & 0 & \cdots & 0 \\
    -1 & \lambda & \cdots & 0 \\
    \vdots & \vdots & & \vdots \\
    -1 & 0 & \cdots & \lambda
\end{array}\right\vert=0$，所以$\lambda_1=n$，$\lambda_2=\cdots=\lambda_n=0$。

从而$A$的特征值为$n+a-1$、$a-1$、$\cdots$、$a-1$。

所以根据特征值$(nE-B)x=0$，$x_1=(1,1,\cdots,1)^T$，$(0E-B)x=0$，$x_2=(1,-1,0,\cdots,0)^T$、$x_3=(1,0,-1,\cdots,0)^T$、$\cdots$、$x_n=(1,0,0,\cdots,-1)^T$。

根据特征值和特征向量的性质，$x_i$也是$A$的特征向量。

令$P=(x_1,x_2,\cdots,x_n)$，则$P^{-1}AP=diag(n+(a-1),a-1,\cdots,a-1)$。

因为$A\sim\Lambda$，所以$\vert A\vert=\vert\Lambda\vert=(n+a-1)(a-1)^n-1$，所以：

$r(A)=\left{\begin{array}{ll}
    n, & a\neq1-n,a\neq1 \\
    n-1, & a=1-n \\
    1, & a=1
\end{array}\right.$，所以$r(A^*)=\left{\begin{array}{ll}
    n, & a\neq1-n,a\neq1 \\
    1, & a=1-n \\
    0, & a=1
\end{array}\right.$。

### 矩阵关系式

若有可逆矩阵$P$，使得$P^{-1}AP=\Lambda$，则：

$P$即是$A$特征向量的拼合。

- $A=P\Lambda P^{-1}$。
- $A^k=P\Lambda^kP^{-1}$。
- $f(A)=Pf(\Lambda)P^{-1}$。

**例题：**已知$A=\left(\begin{array}{ccc}
    2 & x & 1 \\
    0 & 3 & 0 \\
    3 & -6 & 0
\end{array}\right)$相似于对角矩阵，求$A^{100}$。

解：首先$A\sim\Lambda$，所以$A$能相似对角化。

$\vert\lambda E-A\vert=\left|\begin{array}{ccc}
    \lambda-2 & -x & -1 \\
    0 & \lambda-3 & 0 \\
    -3 & 6 & \lambda
\end{array}\right|=(\lambda-3)^2(\lambda+1)=0$。$\lambda_1=\lambda_2=3$，$\lambda_3=-1$。

所以对于$\lambda_1=\lambda_2=3$时，需要$s=2$，从而$r(A)=1$，对应成比例。

代入3：$(3E-A)x=0$，$\left(\begin{array}{ccc}
    1 & -x & -1 \\
    0 & 0 & 0 \\
    -3 & 6 & 3
\end{array}\right)=0$，所以$\dfrac{-1}{3}=\dfrac{-x}{6}$，$x=2$。

解得$\xi_1=(1,0,1)^T$，$\xi_2=(2,1,0)^T$，$\xi_3=(1,0,-3)^T$。

令$P=(\xi_1,\xi_2,\xi_3)$，所以$A=P\Lambda P^{-1}$，$A^{100}=P\Lambda^{100}P^{-1}$。

> 源文件：`Math-master\linear-algebra\exercise\6-quadratic-form\quadratic-form.tex`

## 二次型

即最基本的将二次型式子变为矩阵形式。

### 配方法

### 矩阵乘法

由于二次型是$X^TAX$的形式，所以最后的左右两边都存在所有的$x_i$，所以可以依次把$x_i$缺的项进行补齐$x_n$与其他所有$x_i$乘积的和的形式。

**例题：**将二次型$f(x_1,x_2,x_3)=2x_1^2+2x_2^2+2x_3^2-2x_1x_2-2x_2x_3+2x_1x_3$化为矩阵。

解：$f(x_1,x_2,x_3)=2x_1^2+2x_2^2+2x_3^2-2x_1x_2-2x_2x_3+2x_1x_3=2x_1^2-2x_1x_2+2x_1x_3+2x_2^2-2x_2x_3+2x_3^2=2x_1^2-x_1x_2+x_1x_3+2x_2^2-x_1x_2-x_2x_3+2x_3^2+x_1x_3-x_2x_3=x_1(2x_1-x_2+x_3)+x_2(-x_1+2x_2-x_3)+x_3(x_1-x_2+2x_3)$

$=\left[x_1,x_2,x_3\right]\left[\begin{array}{c}
    2x_1-x_2+x_3 \\
    -x_1+2x_2-x_3 \\\
    x_1-x_2+2x_3
\end{array}\right]=[x_1,x_2,x_3]\left[\begin{array}{ccc}
    2 & -1 & 1\\
    -1 & 2 & -1\\
    1 & -1 & 2
\end{array}\right]\left[\begin{array}{c}
    x_1 \\
    x_2 \\
    x_3
\end{array}\right]$。

即$A=\left[\begin{array}{ccc}
    2 & -1 & 1\\
    -1 & 2 & -1\\
    1 & -1 & 2
\end{array}\right]$。

## 标准形

即将二次型式子变为平方形式，再变量更换，变成矩阵形式。

### 初等变换法

$f(x)=X^TAX$，线性变换$X=CY$，$C^TAC=\Lambda$，又$C$可逆，$\therefore C=P_1P_2\cdots P_s$，$EP_1P_2\cdots P_s=C$，$\therefore(P_1P_2\cdots P_s)^TAP_1P_2\cdots P_3=\Lambda$，

- 对$A,E$做同样的初等列变换。
- 对$A$做相应的初等行变换。（交换$i,j$列就要交换$i,j$行）。一套行列变换后$\Lambda$为对称矩阵。
- $A$化成对角矩阵时，$E$化成的就是$C$。

$\left(\begin{array}{c}
    A \\
    E
\end{array}\right)\rightarrow\left(\begin{array}{c}
    \Lambda \\
    C
\end{array}\right)$，对整个列变换，只对$A$行变换。

$\left(\begin{array}{c}
    A \\
    E
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 1 & 1 \\
    1 & 2 & 2 \\
    1 & 2 & 1 \\
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    1 & 1 & 2 \\
    1 & 1 & 1 \\
    1 & -1 & 0 \\
    0 & 0 & 0 \\
    0 & 0 & 1
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    0 & 1 & 1 \\
    1 & 1 & 1 \\
    1 & -1 & 0 \\
    0 & 0 & 0 \\
    0 & 0 & 1
\end{array}\right)=\\\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 1 \\
    1 & 1 & 0 \\
    1 & -1 & -1 \\
    0 & 0 & 0 \\
    0 & 0 & 1
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 1 \\
    0 & 1 & 0 \\
    1 & -1 & -1 \\
    0 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 1 & -1 \\
    1 & -1 & 0 \\
    0 & 1 & -1 \\
    0 & 0 & 1
\end{array}\right)=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & -1 \\
    1 & -1 & 0 \\
    0 & 1 & -1 \\
    0 & 0 & 1
\end{array}\right)$

$\therefore\Lambda=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & -1
\end{array}\right)$，$C=\left(\begin{array}{ccc}
    1 & -1 & 0 \\
    0 & 1 & -1 \\
    0 & 0 & 1
\end{array}\right)$

### 可逆线性变换法

即配方法，求可逆线性变换。

- 如果二次型有平方项，则首先从$x_1$开始往后不断配方，让最后的式子全部以平方加和的形式，从而不会有混合项。
- 如果二次型没有平方项，则首先令$x_1=y_1+y_2$，$x_2=y_1-y_2$，$x_i=y_i$等然后带入$f(x)$强行出现平方项，然后配方，成功后再用$z_i$替换。
- 如果总的完全平方项数小于变量个数，则令多余的$x_i$为$y_i$，系数为0。

#### 平方项

即依次对存在$x_i$的式子进行整合配方。从$x_1$开始，后面含$x_1$的都提到一起配方，然后依次按这个方法进行配方。

**例题：**将$f(x_1,x_2,x_3)=x_1^2+2x_1x_2+2x_1x_3-x_2^2-2x_2x_3-x_3^2$化为标准形并求出作的可逆线性变换。

解：首先对$x_1$进行配方，因为有$x_1$因子的式子有$x_1^2+2x_1x_2+2x_1x_3$。

所以将$x_1,x_2,x_3$全部配在一起：$(x_1+x_2+x_3)^2=x_1^2+x_2^2+x_3^2+2x_1x_2+2x_1x_3+2x_2x_3$。

所以$f(x)=(x_1+x_2+x_3)^2-2x_2^2-4x_2x_3-2x_3^2$，然后继续配$x_2$。

因为还有$-2x_2^2-4x_2x_3$，所以配成$-2(x_2+x_3)^2$，正好全部配完了。

$\therefore f(x)=(x_1+x_2+x_3)^2-2(x_2+x_3)^2$。

令$y_1=x_1+x_2+x_3$，$y_2=x_2+x_3$，补$y_3=x_3$，$\therefore f=y_1^2-2y_2^2$。

$(y_1,y_2,y_3)^T=\left(\begin{array}{ccc}
    1 & 1 & 1 \\
    0 & 1 & 1 \\
    0 & 0 & 1
\end{array}\right)(x_1,x_2,x_3)^T$，此时是$y=Dx$，但是我们要求的是$x=Cy$，所以$C=D^{-1}$，所以$D^{-1}$才是作出的可逆线性变换。

所以得到的线性变换为$\left(\begin{array}{ccc}
    1 & -1 & 0 \\
    0 & 1 & -1 \\
    0 & 0 & 1
\end{array}\right)$。

这样方法还要重新求逆，比较麻烦。实际上我们要求的是$x=Cy$，即用$y$来表示$x$，从而直接将$y$来表示$x$就可以了。

首先$y_3=x_3$，所以$x_2=y_2-x_3=y_2-y_3$，$x_1=y_1-x_2-x_3=y_1-y_2+y_3-y_3=y_1-y_2$，综上$x_1=y_1-y_2$，$x_2=y_2-y_3$，$x_3=y_3$，也得到同样结果。

#### 无平方项

**例题：**将二次型$f(x_1,x_2,x_3)=x_1x_2+x_1x_3-x_2x_3$化为规范形，并求所用的可逆线性变换。

解：因为二次型中没有平方项式子，而如果进行配方一定会出现平方，就会产生冲突，所以希望把$x$代换称有平方的式子。

令$x_1=y_1+y_2$，$x_2=y_1-y_2$，$x_3=y_3$，代入二次型中。

$f=y_1^2-y_2^2+y_1y_3+y_2y_3-y_1y_3-+y_2y_3=y_1^2-y_2^2+2y_2y_3=y_1^2-y_2^2+2y_2y_3$。

此时由没有平方项就变成了有平方项，所以就能进行配方。

$=y_1^2-(y_2-y_3)^2+y_3^2$，继续之前的步骤，进行换元：

令$z_1=y_1$，$z_2=y_2-y_3$，$z_3=y_3$，$f=z_1^2-z_2^2+z_3^2$得到标准形。

对于$x$与$y$：$(x_1,x_2,x_3)^T=\left(\begin{array}{ccc}
    1 & 1 & 0 \\
    1 & -1 & 0 \\
    0 & 0 & 1
\end{array}\right)(y_1,y_2,y_3)^T$。$y$作为过渡变量。

将$y$转换为$z$：$(z_1,z_2,z_3)^T=\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & -1 \\
    0 & 0 & 1
\end{array}\right)(y_1,y_2,y_3)^T$，我们需要$x=Cz$。

$(x_1,x_2,x_3)^T=\left(\begin{array}{ccc}
    1 & 1 & 0 \\
    1 & -1 & 0 \\
    0 & 0 & 1
\end{array}\right)\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & -1 \\
    0 & 0 & 1
\end{array}\right)^{-1}(z_1,z_2,z_3)^T$，从而得到$C=\left(\begin{array}{ccc}
    1 & 1 & 1 \\
    1 & -1 & -1 \\
    0 & 0 & 1
\end{array}\right)$。

### 正交变换法

即求正交变换。

**例题：**将二次型$f(x_1,x_2,x_3)=2x_1^2+5x_2^2+5x_3^2+4x_1x_2-4x_1x_3-8x_2x_3$使用正交变换法化为标准形，并求所作的正交变换。

已知将二次型通过矩阵表示：$=(x_1,x_2,x_3)\left(\begin{array}{ccc}
    2 & 2 & -2 \\
    2 & 5 & -4 \\
    -2 & -4 & 5
\end{array}\right)(x_1,x_2,x_3)^T$。

这个矩阵跟第五章相似的实对称矩阵相似对角化的例题的矩阵一样。

所以直接结果：$\lambda_1=\lambda_2=1$，$\lambda_3=10$，$\eta_1'=\dfrac{\sqrt{5}}{5}(-2,1,0)^T$，$\eta_2'=\dfrac{\sqrt{5}}{15}(2,4,5)^T$，$\eta_3'=\dfrac{1}{3}(1,2,-2)^T$。

第五步：$f(x)=g(y)=y^T\Lambda y=(y_1,y_2,y_3)\left(\begin{array}{ccc}
    1 \\
     & 1 \\
     & & 10
\end{array}\right)(y_1,y_2,y_3)^T=y_1^2+y_2^2+10y_3^2$

## 规范形

由于只有少部分二次型能转换为规范形，所以基本上都是选择题考察。

而且因为规范形的系数必然是0或1或-1，所以不需要求，直接使用惯性定理即可求出。

### 惯性定理

多用于规范形的判断。

**例题：**二次型$f(x_1,x_2,x_3)=x_1^2+4x_2^2+4x_3^2-4x_1x_2+4x_1x_3-8x_2x_3$的规范形为()。

$A.f=z_1^2 B.f=z_1^2-z_2^2 C.f=z_1^2+z_2^2+z_3^2 D.f=z_1^2+z_2^2-z_3^2$

解：

已知$f$的二次型矩阵表示$A=\left[\begin{array}{ccc}
    1 & -1 & 2 \\
    -2 & 4 & -4 \\
    2 & -4 & 4
\end{array}\right]$，根据特征方程$\vert\lambda E-A\vert=\lambda^2(\lambda-9)=0$，$\lambda_1=9$，$\lambda_2=\lambda_3=0$，所以根据特征值符号，正惯性系数$p=1$，负惯性系数$q=0$，所以选择$A$。

## 合同

### 合同判断

合同基于二次型，所以只有对称矩阵才能讨论是否合同。

二次型的合同只有两种判断方式：

- 秩相同，正（负）惯性系数相同。
- 正负惯性系数都相同。

**例题：**设$A=\left[\begin{array}{ccc}
    1 & 2 & 0 \\
    2 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right]$，与$A$合同的是()。

$A.\left[\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right]$\;$B.\left[\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & -1
\end{array}\right]$\;$C.\left[\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & -1 & 0 \\
    0 & 0 & -1
\end{array}\right]$\;$D.\left[\begin{array}{ccc}
    -1 & 0 & 0 \\
    0 & -1 & 0 \\
    0 & 0 & -1
\end{array}\right]$ 

解：从四个选项，由于是常量矩阵，所以由对角线元素的正负号可以得出这四个的惯性系数分别为$(3,0)$、$(2,1)$、$(1,2)$、$(0,3)$（前面为正惯性系数，后面为负惯性系数）。

且每个选项的秩都是3。

#### 配方法

即将二次型配方为标准型，然后求该矩阵的秩和惯性系数。

解：经过配方$f=(x_1+2x_2)^2-3x_2^2+x_3^2$，由于有三个平方项，所以矩阵秩为3，正惯性系数为2，与$B$相同。

#### 特征值法

即根据特征方程进行正交变换得到正负惯性系数。

解：求$A$的特征值，得到$\lambda_1=1$、$\lambda_2=3$、$\lambda_3=-1$，所以正交变换后标准形为$y_1^2+3y_2^2-y_3^2$，惯性系数与$B$相同。

### 可逆矩阵

已知$A\simeq\Lambda$，则$C^TAC=\Lambda$。即$f=x^TAx=y^T\Lambda y$，得到$x=Cy$。

**例题：**已知$A=\left[\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & -4 & 0 \\
    0 & 0 & \dfrac{1}{9}
\end{array}\right]$合同于$\Lambda=\left[\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & -1
\end{array}\right]$，求$C^TAC=\Lambda$中的$C$。

解：已知$A$，则可得二次型$f=x^TAx=[x_1,x_2,x_3]A[x_1,x_2,x_3]^T=x_1^2-4x_2^2+\dfrac{1}{9}x_3^2$，规范化让这个二次型与$\Lambda$转换的二次型相等，由于正负惯性系数相同，平方必然是正数，所以符号对齐，令$x_1^2=y_1^2$、$4x_2^2=y_3^2$、$\dfrac{1}{9}x_3^2=y_2^2$。

解得$x_1=y_1$，$x_2=\dfrac{1}{2}y_3$，$x_3=3y_2$，即$\left[\begin{array}{c}
    x_1 \\
    x_2 \\
    x_3
\end{array}\right]=\left[\begin{array}{ccc}
    1 \\
    & & \dfrac{1}{2} \\
    & 3
\end{array}\right]\left[\begin{array}{c}
    y_1 \\
    y_2 \\
    y_3
\end{array}\right]$。

所以$x=Cy$，解得$C=\left[\begin{array}{ccc}
    1 \\
    & & \dfrac{1}{2} \\
    & 3
\end{array}\right]$，此时$f=x^TAx=y^TC^TACy=y^T\Lambda y$。

## 正定二次型

### 具体型

- 顺序主子式全部大于0。
- 特征值全部大于0。
- 配方化为全平方和的标准型，正惯性指数$p=n$（未知数个数）。
- 矩阵乘法配方为完全平方和，内积$D^TD$不等于0。

### 抽象型

## 二次型最值

若$A$的特征值大小排序$\lambda_1\leqslant\lambda_2\leqslant\cdots\leqslant\lambda_n$，则：

- $\lambda_1x^Tx\leqslant x^TAx\leqslant\lambda_nx^Tx$。
- 若$x^Tx=1$，则$f_{\min}=\lambda_1$，$f_{\max}=\lambda_n$。

> 源文件：`Math-master\linear-algebra\knowledge\1-determinant\determinant.tex`

高数研究连续的问题，而代数研究离散的问题。

行列式本质是研究线性方程组的问题。行列式本质是一个数，必须是一个长宽相等的形式。

## 行列式概念

### 低阶行列式

若对于一个一阶行列式，就是$\vert a_11\vert$来表示，这个就是一个数。

若要解一个二元一次方程组：

$\begin{cases}
    a_1x+b_1y=c_1 (1) \\
    a_2x+b_2y=c_2 (2)
\end{cases}
$

则利用$(1)\times b_2-(2)\times b_1=(a_1b_2-a_2b_1)x=c_1b_2-c_2b_1$。

$(1)\times a_2-(2)\times a_1=(a_2b_1-a_1b_2)y=c_1a_2-c_2a_1$。

根据系数形式可以得到一个二阶行列式：

$
\left|\begin{array}{cc}
    a & b \\
    c & d
\end{array}\right|
=ad-bc$。

而二阶行列式的几何意义是指由两个二维向量组成的，结果为这两个向量为邻边的平行四边形的面积。行列式的一行或一列就是一个向量。

同理解三元一次方程组可得三阶行列式：

$
\left|\begin{array}{ccc}
    a_{11} & a_{12} & a_{13} \\
    a_{21} & a_{22} & a_{23} \\
    a_{31} & a_{32} & a_{33}
\end{array}\right|
=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{13}a_{22}a_{31}-a_{11}a_{23}a_{32}+a_{12}a_{21}a_{33}$。

三阶行列式的几何意义就是由三个向量为邻边所构成的平行六面体的体积。

行列式是一个数，是不同行不同列元素乘积的代数和。

横排为**行**，竖排为**列**，数$a_{ij}$为**元素**或**元**，第一个下标$i$为**行标**，第二个下标$j$为**列标**。

对角线法则\textcolor{violet}{**定义：**}二阶三阶行列式的值就是所有左对角线的值减去所有右对角线的值。

### 排列、逆序、逆序数

由$1,2,\cdots,n$任意组成的有序数组称为一个$n$阶排列（**全排列**），通常用$j_1j_2\cdots j_n$表示$n$阶排列。如9 5 4 7就是一个4阶排列。

一个排列中，若一个大的数排在一个小的数的前面，就称为这两个数构成一个**逆序**。如9 5 4 7的9和4就构成一个逆序。

\textcolor{violet}{**定义：**}一个排列的逆序的总数称为这个排列的逆序数，用$\tau(j_1j_2\cdots j_n)$表示排列$j_1j_2\cdots j_n$的逆序数。如9 5 4 7有逆序9-5，9-4，9-7，5-4四个逆序，逆序数为4。

若一个排列的逆序数是偶数，则这个排列是**偶排列**，否则称为**奇排列**。如9 5 4 7是偶排列。

若是1 2 $\cdots$ n按序排列，称为这个排列为自然排列，逆序数为0，是偶排列。

\textcolor{violet}{**定义：**}将任意两个元素对调，其他元素不动就是对换，若这两个元素相邻则是相邻对换。

\textcolor{aqua}{**定理：**}一个排列中任意两个元素对换，排列奇偶性变化。

\textcolor{aqua}{**定理：**}奇排列对换成标准排列（一般为自然排列）的对换次数为奇数，偶排列的对换次数为偶数。

### n阶行列式

$
\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    a_{21} & a_{22} & \cdots & a_{2n} \\
    \vdots & \vdots & \ddots & \vdots \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|
=\sum\limits_{j_1j_2\cdots j_n}(-1)^{\tau(j_1j_2\cdots j_n)}a_{1j_1}a_{2j_2}\cdots a_{nj_n}$。

即在$n$行每一行都取一个不同于之前取的列的数相乘，把所有的乘积相加起来，其每个项的正负号由其列号序列的逆序数决定。一共有$n!$个项相加减。

从几何意义来看就是由$n$个$n$维向量：

$\alpha_1=[a_{11},a_{12},\cdots,a_{1n}]$，$\alpha_2=[a_{21},a_{22},\cdots,a_{2n}]$，$\cdots$，$\alpha_n=[a_{n1},a_{n2},\cdots,a_{nn}]$为邻边的$n$维图形体积。

从而行列式的值$D$，若$D\neq0$则行列式的三个向量称为线性无关，体积就不是0，否则线性相关，即两条线重叠，体积为0。

### 特殊行列式

#### 主对角线行列式

$\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
     & \ddots & \cdots & a_{2n} \\
     & & \ddots & \vdots  \\
     & & & a_{nn}
\end{array}\right|=
\left|\begin{array}{cccc}
    a_{11} & & & \\
    a_{21} & \ddots & & \\
    \vdots & \cdots & \ddots &  \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|=
\left|\begin{array}{cccc}
    a_{11} & & & \\
     & \ddots & & \\
     & & \ddots &  \\
     & & & a_{nn}
\end{array}\right|=a_{11}\cdots a_{nn}$

上三角行列式：包括主对角线的右上部分元素不全为0，左下部分元素全为0。

下三角行列式：包括主对角线的左下部分元素不全为0，右上部分元素全为0。

对角行列式：省略号处的元素不全为0，其他主对角线外的元素全为0。

#### 副对角线行列式

$\left|\begin{array}{cccc}
     & & & a_{1n} \\
     & & \begin{turn}{80}$\ddots$\end{turn} & a_{2n} \\
     &  \begin{turn}{80}$\ddots$\end{turn} & \cdots & \vdots  \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|=
\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    a_{21} & \cdots & \begin{turn}{80}$\ddots$\end{turn} & \\
    \vdots & \begin{turn}{80}$\ddots$\end{turn} & & \\
    a_{n1} & & &
\end{array}\right|=
\left|\begin{array}{cccc}
     & & & a_{1n} \\
     & & \begin{turn}{80}$\ddots$\end{turn} & \\
     & \begin{turn}{80}$\ddots$\end{turn} & & \\
    a_{n1} & & &
\end{array}\right|=(-1)^{\frac{n(n-1)}{2}}a_{1n}\cdots a_{n1}$

可以从第$n$行开始向上相邻对换$n-1$次到达第$1$层，依此类推，反下三角可以对换成上三角行列式，对换次数为$(n-1),(n-2),\cdots,1$一共$\dfrac{n(n-1)}{2}$次，反上三角行列式也同理。

#### 范德蒙德行列式

    $\left|\begin{array}{cccc}
        1 & 1 & \cdots & 1 \\
        a_1 & a_2  & \cdots & a_n \\
        \cdots & \cdots & \vdots & \cdots \\
        a_1^{n-1} & a_2^{n-1} & \cdots & a_n^{n-1} \\
    \end{array}\right|$

    范德蒙德行列式：元素连乘，结果为$\prod\limits_{1\leqslant j<i\leqslant n}(a_i-a_j)$。
    若一个四阶范德蒙德行列式的结果为$(a_4-a_1)(a_4-a_2)(a_4-a_3)(a_3-a_1)(a_3-a_2)(a_2-a_1)$。

若一个范德蒙德行列式不等于0，则其每个元素$a_1a_2\cdots a_n$两两不等。

#### 爪形行列式

$\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    a_{21} & \ddots & & \\
    \vdots & & \ddots &  \\
    a_{n1} & & & a_{nn}
\end{array}\right|$，$
\left|\begin{array}{cccc}
    a_{11} & & & a_{1n} \\
    a_{21} & & \begin{turn}{80}$\ddots$\end{turn} & \\
    \vdots & \begin{turn}{80}$\ddots$\end{turn} & &  \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|$，$
\left|\begin{array}{cccc}
    a_{11} & & & a_{1n} \\
     & \ddots & & a_{2n} \\
     & & \ddots & \vdots \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|$，

$
\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
     & & \begin{turn}{80}$\ddots$\end{turn} & a_{2n} \\
     & \begin{turn}{80}$\ddots$\end{turn} & & \vdots \\
    a_{n1} & & & a_{nn}
\end{array}\right|$。

#### 分块行列式

$\left|\begin{array}{cc}
    A & O \\
    O & B
\end{array}\right|=
\left|\begin{array}{cc}
    A & * \\
    O & B
\end{array}\right|=
\left|\begin{array}{cc}
    A & O \\
    * & B
\end{array}\right|=\vert A\vert\cdot\vert B\vert$。

## 行列式性质

拉普拉斯法则\textcolor{violet}{**定义：**}$A_{n\times n}$，$B_{n\times n}$，则$\vert AB\vert=\vert A\vert\cdot\vert B\vert$。

若对于行列式$A$，将$a_{ij}$和$a_{ji}$的元素互换位置得到$A^T$，则其就是$A$的转置行列式。

\textcolor{aqua}{**定理：**}转置行列式与其行列式相等，即$\vert A\vert=\vert A^T\vert$。

\textcolor{aqua}{**定理：**}对调行列式的任意两行或两列，行列式变号。

\textcolor{aqua}{**定理：**}若行列式中有两行或两列元素完全相同，则此行列式等于0。

\textcolor{aqua}{**定理：**}行列式中如果有两行或两列元素成比例，则此行列式等于0。

\textcolor{aqua}{**定理：**}行列式的某一行或某一列中所有的元素都乘以同一个数$k$，则等于用$k$乘此行列式。行列式中某一行或一列的所有元素的公因子可以提到行列式记号外面。

即$
\left|\begin{array}{ccccc}
    a_{11} & \cdots & ka_{1i} & \cdots & a_{1n} \\
    a_{21} & \cdots & ka_{2i} & \cdots & a_{2n} \\
    \vdots & \cdots & \vdots & \ddots & \vdots \\
    a_{n1} & \cdots & ka_{ni} & \cdots & a_{nn}
\end{array}\right|
=k\left|\begin{array}{ccccc}
    a_{11} & \cdots & a_{1i} & \cdots & a_{1n} \\
    a_{21} & \cdots & a_{2i} & \cdots & a_{2n} \\
    \vdots & \cdots & \vdots & \ddots & \vdots \\
    a_{n1} & \cdots & a_{ni} & \cdots & a_{nn}
\end{array}\right|$。

\textcolor{aqua}{**定理：**}某一行列的元素是两数之和$
\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    \vdots & \vdots & \cdots & \vdots \\
    a_{i1}+a_{j1} & a_{i2}+a_{j2} & \cdots & a_{in}+a_{jn} \\
    \vdots & \vdots & \cdots & \vdots \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|
$，

则$=\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    \vdots & \vdots & \cdots & \vdots \\
    a_{i1} & a_{i2} & \cdots & a_{in}\\
    \vdots & \vdots & \cdots & \vdots \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|+
\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    \vdots & \vdots & \cdots & \vdots \\
    a_{j1} & a_{j2} & \cdots & a_{jn} \\
    \vdots & \vdots & \cdots & \vdots \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|$

\textcolor{aqua}{**定理：**}把行列式的某一行或某一列的个元素乘以同一个数然后加到另一行或一列对应元素上去，行列式不变。

## 行列式展开

### 余子式

$
D=\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    a_{21} & a_{22} & \cdots & a_{2n} \\
    \vdots & \vdots & \ddots & \vdots \\
    a_{n1} & a_{n2} & \cdots & a_{nn}
\end{array}\right|
$

\textcolor{violet}{**定义：**}$\forall a_{ij}$，$D$中划去$i$行，$j$列余下元素而成的$n-1$阶行列式记为$M_{ij}$，其就是$a_{ij}$的余子式。

余子式$a_{ij}$只与$ij$即位置有关，与$a_{ij}$大小无关。

### 代数余子式

令$A_{ij}=(-1)^{i+j}M_{ij}$，其就是$a_{ij}$的**代数余子式**。

\textcolor{aqua}{**定理：**}若一个$n$阶行列式，若其中第$i$行所有元素除$(i,j)$元$a_{ij}$外都是零，则行列式值$D=a_{ij}A_{ij}$。

### 展开公式

\textcolor{violet}{**定义：**}行列式等于其任一行或列的各元素与对应的代数余子式乘积之和。即$D=a_{i1}A_{i1}+\cdots+a_{in}A_{in}$或$D=a_{1j}A_{1j}+\cdots+a_{nj}A_{nj}$。

\textcolor{aqua}{**定理：**}若元素与不对应的代数余子式乘积之和必然为0。即$a_{i1}A_{k1}+\cdots+a_{in}A_{kn}=0$。

> 源文件：`Math-master\linear-algebra\knowledge\2-matrix\matrix.tex`

矩阵本质是一个表格。

## 矩阵定义

\textcolor{violet}{**定义：**}$m\times n$矩阵是由$m\times n$个数$a_{ij}$（元素）排成的$m$行$n$列的数表。

元素是实数的矩阵称为**实矩阵**，元素是复数的矩阵是**复矩阵**。

行数列数都为$n$的就是**$n$阶矩阵**或**方阵**，记为$A_n$。

行矩阵或行向量\textcolor{violet}{**定义：**}只有一行的矩阵$A=(a_1a_2\cdots a_n)$。

列矩阵或列向量\textcolor{violet}{**定义：**}只有一列的矩阵$B=
\left(\begin{array}{c}
    b_1 \\
    b_2 \\
    \cdots \\
    b_m
\end{array}\right)$。

同型矩阵\textcolor{violet}{**定义：**}两个矩阵行数、列数相等。

相等矩阵\textcolor{violet}{**定义：**}是同型矩阵，且对应元素相等的矩阵。记为$A=B$。

零矩阵\textcolor{violet}{**定义：**}元素都是零的矩阵，记为$O$，但是不同型的零矩阵不相等。

    对角矩阵或对角阵\textcolor{violet}{**定义：**}从左上角到右下角的直线（对角线）以外的元素都是0的矩阵，记为$\varLambda=\textrm{diag}(\lambda_1,\lambda_2,\cdots,\lambda_n)$。

    $\varLambda=\left(
        \begin{array}{cccc}
            \lambda_1 & 0 & \cdots & 0 \\
            0 & \lambda_2 & \cdots & 0 \\
            \vdots & \vdots & \vdots & \vdots \\
            0 & 0 & \cdots & \lambda_n
        \end{array}
    \right)$

    单位矩阵或单位阵\textcolor{violet}{**定义：**}$\lambda_1=\lambda_2=\cdots=\lambda_n=1$的对角矩阵，记为$E$。这种线性变换叫做恒等变换，$AE=A$。 

    $E=\left(
        \begin{array}{cccc}
            1 & 0 & \cdots & 0 \\
            0 & 1 & \cdots & 0 \\
            \vdots & \vdots & \vdots & \vdots \\
            0 & 0 & \cdots & 1
        \end{array}
    \right)$

## 矩阵运算

### 矩阵加法减法

设与两个矩阵都是同型矩阵$m\times n$，$A=(a_{ij})$和$B=(b_{ij})$，则其加法就是$A+B$。

$A+B=\left(
    \begin{array}{cccc}
        a_{11}+b_{11} & a_{12}+b_{12} & \cdots & a_{1n}+b_{1n} \\
        a_{21}+b_{21} & a_{22}+b_{22} & \cdots & a_{2n}+b_{2n} \\
        \vdots & \vdots & \vdots & \vdots \\
        a_{m1}+b_{m1} & a_{m2}+b_{m2} & \cdots & a_{m+n}+b_{m+n}
    \end{array}
\right)$

- $A+B=B+A$。
- $(A+B)+C=A+(B+C)$。

若$-A=(-a_{ij})$，则$-A$是$A$的负矩阵，$A+(-A)=O$。

从而矩阵的减法为$A-B=A+(-B)$。

### 数乘矩阵

数$\lambda$与矩阵$A$的乘积记为$\lambda A$或$A\lambda$，规定：

$\lambda A=A\lambda=\left(
    \begin{array}{cccc}
        \lambda a_{11} & \lambda a_{12} & \cdots & \lambda a_{1n} \\
        \lambda a_{21} & \lambda a_{22} & \cdots & \lambda a_{2n} \\
        \vdots & \vdots & \ddots & \vdots \\
        \lambda a_{m1} & \lambda a_{m2} & \cdots & \lambda a_{mn}
    \end{array}
\right)$ 

假设$A$、$B$都是$m\times n$的矩阵，$\lambda$、$\mu$为数：

- $(\lambda\mu)A=\lambda(\mu A)$。
- $(\lambda+\mu)A=\lambda A+\mu A$。
- $\lambda(A+B)=\lambda A+\lambda B$。

矩阵加法与数乘矩阵都是矩阵的线性运算。

### 矩阵相乘

设$A=(a_{ij})$是一个$m\times s$的矩阵，$B=(b_{ij})$是一个$s\times n$的矩阵，那么$A\times B=AB=C_{m\times n}=(c_{ij})$。即：$c_{ij}=a_{i1}b_{1j}+a_{i2}b_{2j}+\cdots+a_{is}b_{sj}=\sum\limits_{k=1}^sa_{ik}b_{kj}\,\text{（}i=1,2,\cdots,m;j=1,2,\cdots,n\text{）}$。

即前一个矩阵的行乘后一个矩阵的列就得到当前元素的值。

所以按此定义一个$1\times s$行矩阵与$s\times 1$列矩阵的乘积就是一个1阶方针即一个数：

$(a_{i1},a_{i2},\cdots,a_{is})\left(
    \begin{array}{c}
        b_{1j} \\
        b_{2j} \\
        \cdots \\
        b_{sj}
    \end{array}
\right)=a_{i1}b_{1j}+a_{i2}b_{2j}+\cdots+a_{is}b_{sj}=\sum\limits_{k=1}^sa_{ik}b_{kj}=c_{ij}$。

从而$AB=C$的$c_{ij}$就是$A$的第$i$行与$B$的$j$列的乘积。

当$A$左边乘$P$为$PA$，称为**左乘**$P$，若右边乘$P$为$AP$，则称为**右乘**$P$。

\textcolor{orange}{注意：}只有左矩阵的列数等于右矩阵的行数才能相乘。

只有$AB$都是方阵的时候才能$AB$与$BA$。

矩阵的左乘与右乘不一定相等，即$AB\neq BA$。

\textcolor{violet}{**定义：**}若方阵$AB$乘积满足$AB=BA$，则表示其是**可交换**的。

$A\neq O$，$B\neq O$，但是不能推出$AB\neq O$或$BA\neq O$。

$AB=O$不能推出$A=O$或$B=O$。

$A(X-Y)=O$当$A\neq O$也不能推出$X=Y$。

- $(AB)C=A(BC)$。
- $\lambda(AB)=(\lambda A)B=A(\lambda B)$。
- $A(B+C)=AB+AC$。
- $(B+C)A=BA+CA$。
- $EA=AE=A$。

$\lambda E$称为**纯量阵**，$(\lambda E_n)A_n=\lambda A_n=A_n(\lambda E_n)$。

若$A_{m\times s}$，$B_{s\times n}=(\beta_1,\cdots,\beta_s)$，其中$\beta$为$n$行的列矩阵，则：

$AB=A(\beta_1,\cdots,\beta_s)=(A\beta_1,\cdots,A\beta_n)$。

### 矩阵幂

只有方阵才能连乘，从而只有方阵才有幂。

若$A$是$n$阶方阵，所以：

$A^1=A\text{，}A^2=A^1A^1\text{，}\cdots\text{，}A^{k+1}=A^kA^1$

- $A^kA^l=A^{k+l}$。
- $(A^k)^l=A^{kl}$。

因为矩阵乘法一般不满足交换率，所以$(AB)^k\neq A^kB^k$。只有$AB$可交换时才相等。

若$A\neq 0$不能推出$A^k\neq 0$，如：

$A=\left(
    \begin{array}{cc}
        0 & 2 \\
        0 & 0
    \end{array}
\right)\neq 0$。$A^2=\left(
    \begin{array}{cc}
        0 & 2 \\
        0 & 0
    \end{array}
\right)\left(
    \begin{array}{cc}
        0 & 2 \\
        0 & 0
    \end{array}
\right)=\left(
    \begin{array}{cc}
        0 & 0 \\
        0 & 0
    \end{array}
\right)=O$。

$A=\left(
    \begin{array}{ccc}
        0 & 1 & 1 \\
        0 & 0 & 1 \\
        0 & 0 & 0
    \end{array}
\right)$，$A^3=O$。

矩阵幂可以同普通多项式进行处理。

如$f(x)=a_nx^n+\cdots+a_1x+n$，对于$A$就是$f(A)=a_nA^n+\cdots+a_1A+a_nE$。

$f(A)=A^2-A-6E=(A+2E)(A-3E)$。

### 矩阵转置

把矩阵$A$的行换成同序数的列就得到一个新矩阵，就是$A$的转置矩阵$A^T$。若$A$为$m\times n$，则$A^T$为$n\times m$。

- $(A^T)^T=A$。
- $(A+B)^T=A^T+B^T$。
- $(\lambda A)^T=\lambda A^T$。
- $(AB)^T=B^TA^T$。
- 若$m=n$，$\vert A\vert=\vert A^T\vert$。

对称矩阵或对称阵\textcolor{violet}{**定义：**}矩阵$A$是方阵，且元素以对角线为对称轴对应相等，$A=A^T$。

反对称矩阵\textcolor{violet}{**定义：**}矩阵$A$是方阵，且满足$-A=A^T$。即$\left{\begin{array}{l}
    a_{ij}=-a_{ji},i\neq j \\
    a_{ii}=0
\end{array}\right.$。

正交矩阵\textcolor{violet}{**定义：**}矩阵$A$是方阵，且满足$A^TA=E$。

### 方阵行列式

由$n$阶方阵$A$的元素所构成的行列式称为矩阵$A$的行列式，记为$\textrm{det}\,A$或$\vert A\vert$。

- $\vert A^T\vert=\vert A\vert$。
- $\vert A^{-1}\vert=\dfrac{1}{\vert A\vert}$。
- $\vert\lambda A\vert=\lambda^n\vert A\vert$。
- $\vert AB\vert=\vert A\vert\cdot\vert B\vert=\vert BA\vert$。

一般而言：$\vert A+B\vert\neq\vert A\vert+\vert B\vert$，$\vert A\vert\neq O\nRightarrow\vert A\vert\neq0$，$A\neq B\nRightarrow\vert A\vert\neq\vert B\vert$。

### 伴随矩阵

伴随矩阵或伴随阵\textcolor{violet}{**定义：**}行列式$\vert A\vert$各个元素的代数余子式$A_{ij}$转置构成的矩阵。

$A^*=\left(
    \begin{array}{cccc}
        A_{11} & A_{21} & \cdots & A_{n1} \\
        A_{12} & A_{22} & \cdots & A_{n2} \\
        \vdots & \vdots & \ddots & \vdots \\
        A_{1n} & A_{2n} & \cdots & A_{nn}
    \end{array}
\right)$

- 任何方阵都有伴随矩阵，其中$AA^*=A^*A=\vert A\vert E$。
- $A^*=\vert A\vert A^{-1}$，$A^{-1}=\dfrac{1}{\vert A\vert}A^*$，$A=\vert A\vert(A^*)^{-1}$。
- $\vert A^*\vert=\vert A\vert^{n-1}$，$(kA)^*=k^{n-1}A^*$，$(kA)(kA)^*=\vert kA\vert E$，$A^T(A^T)^*=\vert A^T\vert E$，$A^{-1}(A^{-1})^*=\vert A^{-1}\vert E$，$A^*(A^*)^*=\vert A^*\vert E$。
- $(A^T)^*=(A^*)^T$，$(A^{-1})^*=(A^*)^{-1}$，$(AB)^*=B^*A^*$，$(A^*)^*=\vert A\vert^{n-2}A$。

**例题：**假设$A$为$n$阶方阵，求$\vert A^*\vert$与$(A^*)^*$。

解：$\because AA^*=A^*A=\vert A\vert E$，$\therefore A^*(A^*)^*=\vert A^*\vert E$。

$(A^*)^{-1}A^*(A^*)^*=(A^*)^*=(A^*)^{-1}\vert A^*\vert E$，又$AA^*=\vert A\vert E$，$\vert AA^*\vert=\vert\vert A\vert E\vert$，

$\therefore\vert A\vert\vert A^*\vert=\vert A\vert^n\vert E\vert$，$\therefore\vert A^*\vert=\vert A\vert^{n-1}$。

又$AA^*=\vert A\vert E$，$\therefore A^*=\vert A\vert A^{-1}$，$(A^*)^{-1}=(\vert A\vert A^{-1})^{-1}=\dfrac{1}{\vert A\vert}A$。

$\because(A^*)^*=(A^*)^{-1}\vert A^*\vert E$，$\therefore=\dfrac{1}{\vert A\vert}A\vert A^*\vert=\dfrac{1}{\vert A\vert}A\vert A\vert^{n-1}=\vert A\vert^{n-2}A$。

**例题：**假设$A$为$n$阶方阵，求$(kA)^*$。

解：根据$AA^*=\vert A\vert E$，$\therefore (kA)(kA)^*=\vert kA\vert E$，推出$(kA)^*=\vert kA\vert(kA)^{-1}$。

$=k^n\vert A\vert\dfrac{1}{k}A^{-1}=k^{n-1}\vert A\vert A^{-1}=k^{n-1}A^*$。

### 分块矩阵

在行列式的时候提到了分块行列式，分块行列式计算时要求对应的零行列式必须是行列数相等的，而对于分块矩阵而言则不要求，且不一定要零矩阵。

对于行列数较多的矩阵常使用**分块法**，将大矩阵化为小矩阵。将矩阵用横纵线分为多个小矩阵，每个矩阵成为矩阵的**子块**，以子块为元素的矩阵就是**分块矩阵**。

#### 分块矩阵计算

分块矩阵的计算法则与普通矩阵计算类似。

\textcolor{aqua}{**定理：**}若$AB$矩阵行列数相同，采用相同的分块法，则 

$A=\left(
    \begin{array}{ccc}
        A_{11} & \cdots & A_{1r} \\
        \vdots & & \vdots \\
        A_{s1} & \cdots & A_{sr}
    \end{array}
\right)\text{，}B=\left(
    \begin{array}{ccc}
        B_{11} & \cdots & B_{1r} \\
        \vdots & & \vdots \\
        B_{s1} & \cdots & B_{sr}
    \end{array}
\right)$

$A+B=\left(
    \begin{array}{ccc}
        A_{11}+B_{11} & \cdots & A_{1r}+B_{1r} \\
        \vdots & & \vdots \\
        A_{s1}+B_{s1} & \cdots & A_{sr}+B_{sr}
    \end{array}
\right)\text{。}$

\textcolor{aqua}{**定理：**}设$A=\left(
    \begin{array}{ccc}
        A_{11} & \cdots & A_{1r} \\
        \vdots & & \vdots \\
        A_{s1} & \cdots & A_{sr}
    \end{array}
\right)$，$\lambda$为数，则$\lambda A=\left(
    \begin{array}{ccc}
        \lambda A_{11} & \cdots & \lambda A_{1r} \\
        \vdots & & \vdots \\
        \lambda A_{s1} & \cdots & \lambda A_{sr}
    \end{array}
\right)$。

\textcolor{aqua}{**定理：**}若$A_{m\times l}$，$B_{l\times n}$，采用相同的分块法，则 

$A=\left(
    \begin{array}{ccc}
        A_{11} & \cdots & A_{1t} \\
        \vdots & & \vdots \\
        A_{s1} & \cdots & A_{st}
    \end{array}
\right)\text{，}B=\left(
    \begin{array}{ccc}
        B_{11} & \cdots & B_{1t} \\
        \vdots & & \vdots \\
        B_{t1} & \cdots & B_{sr}
    \end{array}
\right)$

$AB=\left(
    \begin{array}{ccc}
        C_{11} & \cdots & C_{1r} \\
        \vdots & & \vdots \\
        C_{s1} & \cdots & C_{sr}
    \end{array}
\right)\text{，}C_{ij}=\sum\limits_{k=1}^tA_{ik}B_{kj}\text{。}$

\textcolor{aqua}{**定理：**}设$A=\left(
    \begin{array}{ccc}
        A_{11} & \cdots & A_{1r} \\
        \vdots & & \vdots \\
        A_{s1} & \cdots & A_{sr}
    \end{array}
\right)$，则$A^T=\left(
    \begin{array}{ccc}
        A_{11}^T & \cdots & A_{s1}^T \\
        \vdots & & \vdots \\
        A_{1r}^T & \cdots & A_{sr}^T
    \end{array}
\right)$。 

\textcolor{aqua}{**定理：**}设$A$为$n$阶方阵，$A$的分块矩阵只有对角线上才有非零子块且都是方阵，其余子块都是零矩阵，即$A=\left(
    \begin{array}{cccc}
        A_1 & & & O \\
         & A_2 & \\
         & & \ddots & \\
        O & & & A_s
    \end{array}
\right)$，称为**分块对角矩阵**。$\vert A\vert=\vert A_1\vert\vert A_2\vert\cdots\vert A_s\vert$。

若$\vert A_i\vert\neq0$，则$\vert A\vert\neq0$，且$A^{-1}=\left(
    \begin{array}{cccc}
        A_1^{-1} & & & O \\
         & A_2^{-1} & \\
         & & \ddots & \\
        O & & & A_s^{-1}
    \end{array}
\right)$。

#### 按行按列分块

对于$m\times n$的矩阵$A$，其$n$列称为$A$的$n$个列向量，若第$j$列记为$a_j=\left(
    \begin{array}{c}
        a_{1j} \\
        a_{2j} \\
        \vdots \\
        a_{mj}
    \end{array}
\right)$，则$A$可以按列分块为$A=(a_1,a_2,\cdots,a_n)$。

其$m$行称为$A$的$m$个行向量，若第$i$行记为$a_i^T=(a_{i1},a_{i2},\cdots,a_{in})$，则$A$可以按行分块为$A=\left(\begin{array}{c}
    a_1^T \\
    a_2^T \\
    \vdots \\
    a_{m}^T
\end{array}\right)$。

若对于$A_{m\times s}$与$B_{s\times n}$的乘积矩阵$AB=C=(c_{ij})_{m\times n}$，若将$A$按行分为$m$块，$B$按列分为$n$块，则有：

$AB=\left(
    \begin{array}{c}
        a_1^T \\
        a_2^T \\
        \vdots \\
        a_{m}^T
    \end{array}
\right)(b_1,b_2,\cdots,b_n)$

$=\left(
    \begin{array}{cccc}
        a_1^Tb_1 & a_1^Tb_2 & \cdots & a_1^Tb_n \\
        a_2^Tb_1 & a_2^Tb_2 & \cdots & a_2^Tb_n \\
        \vdots & \vdots & \ddots & \vdots \\
        a_{m}^Tb_1 & a_{m}^Tb_2 & \cdots & a_{m}^Tb_n
    \end{array}
\right)=(c_{ij})_{m\times n}\text{。}$

其中：$c_{ij}=a_i^Tb_j=(a_{i1},a_{i2},\cdots,a_{is})\left(\begin{array}{c}
    b_{1j} \\
    b_{2j} \\
    \vdots \\
    b_{sj}
\end{array}\right)=\sum\limits_{k=1}^s=a_{ik}b_{kj}\text{。}$

\textcolor{aqua}{**定理：**}$A=O$的充要条件是$A^TA=O$。

证明：$\because A=O$，$\therefore A^T=O$，$A^TA=O$。

设$A=(a_{ij})_{m\times n}$，将$A$按列分块为$A=(a_1,a_2,\cdots,a_n)$，则 

$A^TA=\left(
    \begin{array}{c}
        a_1^T \\
        a_2^T \\
        \vdots \\
        a_{m}^T
    \end{array}
\right)(a_1,a_2,\cdots,a_n)=\left(
    \begin{array}{cccc}
        a_1^Ta_1 & a_1^Ta_2 & \cdots & a_1^Ta_n \\
        a_2^Ta_1 & a_2^Ta_2 & \cdots & a_2^Ta_n \\
        \vdots & \vdots & \ddots & \vdots \\
        a_{m}^Ta_1 & a_{m}^Ta_2 & \cdots & a_{m}^Ta_n
    \end{array}
\right)\text{。}$

所以$A^TA$的元为$a^T_ia_j$，又$\because A^TA=O$，$\therefore a^T_ia_j=0$（$i,j=1,2,\cdots n$）。

$\therefore a^T_ja_j=0$（$j=1,2,\cdots n$），对角线元素全部为0。

且$a^T_ja_j=\left(
    \begin{array}{cccc}
        a_1^Ta_1 & & & \\
         & a_2^Ta_2 & & \\
         & & \ddots & \\
         & & & a_{m}^Ta_n
    \end{array}
\right)=(a_{1j},a_{2j},\cdots,a_{mj})\left(\begin{array}{c}
    a_{1j} \\
    a_{2j} \\
    \vdots \\
    a_{mj}
\end{array}\right)$ 

$=a_{1j}^2+a_{2j}^2+\cdots+a_{mj}^2=0$，所以$a_{1j}=a_{2j}=\cdots+a_{mj}=0$。

$\therefore A=O$。

## 逆矩阵

### 逆矩阵定义

逆矩阵就是类似矩阵的除运算。

\textcolor{violet}{**定义：**}逆矩阵类比倒数，若对于$n$阶方阵$A$，有一个$n$阶方阵$B$，使得$AB=BA=E$，则$A$可逆，$B$是$A$的逆矩阵也称为逆阵，且逆矩阵唯一，记为$B=A^{-1}$。

\textcolor{aqua}{**定理：**}若方阵$A$可逆，则$\vert A\vert\neq 0$。

证明：若$A$可逆，则$AA^{-1}=E$，所以$\vert A\vert\cdot\vert A^{-1}\vert=\vert E\vert=1$，$\vert A\vert\neq 0$。

可以类比普通数字，若$a$有一个倒数$\dfrac{1}{a}$，则$a\neq 0$，否则无法倒。

\textcolor{aqua}{**定理：**}若$\vert A\vert\neq 0$，则$A$可逆，且$A^{-1}=\dfrac{1}{\vert A\vert}A^*$。

证明：$\because AA^*=A^*A=\vert A\vert E$，又$\vert A\vert\neq 0$，$A\dfrac{1}{\vert A\vert}A^*=\dfrac{1}{\vert A\vert}A^*A=E$。

按逆矩阵定义，当$A$可逆，与$A^{-1}=\dfrac{1}{\vert A\vert}A^*$。

当$\vert A\vert=0$时，$A$为**奇异矩阵**，否则是**非奇异矩阵**。

\textcolor{aqua}{**定理：**}矩阵是可逆矩阵的必要条件是非奇异矩阵。

\textcolor{aqua}{**定理：**}若$AB=E$或$BA=E$，则$B=A^{-1}$。

### 逆矩阵性质

- 若$A$可逆，则$(A^{-1})^{-1}=A$。
- 若$A$可逆，数$\lambda\neq0$，则$(\lambda A)^{-1}=\dfrac{1}{\lambda}A^{-1}$。
- 若$AB$为同阶矩阵且都可逆，则$(AB)^{-1}=B^{-1}A^{-1}$。
- 若$A$可逆，则$(A^T)^{-1}=(A^{-1})^T$。
- 若$A$可逆，则$\vert A^{-1}\vert=\vert A\vert^{-1}$。
- 若$A$可逆，$\lambda\mu$为整数时，$A^\lambda A^\mu=A^{\lambda+\mu}$，$(A^\lambda)^\mu=A^{\lambda\mu}$。

若$A$、$B$可逆，则$A+B$不一定可逆，且$(A+B)^{-1}\neq A^{-1}+B^{-1}$。

### 求逆矩阵

#### 伴随矩阵

根据伴随矩阵的定义，即求出矩阵所代表行列式的各行元素的代数余子式，然后按列进行排列。

只能求四阶以下的矩阵，过高阶的矩阵很难求出。

- 求出$\vert A\vert$，判断是否为0。
- 写出$A^*$。
- 计算$A^{-1}=\dfrac{1}{\vert A\vert}A^*$。

#### 初等变换

可以利用初等变换来求逆矩阵。

## 矩阵初等变换

可以使用矩阵初等变换来实现求逆矩阵。且初等变换还可以用来求线性方程组的解。

### 初等变换

矩阵的三种初等行变换，互换、倍乘、倍加：

- 对换两行（对换$ij$两行，记为$r_i\leftrightarrow r_j$）。
- 以数$k\neq0$乘某一行中的所有元（第$i$行乘$k$，记为$r_i\times k$），对角线元素全部为0。
- 把某一行所有元的$k$倍加到另一行对应元上（第$j$行的$k$倍加上第$i$行上，记为$r_i+kr_j$）。

把对应的行换为列就得到初等列变换，将$r$改为$c$。其逆变换也是一种初等变换。初等行变换和初等列变换都是**初等变换**。

\textcolor{violet}{**定义：**}若$A$经过有限次行变换得到$B$，则称$AB$行等价，记为$A\overset{r}{\sim}B$；若$A$经过有限次列变换得到$B$，则称$AB$行等价，记为$A\overset{c}{\sim}B$；若$A$经过有限次初等变换得到$B$，则称$AB$行等价，记为$A\sim B$。

矩阵之间的等价关系：

- 反身性：$A\sim A$。
- 对称性：若$A\sim B$，则$B\sim A$。
- 传递性：若$A\sim B$，$B\sim C$，则$A\sim C$。

若是解方程组，则使用初等行变换解不会发生改变，若使用初等列变换则会改变解。

### 阶梯型矩阵

将方程式用增广矩阵表示，然后通过初等行变换就可以对方程式进行消元。得到如下类型的矩阵结果，类似三角行列式，如：

    $
    \left(
    \begin{array}{@{} c c c c c @{}}
        \multicolumn{1}{: c}{1} & 2 & -1 &  3 &  4 \\
      \cdashline{1-1}
      0 & \multicolumn{1}{: c}{1} &  3 & -2 & -1 \\
      \cdashline{2-5}
      0 & 0 &  0 &  0 &  0 \\
      0 & 0 &  0 &  0 &  0
    \end{array}
    \right)
    $

    竖线区分零元素与非零元素，每行的竖线右方第一个元素，称为该非零行的**首非零元**。

行阶梯形矩阵\textcolor{violet}{**定义：**}非零行在零行的上面，非零行的首非零元素所在列在上一行首非零元素所在列的右边的非零矩阵。

行最简形矩阵\textcolor{violet}{**定义：**}非零行的首非零元素为1，首非零元所在列其他的元全部为0的行阶梯矩阵。

对于任何矩阵都能通过初等列变换变为行阶梯形矩阵和行最简形矩阵，再通过列变换可以变为**标准形**：左上角是一个单位矩阵，其他元全部是0。

### 初等变换性质

\textcolor{aqua}{**定理：**}设$AB$都是$m\times n$矩阵，初等变换与矩阵乘积关系：\begin{enumerate}
- $A\overset{r}{\sim}B$的充要条件是存在$m$阶可逆矩阵$P$，使得$PA=B$。
- $A\overset{c}{\sim}B$的充要条件是存在$n$阶可逆矩阵$Q$，使得$AQ=B$。
- $A\sim B$的充要条件是存在$m$阶可逆矩阵$P$和$n$阶可逆矩阵$Q$，使得$PAQ=B$。

初等变换具有如下性质：

- 设$A$是一个$m\times n$矩阵，对$A$进行一次初等行变换，相当于在$A$左乘对应$m$阶初等矩阵；对$A$进行一次列变换，相当于在$A$右乘对应$n$阶初等矩阵。
- 方阵$A$可逆的充分必要条件是存在有限个初等矩阵$P_i$使得$A=\prod\limits_{i=1}^nP_i$。
- 可逆方阵$A$一定可以通过有限次初等变换化为同阶单位矩阵$E$。
- 方阵$A$可逆的充要条件是$A\overset{r}{\sim}E$。（即$A$方阵所代表的线性方程组能通过初等计算得到最后的解）

对于$A_{m\times n}$进行初等变换：\begin{enumerate}
- 第$ij$行对换：$E_m(ij)A$，第$ij$列变换：$AE_n(ij)$。
- 数$k$乘第$i$行：$E_m(i(k))A$，数$k$乘第$i$列：$AE_n(i(k))$。
- 数$k$乘第$j$行加到$i$行：$E_m(ij(k))A$，数$k$乘第$j$列加到$i$列：$AE_n(ij(k))$。

已知$A$经过无数次初等变换就能变成单位矩阵，即通过乘无数个初等矩阵就可以变成单位矩阵，那么这些初等矩阵是什么呢？

例如$A=\left(\begin{array}{cc}
    1 & 2 \\
    2 & 3
\end{array}\right)$要变成$\left(\begin{array}{cc}
    1 & 2 \\
    0 & -1
\end{array}\right)$，就需要将第一排的数据乘-2加到第二排。

即按照初等矩阵的表示方法就是$E_{21}(-2)$，然后这个初等矩阵就是对单位矩阵进行同样变换。

即$E_{21}(-2)$就是将初等矩阵第一排的数据乘-2加到第二排，得到$E_{21}(-2)=\left(\begin{array}{cc}
    1 & 0 \\
    -2 & 1
\end{array}\right)$，而行变换$\left(\begin{array}{cc}
    1 & 0 \\
    -2 & 1
\end{array}\right)\left(\begin{array}{cc}
    1 & 2 \\
    2 & 3
\end{array}\right)=\left(\begin{array}{cc}
    1 & 2 \\
    0 & -1
\end{array}\right)$，果然就得到目标结果。

从而对一个矩阵进行初等行变换就是左乘一个进行同样行变换的初等矩阵，列变换同理。

### 初等矩阵性质

初等矩阵\textcolor{violet}{**定义：**}由单位矩阵$E$经过一次初等变换得到的矩阵。所以初等矩阵都是方阵。

- 初等矩阵的转置也是初等矩阵。
- 对初等矩阵进行行或列变换，$\vert E_{ij}\vert=-1$，对其求逆：$E_{ij}^{-1}=E_{ij}$。
- 对初等矩阵$i$行乘$k$，$\vert E_i(k)\vert=k$，对其求逆：$E_i(k)^{-1}=E_i\left(\dfrac{1}{k}\right)$。
- 对初等矩阵第$j$行乘$k$加到$i$行，$\vert E_{ij}(k)\vert=1$，对其求逆：$E_{ij}(k)^{-1}=E_{ij}(-k)$。

### 初等行变换求逆

若该矩阵$A$是可逆矩阵，就将$AX=B$的增广矩阵$(A,B)$化为最简形矩阵，从而得到方程解。

$\because P_i\cdots P_2P_1A=E$，$P_i\cdots P_2P_1E=A^{-1}$。

$\left[A\vdots B\right]\overset{r}{\sim}\left[E\vdots A^{-1}\right]$，$\left[\begin{array}{c}
    A \\
    B
\end{array}\right]\overset{c}{\sim}\left[\begin{array}{c}
    E \\
    A^{-1}
\end{array}\right]$。

**例题：**求解矩阵方程$AX=B$，$A=\left(\begin{array}{ccc}
    2 & 1 & -3 \\
    1 & 2 & -2 \\
    -1 & 3 & 2
\end{array}\right)$，$B=\left(\begin{array}{cc}
    1 & -1 \\
    2 & 0 \\
    -2 & 5
\end{array}\right)$。

解：因为$AX=B$，所以左乘$A^{-1}$：$A^{-1}AX=EX=A^{-1}B$，增广矩阵行变换：

$(A,B)=\left(\begin{array}{ccccc}
    2 & 1 & -3 & 1 & -1 \\
    1 & 2 & -2 & 2 & 0 \\
    -1 & 3 & 2 & -2 & 5
\end{array}\right)\sim\left(\begin{array}{ccccc}
    1 & 2 & -2 & 2 & 0 \\
    0 & -3 & 1 & -3 & -1 \\
    0 & 5 & 0 & 0 & 5
\end{array}\right)$

$\sim\left(\begin{array}{ccccc}
    1 & 2 & -2 & 2 & 0 \\
    0 & 1 & 0 & 0 & 1 \\
    0 & 0 & 1 & -3 & 2
\end{array}\right)\sim\left(\begin{array}{ccccc}
    1 & 0 & 0 & -4 & 2 \\
    0 & 1 & 0 & 0 & 1 \\
    0 & 0 & 1 & -3 & 2
\end{array}\right)$，从而$X=\left(\begin{array}{cc}
    -4 & 2 \\
    0 & 1 \\
    -3 & 2
\end{array}\right)$。

## 矩阵秩

### 定义

秩的本质就是组成矩阵的线性无关的向量个数。

若秩等于矩阵行数就是满秩，否则就是降秩。

### 性质

$r(kA)=r(A)$。

$r(AB)\leqslant\min{r(A),r(B)}$。当且仅当$AB$满秩等号成立。

$r(A+B)\leqslant r(A|B)\leqslant r(A)+r(B)$。

$r(A^*)=\left{\begin{array}{l}
    n, r(A)=n \\
    1, r(A)=n-1 \\
    0, r(A)<n-1
\end{array}\right.$。

$AB=O$，$r(A)+r(B)\leqslant$阶数，即变量数或列数。

### 子式

在矩阵中，任取$k$行和$k$列 ，位于这些行和列的交点上的 个元素原来的次序所组成的$k$阶方阵的行列式，叫做$A$的一个$k$阶子式。

当$r(A)=r$时：

- $A$中一定有$r$阶子式不为0，但并不要求所有的$r$阶子式都不为0。即至少存在一个不为0的$r$阶子式让原式秩保持$r$。
- $A$中一定有$r-1$阶子式不为0，但并不要求所有的$r-1$阶子式都不为0。
- 而$r+1$阶子式则必须全为0。

## 等价矩阵

### 定义

\textcolor{violet}{**定义：**}若有两个同型的$m\times n$的矩阵$AB$，满足$B=QAP$（$Q$为$m\times m$阶可逆矩阵，$P$为$n\times n$阶可逆矩阵），则$AB$等价。

### 性质

- 矩阵$A$和$A$等价（反身性）。
- 矩阵$A$和$B$等价，那么$B$和$A$也等价（等价性）。
- 矩阵$A$和$B$等价，矩阵$B$和$C$等价,那么$A$和$C$等价（传递性）。
- 矩阵$A$和$B$等价，那么$\vert A\vert=k\vert B\vert$。（$k$为非零常数）。
- 具有行等价关系的矩阵所对应的线性方程组有相同的解。

### 判定

\textcolor{aqua}{**定理：**}若$AB$同型且秩相等，则其等价。

> 源文件：`Math-master\linear-algebra\knowledge\3-vector\vector.tex`

线性代数的主要研究对象就是向量，行列式与矩阵都是由向量组成的向量组。

## 向量与向量组

### 向量的定义与运算

$n$维向量\textcolor{violet}{**定义：**}$n$个数构成的一个有序数组$[a_1,a_2,\cdots,a_n]$称为一个$n$维向量，记为$\alpha=[a_1,a_2,\cdots,a_n]$，并称$\alpha$为$n$维行向量，$\alpha^T$为$n$维列向量，$a_i$为向量$\alpha$的$i$个分量。

若$\alpha$与$\beta$都是$n$维向量，且对应元素相等，则$\alpha=\beta$。

$\alpha+\beta=[a_1+b_1,a_2+b_2,\cdots,a_n+b_n]$。

$k\alpha=[ka_1,ka_2,\cdots,ka_3]$。

### 向量组的线性概念

线性组合\textcolor{violet}{**定义：**}$m$个$n$维向量$\alpha_1,\alpha_2,\cdots,\alpha_m$以及$m$个数$k_1,k_2,\cdots,k_m$，则向量$k_1\alpha_1+k_2\alpha_2+\cdots+k_m\alpha_m$就是向量组$a_1,a_2,\cdots,a_m$的线性组合。

线性表出\textcolor{violet}{**定义：**}若向量$\beta$能表示成向量组$\alpha_1,\alpha_2,\cdots,a_m$的线性组合，则存在$m$个数$k_1,k_2,\cdots,k_m$，使得$\beta=k_1\alpha_1+k_2\alpha_2+\cdots+k_m\alpha_m$，则成向量$\beta$能被向量组$a_1,a_2,\cdots,a_m$线性表出。否则不能被线性表出。

线性相关\textcolor{violet}{**定义：**}对$m$个$n$维向量$a_1,a_2,\cdots,a_m$，存在一组不全为0的数$k_1,k_2,\cdots,k_m$，使得$k_1\alpha_1+k_2\alpha_2+\cdots+k_m\alpha_m=0$，则称$a_1,a_2,\cdots,a_m$线性相关。

含有零向量或成比例向量的向量组必然线性相关。

线性无关\textcolor{violet}{**定义：**}对$m$个$n$维向量$a_1,a_2,\cdots,a_m$，不存在一组不全为0的数$k_1,k_2,\cdots,k_m$，使得$k_1\alpha_1+k_2\alpha_2+\cdots+k_m\alpha_m=0$，即仅当$k_1=k_2=\cdots=k_m=0$才成立，则称$a_1,a_2,\cdots,a_m$线性无关。

两个非零向量，不成比例向量的向量必然线性无关。

## 线性相关性

### 线性相关判定

- 向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$（$n\geqslant2$）线性相关的充要条件是向量组中至少有一个向量可由其他$n-1$个向量线性表出。若$\alpha_1,\alpha_2,\cdots,\alpha_n$线性无关的充要条件是向量组的任何一个向量都不能被其他$n-1$个向量线性表出。
- 向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$线性无关，而$\beta,\alpha_1,\alpha_2,\cdots,\alpha_n$线性相关，则$\beta$可由$\alpha_1,\alpha_2,\cdots,\alpha_n$线性表示，且表示方法唯一。
- 向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$可由向量组$\beta_1,\beta_2,\cdots,\beta_s$线性表示，且$n>s$，则$\alpha_1,\alpha_2,\cdots,\alpha_n$线性相关。（以少表多，多的相关）若向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$可由向量组$\beta_1,\beta_2,\cdots,\beta_s$线性表示，$\alpha_1,\alpha_2,\cdots,\alpha_n$线性无关，则$n\leqslant s$。
- 设$m$个$n$维向量$\alpha_1,\alpha_2,\cdots,\alpha_m$，其中$\alpha_1=[a_{11},a_{12},\cdots,a_{m1}]^T$，$\cdots$，$\alpha_m=[a_{1m},a_{2m},\cdots,a_{mm}]^T$，则向量组$\alpha_1,\alpha_2,\cdots,\alpha_m$线性相关的充要条件是齐次线性方程$Ax=0$有非零解，其中$A=[\alpha_1,\alpha_2,\cdots,\alpha_m]$，$x=[x_1,x_2,\cdots,x_m]^T$。$m$个$n$维向量$\alpha_1,\alpha_2,\cdots,\alpha_m$线性无关的充要条件是齐次线性方程$Ax=0$只有零解。
- 向量$\beta$可由向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$表出，则向量组$\alpha_1x_1+\alpha_2x_2+\cdots+\alpha_nx_n=[\alpha_1,\alpha_2,\cdots,\alpha_n][x_1,x_2,\cdots,x_n]^T=\beta$有解，即$r([\alpha_1,\alpha_2,\cdots,\alpha_n])=r([\alpha_1,\alpha_2,\cdots,\alpha_n,\beta])$。否则则不能表出，则方程无解，$r([\alpha_1,\alpha_2,\cdots,\alpha_n])+1=r([\alpha_1,\alpha_2,\cdots,\alpha_n,\beta])$
- 向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$存在一部分向量线性相关，则整个向量组线性相关。若$\alpha_1,\alpha_2,\cdots,\alpha_n$线性无关，则任意一部分向量组线性无关。
- 设$m$个$n$维向量$\alpha_1,\alpha_2,\cdots,\alpha_m$线性无关，则把这些向量中每个各任意添加$s$个分量所得到的新向量组（$n+s$维）$\alpha_1^*,\alpha_2^*,\cdots,\alpha_m^*$也是线性无关的；如果$\alpha_1,\alpha_2,\cdots,\alpha_m$线性相关，则每个各去掉相同的若干分量得到的新向量组也线性相关。（原来无关延长无关，原来相关缩短相关）

### 极大线性无关组

#### 概念

极大线性无关组\textcolor{violet}{**定义：**}在向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$中，若存在部分$a_i,a_j,\cdots,a_k$满足：\ding{172}$a_i,a_j,\cdots,a_k$线性无关；\ding{173}向量组中任一向量$a_s$（$i=1,2,\cdots,n$）均可由$a_i,a_j,\cdots,a_k$线性表出，则称向量组$a_i,a_j,\cdots,a_k$为原向量组的极大线性无关组。

不包含无用约束方程的最简方程组的系数矩阵就是极大线性无关组。

向量组的极大线性无关组一般不唯一，只由一个零向量组成的向量组不存在极大线性无关组，一个线性无关向量组的极大线性无关组就是其本身。

## 向量组秩

向量组构成矩阵的秩等于行向量组的秩等于列向量组的秩。

若$A$通过初等行变换为$B$，则$AB$的行向量组是等价向量组，任何对应的部分列向量组都具有同样的线性相关性。

若向量组$B$均可由$A$线性表出，则$r(B)\leqslant r(A)$。

## 等价向量组

任何一个组都可以由其极大线性无关组来代表。

### 定义

设两个向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$和$\beta_1,\beta_2,\cdots,\beta_m$，若这两个向量组可以互相线性表出，则称其为等价向量组，记为$\alpha\cong\beta$。

具有的性质：

- $A\cong A$（反身性）。
- $A\cong B$，则$B\cong A$（对称性）。
- $A\cong B$，$B\cong C$，则$A\cong C$（传递性）。

向量组和其极大线性无关组是等价向量组。

### 判定

若$r(A)=r(B)=r(A|B)$，则向量组等价。

$r(A)=r(B)$，$A$可以由$B$表出（只需要一个方向的表出），则向量组等价。

$PAQ=B$（$PQ$为可逆矩阵），通过初等行列变换$A$能转换为$B$。

### 与等价矩阵区别

对于矩阵而言，若$A\cong B$，则$AB$同型且$r(A)=r(B)$。

对于向量组而言，若$A\cong B$，则$AB$同维（行数相同）且$r(A)=r(B)=r(A|B)$。

等价向量组跟等价矩阵不同，等价矩阵必然完全一致，而等价向量组只要其极大线性无关组一致，可以多一些其他线性相关向量。

## 向量空间

### 基本概念

若$\xi_1,\xi_2,\cdots,\xi_n$是$n$维向量空间$R^n$中的线性无关的有序向量组，则任意向量$\alpha\in R^n$均可由$\xi_1,\xi_2,\cdots,\xi_n$线性表出，记为$\alpha=a_1\xi_1+a_2\xi_2+\cdots+a_n\xi_n$，类似一个极大线性无关组，则称有序向量组$\xi_1,\xi_2,\cdots,\xi_n$为$R^n$的一个**基**，基向量的个数$n$为向量空间的**维数**，而$[a_1,a_2,\cdots,a_n]([a_1,a_2,\cdots,a_n]^T)$为向量$\alpha$在基$\xi_1,\xi_2,\cdots,\xi_n$下的**坐标**，或称为$\alpha$的坐标行列向量。

### 基变换与坐标变换

若$\eta_1,\eta_2,\cdots,\eta_n$和$\xi_1,\xi_2,\cdots,\xi_n$是$R^n$中两个基，且有关系：$[\eta_1,\eta_2,\cdots,\eta_n]=[\xi_1,\xi_2,\cdots,\xi_n]C_{n\times n}$，则这个式子称为基$\xi_1,\xi_2,\cdots,\xi_n$到基$\eta_1,\eta_2,\cdots,\eta_n$的**基变换公式**，矩阵$C$就是基$\xi_1,\xi_2,\cdots,\xi_n$到基$\eta_1,\eta_2,\cdots,\eta_n$的**过渡矩阵**，$C$可逆，$C$的第$i$列就是$\eta_i$在基$\xi_1,\xi_2,\cdots,\xi_n$下的坐标列向量。

$\alpha$在基$\xi_1,\xi_2,\cdots,\xi_n$和基$\eta_1,\eta_2,\cdots,\eta_n$下坐标分别为$x=[x_1,x_2,\cdots,x_n]^T$，$y=[y_1,y_2,\cdots,y_n]^T$，即$\alpha=[\xi_1,\xi_2,\cdots,\xi_n]x=[\eta_1,\eta_2,\cdots,\eta_n]y$。又$C$是基$\xi_1,\xi_2,\cdots,\xi_n$到基$\eta_1,\eta_2,\cdots,\eta_n$的过渡矩阵，则$[\xi_1,\xi_2,\cdots,\xi_n]=[\eta_1,\eta_2,\cdots,\eta_n]C$，则$\alpha=[\xi_1,\xi_2,\cdots,\xi_n]x=[\eta_1,\eta_2,\cdots,\eta_n]y=[\xi_1,\xi_2,\cdots,\xi_n]Cy$，从而$x=Cy$或$y=C^{-1}x$，这个就是**坐标变换公式**。

> 源文件：`Math-master\linear-algebra\knowledge\4-linear-equations-system\linear-equations-system.tex`

## 基本概念

矩阵是根据线性方程组得到。线性方程组和向量组本质上是一致的。

### 线性方程组与矩阵

    $\begin{cases}
        a_{11}x_1+\cdots+a_{1n}x_n=0 \\
        \cdots \\
        a_{m1}x_1+\cdots+a_{mn}x_n=0
    \end{cases}$ 

    $n$元齐次线性方程组。

    $\begin{cases}
        a_{11}x_1+\cdots+a_{1n}x_n=b_1 \\
        \cdots \\
        a_{m1}x_1+\cdots+a_{mn}x_n=b_n
    \end{cases}$ 

    $n$元非齐次线性方程组。

$m$是方程个数，即方程组行数，$n$是方程未知数个数，即类似方程组的列数。

对于齐次方程，$x_1=\cdots=x_n=0$一定是其解，称为其**零解**，若有一组不全为零的解，则称为其**非零解**。其一定有零解，但是不一定有非零解。

对于非齐次方程，只有$b_1\cdots b_n$不全为零才是。

令**系数矩阵**$A_{m\times n}=\left(
    \begin{array}{ccc}
        a_{11} & \cdots & a_{1n} \\
        \cdots \\
        a_{m1} & \cdots & a_{mn}
    \end{array}
\right)$，**未知数矩阵**$x_{n\times 1}=\left(
    \begin{array}{c}
        x_1 \\
        \cdots \\
        x_n
    \end{array}
\right)$，**常数项矩阵**$b_{m\times 1}=\left(
    \begin{array}{c}
        b_1 \\
        \cdots \\
        b_m
    \end{array}
\right)$，**增广矩阵**$B_{m\times(n+1)}=\left(
    \begin{array}{c:c}
        \begin{matrix}
            a_{11} & \cdots & a_{1n}\\
            \cdots \\
            a_{m1} & \cdots & a_{mn}
        \end{matrix}&
        \begin{matrix}
            b_1\\
            \\
            b_n
        \end{matrix}
    \end{array}
\right)$。

所以$AX=\left(
    \begin{array}{c}
        a_11x_1+\cdots+a_{1n}x_n \\
        \cdots \\
        a_{m1}x_1+\cdots+a_{mn}x_n
    \end{array}
\right)$。

从而$AX=b$等价于$\begin{cases}
    a_{11}x_1+\cdots+a_{1n}x_n=b_1 \\
    \cdots \\
    a_{m1}x_1+\cdots+a_{mn}x_n=b_n
\end{cases}$，当$b=O$就是齐次线性方程。

从而矩阵可以简单表示线性方程。

### 矩阵乘法与线性变换

矩阵乘法实际上就是线性方程组的线性变换，将一个变量关于另一个变量的关系式代入原方程组，得到与另一个变量的关系。

$\begin{cases}
    y_1=a_{11}x_1+a_{12}x_2+\cdots+a_{1s}x_s \\
    \cdots \\
    y_m=a_{m1}x_1+a_{m2}x_2+\cdots+a_{ms}x_s
\end{cases}\begin{cases}
    x_1=b_{11}t_1+b_{12}t_2+\cdots+b_{1n}t_n \\
    \cdots \\
    x_s=b_{s1}t_1+b_{s2}t_2+\cdots+b_{sn}t_n
\end{cases}$

原本是线性方程分别是$y$与$x$和$x$与$t$的关系式，而如果将$t$关于$x$的关系式代入$x$关于$y$的关系式中，就会得到$t$关于$y$的关系式：

$\begin{cases}
    y_1=a_{11}(b_{11}t_1+\cdots+b_{1n}t_n)+\cdots+a_{1s}(b_{s1}t_1+b_{s2}t_2+\cdots+b_{sn}t_n) \\
    \cdots \\
    y_m=a_{m1}(b_{11}t_1+\cdots+b_{1n}t_n)+\cdots+a_{ms}(b_{s1}t_1+b_{s2}t_2+\cdots+b_{sn}t_n)
\end{cases}$

$=\begin{cases}
    y_1=(a_{11}b_{11}+\cdots+a_{1s}b_{s1})t_1+\cdots+(a_{11}b_{1n}+\cdots+a_{1s}b_{sn})t_n \\
    \cdots \\
    y_m=(a_{m1}b_{11}+\cdots+a_{ms}b_{s1})t_1+\cdots+(a_{m1}b_{1n}+\cdots+a_{ms}b_{sn})t_m
\end{cases}$ 

这可以看作上面两个线性方程组相乘，也可以将线性方程组表示为矩阵，进行相乘就得到乘积，从而了解矩阵乘积与线性方程组的关系：

$\left(\begin{array}{ccc}
    a_{11} & \cdots & a_{1s} \\
    \vdots & \ddots & \vdots \\
    a_{m1} & \cdots & a_{ms}
\end{array}\right)_{m\times s}\left(\begin{array}{ccc}
    b_{11} & \cdots & a_{1n} \\
    \vdots & \ddots & \vdots \\
    b_{s1} & \cdots & b_{sn}
\end{array}\right)_{s\times n}$

$=\left(\begin{array}{ccc}
    a_{11}b_{11}+\cdots+a_{1s}b_{s1} & \cdots & a_{11}b_{1n}+\cdots+a_{1s}b_{sn} \\
    \vdots & \ddots & \vdots \\
    a_{m1}b_{11}+\cdots+a_{ms}b_{s1} & \cdots & a_{m1}b_{1n}+\cdots+a_{ms}b_{sn}
\end{array}\right)_{m\times n}\text{。}$

### 线性方程组的解

对于一元一次线性方程：$ax=b$：

- 当$a\neq 0$时，可以解得$x=\dfrac{b}{a}$。
- 当$a=0$时，若$b\neq 0$时，无解，若$b=0$时，无数解。

当推广到多元一次线性方程组：$Ax=b$，如何求出$x$这一系列的$x$的解？

从数学逻辑上看，已知多元一次方程，有$m$个约束方程，有$n$个未知数，假定$m\leqslant n$。

当$m<n$时，就代表有更多的未知变量不能被方程约束，从而有$n-m$个自由变量，所以就是无数解，解组中其他解可以由自由变量来表示。无穷多解需要一个解来代表其他解，这个解就是**基础解系**。

当$m=n$时代表约束与变量数量相等，此时又要分三种情况。

当所有的约束条件其中存在线性相关，即一部分约束条件可以由其他约束表示，则代表这部分约束条件是没用的，实际上的约束条件变少，从而情况等于$m<n$，结果是无数解。

当所有的约束条件不存在线性相关，但是一部分约束条件互相矛盾，则约束条件下就无法解出解，从而结果是无实数解。

当所有的约束条件不存在线性相关，且相互之间不存在矛盾情况，这时候才会解出一个实数解，从而结果是有唯一实解。

若使用矩阵来解决线性方程组的问题，其系数矩阵$A_{m\times n}$。

对于$A\neq O$，则$Ax=b$，若存在一个矩阵$B_{n\times n}$类似$\dfrac{1}{a}$，使得$BAx=Bb$，解得$Ex=x=Bb$，这个$B$就是$A$的逆矩阵。

对于$A=O$即不可逆，需要判断$b$是否为0，若不是则无实数解，若是则无穷解，这种判断需要用到增广矩阵，需要用到矩阵的秩判断。

取自由变量时必须要保证取完后的矩阵行列式不为0，否则自由变量不能表示其他向量。

### 线性方程组的矩阵解表示

已知对于线性方程组$\begin{cases}
    a_{11}x_1+\cdots+a_{1n}x_n=b_1 \\
    \cdots \\
    a_{m1}x_1+\cdots+a_{mn}x_n=b_n
\end{cases}$。

按乘积表示为$A_{m\times n}x_{n\times 1}=b_{m\times 1}$，然后将$A$按列分块，$x$按行分块：

$(a_1,a_2,\cdots,a_n)\left(\begin{array}{c}
    x_1 \\
    x_2 \\
    \vdots \\
    x_n
\end{array}\right)=b\text{，}\left(\begin{array}{c}
    a_{11} \\
    a_{21} \\
    \vdots \\
    a_{m1}
\end{array}\right)x_1+\cdots+\left(\begin{array}{c}
    a_{1n} \\
    a_{2n} \\
    \vdots \\
    a_{mn}
\end{array}\right)x_n=\left(\begin{array}{c}
    b_1 \\
    b_2 \\
    \vdots \\
    b_m
\end{array}\right)\text{。}$

这三种都是解的表示方法。

## 具体线性方程

### 齐次方程组

即$Ax=0$。其中$A$有$m$行$n$列。

#### 有解条件

必有一个零解。

有解条件讨论是否列满秩问题，即方程组是否能约束全部变量。

对系数矩阵进行行变换，若$r(A)=m$，即使行满秩若$m<n$则列不满秩，那么还是无法约束所有变量；若$r(A)=n$，即使行不满秩但是列满秩，所以还是能约束所有变量。

当$r(A)=n$时，即$\alpha_1,\alpha_2,\cdots,\alpha_n$线性无关，则方程组有唯一零解。

当$r(A)=r<n$时，即$\alpha_1,\alpha_2,\cdots,\alpha_n$线性相关，则方程具有无穷多个非零解，具有$n-r$个线性无关解（自由变量）。

#### 解的性质

若$A\xi_1=0$，$A\xi_2=0$，则$A(k_1\xi_1+k_2\xi_2)=0$。

#### 解的结构

基础解系\textcolor{violet}{**定义：**}假如$\xi_1,\xi_2,\cdots,\xi_{n-r}$满足：\ding{172}是方程组$Ax=0$的解；\ding{173}线性无关；\ding{174}方程组$Ax=0$的任一解均可由$\xi_1,\xi_2,\cdots,\xi_{n-r}$线性表出，则称$\xi_1,\xi_2,\cdots,\xi_{n-r}$为$Ax=0$的**基础解系**。

当$r(A)<n$时讨论基础解系。

通解\textcolor{violet}{**定义：**}设$\xi_1,\xi_2,\cdots,\xi_{n-r}$是$Ax=0$的基础解系，则$k_1\xi_1+k_2\xi_2+\cdots+k_{n-r}\xi_{n-r}$是方程组$Ax=0$的通解，$k_1,k_2,\cdots,k_{n-r}$为任意常数。

#### 求解过程

- 将系数矩阵$A$作为**初等行变换**后化为阶梯形矩阵或最简阶梯形矩阵$B$，因为初等行变换将方程组化为同解方程组，所以$Ax=0$与$Bx=0$同解，只需解$Bx=0$，设$r(A)=r$。其中$A$为$m$行$n$列，$m$为约束方程组个数，$n$为变量个数。
- 在$B$中按列找到一个秩为$r$的子矩阵，即在每排阶梯都选出一列组合成子矩阵，则剩余列位置的未知数就是自由变量。（极大线性无关组）
- 按基础解析定义求出$\xi_1,\xi_2,\cdots,\xi_{n-r}$，并写出通解。

**例题：**求齐次线性方程组$\left{\begin{array}{l}
    x_1+x_2-3x_4-x_5=0 \\
    x_1-x_2+2x_3-x_4=0 \\
    4x_1-2x_2+6x_3+3x_4-4x_5=0 \\
    2x_1+4x_2-2x_3+4x_4-7x_5=0
\end{array}\right.$的通解。

解：系数矩阵$A=\left(\begin{array}{ccccc}
    1 & 1 & 0 & -3 & -1 \\
    1 & -1 & 3 & -1 & 0 \\
    4 & -2 & 6 & 3 & -4 \\
    2 & 4 & -2 & 4 & -7
\end{array}\right)$，然后对其行变换，得到：

$=\left(\begin{array}{ccccc}
    1 & 1 & 0 & -3 & -1 \\
    0 & -2 & 2 & 2 & 1 \\
    0 & 0 & 0 & 3 & -1 \\
    0 & 0 & 0 & 0 & 0
\end{array}\right)=\left(\begin{array}{ccccc}
    1 & 0 & 1 & 0 & -\dfrac{7}{6}  \\
    0 & 1 & -1 & 0 & -\dfrac{5}{6}  \\
    0 & 0 & 0 & 1 & -\dfrac{1}{3} \\
    0 & 0 & 0 & 0 & 0
\end{array}\right)$，$r(A)=3$。

然后找子矩阵，第一台阶选$C_1$，第二台阶选$C_2$或$C_3$，第三台阶选$C_4$或$C_5$，随便找一个，如$(C_1,C_2,C_4)$为子矩阵，则$C_3$，$C_5$所代表的未知数$x_3$，$x_5$就是自由变量。

所以选择两个分量$\xi_1=(\xi_{11},\xi_{12},\xi_{13},\xi_{14},\xi_{15})^T$和$\xi_2=(\xi_{21},\xi_{22},\xi_{23},\xi_{24},\xi_{25})^T$作为基础解系。

因为此时选择$x_3$，$x_5$为自由变量，所以$x_3$和$x_5$所对应的$\xi_{13}$、$\xi_{15}$、$\xi_{23}$、$\xi_{25}$可以任意取，但是为了保证秩为2，所以让$\xi_{13}=1$、$\xi_{15}=0$、$\xi_{23}=0$、$\xi_{25}=1$。这四个分量组成的矩阵线性无关，原矩阵线性无关，延长矩阵线性无关，从而$\xi_1$和$\xi_2$必然线性无关。

所以此时已经给定两组解，一种是$\xi_1$的$x_3=1$，$x_5=0$，另一种是$\xi_2$的$x_3=0$，$x_5=1$，这样就只有三个未知数和三个方程，分别代入$A$矩阵所代表的方程组中（代入行阶梯矩阵就可以，不用代入最简行阶梯矩阵）：

$\left{\begin{array}{l}
    1\cdot x_1+1\cdot x_2+0\cdot x_3-3\cdot x_4-1\cdot x_5=0 \\
    0\cdot x_1-2\cdot x_2+2\cdot x_3+2\cdot x_4+1\cdot x_5=0 \\
    0\cdot x_1+0\cdot x_2+0\cdot x_3+3\cdot x_4-1\cdot x_5=0
\end{array}\right.$，分别代入：

$\xi_1$：$\left{\begin{array}{l}
    1\cdot x_1+1\cdot x_2+0\cdot1-3\cdot x_4-1\cdot0=0 \\
    0\cdot x_1-2\cdot x_2+2\cdot1+2\cdot x_4+1\cdot0=0 \\
    0\cdot x_1+0\cdot x_2+0\cdot1+3\cdot x_4-1\cdot0=0
\end{array}\right.$，$\xi_1=(-1,1,1,0,0)^T$。

$\xi_2$：$\left{\begin{array}{l}
    1\cdot x_1+1\cdot x_2+0\cdot0-3\cdot x_4-1\cdot1=0 \\
    0\cdot x_1-2\cdot x_2+2\cdot0+2\cdot x_4+1\cdot1=0 \\
    0\cdot x_1+0\cdot x_2+0\cdot0+3\cdot x_4-1\cdot1=0
\end{array}\right.$，$\xi_2=(7,5,0,2,6)^T$。

所以通解为$k_1\xi_1+k_2\xi_2=k_1(-1,1,1,0,0)^T+k_2(7,5,0,2,6)^T$。

### 非齐次方程组

即$Ax=b$，$b$为不全为0的列向量。

#### 有解条件

$A=[\alpha_1,\alpha_2,\cdots,\alpha_n]$，其中$\alpha_j=[a_{1j},a_{2j},\cdots,a_{mj}]^T$，$j=1,2,\cdots,n$。

当$r(A)\neq r([A,b])$时（$r(A)+1=r([A,b])$），即$b$不能被$A$线性表出，则方程组无解。

当$r(A)=r([A,b])=n$时，即$b$能被$A$线性表出，$A$线性无关，$[A,b]$线性相关，矩阵列满秩，则方程组有唯一解。

当$r(A)=r([A,b])=r<n$时，即$b$能被$A$线性表出，$A$线性相关，矩阵列降秩，则方程组有无穷多解。

#### 解的性质

若$\eta_1,\eta_2,\eta$是非齐次线性方程组$Ax=b$的解，$\xi$是对应齐次线性方程组$Ax=0$的解，则：

\ding{172}$\eta_1-\eta_2$是$Ax=0$的通解。

\ding{173}$k\xi+\eta$是$Ax=b$的解。

#### 求解过程

将系数矩阵和常数项矩阵合并为一个增广矩阵，对增广矩阵进行行变换变为阶梯形矩阵，求出对应齐次线性方程组的通解，最后假设一个非齐次线性方程组的特解。

- 写出$Ax=b$的导出方程组$Ax=0$并求出其通解$k_1\xi_1+k_2\xi_2+\cdots+k_{n-r}\xi_{n-r}$。
- 求出$Ax=b$的一个特解$\eta$。
- $Ax=b$的通解为$k_1\xi_1+k_2\xi_2+\cdots+k_{n-r}\xi_{n-r}+\eta$。

**例题：**求非齐次线性方程组$\left{\begin{array}{l}
    x_1+5x_2-x_3-x_4=-1 \\
    x_1-2x_2+x_3+3x_4=3 \\
    3x_1+8x_2-x_3+x_4=1 \\
    x_1-9x_2+3x_3+7x_4=7
\end{array}\right.$的通解。

解：对方程组提取出增广矩阵并进行行变换：

$\left(\begin{array}{c:c}
    \begin{matrix}
        1 & 5 & -1 & -1 \\
        1 & -2 & 1 & 3 \\
        3 & 8 & -1 & 1 \\
        1 & -9 & 3 & 7
    \end{matrix}&
    \begin{matrix}
        -1 \\
        3 \\
        1 \\
        7
    \end{matrix}
\end{array}\right)=\left(\begin{array}{c:c}
    \begin{matrix}
        1 & 5 & -1 & -1 \\
        0 & -7 & 2 & 4 \\
        0 & 0 & 0 & 0 \\
        0 & 0 & 0 & 0
    \end{matrix}&
    \begin{matrix}
        -1 \\
        4 \\
        0 \\
        0
    \end{matrix}
\end{array}\right)$。

然后求齐次方程的通解：找两列作为子矩阵，如$x_1$，$x_2$，则$x_3$，$x_4$作为自由变量，设两个$\xi_1=(\xi_{11},\xi_{12},1,0)^T$和$\xi_2=(\xi_{21},\xi_{22},0,1)^T$。

解得$\xi_1=(-3,2,7,0)^T$，$\xi_2=(-13,4,0,7)^T$（为了得到整数通解都乘了7）。

通解为$k_1\xi_1+k_2\xi_2=k_1(-3,2,7,0)^T+k_2(-13,4,0,7)^T$。

然后求其非齐次的特解，让两个自由变量为0减少计算，即$\eta=(\eta_1,\eta_2,0,0)^T$代入方程得到$\eta=\left(\dfrac{13}{7},-\dfrac{4}{7},0,0\right)^T$。

所以通解为$k_1(-3,2,7,0)^T+k_2(-13,4,0,7)^T+\left(\dfrac{13}{7},-\dfrac{4}{7},0,0\right)^T$。

\textcolor{orange}{注意：}通解的向量可以同乘一个数，因为其表示的是一个关系而不是具体数，但是特解不能同乘一个数，因为其表示的是一个具体的数。

### 克拉默法则

克拉默法则本来是矩阵中的运算法则，但是与方程组有更密切的关系，所以放到线性方程组中。

\textcolor{aqua}{**定理：**}若$Ax=b$的系数矩阵$A$的行列式$\vert A\vert\neq0$，则方程有唯一解，且$x_i=\dfrac{\vert A_i\vert}{\vert A\vert}$，其中$A_i$为把系数矩阵$A$的第$i$列的元素用方程组右侧的常数项代替后所得到的$n$阶矩阵。

## 抽象线性方程

### 解的判定

$Ax=0$，总有解，至少有零解。

$A_{m\times n}x=0$，当$r(A)=n$时，只有零解；当$r(A)<n$时，无穷多解。

$A_{m\times n}x=b$时，当$r(A)=r([A,b])+1\neq r([A,b])$时，无解；当$r(A)=r([A,b])=n$时，有唯一解；当$r(A)=r([A,b])=r<n$时，无穷多解。

当$Ax=0$只有零解时，$r(A)=n$，当$Ax=0$有无穷多解时，$r(A)=r<n$，都不能判定$r(A)$与$r([A,b])$的关系，若以$Ax=b$可能有解也可能无解。

当$Ax=b$有唯一解时，$r(A)=r([A,b])=n$，所以$Ax=0$列满秩，只有零解。

当$Ax=b$有无穷多解时，$r(A)=r([A,b])=r<n$，则$Ax=0$有无穷多解。

当$A$行满秩，则$r(A)=r([A,b])$，则$Ax=\beta$必有解，因为原来无关，延长无关。

所以已知非齐次解情况能推出齐次解情况，但是反之不能。

### 解的性质

非齐次通解=齐次的通解+非齐次一个特解。

**例题：**$r(A_{4\times4})=2$，$\eta_1,\eta_2,\eta_3$为$Ax=b$的三个解向量，其中具有如下关系：

$\left{\begin{array}{l}
    \eta_1-\eta_2=(-1,0,3,-4)^T \\
    \eta_1+\eta_2=(3,2,1,-2)^T \\
    \eta_3+2\eta_2=(5,1,0,3)^T
\end{array}\right.$，求$Ax=b$的通解。

解：$s=n-r(A)=4-2=2$，所以通解的基础解系中有两个分量$\xi_1$和$\xi_2$。

所以需要解$Ax=0$，又存在三个解向量，所以$A\eta_1=A\eta_2=A\eta_3=b$，所以$A(\eta_1-\eta_2)=0$，所以$\eta_1-\eta_2=(-1,0,3,-4)^T$就是其中一个解，所以令$\xi_1=\eta_1-\eta_2=(-1,0,3,-4)^T$。

然后根据所给出的$\eta$进行凑，$A(\eta_1+\eta_2)=2b=A(3,2,1,-2)^T$，$A(\eta_3+2\eta_2)=3b=A(5,1,0,3)^T$。所以$3A(\eta_1+\eta_2)-2A(\eta_3+2\eta_2)=0$，所以$A(3(\eta_1+\eta_2)-2(\eta_3+2\eta_2))=0$，所以令$\xi_2=3(\eta_1+\eta_2)-2(\eta_3+2\eta_2)=(-1,4,3,-12)^T$。

最后找一个特解，$\because A(\eta_1+\eta_2)=2b$，$\therefore A\left(\dfrac{\eta_1+\eta_2}{2}\right)=b$，$\dfrac{\eta_1+\eta_2}{2}=\left(\dfrac{3}{2},1,\dfrac{1}{2},-1\right)^T$就是一个特解。

所以通解为$k_1(-1,0,3,-4)^T+k_2(-1,4,3,-12)^T+\left(\dfrac{3}{2},1,\dfrac{1}{2},-1\right)^T$

### 基础解系

对于$A_{m\times n}x=0$，$r(A)=r$，若向量组$\alpha_1,\alpha_2,\cdots,\alpha_s$满足：\ding{172}$A\alpha_i=0$，$i=1,2,\cdots,s$；\ding{173}$\alpha_1,\alpha_2,\cdots,\alpha_s$线性无关；\ding{174}$s=n-r$，则称$\alpha_1,\alpha_2,\cdots,\alpha_s$为$Ax=0$的基础解系。

**例题：**设$\xi_1,\xi_2,\xi_3$是方程组$Ax=0$的基础解系，则下列向量组也是方程组$Ax=0$的基础解系的是()。

$A.\xi_1-\xi_2$，$\xi_2-\xi_3$，$\xi_3-\xi_1$$B.\xi_1+\xi_2$，$\xi_2-\xi_3$，$\xi_3+\xi_1$

$C.\xi_1+\xi_2-\xi_3$，$\xi_1+2\xi_2+\xi_3$，$2\xi_1+3\xi_2$$D.\xi_1+\xi_2$，$\xi_2+\xi_3$，$\xi_3+\xi_1$

解：需要判断基础解系是否线性无关，需要对应的行列式值非0。

对于$D$：$(\xi_1+\xi_2$，$\xi_2+\xi_3$，$\xi_3+\xi_1)=(\xi_1,\xi_2,\xi_3)\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    1 & 1 & 0 \\
    0 & 1 & 1
\end{array}\right)\neq0$，所以$D$线性无关，从而为基础解系。

**例题：**设$\xi_1=[1,-2,3,1]^T$，$\xi_2=[2,0,5,-2]^T$是齐次线性方程组$A_{3\times4}x=0$的解，且$r(A)=2$，则下列向量中是其解向量的是()。

$A.\alpha_1=[1,-2,3,2]^T$$B.\alpha_2=[0,0.5,-2]^T$

$C.\alpha_3=[-1,-6,-1,7]^T$$D.\alpha_4=[1,6,1,6]^T$

解：若$\xi_1$和$\xi_2$为$Ax=0$的基，所以$\xi_1$和$\xi_2$应该能表示其解向量。

所以将$\xi_1$和$\xi_2$与$\alpha_1,\alpha_2,\alpha_3,\alpha_4$分别联立为矩阵，进行初等行变换，查看是否有解，即新增广矩阵必须秩为2。

$ABD$选项增广矩阵的秩都为3，所以不能表示，而只有$C$的为2，所以$C$可以表示。

### 系数矩阵列向量与解

对于齐次方程而言，其解是让$A$的线性组合为零向量时线性组合的系数，对于非齐次而言解是$b$由$A$线性表出的表出系数。

所以方程的解就是描述列向量组之间数量关心的系数。

**例题：**已知$A=[\alpha_1,\alpha_2,\alpha_3,\alpha_4]$，其中$\alpha_1,\alpha_2,\alpha_3,\alpha_4$是四维列向量，且$\alpha_1=2\alpha_2+\alpha_3$，$r(A)=3$，若$\beta=\alpha_1+2\alpha_2+3\alpha_3+4\alpha_4$，求线性方程组$Ax=\beta$的通解。

解：$\because\alpha_1=2\alpha_2+\alpha_3$，$1\alpha_1-2\alpha_2-1\alpha_3+0\alpha_4=0$，即$A(1,-2,-1,0)^T=0$。

又$r(A_{4\times4})=4$，$s=n-r(A)=4-3=1$，$\therefore\xi=(1,-2,-1,0)^T$。

所以特解为$\beta$的系数：$(1,2,3,4)^T$，通解为$k(1,-2,-1,0)^T+(1,2,3,4)^T$。

## 公共解

### 待定系数法

- 求两个方程组解的交集部分。可以联立两个方程求解。
- 求出$A_{m\times n}x=0$的通解$k_1\xi_1+k_2\xi_2+\cdots+k_s\xi_s$，这些$k$本来是独立的，然后代入$B_{m\times n}x=0$，求出$k_i(i=1,2,\cdots,s)$之间的关系，再代回$A_{m\times n}x=0$的通解中就得到公共解。
- 给出$A_{m\times n}x=0$的通解与$B_{m\times n}x=0$的通解联立：$k_1\xi_1+k_2\xi_2+\cdots+k_s\xi_s=l_1\eta_1+l_2\eta_2+\cdots+l_s\eta_s=0$，能解出$k_i$和$l_i$。

这种方法可以求出公共解，不过比较麻烦。

如果已经给出原方程的基础解系而没有给出矩阵，则这个方法解出公共解较好。

**例题：**已知线性方程组$A=\left{\begin{array}{l}
    x_1+x_2=0 \\
    x_2-x_4=0
\end{array}\right.$，$B=\left{\begin{array}{l}
    x_1-x_2+x_3=0 \\
    x_2-x_3+x_4=0
\end{array}\right.$，求方程组的公共解。

解：$A=\left(\begin{array}{cccc}
    1 & 1 & 0 & 0 \\
    0 & 1 & 0 & -1
\end{array}\right)$，$B=\left(\begin{array}{cccc}
    1 & -1 & 1 & 0 \\
    0 & 1 & -1 & 1
\end{array}\right)$。

两个秩都为2，选择前两个分量为基子矩阵，后两个为通解分量。

$\xi_1=(0,0,1,0)^T$，$\xi_2=(-1,1,0,1)^T$，$\eta_1=(0,1,1,0)^T$，$\eta_2=(-1,-1,0,1)^T$。

$k_1\xi_1+k_2\xi_2=k_1(0,0,1,0)^T+k_2(-1,1,0,1)^T=(-k_2,k_2,k_1,k_2)^T$。

$l_1\eta_1+l_2\eta_2=l_1(0,1,1,0)^T+l_2(-1,-1,0,1)^T=(-l_2,l_1-l_2,l_1,l_2)^T$。

令$(-k_2,k_2,k_1,k_2)^T=(-l_2,l_1-l_2,l_1,l_2)^T$，所以解得$2k_2=k_1$。

公共解为$(-k_2,k_2,2k_2,k_2)^T=k_2(-1,1,2,1)^T$。

### 矩阵法

要求$A$和$B$的非零公共解，即求联立矩阵$\left(\begin{array}{c}
    A \\
    B
\end{array}\right)x=0$的非零解。对这个矩阵求出基础解系。

如果直接给出矩阵，则这种方法可以不用求出基础解系就能得到公共解。

## 同解

### 性质

若$A_{m\times n}x=0$和$B_{s\times n}x=0$有完全相同的解，就是同解方程组。

$\therefore r(A)=r(B)=r([A,B]^T)$。即行向量组等价。

$A$与$A^TA$同解。

### 代入法

先求一个方程组的通解，然后把这个通解代入到第二个方程组中，不用管$k$的取值（因为$k$为任意数，所以直接令其为0）直接求出对应参数。

**例题：**线性方程组$A=\left{\begin{array}{l}
    x_1+3x_3+5x_4=0 \\
    x_1-x_2-2x_3+2x_4=0 \\
    2x_1-x_2+x_3+3x_4=0
\end{array}\right.$，在其基础上加一个方程$B=\left{\begin{array}{l}
    x_1+3x_3+5x_4=0 \\
    x_1-x_2-2x_3+2x_4=0 \\
    2x_1-x_2+x_3+3x_4=0 \\
    4x_4+ax_2+bx_3+13x_4=0
\end{array}\right.$，$ab$满足什么条件，$AB$是同解方程组。

解：$B$在$A$的基础上增加一个方程，即多增加了约束，从而$B$的解一定为$A$的解的子集。所以只要$A$的解也满足$B$的解就是同解方程组。

$A=\left(\begin{array}{cccc}
    1 & 0 & 3 & 5 \\
    0 & -1 & -5 & -3 \\
    0 & 0 & 0 & -4
\end{array}\right)$，$s=n-r=4-3=1$，$\xi=(-3,-5,1,0)^T$，$k\xi=k(-3,-5,1,0)^T=(-3k,-5k,k,0)^T$。

所以这个对于$B$而言必然满足前三行，若要整体满足，就也要满足$B$的第四行，所以直接代入第四行：$4(-3k)+a(-5k)+bk+0=k(-12-5a+b)=0$。

又$k$为任意数，所以$-12-5a+b=0$，即$b=5a+12$。

**例题：**设$A$为$n$阶实矩阵，$A^T$是$A$的转置矩阵，证明方程组$\Lambda:Ax=0$和$\Upsilon:A^TAx=0$是同解方程组。

证明：若$\gamma$为$\Lambda$的唯一解，则$A\gamma=0$，则$A^TA\gamma=A^T0=0$，$\therefore\gamma$也为$\Upsilon$的解。

若$\eta$为$\Upsilon$的唯一解，则$A^TA\eta=0$，$\eta^TA^TA\eta=(A\eta)^TA\eta=\Vert A\eta\Vert^2=0$，所以$A\eta=0$，从而$\eta$也为$\Lambda$的解。

所以同解，所以其两个矩阵的基解等价。

\textcolor{aqua}{**定理：**}$r(A)=r(A^T)=r(A^TA)=r(AA^T)$。

> 源文件：`Math-master\linear-algebra\knowledge\5-similar\similar.tex`

主要包括特征值与特征向量，相似矩阵，对角矩阵。

这里的矩阵都是指方阵。

## 特征值与特征向量

### 定义

设$A$是$n$阶矩阵，$\lambda$是一个数，若存在$n$维非零列向量$\xi\neq0$，使得$A\xi=\lambda\xi$，则$\lambda$是$A$的特征值，$\xi$是$A$的对应于特征值$\lambda$的特征向量。

### 性质

#### 特征值性质

设$A=(a_{ij})_{n\times n}$，$\lambda_i$（$i=1,2,\cdots,n$）是$A$的特征值，则：

- $\sum\limits_{i=1}^n\lambda_i=\sum\limits_{i=1}^n=tr(A)$。主对角线元素和即矩阵的迹。
- $\prod\limits_{i=1}^n\lambda_i=\vert A\vert$。
- $f(A)\xi=f(\lambda)\xi$。
- $A^{-1}\xi=\dfrac{1}{\lambda}\xi$。
- $A^*\alpha=\dfrac{\vert A\vert}{\lambda}\xi$。

#### 特征向量性质

- $k$重特征值$\lambda$至多只有$k$个线性无关的特征向量。一共有$k$个特征向量。
- 若$\xi_1$和$\xi_2$是$A$的属于不同特征值$\lambda_1$和$\lambda_2$的特征向量，则$\xi_1$和$\xi_2$线性无关。
- 若$\xi_1$和$\xi_2$是$A$的属于同特征值$\lambda$的特征向量，则$k_1\xi_1+k_2\xi_2$（$k_1k_2$不同时为0）仍是$A$的属于特征值$\lambda$的特征向量。
- 若$A$可逆，则$A$、$A^{-1}$、$A^*$的特征向量相同。

证明性质二：利用定义法，首先$A\xi_1=\lambda_1\xi_1$，$A\xi_2=\lambda_2\xi_2$。

要证明两个特征向量线性无关，则证明$k_1\xi_1+k_2\xi_2=0$时$k_1=k_2=0$。

$Ak_1\xi_1+Ak_2\xi_2=k_1\lambda_1\xi_1+k_2\lambda_1\xi_2=0$。又$k_1\xi_1+k_2\xi_2=\lambda_1k_1\xi_1+\lambda_1k_2\xi_2=0$，

两式相减：$k_2(\lambda_2-\lambda_1)\xi_2=0$，且$\lambda_1\neq\Lambda_2$，$\xi_2\neq0$，$\therefore k_2=0$。

代入$k_1\xi_1+k_2\xi_2=0$，即$k_1\xi_1=0$，又$\xi_1\neq0$，$\therefore k_1=0$。

#### 特征值与特征向量

- 若特征值不相等，则特征向量线性无关。
- 若特征值相等，则特征向量可能线性相关也可能线性无关。

性质一是因为特征向量的性质而来。从几何来理解，特征向量表示的是矩阵变换中只有伸缩变换没有旋转变换的方向向量，特征值是这个方向的伸缩系数，一个方向当然只有一个伸缩系数。

#### 运算性质

$\because\lambda\xi-A\xi=0$，$\therefore(\lambda E-A)\xi=0$，又$\xi\neq0$，$\therefore(\lambda E-A)x=0$有非零解。

从而$\lambda E-A$所表示的方阵线性相关，为降秩，从而$\vert\lambda E-A\vert=0$。

其中$n-r(\lambda E-A)$的值就是特征向量中自由变量的个数。

$\vert\lambda E-A\vert=0$也称为特征方程或是特征多项式，解出的$\lambda_i$就是特征值。

将$\lambda_i$代回原方程求解。即$(\lambda E-A)x=0$有非零解，齐次方程只有唯一零解和无穷非零解两种结果，所以这里求出来的就是无穷非零解，所以只用求出解的基础解系即可。

根据极大线性无关组解出通解就是$\xi$，非线性无关组的变量设为自由变量（不能被约束的）用来表示其他变量。

如果没有行阶梯型，则对于一列全是0的变量就是自由变量。

### 运算

#### 具体型

\textcolor{aqua}{**定理：**}若矩阵$A$为对角线矩阵，则特征值为对角线上元素。

\textcolor{aqua}{**定理：**}若$n$阶矩阵$A$行或列对应成比例，即$r(A)=1$，则$\lambda_1=\lambda_2=\cdots=\lambda_{n-1}=0$，$\lambda_n=tr(A)$。

\textcolor{orange}{注意：}特征向量因为要求不为0，所以需要$k\neq0$。

\textcolor{orange}{注意：}得到多重特征值时要全部写出，$\lambda_1=\lambda_2=\cdots=\lambda_n=\lambda$。

**例题：**求$A=\left(\begin{array}{ccc}
    2 & -2 & 0 \\
    -2 & 1 & -2 \\
    0 & -2 & 0
\end{array}\right)$的特征值与特征向量。

$\vert\lambda E-A\vert=\left|\begin{array}{ccc}
    \lambda_2 & 2 & 0 \\
    2 & \lambda-1 & 2 \\
    0 & 2 & \Lambda
\end{array}\right|=(\lambda-2)(\lambda-1)\lambda-4\lambda-4(\lambda-2)=\lambda^3-3\lambda^2-6\lambda+8=(\lambda+2)(\lambda-1)(\lambda-4)=0$。

$\therefore\lambda_1=-2$，$\lambda_2=1$，$\lambda=4$。

当计算$\vert\lambda E-A\vert$时往往难点就是从多项式中解出$\lambda$，对于$f(\lambda)=a_k\lambda^k+\cdots+a_1\lambda+a_0=0$，可以使用试根法：

- 若$a_0=0$，$\lambda=0$就是其根。
- 若$a_k+\cdots+a_1+a_0=0$，$\lambda=1$就是其根。
- 若$a_0+a_2+\cdots+a_{2k}=a_1+a_3\cdots+a_{2k-1}$，$\lambda=-1$就是其根。
- 若$a_k=1$，且系数都是整数，则有理根是整数，且均为$a_0$的因子。

对于第四个，如$\lambda^3-4\lambda^2+3\lambda+2=0$，2的因子为$\pm1$和$\pm2$，分别代入得到一根为2。

#### 抽象型

- 利用定义，寻找$A\xi=\lambda\xi$，$\xi\neq0$，$\lambda$是$A$的特征值，$\xi$是$A$属于$\lambda$的特征向量。
- 根据$\vert\lambda E-A\vert=0$计算出对应的$\lambda$值，再计算$\xi$的值。

| 矩阵 | $A$ | $kA$ | $A^k$ | $f(A)$ | $A^{-1}$ | $A^*$ | $P^{-1}AP$ | $A^T$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 特征值 | $\lambda$ | $k\lambda$ | $\lambda^k$ | $f(\lambda)$ | $\lambda^{-1}$ | $\vert A\vert/\lambda$ | $\lambda$ | $\lambda$ |
| 特征向量 | $\xi$ | $\xi$ | $\xi$ | $\xi$ | $\xi$ | $\xi$ | $P^{-1}\xi$ | 无关 |
 

**例题：**设$A$为$n$阶矩阵，且$A^T=A$（此时$A$就是幂等矩阵）。

(1)求$A$的特征值可能的取值。

(2)证明$E+A$是可逆矩阵。

(1)解：$\because A^2=A$，$\therefore f(A)=A^2-A=0$，$f(\lambda)=\lambda^2-\lambda=0$，$\lambda_1=0$，$\lambda_2=1$。

值得注意的是这里求的$\lambda$是可能的取值，因为不同的矩阵特征值不同，只有通过$\vert\lambda E-A\vert=0$的值才是真实的特征值。

## 相似理论

特征值和特征向量应用于矩阵的相似。

### 矩阵相似

#### 定义

\textcolor{violet}{**定义：**}设$A,B$是两个$n$阶方阵，若存在$n$阶可逆矩阵$P$，使得$P^{-1}AP=B$，则称$A$相似于$B$，记为$A\sim B$。

其实就是对矩阵进行初等变换。

#### 性质

相似的性质：

- 反身性：$A\sim A$。
- 对称性：若$A\sim B$，则$B\sim A$。
- 传递性：若$A\sim B$，$B\sim C$，则$A\sim C$。

相似与其他部分的关系。

- 若$A\sim B$，$r(A)=r(B)$，$\vert A\vert=\vert B\vert$，$\vert\lambda E-A\vert=\vert\lambda E-B\vert$，$tr(A)=tr(B)$，$AB$具有相同的特征值。但是反之不能推出。
- 若$A\sim B$，$AB\sim BA$，$A^2=B^2$。
- 若$A\sim B$，$A^m\sim B^m$，$f(A)\sim f(B)$。
- 若$A\sim B$，且$A$可逆，则$A^{-1}\sim B^{-1}$，$f(A^{-1})\sim f(B^{-1})$。
- 若$A\sim B$，$A^T\sim B^T$，$A^*\sim B^*$。

### 可逆矩阵相似对角化

#### 定义

\textcolor{violet}{**定义：**}设$n$阶矩阵$A$，若存在$n$阶可逆矩阵$P$，使得$P^{-1}AP=\Lambda$，其中$\Lambda$为对角矩阵（纯量阵，即对角线元素不全为0，其他元素全为0），则称$A$可**相似对角化**，记为$A\sim\Lambda$，称$\Lambda$是$A$的**相似标准形**。

为什么要选择$\Lambda$？，因为对角矩阵计算非常简单，只需要对对角线元素进行运算就可以了。

#### 对角化条件

$\because P^{-1}AP=\Lambda$，$AP=P\Lambda$，将$P$拆解为列向量组合：

$A(\xi_1,\xi_2,\cdots,\xi_n)=(\xi_1,\xi_2,\cdots,\xi_n)\left(\begin{array}{cccc}
    \lambda_1 \\
     & \lambda_2 \\
     & & \ddots \\
     & & & \lambda_n
\end{array}\right)$

$(A\xi_1,A\xi_2,\cdots,A\xi_n)=(\lambda_1\xi_1,\lambda_2\xi_2,\cdots,\lambda_n\xi_n)$，$A\xi_i=\lambda_i\xi_i$，$i=1,2,\cdots,n$。

由于$P$可逆，从而$\xi$线性无关，$\xi\neq0$，$\xi$为特征向量，$\lambda$是特征值。

$A\sim\Lambda$的充要条件是：\ding{172}$A$有$n$个线性无关的特征向量；\ding{173}$A$对应每个$k_i$重特征值都有$k_i$个线性无关的特征向量。

$A\sim\Lambda$的充分条件是：\ding{172}$n$解矩阵$A$有$n$个不同的特征值；\ding{173}$A$为实对称方阵。（$A$可相似对角化不能反推这两个结论）

**例题：**判断$A=\left(\begin{array}{ccc}
    1 & -2 & 1 \\
    2 & -4 & 2 \\
    1 & -2 & 1
\end{array}\right)$是否可以相似对角化。

解：因为$A$，对应行成比例，所以$\lambda_1=\lambda_2=0$，$\lambda_3=1-4+1=-2$。

有两个不同的特征值，无法判断有多少个不同的特征向量，将特征值代回到$(\lambda E-A)x=0$。首先代入0：

$(0E-A)x=0$，$Ax=0$，$\left(\begin{array}{ccc}
    1 & -2 & 1 \\
    2 & -4 & 2 \\
    1 & -2 & 1
\end{array}\right)=\left(\begin{array}{ccc}
    1 & -2 & 1 \\
    0 & 0 & 0 \\
    0 & 0 & 0
\end{array}\right)$，$s=n-r=2$，所以有两个基础解系向量。

所以一共有三个线性无关的特征向量，从而可以相似对角化。

#### 步骤

- 求出$A$的所有特征值$\lambda$。
- 求出$A$的所有$\lambda$的特征向量$\xi$。
- 令$P=(\xi_1,\xi_2,\cdots,\xi_n)$，则$P^{-1}AP=\Lambda$。（$\xi$线性无关，$\vert P\vert\neq0$，$P$可逆）

**例题：**设$A=\left(\begin{array}{ccc}
    2 & 2 & -2 \\
    2 & 5 & -4 \\
    -2 & -4 & 5
\end{array}\right)$，求可逆矩阵$P$，使得$P^{-1}AP=\Lambda$。

解：$\vert\lambda E-A\vert=\left|\begin{array}{ccc}
    \lambda-2 & -2 & 2 \\
    2 & \lambda+5 & -4 \\
    -2 & -4 & \lambda+5
\end{array}\right|=0$，$(\lambda-1)^2(\lambda-10)=0$。

$\therefore\lambda_1=\lambda_2=1$，$\lambda_3=10$。

当$\lambda_1=\lambda_2=1$时，$(E-A)x=0$，$\left|\begin{array}{ccc}
    -1 & -2 & 3 \\
    2 & 6 & -4 \\
    -2 & -4 & 6
\end{array}\right|$，$\xi_1=(-2,1,0)^T$，$\xi_2=(2,0,1)^T$。同理代入$\lambda_3=10$，$(10E-A)x=0$，$\xi_3=(1,2,-2)^T$。

令$P=(\xi_1,\xi_2,\xi_3)=\left(\begin{array}{ccc}
    -2 & 2 & 1 \\
    1 & 0 & 2 \\
    0 & 1 & -2
\end{array}\right)$，使得$P^{-1}AP=\left(\begin{array}{ccc}
    1 \\
     & 1 \\
     & & 10
\end{array}\right)$。

### 实对称矩阵相似对角化

由相似对角化的充分条件可知，实对称矩阵必然可以相似对角化。

#### 正交

\textcolor{violet}{**定义：**}若$\alpha=(a_1,a_2,\cdots,a_n)$，$\beta=(b_1,b_2,\cdots,b_n)$，则内积$(\alpha,\beta)=a_1b_1+a_2b_2+\cdots+a_nb_n$。

所以内积是一个数值。

单位化是保持向量方向不变，将其长度化为1。

正交化是指将线性无关向量系转化为正交系的过程。

#### 施密特正交化

将一个线性无关向量组变为一个标准正交向量组。

对于线性无关向量组$\alpha_1,\alpha_2,\cdots,\alpha_n$，令$\beta_1=\alpha_1$，$\beta_2=\alpha_2-\dfrac{<\alpha_2,\beta_1>}{<\beta_1,\beta_1>}\beta_1$，$\beta_3=\alpha_3-\dfrac{<\alpha_3,\beta_1>}{<\beta_1,\beta_1}\beta_1-\dfrac{<\alpha_3,\beta_2>}{<\beta_2,\beta_2>}\beta_2$，$\cdots$，$\beta_n=\alpha_n-\dfrac{<\alpha_n,\beta_1>}{<\beta_1,\beta_1>}\beta_1-\dfrac{<\alpha_n,\beta_2>}{<\beta_2,\beta_2>}\beta_2-\cdots-\dfrac{<\alpha_n,\beta_{n-1}}{<\beta_{n-1},\beta_{n-1}>}\beta_{n-1}$。其中$<n,n>$代表$n,n$的内积。

最后单位化：$\gamma_i=\dfrac{\beta_i}{\Vert\beta_i\Vert}$。

#### 定义

\textcolor{violet}{**定义：**}$A^T=A$则$A$就是对称矩阵，若$A$的元素都是实数，则$A$是实对称矩阵。

- $A$是实对称矩阵，则$A$的特征值是实数，特征向量是实向量。
- $A$是实对称矩阵，则其属于不同特征值的特征向量相互正交（线性无关）。
- $A$是实对称矩阵，必然相似于对角矩阵，必与$n$个线性无关的特征向量$\xi_1,\xi_2,\cdots,\xi_n$，即必有可逆矩阵$P=[\xi_1,\xi_2,\cdots,\xi_n]$使得$P^{-1}AP=\Lambda$，且存在正交矩阵$Q$，使得$Q^{-1}AQ=Q^TAQ=\Lambda$，所以$A$与$\Lambda$正交相似。（正交：$A^TA=E$）

证明性质二：已知实对称矩阵$A^T=A$。

令$Ax_1=\lambda_1x_1$，$Ax_2=\lambda_2x_2$，$\lambda_1\neq\lambda_2$。对于第一个式子左乘$x_2^T$：

$x_2^TAx_1=x_2^T\lambda_1x_1$，$x_2^TA^Tx_1=\lambda_1x_2^Tx_1$，$(Ax_2)^Tx_1=\lambda_1x_2^Tx_1$，代入$Ax_2=\lambda_2x_2$：

$(\lambda_2x_2)^Tx_1=\lambda_1x_2^Tx_1$，$\lambda_2x_2^Tx_1=\lambda_1x_2^Tx_1$，$(\lambda_2-\lambda_1)x_2^Tx_1=0$，$x_2^Tx_1=0$。

即$(x_2,x_1)=0$，从而$x_1$与$x_2$正交。

#### 步骤

对于实对称矩阵，一定存在$P$，所以一般而言还会考求正交单位化的$Q$，步骤如下：

- 求出$A$的所有特征值$\lambda$。
- 求出$A$的所有$\lambda$的特征向量$\xi$。
- 将$(\xi_1,\xi_2,\cdots,\xi_n)$正交化、单位化为$(\eta_1,\eta_2,\cdots,\eta_n)$。
- 令$Q=(\eta_1,\eta_2,\cdots,\eta_n)$，则$Q^{-1}AQ=Q^TAQ=\Lambda$。

**例题：**设$A=\left(\begin{array}{ccc}
    2 & 2 & -2 \\
    2 & 5 & -4 \\
    -2 & -4 & 5
\end{array}\right)$，求正交矩阵$Q$，使得$Q^{-1}AQ=\Lambda$。

解：这个题基本上跟上面的例题一致，只是将可逆矩阵改成了正交矩阵。

所以得到三个特征向量：$\xi_1=(-2,1,0)^T$，$\xi_2=(2,0,1)^T$，$\xi_3=(1,2,-2)^T$。

实对称矩阵不同特征值的特征向量必然相互正交，从而$\xi_1\perp\xi_3$，$\xi_2\perp\xi_3$。

而$\xi_1$与$\xi_2$特征值相同从而不一定正交，$(\xi_1,\xi_2)=-4\neq0$，所以并不正交。

令$\eta_1=\xi_1=(-2,1,0)^T$，$\eta_2=\xi_2-\dfrac{(\xi_2,\eta_1)}{(\eta_1,\eta_1)}\eta_1=(2,0,1)^T-\dfrac{-4}{5}(-2,1,0)^T$。

$\therefore\eta_2=\left(\dfrac{2}{5},\dfrac{4}{5},1\right)^T$，取$\eta_2=(2,4,5)^T$，$\eta_1=(-2,1,0)^T$，$\eta_3=\xi_3=(1,2,-2)^T$。

单位化$\eta_1'=\dfrac{\sqrt{5}}{5}(-2,1,0)^T$，$\eta_2'=\dfrac{\sqrt{5}}{15}(2,4,5)^T$，$\eta_3'=\dfrac{1}{3}(1,2,-2)^T$。

令$Q=(\eta_1',\eta_2',\eta_3')$，使得$Q^{-1}AQ=Q^TAQ=\Lambda$。

> 源文件：`Math-master\linear-algebra\knowledge\6-quadratic-form\quadratic-form.tex`

## 二次型

### 定义

$n$元变量$x_1,x_2,\cdots,x_n$的二次齐次多项式：

$
\begin{array}{cr}
    f(x_1,x_2,\cdots,x_n)= & a_{11}x_1^2+2a_{12}x_1x_2+\cdots+2a_{1n}x_1x_n \\
    & +a_{22}x_2^x+\cdots+2a_{2n}x_2x_n \\
    & \cdots \\
    & +a_{nn}x_n^2
\end{array}
$

这就是**$n$元二次型**，简称**二次型**。

$\because x_ix_j=x_jx_i$，令$a_{ij}=a_{ji}$（$i,j=1,2,\cdots,n$），则$2a_{ij}x_ix_j=a_{ij}x_ix_j+a_{ji}x_jx_i$：

$f(x_1,x_2,\cdots,x_n)=a_{11}x_1^2+a_{12}x_1x_2+\cdots+a_{1n}x_1x_n+a_{21}x_2x_1+a_{22}x_2^2+a_{2n}x_2x_n+\cdots+a_{n1}x_nx_1+a_{n2}x_nx_2+\cdots+a_{nn}x_n^2$，这个式子就是完全展开式。

$f(x_1,x_2,\cdots,x_n)=\sum\limits_{i=1}^n\sum\limits_{j=1}^na_{ij}x_ix_j$，这个就是和式。

### 矩阵表示

二次型可以用矩阵来表示，即$f(x)=x^TAx$。其中$x$是列向量。

矩阵表示的重点就是找到中间的$A$，$A$是$f$的二次型矩阵。

方法是：$A$的主对角线元素$a_{ii}$是$x_i^2$的对应系数，$a_{ij}$与$a_{ji}$是混合项$x_ix_j$的系数的一半。

如一个二次型$f(x_1,x_2,x_3)=2x_1^2+5x_2^2+5x_3^2+4x_1x_2-4x_1x_3-8x_2x_3$

$=(x_1,x_2,x_3)\left(\begin{array}{ccc}
    2 & 2 & -2 \\
    2 & 5 & -4 \\
    -2 & -4 & 5
\end{array}\right)(x_1,x_2,x_3)^T$。

所以可以发现二次型矩阵就是一个对称矩阵，$A^T=A$，所以只要能写出二次型的就一定存在一个对称矩阵，就一定可以相似对角化。

## 标准形与规范形

\textcolor{violet}{**定义：**}若二次型中只含有平方项，没有混合项（交叉项，即所有交叉项的系数全部为0），形如$d_1x_1^2+d_2x_2^2+\cdots+d_nx_n^2$的二次型就是**标准形**。

\textcolor{violet}{**定义：**}若标准形中系数$d_i$仅为1，0，-1，即形如$x_1^2+\cdots+x_p^2-x_{p+1}^2-\cdots-x_{p+q}^2$的二次型称为**规范形**。

其实二次型的标准形与规范形就是相似理论中的可逆矩阵相似对角化与实对称矩阵相似对角化的方法。

### 合同变换

#### 线性变换

对于$n$元二次型$f(x_1,x_2,\cdots,x_n)$，若令$\left{\begin{array}{l}
    x_1=c_{11}y_1+c_{12}y_2+\cdots+c_{1n}y_n \\
    x_2=c_{21}y_1+c_{22}y_2+\cdots+c_{2n}y_n \\
    \cdots \\
    x_n=c_{n1}y_1+c_{n2}y_2+\cdots+c_{nn}y_n
\end{array}\right.$

记$x=(x_1,x_2,\cdots,x_n)$，$C=\left(\begin{array}{cccc}
    c_{11} & c_{12} & \cdots & c_{1n} \\
    c_{21} & c_{22} & \cdots & c_{2n} \\
    \vdots & \vdots & \ddots & \vdots \\
    c_{n1} & c_{n2} & \cdots & c_{nn}
\end{array}\right)$，$y=(y_1,y_2,\cdots,y_n)$，则上式写为$x=Cy$称为$y_1,y_2,\cdots,y_n$到$x_1,x_2,\cdots,x_n$的**线性变换**。

若线性变换的系数矩阵$C$可逆，即$\vert C\vert\neq0$，则称为**可逆线性变换**。

若$f(x)=x^TAx$，令$x=Cy$，则$f(x)=(Cy)^TA(Cy)=y^T(C^TAC)y$，记$B=C^TAC$，则$f(x)=y^TBy=g(y)$，此时二次型$f(x)=x^TAx$通过线性变换$x=Cy$得到一个新二次型$g(y)=y^TBy$。即将二次型用$x$表示换成用$y$表示。

$x^TAx=y^TBy$这种改变表示方法的变换就是合同变换。

#### 定义

\textcolor{violet}{**定义：**}二次型$f(x)$与$g(y)$的系数矩阵$A$与$B$满足$B=C^TAC$，这种关系就是**合同变换**。

设$AB$为$n$阶实对称矩阵，若存在可逆矩阵$C$，使得$C^TAC=B$，则称$AB$**合同**，记为$A\simeq B$，此时$f(x)$与$g(x)$为**合同二次型**。

若二次型$f(x)=x^TAx$合同与标准形$d_1x_1^2+d_2x_2^x+\cdots+d_nx_n^2$或合同于规范形$x_1^2+\cdots+x_p^2-x_{p+1}^2-\cdots-x_{p+q}^2$，则称$d_1x_1^2+d_2x_2^x+\cdots+d_nx_n^2$为$f(x)$的**合同标准形**或**合同规范形**。

#### 性质

- 反身性：$A\simeq A$。取$C=E$。
- 对称性：$A\simeq B$，$B\simeq A$。$A\simeq B$则$C^TAC=B$，$(C^T)^{-1}C^TACC^{-1}=(C^T)^{-1}BC^{-1}$，$A=(C^{-1})^TAB^{-1}$。
- 传递性：$A\simeq B$，$B\simeq C$，$A\simeq C$。
- $A\simeq B$，$r(A)=r(B)$。$C^TAC=B$，矩阵左右乘一个可逆矩阵，秩不变。
- $A\simeq B$，$A^T=A\Leftrightarrow B^T=B$。$B^T=B$，即$(C^TAC)^T=C^TAC$，$C^TA^TC=C^TAC$，$(C^T)^{-1}C^TA^TCC^{-1}=(C^T)^{-1}C^TACC^{-1}$，$A^T=A$。
- $A\simeq B$，$AB$可逆，则$A^{-1}\simeq B^{-1}$。
- $A\simeq B$，$A^T\simeq B^T$。

### 配方法

也称为拉格朗日配方法。配方法与前面的特征值、相似、正交理论无关，是通过配方找到一个可逆的合同矩阵。

任何二次型均可通过配方法（做可逆线性变换）化为标准形与规范形，即对于任何实对称矩阵$A$，必存在可逆矩阵$C$，使得$C^TAC=\Lambda$，其中：

$\Lambda=\left(\begin{array}{cccc}
    d_1 \\
     & d_2 \\
     & & \ddots \\
     & & & d_n
\end{array}\right)$或$\Lambda=\left(\begin{array}{ccccccccc}
    A \\
     & B \\
     & & C \\
\end{array}\right)$，$A=\left(\begin{array}{ccc}
    1 \\
     & \ddots \\
     & & 1 \\
\end{array}\right)$，$B=\left(\begin{array}{ccc}
    -1 \\
     & \ddots \\
     & & -1 \\
\end{array}\right)$，$C=\left(\begin{array}{ccc}
    0 \\
     & \ddots \\
     & & 0 \\
\end{array}\right)$。

一个二次型可以通过相似对角化来求矩阵$\lambda$和$\xi$来化成标准形或规范形，而也可以通过配方法来更简单得到。

配方法的核心：将某个变量的平方项与其混合项一次性配称一个完全平方。

### 正交变换法

是对实对称矩阵相似对角化的正交变换的延申。

任何二次型均可通过正交变换法化为标准形（规范形不一定能表示出），即对于任何实对称矩阵$A$，必存在正交矩阵$Q$，使得$Q^TAQ=Q^{-1}AQ=\Lambda$，其中$\Lambda=\left(\begin{array}{cccc}
    \lambda_1 \\
     & \lambda_2 \\
     & & \ddots \\
     & & & \lambda_n
\end{array}\right)$。

二次型正交变换法基于实对称矩阵相似对角化：

- 求出$A$的所有特征值$\lambda$。
- 求出$A$的所有$\lambda$的特征向量$\xi$。
- 将$(\xi_1,\xi_2,\cdots,\xi_n)$正交化、单位化为$(\eta_1,\eta_2,\cdots,\eta_n)$。
- 令$Q=(\eta_1,\eta_2,\cdots,\eta_n)$，则$Q^{-1}AQ=Q^TAQ=\Lambda$。
- 因为$f(x)=x^TAx$，代入$x=Qy$，$(Qy)^TA(Qy)=y^TQ^TAQy=y^T\Lambda y$。

### 惯性定理

\textcolor{violet}{**定义：**}无论选取什么样的可逆线性变换，将二次型化为标准形或规范形，其正项个数$p$，负项个数$q$都是不变的，$p$称为**正惯性指数**，$q$称为**负惯性指数**。

\textcolor{aqua}{**定理：**}若二次型的矩阵秩为$r$，则$r=p+q$，可逆线性变换不改变正负惯性指数。

\textcolor{aqua}{**定理：**}两个二次型或实对称矩阵合同的充要条件是有相同的正负惯性指数，或有相同的秩及正负惯性指数。

**例题：**设$A=\left(\begin{array}{ccc}
    1 & 2 & 0 \\
    2 & 1 & 0 \\
    0 & 0 & 1
\end{array}\right)$，判断是否与$\left(\begin{array}{ccc}
    1 & 0 & 0 \\
    0 & 1 & 0 \\
    0 & 0 & -1
\end{array}\right)$合同。

解：第一种方法使用配方法，将实对称矩阵化为二次型进行配方，得到$f=(x_1+2x_2)^2-3x_2^2+x_3^2=y_1^2-3y_2^2+y_3^2$，$p=2$，$q=1$。

第二种方式使用特征值法，$\vert\lambda E-A\vert=0$，得到$\lambda_1=1$，$\lambda_2=3$，$\lambda_3=-1$，令$\xi=y$，$f=\lambda_1y_1^2+\lambda_2y_2^2+\lambda_3y_3^2=y_1^2+3y_2^2-y_3^2$，$p=2$，$q=1$。

\textcolor{orange}{注意：}我们会发现$y$前面的系数是不一样的，因为通过配方法得到的系数不一定是特征值，而正交变换法或相似对角化的方法得到的一定是特征值。因为对于配方法，$x=Cy$，$f=(Cy)^TACy=y^TC^TACy=y^T\Lambda y$，这个$\Lambda$是合同的，不满足相似的要求，而对于正交变换$x=Qy$，$f=(Qy)^TAQy=y^TQ^TAQy=y^TQ^{-1}AQy=y^T\Lambda y$，因为$Q$选用的不仅是可逆矩阵$C$，更是正交矩阵，从而即合同又相似，从而得到的$\Lambda$是特征值。

因为有两个正系数1和一个负系数-1，根据惯性定理，所以与它合同。

## 正定二次型

### 定义

\textcolor{violet}{**定义：**}$n$元二次型$f(x_1,x_2,\cdots,x_n)=x^TAx$，若任意$x=(x_1,x_2,\cdots,x_n)^T\neq0$均有$x^TAx>0$，则称$f$为**正定二次型**，对应矩阵$A$为**正定矩阵**。

若令一个正定二次型等于某个正数，则对于空间就是一个封闭曲面。

### 性质

$n$元二次型$f=x^TAx$正定的充要条件是：

- 对于任意$x\neq0$，有$x^TAx>0$。（定义）
- $f$的正惯性指数$p=n$，即所有系数全为正。
- 存在可逆矩阵$D$，使得$A=D^TD$。
- $A\simeq E$。
- $A$的特征值$\Lambda_i>0$（$i=1,2,\cdots,n$）。
- $A$的全部顺序主子式均大于0。

若$C^TAC=E$，则$A=(C^T)^{-1}EC^{-1}=(C^{-1})^TC^{-1}=D^TD$。

设$A=(a_{ij})_{n\times n}$，则$\vert A_k\vert=\left|\begin{array}{cccc}
    a_{11} & a_{12} & \cdots & a_{1k} \\
    a_{21} & a_{22} & \cdots & a_{2k} \\
    \vdots & \vdots & \ddots & \vdots \\
    a_{k1} & a_{k2} & \cdots & a_{kk}
\end{array}\right|$称为$n$阶矩阵$A$的**$k$阶顺序（左上角）主子式**。

$n$元二次型$f=x^TAx$正定的必要条件是：

- $a_{ii}>0$（$i=1,2,\cdots,n$）。
- $\vert A\vert>0$。

### 判定

#### 具体型

- 判定主子式是否全部大于0。
- 求特征值是否全部大于0。
- 配方法判定正惯性指数是否全为$n$。
- 定义法，证明$\forall x\neq0$，$x^TAx>0$，即$f>0$。
- 找到可逆矩阵$D$，使得$A=D^TD$。

主要使用前面三种方法。

**例题：**判别二次型$f(x_1,x_2,x_3)=2x_1^2+2x_2^2+2x_3^2+2x_1x_2+2x_1x_3+2x_2x_3$的正定性。

解：根据题目写出二次型矩阵：$A=\left(\begin{array}{ccc}
    2 & 1 & 1 \\
    1 & 2 & 1 \\
    1 & 1 & 2
\end{array}\right)$

第一种方法：2>0，$\left|\begin{array}{cc}
    2 & 1 \\
    1 & 2
\end{array}\right|>0$，$\vert A\vert>0$，所以正定。

第二种方法：$\vert\lambda E-A\vert=0$，所以$\lambda_1=4$，$\lambda_2=\lambda_3=1$，所以正定。

第三种方法：通过配方法，将$f=2\left(x_1+\dfrac{x_2}{x}+\dfrac{x_3}{2}\right)^2+\dfrac{3}{2}\left(x_2+\dfrac{1}{3}x_3\right)+\dfrac{4}{3}x_3^2$，$p=3$，所以正定。

第四种方法：将$f$进行配方，$f=(x_1+x_2)^2+(x_2+x_3)^2+(x_3+x_1)^2\geqslant0$，所以要证明$f>0$对于$\forall x\neq0$成立。

假设$f=0$，则$x_1+x_2=0$，$x_2+x_3=0$，$x_3+x_1=0$，则$x_1=x_2=x_3=0$，所以$x\neq0$时$f>0$。

第五种方法：将$f$进行配方，$f=(x_1+x_2)^2+(x_2+x_3)^2+(x_3+x_1)^2$

$=(x_1+x_2,x_2+x_3,x_3+x_1)(x_1+x_2,x_2+x_3,x_3+x_1)^T$

$=(x_1+x_2,x_2+x_3,x_3+x_1)\left(\begin{array}{ccc}
    1 & 0 & 1 \\
    1 & 1 & 0 \\
    0 & 1 & 1
\end{array}\right)\left(\begin{array}{ccc}
    1 & 1 & 0 \\
    0 & 1 & 1 \\
    1 & 0 & 1
\end{array}\right)\left(\begin{array}{c}
    x_1 \\
    x_2 \\
    x_3
\end{array}\right)=x^TD^TDx$

$=x^TAx$，所以找到了这个$D$，从而正定。

#### 抽象型

对于抽象型二次型正定问题，首先要表明$A$是对称的，即$A^T=A$；基本的方法就是判定特征值$\lambda$是否全部为正。

\textcolor{aqua}{**定理：**}若$A$正定，则充要条件是$A^T$正定，$A^{-1}$正定，充分条件是$A^*$正定，即$A$正定则$A^*$正定，但是$A^*$正定不一定$A$正定。

证明：$\because$对称矩阵，所以$A^T=A$，所以$AA^T$等价，所以是充要条件。

若$A$特征值为$\lambda>0$，则$A^{-1}$的特征值$\dfrac{1}{\lambda}$也全为正，同理也可以反推回去，从而是充要条件。

若$A$特征值为$\lambda>0$，则$A^*$的特征值为$\dfrac{\vert A\vert}{\lambda_i}=\dfrac{\lambda_1\cdots\lambda_n}{\lambda_i}$，若$\lambda_i$全为正则可以推出$\dfrac{\vert A\vert}{\lambda_i}$为正，但是反之若$\dfrac{\vert A\vert}{\lambda_i}$为正，不能推出$\lambda_1\cdots\lambda_n$每一个都是正的。
