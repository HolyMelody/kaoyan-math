**例：伴随矩阵的三种命运，2 阶矩阵各看一个。** 对

\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\qquad
A^*=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.
\]

**例 1（\(r(A)=2\)）：**

\[
A=\begin{pmatrix}1&2\\3&4\end{pmatrix},\quad
A^*=\begin{pmatrix}4&-2\\-3&1\end{pmatrix},\quad
AA^*=\begin{pmatrix}-2&0\\0&-2\end{pmatrix}=-2I.
\]

\(|A|=-2\ne0\)，逆矩阵就是 \(A^{-1}=A^*/|A|\)。

**例 2（\(r(A)=1\)）：**

\[
A=\begin{pmatrix}1&2\\2&4\end{pmatrix},\quad
A^*=\begin{pmatrix}4&-2\\-2&1\end{pmatrix},\quad
AA^*=\begin{pmatrix}0&0\\0&0\end{pmatrix}.
\]

\(|A|=0\)，\(A^*\ne O\) 但秩只剩 1——两列仍成比例。

**例 3（\(r(A)=0\)）：**

\[
A=\begin{pmatrix}0&0\\0&0\end{pmatrix},
\qquad A^*=\begin{pmatrix}0&0\\0&0\end{pmatrix}.
\]

连伴随矩阵都被压成零——秩不到 \(n-1\) 时，\(A^*=O\)。

三例合起来就是那张分段表：满秩给 \(n\)，差一阶给 1，再低直接归零。
