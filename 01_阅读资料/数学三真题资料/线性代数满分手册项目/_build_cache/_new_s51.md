**例：同一个矩阵做三种行变换。** 取

\[
A=\begin{pmatrix}1&2\\3&4\end{pmatrix}.
\]

三类初等矩阵分别是：

**交换型**（换第 1、2 行，再换一次就回来）：

\[
E=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
EA=\begin{pmatrix}3&4\\1&2\end{pmatrix},
\qquad
E^2=I.
\]

**倍乘型**（第 1 行乘 2，逆是第 1 行乘 \(1/2\)）：

\[
E=\begin{pmatrix}2&0\\0&1\end{pmatrix},
\qquad
EA=\begin{pmatrix}2&4\\3&4\end{pmatrix}.
\]

**倍加型**（第 2 行加第 1 行的 2 倍，逆是减 2 倍）：

\[
E=\begin{pmatrix}1&0\\2&1\end{pmatrix},
\qquad
EA=\begin{pmatrix}1&2\\5&8\end{pmatrix}.
\]

看矩阵本身：对角线永远是 1（倍乘型除外），其余位置最多一个非零数——初等矩阵就是“单位矩阵动了一下”。
