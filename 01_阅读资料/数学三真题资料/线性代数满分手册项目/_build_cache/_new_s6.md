**例：五种特殊结构，各看一个 2 阶矩阵。**

**幂零 \(N^2=O\)：**

\[
N=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
N^2=\begin{pmatrix}0&0\\0&0\end{pmatrix}=O,\qquad
N\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}y\\0\end{pmatrix}.
\]

做两次就把一切归零；特征值全是 0。

**幂等 \(P^2=P\)：**

\[
P=\begin{pmatrix}1&1\\0&0\end{pmatrix},\qquad
P^2=\begin{pmatrix}1&1\\0&0\end{pmatrix}=P,\qquad
P\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x+y\\0\end{pmatrix}.
\]

做一次得到 \((x+y,0)\)，再做一次还是 \((x+y,0)\)——投影到横轴，方向是斜的（不是正交投影）。

**对合 \(A^2=I\)：**

\[
A=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
A^2=I,\qquad A^{-1}=A.
\]

交换两坐标：做两次回到原点。

**对角矩阵：**

\[
D=\begin{pmatrix}2&0\\0&3\end{pmatrix},\qquad
D^k=\begin{pmatrix}2^k&0\\0&3^k\end{pmatrix}.
\]

每个方向独立伸缩，幂直接对角线逐项取幂。

**秩一 \(A=\alpha\beta^T\)：**

\[
A=\begin{pmatrix}1\\2\end{pmatrix}\begin{pmatrix}1&1\end{pmatrix}
=\begin{pmatrix}1&1\\2&2\end{pmatrix},\qquad
A\begin{pmatrix}x\\y\end{pmatrix}=(x+y)\begin{pmatrix}1\\2\end{pmatrix}.
\]

先把输入压成一个数 \(x+y\)，再沿固定方向 \((1,2)\) 输出；\(A^2=3A\)。
