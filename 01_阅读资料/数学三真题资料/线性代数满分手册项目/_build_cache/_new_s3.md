**例：单位矩阵的三种面貌。**

**例 1（什么都不做）：** \(I_2=\begin{pmatrix}1&0\\0&1\end{pmatrix}\)，对任意 \((x,y)\)：

\[
I_2\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x\\y\end{pmatrix}.
\]

**例 2（维数要对得上）：** \(A\) 是 \(2\times3\)，只有 \(I_2A\) 和 \(AI_3\) 有意义：

\[
I_2A=A\ (2\times3),\qquad AI_3=A\ (2\times3),\qquad I_3A\ \text{无意义}.
\]

下标不是装饰，是“管几行/管几列”的尺寸标签。

**例 3（它是唯一的“恒等”）：** 若矩阵 \(B\) 满足 \(Bx=x\) 对一切 \(x\) 成立，逐个代入 \(x=e_1,e_2,\ldots\)：

\[
Be_1=\text{第 1 列}=e_1,\quad Be_2=\text{第 2 列}=e_2,\quad\ldots
\quad\Longrightarrow\quad B=I.
\]

“对所有输入都不改变”只有单位矩阵做得到——这正是它当“中立元”和“标尺”的原因。
