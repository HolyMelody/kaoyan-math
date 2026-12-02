**例：零空间决定自由度。** 仍用 \(A=\begin{pmatrix}1&2\\2&4\end{pmatrix}\)，解 \(Ax=\begin{pmatrix}3\\6\end{pmatrix}\)。

**例 1（特解 + 零空间方向）：** 一个特解是 \(x_0=(3,0)\)，因为 \(A\begin{pmatrix}3\\0\end{pmatrix}=\begin{pmatrix}3\\6\end{pmatrix}\)。齐次方向：

\[
A\begin{pmatrix}2\\-1\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}
\quad\Longrightarrow\quad
x=\begin{pmatrix}3\\0\end{pmatrix}+t\begin{pmatrix}2\\-1\end{pmatrix}
=\begin{pmatrix}3+2t\\-t\end{pmatrix}.
\]

验证：\(A\begin{pmatrix}3+2t\\-t\end{pmatrix}=\begin{pmatrix}3+2t-2t\\6+4t-4t\end{pmatrix}=\begin{pmatrix}3\\6\end{pmatrix}\)——任意 \(t\) 都成立，无穷多解。

**例 2（零空间只剩原点）：** \(A=\begin{pmatrix}1&2\\3&4\end{pmatrix}\)，\(\det A=-2\ne0\)，\(Ax=0\) 只有 \(x=0\)。非齐次解只能是唯一的特解，没有可加的方向。

**例 3（零空间是一整张平面）：** \(A=\begin{pmatrix}0&0\\0&0\end{pmatrix}\)，任意 \(x\) 都满足 \(Ax=0\)：\(N(A)=\mathbb R^2\)，自由度拉满。

三例合起来：\(\dim N(A)\) 就是非齐次解里能自由取值的方向数——0 个方向给唯一解，1 个方向给一条解直线，2 个方向给整个解平面。
