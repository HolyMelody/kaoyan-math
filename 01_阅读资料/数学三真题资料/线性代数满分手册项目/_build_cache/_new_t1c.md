**例：相关与无关，各看一组。**

**例 1（无关）：** \(\alpha_1=(1,0),\ \alpha_2=(0,1)\)。若 \(c_1\alpha_1+c_2\alpha_2=0\)，即 \((c_1,c_2)=(0,0)\)——只有零组合能产生零向量。

**例 2（相关）：** \(\alpha_1=(1,2),\ \alpha_2=(2,4)\)。

\[
2\alpha_1-\alpha_2=2\binom{1}{2}-\binom{2}{4}=\binom{0}{0},
\]

系数 \((2,-1)\ne0\)，两列共线。

**例 3（判定 = 解齐次方程组）：** 把向量排成矩阵 \(A=[\alpha_1\ \alpha_2]\)，相关 ⟺ 齐次方程 \(Ac=0\) 有非零解：

\[
\underbrace{\begin{pmatrix}1&2\\2&4\end{pmatrix}}_{A}
\begin{pmatrix}c_1\\c_2\end{pmatrix}=0
\ \Longleftrightarrow\ 
\begin{pmatrix}c_1\\c_2\end{pmatrix}=t\begin{pmatrix}2\\-1\end{pmatrix}.
\]

非零解 \(c=(2,-1)\) 正好给出 \(2\alpha_1-\alpha_2=0\)。

**例 4（极大无关组）：** \(\alpha_1=(1,0),\ \alpha_2=(0,1),\ \alpha_3=(1,1)\)。因 \(\alpha_3=\alpha_1+\alpha_2\)，前两个已张成整个平面，极大无关组就是 \(\{\alpha_1,\alpha_2\}\)，\(r=2\)。换一组：\(\beta_1=(1,1),\ \beta_2=(2,2),\ \beta_3=(1,0)\)，\(\beta_2=2\beta_1\)，极大无关组是 \(\{\beta_1,\beta_3\}\)——要选的是“不重复贡献方向”的向量。

**例 5（基础解系）：** 求 \(N(A)\) 的一组基：

\[
A=\begin{pmatrix}1&2\\2&4\end{pmatrix}:\quad N=\operatorname{span}\left\{\binom{2}{-1}\right\};\qquad
A=O:\quad N=\mathbb R^2,\ \text{基}=\{e_1,e_2\};\qquad
A=I:\quad N=\{0\},\ \text{基为空}.
\]

基础解系的向量个数就是 \(n-r(A)\)：自由变量的个数。
