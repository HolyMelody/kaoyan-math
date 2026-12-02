**例：二次型、正交、合同，各看一个矩阵。**

**例 1（二次型 = 矩阵的"方向测量"）：** \(f(x,y)=x^2+2xy+3y^2\)。交叉项系数拆半：

\[
f=\begin{pmatrix}x&y\end{pmatrix}
\underbrace{\begin{pmatrix}1&1\\1&3\end{pmatrix}}_{A}
\begin{pmatrix}x\\y\end{pmatrix}.
\]

在 \(x\) 轴方向 \(f(1,0)=1\)，在 \(y\) 轴方向 \(f(0,1)=3\)，在斜向 \((1,1)\) 方向 \(f=1+2+3=6\)——二次型就是"这个方向有多陡"的测量仪。

**例 2（正交变换保长度）：** 旋转 \(45^\circ\)：\(Q=\frac1{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}\)，\(Q^TQ=I\)。对任意 \(x\)：

\[
\|Qx\|^2=(Qx)^T(Qx)=x^TQ^TQx=x^Tx=\|x\|^2.
\]

长度、角度、圆不变——这就是"正交"的全部含义。

**例 3（合同 ≠ 相似）：** 同一矩阵 \(A=\begin{pmatrix}1&1\\1&3\end{pmatrix}\)：

\[
\underbrace{P^{-1}AP}_{\text{相似：换坐标看同一操作}},\qquad
\underbrace{P^TAP}_{\text{合同：换基底重新测量}}.
\]

相似看的是"操作本身"（特征值不变），合同看的是"测量方式"（惯性指数不变）——二次型关心的是后者。
