**例：三种秩，各看一个 2 阶矩阵。**

**例 1（秩 2）。**

\[
A=\begin{pmatrix}1&2\\3&4\end{pmatrix}.
\]

两列不成比例，\(C(A)=\mathbb R^2\)，\(r(A)=2\)，\(N(A)=\{0\}\)——没有信息被抹掉。

**例 2（秩 1）。**

\[
A=\begin{pmatrix}1&2\\2&4\end{pmatrix},
\qquad\text{第 2 列}=2\times\text{第 1 列}.
\]

所有输出都落在一条直线上，\(r(A)=1\)，\(\dim N(A)=1\)：比如

\[
A\begin{pmatrix}2\\-1\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix},
\]

\((2,-1)\) 这个方向被整个抹掉。

**例 3（秩 0）。**

\[
A=\begin{pmatrix}0&0\\0&0\end{pmatrix}.
\]

一切输入都被送到零向量，\(r(A)=0\)，\(N(A)=\mathbb R^2\)——全部信息丢失。
