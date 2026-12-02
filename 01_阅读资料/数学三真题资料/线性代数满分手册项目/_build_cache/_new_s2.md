**例：矩阵乘法的三种命运。** 记两个操作：

**例 1（顺序就是结果）：** \(B=\begin{pmatrix}2&0\\0&1\end{pmatrix}\) 是“横坐标乘 2”，\(A=\begin{pmatrix}1&0\\3&1\end{pmatrix}\) 是“纵坐标加 3 倍横坐标”。先 \(B\) 后 \(A\)：

\[
AB=\begin{pmatrix}1&0\\3&1\end{pmatrix}\begin{pmatrix}2&0\\0&1\end{pmatrix}
=\begin{pmatrix}2&0\\6&1\end{pmatrix},
\quad
AB\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}2x\\6x+y\end{pmatrix}.
\]

先 \(A\) 后 \(B\)：

\[
BA=\begin{pmatrix}2&0\\0&1\end{pmatrix}\begin{pmatrix}1&0\\3&1\end{pmatrix}
=\begin{pmatrix}2&0\\3&1\end{pmatrix},
\quad
BA\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}2x\\3x+y\end{pmatrix}.
\]

\(AB\ne BA\)：先缩放再倾斜，和先倾斜再缩放，不是同一个操作。

**例 2（按列读）：** \(AB\) 的第 \(j\) 列就是 \(A\) 乘 \(B\) 的第 \(j\) 列：

\[
A\begin{pmatrix}2\\0\end{pmatrix}=\begin{pmatrix}2\\6\end{pmatrix},
\qquad
A\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}0\\1\end{pmatrix},
\qquad
AB=\begin{pmatrix}2&0\\6&1\end{pmatrix}.
\]

**例 3（零因子——乘法不保证“非零乘非零”）：**

\[
\underbrace{\begin{pmatrix}1&2\\2&4\end{pmatrix}}_{\ne O}
\underbrace{\begin{pmatrix}2&-4\\-1&2\end{pmatrix}}_{\ne O}
=\begin{pmatrix}0&0\\0&0\end{pmatrix}=O.
\]

两个都不是零矩阵，乘积却是零——因为第一张的输出空间只有一条直线，正好被第二张整个压掉。这和实数乘法完全不同。
