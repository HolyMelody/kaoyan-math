**例：正定性的三种命运。** 判断 \(x^TAx\) 的符号：

**例 1（正定）：** \(A=\begin{pmatrix}2&0\\0&3\end{pmatrix}\)：

\[
x^TAx=2x_1^2+3x_2^2>0\quad(\forall x\ne0),\qquad
\lambda_1=2>0,\ \lambda_2=3>0,\ \Delta_1=2>0,\ \Delta_2=6>0.
\]

所有方向都往上开口——椭圆，不是双曲线。

**例 2（半正定）：** \(A=\begin{pmatrix}1&1\\1&1\end{pmatrix}\)：

\[
x^TAx=(x_1+x_2)^2\ge0,\qquad
\lambda=2,0.
\]

只在 \(x_1+x_2=0\) 这条直线上取零，其余方向为正——退化成一条直线的"平底"。

**例 3（不定）：** \(A=\begin{pmatrix}1&2\\2&1\end{pmatrix}\)：

\[
x^TAx=x_1^2+4x_1x_2+x_2^2,\qquad
\lambda=3,-1.
\]

一个正特征值一个负特征值：沿 \(\lambda=3\) 的方向往上、沿 \(\lambda=-1\) 的方向往下——双曲线型，既有正值也有负值。

三例合起来就是正定性的全部：特征值全正 ⟺ 顺序主子式全正 ⟺ \(x^TAx>0\)。任一不满足，就是退化或不定。
