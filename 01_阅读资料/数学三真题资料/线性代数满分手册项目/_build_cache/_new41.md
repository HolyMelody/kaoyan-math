### 4.1 最小例子：三个例子看懂逆矩阵

平面上的点用两个数表示：横坐标 \(x\)，纵坐标 \(y\)。下面连续做三个操作，看矩阵怎么记、撤回怎么写。

**例 1：纵坐标加 3 倍横坐标。**

\[
(x,y)\mapsto(x,\,y+3x).
\]

新坐标怎么算：

\[
\begin{aligned}
\text{新横坐标}&=1\cdot x+0\cdot y,\\
\text{新纵坐标}&=3\cdot x+1\cdot y.
\end{aligned}
\]

系数抄进矩阵，\((x,y)\) 竖成列向量：

\[
E=\begin{pmatrix}1&0\\3&1\end{pmatrix},
\qquad
E\begin{pmatrix}x\\y\end{pmatrix}
=\begin{pmatrix}x\\y+3x\end{pmatrix}.
\]

矩阵的每一行就是一条“新坐标公式”——行看系数，列看基向量的像。

撤回：纵坐标减 3 倍横坐标。

\[
(x,\,y+3x)\mapsto(x,\,y+3x-3x)=(x,y).
\]

抄成矩阵，记操作后的点 \((u,v)=(x,\,y+3x)\)：

\[
(u,v)\mapsto(u,\,v-3u)=(x,y),
\qquad
E^{-1}=\begin{pmatrix}1&0\\-3&1\end{pmatrix}.
\]

\[
E^{-1}E=EE^{-1}=I.
\]

**例 2：横坐标乘 2。**

\[
(x,y)\mapsto(2x,\,y),
\qquad
E=\begin{pmatrix}2&0\\0&1\end{pmatrix}.
\]

撤回：横坐标除以 2。

\[
(u,v)=(2x,y)\ \Rightarrow\ (u,v)\mapsto\left(\frac{u}{2},\,v\right)=(x,y),
\qquad
E^{-1}=\begin{pmatrix}1/2&0\\0&1\end{pmatrix}.
\]

**例 3：纵坐标直接清零——撤不回。**

\[
(x,y)\mapsto(x,\,0),
\qquad
E=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\]

不管原来的 \(y\) 是多少，输出都是 \((x,0)\)：不同的输入挤到同一个输出，撤回不存在。这就是下一节“有些矩阵不可逆”的原因。
