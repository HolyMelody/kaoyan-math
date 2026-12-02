**例：同一个方程组，三种命运。** 取

\[
A=\begin{pmatrix}1&2\\2&4\end{pmatrix},\qquad a_1=\begin{pmatrix}1\\2\end{pmatrix},\quad a_2=\begin{pmatrix}2\\4\end{pmatrix}.
\]

两列成比例，列空间 \(C(A)\) 只是一条直线：所有输出都是 \((t,2t)\) 的形式。

**例 1（\(b\) 在列空间里）：** \(b=\begin{pmatrix}3\\6\end{pmatrix}=3a_1+0a_2\)，解为 \(x=(3,0)\)——也可以是 \(x=(1,1)\)，因为 \(a_1+a_2=(3,6)\) 同样成立。

**例 2（\(b\) 不在列空间里）：** \(b=\begin{pmatrix}1\\0\end{pmatrix}\)。若 \(Ax=b\) 有解，两式必须同时成立：

\[
x_1+2x_2=1,\qquad 2x_1+4x_2=0.
\]

第二式是第一式的 2 倍，左边得 2，右边却是 0——矛盾。\(b\notin C(A)\)，无解。

**例 3（唯一解）：** 换成可逆矩阵 \(A=\begin{pmatrix}1&2\\3&4\end{pmatrix}\)，任意 \(b\) 都能被唯一表示：列空间是整个 \(\mathbb R^2\)，零空间只剩 \(\{0\}\)。

三例合起来就是归属判定：\(b\in C(A)\) 才有解；解唯一还是不唯一，看零空间有没有方向。
