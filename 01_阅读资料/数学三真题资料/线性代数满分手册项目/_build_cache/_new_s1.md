**例 2：对角矩阵——每个方向各自伸缩。** 操作 \(T(x)=(2x_1,\,3x_2)\)，矩阵

\[
A=\begin{pmatrix}2&0\\0&3\end{pmatrix}.
\]

两列就是两个基向量各自的像：

\[
Ae_1=\begin{pmatrix}2\\0\end{pmatrix}=2e_1,
\qquad
Ae_2=\begin{pmatrix}0\\3\end{pmatrix}=3e_2.
\]

横向拉长 2 倍、纵向拉长 3 倍，互不干扰——对角线外全是 0，就是“各管各的”。

**例 3：投影——有信息被压没。** 操作 \(T(x)=(x_1,\,0)\)，矩阵

\[
A=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\]

\[
Ae_1=\begin{pmatrix}1\\0\end{pmatrix}=e_1,
\qquad
Ae_2=\begin{pmatrix}0\\0\end{pmatrix}=0.
\]

\(e_2\) 方向被整个压没：整张平面被压到横轴一条线上，输出只剩 1 个维度。这就是后面“秩”“不可逆”要数的东西。
