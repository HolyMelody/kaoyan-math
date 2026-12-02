**例：特征值、相似、正交对角化，各看一个矩阵。**

**例 1（特征值 = 不变方向上的伸缩倍数）：** \(A=\begin{pmatrix}2&0\\0&3\end{pmatrix}\)。

\[
Ae_1=2e_1,\quad Ae_2=3e_2
\quad\Longrightarrow\quad
\lambda_1=2,\ \lambda_2=3,\ \operatorname{tr}A=5,\ \det A=6.
\]

横向伸 2 倍、纵向伸 3 倍——这两个方向上的向量只被拉长不被转动。

**例 2（重根但不能对角化）：** \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\)。特征方程 \((\lambda-1)^2=0\)，\(\lambda=1\) 二重。但求特征向量：

\[
(A-I)v=\begin{pmatrix}0&1\\0&0\end{pmatrix}v=0
\quad\Longrightarrow\quad v=t\binom{1}{0},
\]

只有一条特征方向——几何重数 1 小于代数重数 2，**不能对角化**。这就是 Jordan 块的样子。

**例 3（相似 = 换一组坐标轴看同一个操作）：** \(A=\begin{pmatrix}1&2\\0&3\end{pmatrix}\)，特征值 1、3（不同根必可对角化）：

\[
\lambda=1:\ v_1=\binom{1}{0};\qquad
\lambda=3:\ v_2=\binom{1}{1};\qquad
P=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad
P^{-1}AP=\begin{pmatrix}1&0\\0&3\end{pmatrix}.
\]

在 \(P\) 的新坐标里，同一个操作就变成"横向不动、纵向伸 3 倍"——相似变换就是换坐标系看操作。

**例 4（正交矩阵没有实特征值）：** 旋转 \(R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\)：

\[
\det(R-\lambda I)=\lambda^2+1=0
\quad\Longrightarrow\quad
\lambda=\pm i\ \text{（无实特征值）}.
\]

旋转把每个方向都转了，没有哪条直线只被拉伸——这正是"正交变换保长度"的代数表达。
