# MadeEasy_notebook（AI 易读版）

> 来源：`资料大杂烩/网上资料-GitHub/Linear-Algebra-Made-Easy---Learn-with-Python-and-Visualization-main`，共 88 个 notebook。
> 按原顺序抽取 Markdown 单元与代码单元，代码以 ```python 保留。
> **图**：代码单元的绘图输出已解码存到 `assets/notebooks/`，紧跟在对应代码后；读图时请连同上方代码一起看，代码里的矩阵与坐标就是图的生成参数。

## 文件：LA_01_01_01.ipynb

Chapter 01

# 一维数组
《线性代数》 | 鸢尾花书：数学不难

本代码首先导入了用于数值计算的 NumPy 库，目的是利用其高效的数组操作功能。数学上，我们可以把数据看作一个向量，这里定义的 Python 列表  
$$a\_list = [1,\,2,\,3,\,4,\,5,\,6,\,7,\,8,\,9,\,10]$$  
包含 $10$ 个元素。接下来，利用 NumPy 的 array 函数将这个列表转换为一个一维数组，我们将其视为一个行向量，记作  
$$a = [1,\; 2,\; 3,\; 4,\; 5,\; 6,\; 7,\; 8,\; 9,\; 10].$$  

数组的维数由属性 $a.ndim$ 得到，此处 $dim = 1$，表明这是一个一维向量。数组的形状由 $a.shape$ 给出，返回值为 $(10,)$，说明行向量在其唯一的维度上共有 $10$ 个元素。

在索引部分，代码展示了如何访问行向量中的特定元素。注意在 NumPy 中采用零索引法，即第一个元素的索引为 $0$。例如：  
- $a[0]$ 返回向量的第一个元素（数学上对应 $a_1$）；  
- $a[1]$ 返回第二个元素（对应数学中的 $a_2$）；  
- $a[-1]$ 返回最后一个元素（对应数学中的 $a_{10}$）；  
- $a[-2]$ 返回倒数第二个元素（对应 $a_9$）。

切片操作则用于提取向量的子部分。切片表达式采用半开区间的形式，如 $a[0:2]$ 表示从索引 $0$ 开始，直到索引 $2$（不含 $2$）的所有元素，即得到  
$$a_{\text{slice}} = [1,\; 2].$$  
同样，$a[:2]$ 是简写形式，效果相同。表达式 $a[1:]$ 则提取从索引 $1$（即数学中的 $a_2$）开始到最后的所有元素，得到  
$$a_{\text{slice}} = [2,\; 3,\; 4,\; 5,\; 6,\; 7,\; 8,\; 9,\; 10].$$  
此外，$a[-3:]$ 和 $a[7:]$ 均提取了最后 $3$ 个元素，因为索引 $7$ 对应的是第 $8$ 个元素，于是得到  
$$a_{\text{slice}} = [8,\; 9,\; 10].$$

总体来说，这段代码展示了如何从数学上定义的行向量转化为 NumPy 数组，并通过索引与切片操作实现对向量元素的访问与提取，同时强调了 Python 中零索引与数学中常见的一索引之间的差别。

## 初始化

〔代码〕
```python
# 导入NumPy库，用于数组操作和数值计算
import numpy as np
```

## 创建数组

〔代码〕
```python
# 定义一个包含 10 个元素的 Python 列表
a_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

〔代码〕
```python
a_list
```

〔代码〕
```python
# 将 Python 列表转换为 NumPy 数组
a_ = np.array(a_list)
# a_ = np.arange(1,11)
```

〔代码〕
```python
a_
```

〔代码〕
```python
# 获取数组的维度（即数组的轴数，1D数组的维度为1）
dim = a_.ndim
dim  # 输出数组的维度
```

〔代码〕
```python
# 获取数组的形状（即数组每个轴上的元素个数）
shape = a_.shape
shape  # 输出数组的形状
```

## 索引

〔代码〕
```python
# 访问数组的第一个元素（索引从 0 开始）
a_[0]
```

〔代码〕
```python
# 访问数组的第二个元素
a_[1]
```

〔代码〕
```python
# 访问数组的最后一个元素，索引 -1 表示倒数第一个
a_[-1]
```

〔代码〕
```python
# 访问数组的倒数第二个元素
a_[-2]
```

## 切片

〔代码〕
```python
# 获取数组的前两个元素（索引范围 [0,2)）
a_[0:2]
```

〔代码〕
```python
# 使用简写的切片方式，获取数组的前两个元素
a_[:2]
```

〔代码〕
```python
# 获取从索引 1 开始的所有元素（从第二个到最后一个）
a_[1:]
```

〔代码〕
```python
# 获取数组的最后三个元素
a_[-3:]
```

〔代码〕
```python
# 获取索引 7 及之后的所有元素（即最后三个元素）
a_[7:]
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_01_02.ipynb

Chapter 01

# 二维数组创建向量
《线性代数》 | 鸢尾花书：数学不难

这段代码首先利用 NumPy 库创建了一个二维行向量，并通过各种索引和切片操作对其进行数学上的处理。具体来说，代码定义了

$$
row\_vector = \begin{bmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \end{bmatrix},
$$

其中 $row\_vector$ 是一个形状为 $(1,10)$ 的二维数组。通过属性 $ndim$ 和 $shape$ 分别确认该数组有 2 个维度和 1 行 10 列。

接下来，代码使用索引操作，如 $row\_vector[0,0]$ 访问第一个元素（$1$），$row\_vector[0,1]$ 访问第二个元素（$2$），以及 $row\_vector[0,-1]$ 访问最后一个元素（$10$）。切片操作则用于提取子数组，例如：

$$
row\_vector[:, :2] \quad \text{提取} \quad [1,2],
$$

$$
row\_vector[:, 1:] \quad \text{提取} \quad [2,3,4,5,6,7,8,9,10],
$$

$$
row\_vector[:, -3:] \quad \text{提取} \quad [8,9,10].
$$

随后，通过转置操作 $T$ 将行向量转换为列向量，得到

$$
col\_vector = row\_vector^T = \begin{bmatrix} 1 \\ 2 \\ 3 \\ 4 \\ 5 \\ 6 \\ 7 \\ 8 \\ 9 \\ 10 \end{bmatrix}.
$$

对列向量的索引操作，如 $col\_vector[0,0]$、$col\_vector[1,0]$ 和 $col\_vector[-1,0]$ 分别返回 $1$、$2$ 和 $10$。而切片操作 $col\_vector[:2, :]$、$col\_vector[1:, :]$ 和 $col\_vector[-3:, :]$ 则提取出列向量的前两行、从第二行开始的所有行以及最后三行。这些操作与矩阵中选取子矩阵的方法类似，展示了如何用编程实现数学中的向量与矩阵操作。

〔代码〕
```python
# 导入 NumPy 库，用于数组操作和数值计算
import numpy as np
```

〔代码〕
```python
# 创建一个行向量（二维数组）：该数组有 1 行 10 列
row_vector = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])
# 输出行向量，数学上表示为 r = [1, 2, 3, ..., 10]
print("row_vector =", row_vector)
```

〔代码〕
```python
# 获取数组的维数，二维数组的维数为 2（即存在行和列两个轴）
print("row_vector.ndim =", row_vector.ndim)
```

〔代码〕
```python
# 获取数组的形状，返回一个元组，此处为 (1, 10) 表示 1 行 10 列
print("row_vector.shape =", row_vector.shape)
```

### 索引操作

〔代码〕
```python
# 访问行向量的第一个元素，索引 [0, 0] 表示第一行第一列，结果为 1
print("row_vector[0, 0] =", row_vector[0, 0])
```

〔代码〕
```python
# 访问行向量的第二个元素，索引 [0, 1] 表示第一行第二列，结果为 2
print("row_vector[0, 1] =", row_vector[0, 1])
```

〔代码〕
```python
# 访问行向量的最后一个元素，索引 [0, -1] 中 -1 表示最后一列，结果为 10
print("row_vector[0, -1] =", row_vector[0, -1])
```

### 切片操作

〔代码〕
```python
# 提取所有行中前两列的元素（索引范围 [0,2)），得到 [1, 2]
print("row_vector[:, :2] =", row_vector[:, :2])
```

〔代码〕
```python
row_vector[:, :2]
```

〔代码〕
```python
# 提取所有行中从第二列开始到最后一列的元素（索引范围 [1, end)），得到 [2, 3, ..., 10]
print("row_vector[:, 1:] =", row_vector[:, 1:])
```

〔代码〕
```python
# 提取所有行中最后三列的元素（索引范围 [-3, end)），得到 [8, 9, 10]
print("row_vector[:, -3:] =", row_vector[:, -3:])
```

〔代码〕
```python
## 创建列向量 (二维)
```

〔代码〕
```python
### 转置操作：将行向量转置为列向量
```

〔代码〕
```python
col_vector = row_vector.T
```

〔代码〕
```python
# 输出转置后的列向量，数学上表示为
# c = [1, 2, 3, ..., 10]^T = 
#     [1]
#     [2]
#     [3]
#     ...
#     [10]
print("col_vector =", col_vector)
```

### 索引操作（针对列向量）

〔代码〕
```python
# 访问列向量的第一个元素，索引 [0, 0] 表示第一行第一列，结果为 1
print("col_vector[0, 0] =", col_vector[0, 0])
```

〔代码〕
```python
# 访问列向量的第二个元素，索引 [1, 0] 表示第二行第一列，结果为 2
print("col_vector[1, 0] =", col_vector[1, 0])
```

〔代码〕
```python
# 访问列向量的最后一个元素，索引 [-1, 0] 表示最后一行第一列，结果为 10
print("col_vector[-1, 0] =", col_vector[-1, 0])
```

### 切片操作（针对列向量）

〔代码〕
```python
# 提取列向量前两行的所有列（所有元素），得到 [[1], [2]]
print("col_vector[:2, :] =", col_vector[:2, :])
```

〔代码〕
```python
# 提取列向量从第二行到最后一行的所有列，得到 [[2], [3], ..., [10]]
print("col_vector[1:, :] =", col_vector[1:, :])
```

〔代码〕
```python
# 提取列向量最后三行的所有列，得到 [[8], [9], [10]]
print("col_vector[-3:, :] =", col_vector[-3:, :])
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_02_01.ipynb

Chapter 01

# 使用numpy.meshgrid() 创建二维网格数组
《线性代数》 | 鸢尾花书：数学不难

这段代码的数学核心是创建一个二维网格，其中 $x_1$ 和 $x_2$ 分别表示平面上的两个变量。我们可以从数学角度详细描述其作用如下：

首先，$x_1$ 和 $x_2$ 是从 $-4$ 到 $4$ 之间等间距取值的数列，步长为 $1$：
\[
x_1 = x_2 = \{-4, -3, -2, -1, 0, 1, 2, 3, 4\}
\]
这两个数列定义了一系列离散的坐标点，它们将用于构造一个网格。

**网格生成（Meshgrid）**

使用 $\text{np.meshgrid}(x_1, x_2)$，代码生成了两个矩阵 $xx_1$ 和 $xx_2$，它们的形状均为 $(9, 9)$。这些矩阵的作用是形成一个二维坐标网格，其中：
- $xx_1$ 的每一行都与 $x_1$ 相同，表示 $x_1$ 方向上的坐标重复扩展。
- $xx_2$ 的每一列都与 $x_2$ 相同，表示 $x_2$ 方向上的坐标重复扩展。

用数学表示，网格上的每个点 $(x_1, x_2)$ 由：
\[
xx_1(i, j) = x_1(j), \quad xx_2(i, j) = x_2(i)
\]
其中 $i, j$ 分别是矩阵的行索引和列索引。

最终，$xx_1$ 和 $xx_2$ 可以被看作是二维平面上 $x_1$ 和 $x_2$ 轴上的坐标网格，它们常用于绘制等高线图、三维曲面图或者计算某些二维函数值。

**示例网格点**
例如，$(x_1, x_2)$ 的部分取值：
\[
\begin{aligned}
xx_1 &= 
\begin{bmatrix}
-4 & -3 & -2 & -1 & 0 & 1 & 2 & 3 & 4 \\
-4 & -3 & -2 & -1 & 0 & 1 & 2 & 3 & 4 \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\
-4 & -3 & -2 & -1 & 0 & 1 & 2 & 3 & 4
\end{bmatrix} \\
xx_2 &= 
\begin{bmatrix}
-4 & -4 & -4 & -4 & -4 & -4 & -4 & -4 & -4 \\
-3 & -3 & -3 & -3 & -3 & -3 & -3 & -3 & -3 \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\
4 & 4 & 4 & 4 & 4 & 4 & 4 & 4 & 4
\end{bmatrix}
\end{aligned}
\]
这些矩阵的每个元素对应于二维平面上的一个坐标点 $(x_1, x_2)$，用于后续的数学计算或可视化。

总结来说，这段代码的作用是构建一个二维网格，它定义了在 $[-4,4] \times [-4,4]$ 这个离散点集上的坐标点分布，为进一步计算函数值或绘图提供基础。

## 初始化

〔代码〕
```python
import numpy as np
```

## 一维数组

〔代码〕
```python
# 生成 x1 和 x2 的一维数组，范围 [-4, 4]，步长为 1
x1 = np.arange(-4, 5, 1)
x2 = np.arange(-4, 5, 1)
```

## 二维网格数据

〔代码〕
```python
# 生成网格
xx1, xx2 = np.meshgrid(x1, x2)
```

〔代码〕
```python
xx1
```

〔代码〕
```python
xx1.shape
```

〔代码〕
```python
xx1.ndim
```

〔代码〕
```python
xx2
```

〔代码〕
```python
xx2.shape
```

〔代码〕
```python
xx2.ndim
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_02_02.ipynb

Chapter 01

# 使用numpy.meshgrid() 创建三维网格数组
《线性代数》 | 鸢尾花书：数学不难

这段代码的数学本质是创建一个三维空间中的规则网格，其中每个点的坐标由三个数 $(x_1, x_2, x_3)$ 组成。具体来说，代码首先定义了三个一维数组 $x_1, x_2, x_3$，其中 

$$
x_1 = x_2 = x_3 = [-4, -3, -2, -1, 0, 1, 2, 3, 4]
$$

这些数组表示三维空间中的离散坐标取值范围，每个维度的取值从 $-4$ 到 $4$，步长为 $1$，即 $9$ 个值。

随后，使用 `numpy.meshgrid()` 生成三维网格数据，其中 `xxx1, xxx2, xxx3` 是三个三维数组，它们的形状 (shape) 相同，每个数组的大小均为 $(9,9,9)$，即沿着每个维度都有 $9$ 个数据点。

- `xxx1` 表示网格中所有点在 $x_1$ 方向上的坐标值，它的值在第一维上是变化的，而在其他维度上是重复的。
- `xxx2` 表示网格中所有点在 $x_2$ 方向上的坐标值，它的值在第二维上是变化的，而在其他维度上是重复的。
- `xxx3` 表示网格中所有点在 $x_3$ 方向上的坐标值，它的值在第三维上是变化的，而在其他维度上是重复的。

从数学角度来看，`numpy.meshgrid()` 生成的坐标网格 $(xxx1, xxx2, xxx3)$ 可以表示一个离散的三维直角坐标系，每个点 $(i, j, k)$ 在网格中的位置由：

$$
(x_{1,ijk}, x_{2,ijk}, x_{3,ijk})
$$

其中：

$$
x_{1,ijk} = x_1[i]
$$
$$
x_{2,ijk} = x_2[j]
$$
$$
x_{3,ijk} = x_3[k]
$$

这意味着 `xxx1` 数组的第一维（$x_1$ 轴）是不断变化的，而 `xxx2` 数组的第二维（$x_2$ 轴）是不断变化的，`xxx3` 数组的第三维（$x_3$ 轴）是不断变化的。每个维度上都对其他两个维度进行复制，从而形成规则的三维网格。

最后，`xxx1.shape` 返回该数组的形状，即 $(9,9,9)$，表示网格在每个维度上都有 $9$ 个点。`xxx1.ndim` 返回该数组的维度，值为 $3$，表明这是一个三维数据结构。数学上，这样的三维网格用于定义一个离散化的空间，其中可以用于计算物理场（如温度、速度场）、可视化三维函数，或者用于数值模拟等应用。

## 初始化

〔代码〕
```python
import numpy as np
```

## 一维数组

〔代码〕
```python
# 生成一维数组，范围 [-4, 4]，步长为 1
x1 = np.arange(-4, 5, 1)
x2 = x1
x3 = x1
```

## 三维网格数据

〔代码〕
```python
# 生成网格
xxx1, xxx2, xxx3 = np.meshgrid(x1, x2, x3)
```

〔代码〕
```python
xxx1
```

〔代码〕
```python
xxx1.shape
```

〔代码〕
```python
xxx1.ndim
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_02_03.ipynb

Chapter 01

# 计算向量大小
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心任务是计算给定向量 $a$ 和 $b$ 的 **欧几里得范数（L2 范数）**，即它们的长度或模长。在数学上，向量 $a$ 和 $b$ 可以表示为：

$$
a = \begin{bmatrix} 3 \\ 4 \end{bmatrix}, \quad b = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}
$$

L2 范数定义如下：

$$
\|x\|_2 = \sqrt{x_1^2 + x_2^2 + \dots + x_n^2}
$$

### 1. 计算向量 $a$ 的 L2 范数

$$
\|a\|_2 = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5
$$

代码中 `np.linalg.norm(a)` 计算了向量 $a$ 的 L2 范数，并将结果存储在 `length_a` 变量中。同时，`np.sqrt(a[0]**2 + a[1]**2)` 是手动计算范数的方式，等价于上述数学表达式。

### 2. 计算向量 $b$ 的 L2 范数

$$
\|b\|_2 = \sqrt{1^2 + 2^2 + 2^2} = \sqrt{1 + 4 + 4} = \sqrt{9} = 3
$$

代码中 `np.linalg.norm(b)` 计算了向量 $b$ 的 L2 范数，并将结果存储在 `length_b` 变量中。而 `np.sqrt(b[0]**2 + b[1]**2 + b[2]**2)` 通过逐项平方后求和再开方的方式，验证计算结果。

### 结论

代码的主要目的是通过 **NumPy** 提供的 `np.linalg.norm()` 方法计算向量的 L2 范数，并手动验证计算过程。对于向量 $a$，其模长为 5，对于向量 $b$，其模长为 3。这些范数在计算单位向量、向量归一化、向量距离等应用中非常重要。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量 (一维数组)

〔代码〕
```python
a = np.array([3, 4])
a
```

〔代码〕
```python
b = np.array([1, 2, 2])
b
```

## 计算向量长度（L2范数）

〔代码〕
```python
length_a = np.linalg.norm(a)
length_a
```

〔代码〕
```python
np.sqrt(a[0]**2 + a[1]**2)
```

〔代码〕
```python
length_b = np.linalg.norm(b)
length_b
```

〔代码〕
```python
np.sqrt(b[0]**2 + b[1]**2 + b[2]**2)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_03_01.ipynb

Chapter 01

# 向量加法
《线性代数》 | 鸢尾花书：数学不难

代码的目标是演示**向量加法**的数学原理，并计算两个二维向量的和。我们详细分析其数学背景和计算过程。

---

### **1. 向量的数学表示**
在二维欧几里得空间 $\mathbb{R}^2$ 中，一个向量可以表示为：

$$
\mathbf{a} = \begin{bmatrix} a_1 \\ a_2 \end{bmatrix}, \quad
\mathbf{b} = \begin{bmatrix} b_1 \\ b_2 \end{bmatrix}
$$

在代码中：
- 向量 $\mathbf{a}$ 由 `a_vec = np.array([4, 1])` 赋值，其中 $a_1 = 4, a_2 = 1$。
- 向量 $\mathbf{b}$ 由 `b_vec = np.array([1, 2])` 赋值，其中 $b_1 = 1, b_2 = 2$。

---

### **2. 向量加法的数学定义**
向量加法的运算规则是按分量相加，即：

$$
\mathbf{a} + \mathbf{b} =
\begin{bmatrix} a_1 \\ a_2 \end{bmatrix} +
\begin{bmatrix} b_1 \\ b_2 \end{bmatrix} =
\begin{bmatrix} a_1 + b_1 \\ a_2 + b_2 \end{bmatrix}
$$

代入具体数值：

$$
\begin{bmatrix} 4 \\ 1 \end{bmatrix} +
\begin{bmatrix} 1 \\ 2 \end{bmatrix} =
\begin{bmatrix} 4 + 1 \\ 1 + 2 \end{bmatrix} =
\begin{bmatrix} 5 \\ 3 \end{bmatrix}
$$

在代码中：
```python
a_plus_b = a_vec + b_vec
```
执行的是 NumPy 数组的逐元素加法，返回 $\begin{bmatrix} 5 \\ 3 \end{bmatrix}$。

---

### **3. 计算结果**
执行 `a_plus_b` 之后，Python 计算出的结果是：
```python
array([5, 3])
```
这正是数学计算得出的 $\mathbf{a} + \mathbf{b}$ 的值。

---

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量

〔代码〕
```python
a_vec = np.array([4, 1])
b_vec = np.array([1, 2])
```

## 向量加法

〔代码〕
```python
a_plus_b = a_vec + b_vec
a_plus_b
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_03_02.ipynb

Chapter 01

# 平行四边形法则
《线性代数》 | 鸢尾花书：数学不难

这段代码的数学背景基于**向量加法**的概念，并通过图形方式展示两个向量的相加过程。我们详细分析其中的数学原理，并配以公式说明。

---

### **1. 向量的定义**
首先，定义两个二维向量：
$$
\mathbf{a} = \begin{bmatrix} 4 \\ 1 \end{bmatrix}, \quad \mathbf{b} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}
$$
这些向量在二维坐标系中分别表示从原点 $(0,0)$ 指向点 $(4,1)$ 和 $(1,2)$ 的方向。

---

### **2. 向量加法**
向量加法的计算遵循**分量相加**的原则：
$$
\mathbf{a} + \mathbf{b} =
\begin{bmatrix} 4 \\ 1 \end{bmatrix} +
\begin{bmatrix} 1 \\ 2 \end{bmatrix} =
\begin{bmatrix} 4+1 \\ 1+2 \end{bmatrix} =
\begin{bmatrix} 5 \\ 3 \end{bmatrix}
$$
在几何意义上，向量 $\mathbf{a} + \mathbf{b}$ 表示从原点 $(0,0)$ 指向点 $(5,3)$ 的新向量。

---

### **3. 向量的可视化**
代码使用 `matplotlib` 绘制以下内容：
- 以**红色**绘制向量 $\mathbf{a}$
- 以**蓝色**绘制向量 $\mathbf{b}$
- 以**粉色**绘制向量 $\mathbf{a} + \mathbf{b}$

此外，为了清晰展示**向量加法的平行四边形法则**，代码绘制了两条虚线：
- 一条从 $\mathbf{b}$ 的终点 $(1,2)$ 到 $\mathbf{a}+\mathbf{b}$ 的终点 $(5,3)$
- 另一条从 $\mathbf{a}$ 的终点 $(4,1)$ 到 $\mathbf{a}+\mathbf{b}$ 的终点 $(5,3)$

这形成了一个平行四边形，表明：
$$
\mathbf{a} + \mathbf{b} = \mathbf{b} + \mathbf{a}
$$
即向量加法满足**交换律**。

---

### **4. 坐标轴与网格**
- 代码设置了 $x$ 轴范围为 $[0,5]$，$y$ 轴范围为 $[0,5]$，确保所有向量清晰可见。
- 通过 `axhline` 和 `axvline` 添加黑色基准线以标明坐标轴。
- 通过 `grid` 添加灰色网格线以增强可读性。

---

### **5. 结论**
本代码使用**向量可视化**展示了向量加法的几何意义。具体来说：
- **向量相加遵循分量相加法则**。
- **结果向量可以通过平行四边形法则构造**。
- **向量加法满足交换律**，即 $\mathbf{a} + \mathbf{b} = \mathbf{b} + \mathbf{a}$。

最终的图形展示了三个向量，并通过平行四边形展示向量加法的几何特性。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 定义向量

〔代码〕
```python
a_vec = np.array([4, 1])
b_vec = np.array([1, 2])
```

## 计算向量和

〔代码〕
```python
a_plus_b = a_vec + b_vec
```

## 可视化

〔代码〕
```python
plt.figure(figsize=(6,6))

# 绘制向量 a
plt.quiver(0, 0, 
           a_vec[0], a_vec[1], 
           angles='xy', scale_units='xy', scale=1, 
           color='r', label="a")

# 绘制向量 b
plt.quiver(0, 0, 
           b_vec[0], b_vec[1], 
           angles='xy', scale_units='xy', scale=1, 
           color='b', label="a")

# 绘制向量 a + b
plt.quiver(0, 0, 
           a_plus_b[0], a_plus_b[1], 
           angles='xy', scale_units='xy', scale=1, 
           color='pink', label="a + b")

# 画出平行四边形的另外两条边
plt.plot([b_vec[0], a_plus_b[0]], 
         [b_vec[1], a_plus_b[1]], 'k--')

plt.plot([a_vec[0], a_plus_b[0]], 
         [a_vec[1], a_plus_b[1]], 'k--')

# 装饰
plt.gca().set_aspect('equal', adjustable='box')
plt.xlim(0, 5)  # 设置 x 轴范围
plt.ylim(0, 5)  # 设置 y 轴范围
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(color='gray', alpha=0.8, linestyle='-', linewidth=0.25) 

plt.legend() # 添加图例
```

![绘图输出：`LA_01_03_02` 第 9 单元](assets/notebooks/MadeEasy/LA_01_03_02_c9_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_03_03.ipynb

Chapter 01

# 三角形法则
《线性代数》 | 鸢尾花书：数学不难

这段代码的数学核心是**向量的加法及其几何可视化**，通过绘制向量的箭头图形来展示向量的几何和代数性质。  

---

### **向量的定义与加法**
代码首先定义了两个二维向量：

$$
\mathbf{a} = \begin{bmatrix} 4 \\ 1 \end{bmatrix}, \quad \mathbf{b} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}
$$

然后计算它们的**向量和**：

$$
\mathbf{a} + \mathbf{b} = \begin{bmatrix} 4 \\ 1 \end{bmatrix} + \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 4 + 1 \\ 1 + 2 \end{bmatrix} = \begin{bmatrix} 5 \\ 3 \end{bmatrix}
$$

向量加法的几何意义是：  
- 先从原点出发绘制 $\mathbf{a}$，到达终点 $(4,1)$；  
- 再从该点出发绘制 $\mathbf{b}$，最终到达 $(5,3)$；  
- 直接连接原点 $(0,0)$ 和终点 $(5,3)$，得到和向量 $\mathbf{a} + \mathbf{b}$。  

这种方法称为**向量加法的三角形法则**，因为三个点 $(0,0)$、$(4,1)$ 和 $(5,3)$ 形成了一个**三角形**。

---

### **可视化**
代码使用 `matplotlib.pyplot.quiver` 进行向量绘制，以下是绘图细节：

1. **绘制向量 $\mathbf{a}$**
   - 起点设为 $(0,0)$，终点设为 $(4,1)$，颜色设为红色。

2. **绘制向量 $\mathbf{b}$**（**平移到 $\mathbf{a}$ 的终点**）
   - 起点设为 $\mathbf{a}$ 的终点 $(4,1)$，终点设为 $(5,3)$，颜色设为蓝色。

3. **绘制向量 $\mathbf{a} + \mathbf{b}$**
   - 直接从原点 $(0,0)$ 绘制到最终结果 $(5,3)$，颜色设为粉色。

4. **坐标系与美观调整**
   - 设定坐标范围 $x \in [0,5]$，$y \in [0,5]$，以便所有向量可视化。
   - 添加 $x$ 轴和 $y$ 轴，保证绘制的直观性。
   - 启用网格，增强视觉参考。
   - 使用 `plt.legend()` 添加图例，标注每个向量的含义。

---

### **几何解释**
代码本质上展示了**向量加法的三角形法则**，即：

$$
\mathbf{a} + \mathbf{b} = \mathbf{c}
$$

其中，$\mathbf{c}$ 是从原点 $(0,0)$ 到最终点 $(5,3)$ 的向量，且向量 $\mathbf{a}$ 和 $\mathbf{b}$ 首尾相接，形成一个三角形：

- 三角形的 **一条边** 是 $\mathbf{a}$，起点 $(0,0)$，终点 $(4,1)$；
- 三角形的 **第二条边** 是 $\mathbf{b}$，起点 $(4,1)$，终点 $(5,3)$；
- 三角形的 **第三条边** 是 $\mathbf{a} + \mathbf{b}$，连接 $(0,0)$ 和 $(5,3)$。

这个法则表明**向量的加法可以用三角形来表示**，即：  
**从一个点出发，连续沿着两个向量方向移动，最终到达的点就是它们的和。**

---

### **总结**
- **代数上**，向量加法是分量相加的运算；
- **几何上**，向量加法遵循**三角形法则**，即两个向量首尾相接，结果向量从起点到终点；
- **代码实现**了向量加法的几何可视化，使得数学概念更加直观。

这段代码对于学习线性代数中的**向量运算**和**几何解释**非常有帮助，是二维向量加法的一个基本案例。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 定义向量

〔代码〕
```python
a_vec = np.array([4, 1])
b_vec = np.array([1, 2])
```

## 计算向量和

〔代码〕
```python
a_plus_b = a_vec + b_vec
```

## 可视化

〔代码〕
```python
plt.figure(figsize=(6,6))

# 绘制向量 a
plt.quiver(0, 0, 
           a_vec[0], a_vec[1], 
           angles='xy', scale_units='xy', scale=1, 
           color='r', label="a")

# 绘制向量 b，b的起点移动到a终点
plt.quiver(a_vec[0], a_vec[1], 
           b_vec[0], b_vec[1], 
           angles='xy', scale_units='xy', scale=1, 
           color='b', label="a")

# 绘制向量 a + b
plt.quiver(0, 0, 
           a_plus_b[0], a_plus_b[1], 
           angles='xy', scale_units='xy', scale=1, 
           color='pink', label="a + b")

# 装饰
plt.gca().set_aspect('equal', adjustable='box')
plt.xlim(0, 5)  # 设置 x 轴范围
plt.ylim(0, 5)  # 设置 y 轴范围
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(color='gray', alpha=0.8, linestyle='-', linewidth=0.25) 

plt.legend() # 添加图例
```

![绘图输出：`LA_01_03_03` 第 9 单元](assets/notebooks/MadeEasy/LA_01_03_03_c9_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_04_01.ipynb

Chapter 01

# 标量乘法
《线性代数》 | 鸢尾花书：数学不难

这段代码的主要目的是演示**标量乘法**（scalar multiplication）在向量上的作用。具体来说，它定义了一个二维向量，并将其与标量相乘，以观察向量的变化情况。

---

### **数学描述**

1. **初始化向量**  
   代码定义了一个二维向量 $a$：
   $$
   \mathbf{a} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}
   $$
   这个向量在二维平面上指向 $(2,1)$ 这个点。

2. **标量乘法**  
   代码定义了一个标量 $k = -2$，然后计算向量 $\mathbf{a}$ 与标量 $k$ 的乘积：
   $$
   k \mathbf{a} = (-2) \cdot \begin{bmatrix} 2 \\ 1 \end{bmatrix}
   = \begin{bmatrix} -4 \\ -2 \end{bmatrix}
   $$
   这个运算的几何意义是**将原向量沿其方向缩放，并翻转方向**：
   - 由于 $|k| = 2$，新向量的长度是原向量的 $2$ 倍，即：
     $$
     \| k\mathbf{a} \| = |k| \cdot \|\mathbf{a}\| = 2 \|\mathbf{a}\|
     $$
   - 由于 $k$ 是负数，新向量的方向与 $\mathbf{a}$ **相反**。

3. **结论**  
   计算结果是向量：
   $$
   \mathbf{a'} = \begin{bmatrix} -4 \\ -2 \end{bmatrix}
   $$
   这个向量与原向量 $\mathbf{a}$ **共线**（collinear），但方向相反，且长度是原向量的两倍。

---

### **总结**
- 标量乘法会**改变向量的长度**（当 $|k| \neq 1$ 时）。
- 若 $k > 0$，向量方向不变；若 $k < 0$，向量方向翻转。
- 计算后的向量始终与原向量**共线**。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量

〔代码〕
```python
a_vec = np.array([3, 4])
```

〔代码〕
```python
np.linalg.norm(a_vec)
```

## 标量乘法

〔代码〕
```python
k = -2
k_a_vec = k * a_vec
k_a_vec
```

〔代码〕
```python
np.linalg.norm(k_a_vec)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_04_02.ipynb

Chapter 01

# 可视化标量乘法
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目标是展示**向量的标量乘法**及其**几何变换**。它定义了一个二维向量，并将其与标量相乘，然后使用 `matplotlib.pyplot.arrow()` 在二维坐标系中绘制原始向量及其缩放后的向量，以观察几何上的变化。

首先，代码使用 NumPy 定义一个二维向量 $ \mathbf{a} $：
$$
\mathbf{a} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}
$$
这个向量表示从原点 $(0,0)$ 指向点 $(2,1)$，它的长度（欧几里得范数）可以计算为：
$$
\|\mathbf{a}\| = \sqrt{2^2 + 1^2} = \sqrt{5}
$$

接下来，代码定义了一个标量 $ k = -2 $ 并对向量 $\mathbf{a}$ 进行标量乘法：
$$
k \mathbf{a} = (-2) \cdot \begin{bmatrix} 2 \\ 1 \end{bmatrix} =
\begin{bmatrix} -4 \\ -2 \end{bmatrix}
$$
这个操作的几何意义是：
- 由于 $ |k| = 2 $，新向量的长度是原向量的 $ 2 $ 倍，即：
  $$
  \| k\mathbf{a} \| = |k| \cdot \|\mathbf{a}\| = 2 \sqrt{5}
  $$
- 由于 $ k $ 是负数，向量的方向**翻转**，即 $ k \mathbf{a} $ 指向与 $ \mathbf{a} $ 相反的方向。

随后，代码使用 Matplotlib 可视化这两个向量：
- `plt.arrow(0, 0, a_vec[0], a_vec[1], ...)` 绘制原始向量 $\mathbf{a}$，颜色为蓝色（`#00B0F0`）。
- `plt.arrow(0, 0, k_a_vec[0], k_a_vec[1], ...)` 绘制经过标量乘法变换后的向量 $ k\mathbf{a} $，颜色为绿色（`#92D050`）。
- 由于 `plt.arrow()` 仅绘制箭头，代码通过 `head_width=0.2, head_length=0.3` 调整箭头的形状，使其在图像中更清晰可见。

代码最后通过 `plt.xlim(-5,5)` 和 `plt.ylim(-5,5)` 设置坐标轴范围，并添加网格线，使向量在坐标系中的位置更加直观。由于 `plt.legend()` 不能直接与 `plt.arrow()` 结合使用，因此需要额外的 `plt.text()` 来标注向量。

### **几何解释**
从几何角度来看，标量乘法执行的是**伸缩变换**（scaling transformation）：
- 当 $ k > 1 $ 时，向量的长度增加，方向保持不变。
- 当 $ 0 < k < 1 $ 时，向量的长度缩短，方向保持不变。
- 当 $ k < 0 $ 时，向量不仅**翻转方向**，还会被缩放。

在本例中，原向量 $\mathbf{a}$ 指向第一象限，而变换后的向量 $ k\mathbf{a} $ 指向与之**完全相反的第三象限**，但长度变为原来的两倍。这说明**负数标量会导致向量方向翻转，但不会影响共线性**，即 $ \mathbf{a} $ 和 $ k\mathbf{a} $ 始终位于同一条直线上。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 定义向量

〔代码〕
```python
a_vec = np.array([2, 1])
```

## 标量乘法

〔代码〕
```python
k = -2
k_a_vec = k * a_vec
```

## 可视化

〔代码〕
```python
plt.figure(figsize=(6,6))

# 绘制向量 a
plt.arrow(0, 0, a_vec[0], a_vec[1], 
          head_width=0.2, head_length=0.3, 
          fc='#00B0F0', ec='#00B0F0', label="a")

# 绘制向量 k * a
plt.arrow(0, 0, k_a_vec[0], k_a_vec[1], 
          head_width=0.2, head_length=0.3, 
          fc='#92D050', ec='#92D050', label="k*a")

# 装饰
plt.gca().set_aspect('equal', adjustable='box')
plt.xlim(-5, 5)  # 设置 x 轴范围
plt.ylim(-5, 5)  # 设置 y 轴范围
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.xticks(np.arange(-5,6))
plt.yticks(np.arange(-5,6))
plt.grid(color='gray', alpha=0.8, linestyle='-', linewidth=0.25) 
plt.legend()
```

![绘图输出：`LA_01_04_02` 第 9 单元](assets/notebooks/MadeEasy/LA_01_04_02_c9_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_05_01.ipynb

Chapter 01

# 单位向量
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目标是计算向量 $a$ 的 **L2 范数（即欧几里得范数）**，然后基于此计算单位向量，并最终验证单位向量与原始长度的关系。数学上，该过程涉及向量的归一化和数乘运算，具体分析如下：

### 1. 计算向量 $a$ 的 L2 范数

首先，给定二维向量：

$$
a = \begin{bmatrix} 3 \\ 4 \end{bmatrix}
$$

L2 范数（或欧几里得范数）定义如下：

$$
\|a\|_2 = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5
$$

代码中的 `np.linalg.norm(a)` 计算了该范数，并将其存储在变量 `norm_a` 中。

### 2. 计算单位向量

单位向量的定义是 **原始向量除以其范数**，即：

$$
\hat{a} = \frac{a}{\|a\|_2} = \frac{1}{5} \begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 0.6 \\ 0.8 \end{bmatrix}
$$

代码中 `unit_a = a / norm_a` 实现了这一计算，得到向量 $\hat{a}$，它的特点是方向与 $a$ 相同，但长度为 1：

$$
\|\hat{a}\|_2 = \sqrt{0.6^2 + 0.8^2} = \sqrt{0.36 + 0.64} = \sqrt{1} = 1
$$

### 3. 长度 $\times$ 方向向量

在向量运算中，如果将单位向量 $\hat{a}$ 乘以原始向量的范数 $\|a\|_2$，理论上应该得到原向量：

$$
\|a\|_2 \cdot \hat{a} = 5 \cdot \begin{bmatrix} 0.6 \\ 0.8 \end{bmatrix} = \begin{bmatrix} 3 \\ 4 \end{bmatrix} = a
$$

代码中 `norm_a * unit_a` 计算了这个结果，并验证了单位向量的正确性。

### 结论

1. `np.linalg.norm(a)` 计算向量 $a$ 的模长，结果为 $5$。
2. `a / norm_a` 计算单位向量 $\hat{a}$，即 **保持方向不变但长度为 1**。
3. `norm_a * unit_a` 验证单位向量乘以原范数是否能复原向量 $a$，结果证明计算正确。

这段代码展示了 **向量归一化** 的基本数学原理，在机器学习、计算机视觉和物理建模等领域都有重要应用，例如方向向量的计算、余弦相似度、梯度归一化等。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量 a

〔代码〕
```python
a = np.array([3, 4])
a
```

## 计算向量的长度

〔代码〕
```python
norm_a = np.linalg.norm(a)
```

## 计算单位向量

〔代码〕
```python
unit_a = a / norm_a
unit_a
```

## 长度 $\times$ 方向向量

〔代码〕
```python
norm_a * unit_a
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_05_02.ipynb

Chapter 01

# 极坐标、平面直角坐标
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目标是 **在二维平面中实现直角坐标系与极坐标系的相互转换**。数学上，直角坐标 $(x_1, x_2)$ 可以转换为极坐标 $(r, \theta)$，反之亦然。具体分析如下：

---

### 1. 直角坐标转极坐标

#### (a) 计算极径 $r$

在极坐标系中，极径（radius）$r$ 表示点 $(x_1, x_2)$ 到原点的欧几里得距离，计算公式为：

$$
r = \sqrt{x_1^2 + x_2^2}
$$

对于代码中的点 $(3,4)$，计算如下：

$$
r = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5
$$

Python 代码 `np.sqrt(x1**2 + x2**2)` 计算了这个结果并存储在变量 `r` 中。

#### (b) 计算极角 $\theta$

极角 $\theta$ 是从 $x$ 轴正方向逆时针旋转到向量 $(x_1, x_2)$ 所形成的角度，其计算公式为：

$$
\theta = \arctan \left(\frac{x_2}{x_1} \right)
$$

为了正确处理四象限情况，代码使用 `np.arctan2(x2, x1)`，其计算方式等价于：

$$
\theta = \arctan2(4, 3)
$$

由此计算得到的 $\theta$ 角度为（以弧度表示）：

$$
\theta \approx 0.93 \text{ radians}
$$

将其转换为角度（度数）时，使用 `np.rad2deg(theta)` 进行转换：

$$
\theta_{\text{deg}} = \frac{180}{\pi} \cdot \theta \approx 53.13^\circ
$$

因此，点 $(3,4)$ 在极坐标系中的表示为 $(r, \theta) = (5, 53.13^\circ)$。

---

### 2. 极坐标转直角坐标

接下来，我们使用极坐标 $(r, \theta)$ 重新计算直角坐标 $(x_1, x_2)$，验证转换的正确性。

#### (a) 计算 $x_1$

根据极坐标到直角坐标的转换公式：

$$
x_1 = r \cos \theta
$$

代码计算了 `x1_ = r * np.cos(theta)`，代入计算：

$$
x_1 = 5 \cos(0.93) \approx 3.0
$$

#### (b) 计算 $x_2$

同样，根据公式：

$$
x_2 = r \sin \theta
$$

代码计算 `x2_ = r * np.sin(theta)`，代入计算：

$$
x_2 = 5 \sin(0.93) \approx 4.0
$$

这样，我们成功地将极坐标 $(5, 53.13^\circ)$ 转换回了直角坐标 $(3,4)$，验证了坐标转换的正确性。

---

### 结论

1. **直角坐标 $(x_1, x_2)$ 转换为极坐标 $(r, \theta)$**：
   - 计算极径 $r = \sqrt{x_1^2 + x_2^2}$。
   - 计算极角 $\theta = \arctan2(x_2, x_1)$。

2. **极坐标 $(r, \theta)$ 转换回直角坐标 $(x_1, x_2)$**：
   - 计算 $x_1 = r \cos \theta$。
   - 计算 $x_2 = r \sin \theta$。

3. **转换验证**：
   - 计算的直角坐标 $(x_1, x_2) = (3,4)$ 与原始输入一致，说明计算正确。
   - 该转换在计算机图形学、机器人学、物理建模等领域有重要应用。

## 初始化

〔代码〕
```python
import numpy as np
```

## 平面直角坐标转化为极坐标

〔代码〕
```python
x1, x2 = 3, 4  # 直角坐标 (3, 4)
```

〔代码〕
```python
r = np.sqrt(x1**2 + x2**2)  # 计算极径 r
r
```

〔代码〕
```python
theta = np.arctan2(x2, x1)  # 计算极角 theta
theta
```

〔代码〕
```python
np.rad2deg(theta)
```

## 极坐标转化为平面直角坐标

〔代码〕
```python
x1_ = r * np.cos(theta)
x1_
```

〔代码〕
```python
x2_ = r * np.sin(theta)
x2_
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_05_03.ipynb

Chapter 01

# 直角坐标系画单位圆
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度展示了**单位圆在二维平面中的参数化表达和几何结构**，结合了三角函数的性质和可视化技术。以下是其详细数学解释：

---

我们知道，单位圆是定义在二维欧几里得空间 $\mathbb{R}^2$ 中、以原点为圆心、半径为 1 的圆，其集合形式为：

$$
\mathcal{C} = \left\{ (x_1, x_2) \in \mathbb{R}^2 \mid x_1^2 + x_2^2 = 1 \right\}
$$

为了绘制这个圆，代码使用了极坐标的参数化方式。令极角 $\theta$ 在 $[0, 2\pi]$ 区间上均匀采样，我们有如下参数表示：

- $x_1 = \cos(\theta)$  
- $x_2 = \sin(\theta)$

于是，单位圆可以被参数化为：

$$
\mathcal{C}(\theta) = (\cos(\theta), \sin(\theta)), \quad \theta \in [0, 2\pi]
$$

代码中的 `np.linspace(0, 2 * np.pi, 300)` 生成了 300 个 $\theta$ 值点，从而精细地近似绘制整个圆周。每个点 $(x_1, x_2)$ 对应着单位圆上的一个坐标，其在二维空间中满足：

$$
x_1^2 + x_2^2 = \cos^2(\theta) + \sin^2(\theta) = 1
$$

这是三角恒等式的直接应用，确保每个点都恰好落在单位圆上。

---

从可视化角度，代码通过 `matplotlib` 将这些点连接起来，形成一个连续的圆形轮廓。同时，为了强调对称性与几何关系，图中设置了等比例坐标轴（即 $x$ 与 $y$ 方向上的单位长度一致），并绘制了 $x_1$ 与 $x_2$ 坐标轴（即 $x=0$ 和 $y=0$ 的直线），形成十字参考系，使读者更清楚地观察圆与坐标轴的交点（例如 $(1,0)$、$(0,1)$、$(-1,0)$、$(0,-1)$）。

此外，坐标轴范围设置为 $[-2, 2]$，提供了一个略大于单位圆的观察窗口，使圆的整体结构不至于贴边，增强了视觉清晰度。

---

总结来看，这段代码完整展示了：

- 单位圆的**解析几何表示**；
- 利用极角参数 $\theta$ 的**函数化建模**；
- 三角函数恒等式在**几何中的应用**；
- 以及如何通过图形方式表达集合 $\mathcal{C}$ 中的点。

这是数学、几何与编程三者结合的一个典型范例。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 生成数据

〔代码〕
```python
theta_array = np.linspace(0, 2 * np.pi, 300)  # 0 到 2π 之间均匀取点
x1_array = np.cos(theta_array)
x2_array = np.sin(theta_array)
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots(figsize=(6,6))

# 绘制单位圆
ax.plot(x1_array, x2_array, 'b', linewidth=1)  # 黑色圆，线宽 1

# 设置 XY 轴比例相同
ax.set_aspect('equal')
ax.grid(True)

# 设置坐标轴范围
ax.set_xlim([-2, 2])
ax.set_ylim([-2, 2])

# 添加坐标轴
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)

# 增加轴标签
ax.set_xlabel('x1')
ax.set_ylabel('x2')
```

![绘图输出：`LA_01_05_03` 第 7 单元](assets/notebooks/MadeEasy/LA_01_05_03_c7_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_05_04.ipynb

Chapter 01

# 极坐标坐标系画同心圆
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度展示了**如何用极坐标系表示多个同心圆**，并通过编程可视化这些圆的结构。我们从数学建模、函数使用、几何意义等方面来逐步理解。

首先，圆在平面上的定义是：以某一点为圆心、以某个正数为半径的点的集合。如果我们使用极坐标系统而不是常规的笛卡尔坐标系，可以更自然地表示圆。极坐标系的基本表示是用一个角度 $\theta$ 和一个半径 $r$ 来描述一个点的位置，即点的极坐标为 $(r, \theta)$。在极坐标系中，**以原点为中心、固定半径的点集构成一个圆**，其数学表达非常简单，即：

$$
\{ (r, \theta) \mid \theta \in [0, 2\pi) \}
$$

在这段代码中，首先使用 NumPy 的 `np.linspace(1, 5, 5)` 生成了一个数组 $[1, 2, 3, 4, 5]$，它代表了五个同心圆的半径，记作 $\text{radii} = \{r_1, r_2, r_3, r_4, r_5\}$，每一个 $r_i$ 都对应着一个以原点为中心、半径为 $r_i$ 的圆。

接下来，使用 `np.linspace(0, 2 * np.pi, 300)` 生成了一组角度变量 $\theta$，均匀地覆盖从 $0$ 到 $2\pi$ 的整个角度区间。这意味着我们将在每个圆上等间距地取 300 个点，形成光滑的曲线。也就是说，对于每一个固定的半径 $r$，我们都将绘制出如下点集：

$$
\left\{ (r, \theta_i) \mid \theta_i \in \text{linspace}(0, 2\pi, 300) \right\}
$$

在极坐标图上，这样的点集合就正好构成了一个完整的圆。

图像部分使用了 `matplotlib` 中的极坐标子图 `plt.subplots(subplot_kw={'projection': 'polar'})`，这是专门用于极坐标绘图的配置。之后的 `for` 循环遍历每一个半径 $r$，并利用 `ax.plot(theta, np.full_like(theta, r))` 来画出圆。这里的 `np.full_like(theta, r)` 创建了一个和 $\theta$ 同样长度的数组，但所有元素的值都等于当前的半径 $r$，意味着所有点都在同一个距离处，仅角度在变。

因此，对于每个半径 $r_i$，画出来的是：

$$
(r_i, \theta_1),\ (r_i, \theta_2),\ \dots,\ (r_i, \theta_{300})
$$

这些点在极坐标中形成一个**以原点为中心、半径为 $r_i$ 的圆**。所有圆共享同一个中心（原点），因此是**同心圆**。

最终结果是：在极坐标平面中，绘制了五个半径从 1 到 5 的同心圆，每个圆由 300 个等间隔角度点构成，图像中清晰展示出一种径向对称的几何结构。整个过程结合了极坐标的数学定义、数组函数的使用与可视化技术，是对“极坐标中圆的生成”的一种完整编码实现。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 创建数据

〔代码〕
```python
# 定义圆的半径
radii = np.linspace(1, 5, 5)  # 生成 5 个同心圆的半径

# 角度范围
theta = np.linspace(0, 2 * np.pi, 300)  # 0 到 2π 之间均匀取点
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})

# 绘制同心圆
for r in radii:
    ax.plot(theta, np.full_like(theta, r), 'b', linewidth=1)  # 画出同心圆
```

![绘图输出：`LA_01_05_04` 第 7 单元](assets/notebooks/MadeEasy/LA_01_05_04_c7_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_05_05.ipynb

Chapter 01

# 球坐标、三维直角坐标
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目标是 **在三维空间中实现直角坐标系与球坐标系的相互转换**。在数学上，三维直角坐标 $(x_1, x_2, x_3)$ 可以转换为球坐标 $(r, \theta, \phi)$，然后再转换回直角坐标。具体分析如下：

---

### 1. 直角坐标 $(x_1, x_2, x_3)$ 转换为球坐标 $(r, \theta, \phi)$

在球坐标系中：
- **极径 $r$（radius）** 表示点 $(x_1, x_2, x_3)$ 到原点的距离。
- **极角 $\theta$（inclination angle, polar angle）** 是 $r$ 与 $z$ 轴正方向之间的夹角，取值范围 $0 \leq \theta \leq \pi$。
- **方位角 $\phi$（azimuthal angle）** 是投影到 $x$-$y$ 平面后的向量与 $x$ 轴正方向的夹角，取值范围 $-\pi < \phi \leq \pi$。

#### (a) 计算极径 $r$

极径（L2 范数）定义如下：

$$
r = \sqrt{x_1^2 + x_2^2 + x_3^2}
$$

对于代码中的点 $(2,3,6)$，计算如下：

$$
r = \sqrt{2^2 + 3^2 + 6^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7
$$

代码 `np.sqrt(x1**2 + x2**2 + x3**2)` 计算了这个结果，并存储在变量 `r` 中。

---

#### (b) 计算极角 $\theta$

极角 $\theta$ 由公式计算：

$$
\theta = \arccos \left(\frac{x_3}{r} \right)
$$

代入计算：

$$
\theta = \arccos \left(\frac{6}{7} \right) \approx 0.55 \text{ radians}
$$

在代码中，为了避免除零错误，使用了 `if r != 0 else 0` 来处理特殊情况 $r = 0$ 时的 $\theta$。

然后，代码 `np.rad2deg(theta)` 将弧度制转换为角度制：

$$
\theta_{\text{deg}} = \frac{180}{\pi} \cdot 0.55 \approx 32.31^\circ
$$

---

#### (c) 计算方位角 $\phi$

方位角 $\phi$ 定义如下：

$$
\phi = \arctan2(x_2, x_1)
$$

代入计算：

$$
\phi = \arctan2(3, 2) \approx 0.98 \text{ radians}
$$

然后，代码 `np.rad2deg(phi)` 将其转换为角度制：

$$
\phi_{\text{deg}} = \frac{180}{\pi} \cdot 0.98 \approx 56.31^\circ
$$

所以，直角坐标点 $(2,3,6)$ 在球坐标系中的表示为：

$$
(r, \theta, \phi) = (7, 32.31^\circ, 56.31^\circ)
$$

---

### 2. 球坐标 $(r, \theta, \phi)$ 转换回直角坐标 $(x_1, x_2, x_3)$

我们用以下公式将球坐标转换回直角坐标：

$$
x_1 = r \sin\theta \cos\phi
$$

$$
x_2 = r \sin\theta \sin\phi
$$

$$
x_3 = r \cos\theta
$$

代入计算：

$$
x_1 = 7 \sin(0.55) \cos(0.98) \approx 2
$$

$$
x_2 = 7 \sin(0.55) \sin(0.98) \approx 3
$$

$$
x_3 = 7 \cos(0.55) \approx 6
$$

结果 $(x_1, x_2, x_3) = (2,3,6)$ 与原始坐标一致，验证了坐标转换的正确性。

---

### 结论

1. **直角坐标 $(x_1, x_2, x_3)$ 转换为球坐标 $(r, \theta, \phi)$**：
   - 计算极径 $r = \sqrt{x_1^2 + x_2^2 + x_3^2}$。
   - 计算极角 $\theta = \arccos(x_3 / r)$。
   - 计算方位角 $\phi = \arctan2(x_2, x_1)$。

2. **球坐标 $(r, \theta, \phi)$ 转换回直角坐标 $(x_1, x_2, x_3)$**：
   - 计算 $x_1 = r \sin\theta \cos\phi$。
   - 计算 $x_2 = r \sin\theta \sin\phi$。
   - 计算 $x_3 = r \cos\theta$。

3. **转换验证**：
   - 计算的直角坐标 $(x_1, x_2, x_3) = (2,3,6)$ 与原始输入一致，说明计算正确。
   - 该转换在 **3D 计算机图形学、地球物理、天文学、机器人学** 等领域广泛应用，例如球面投影、摄像机视角计算、地球经纬度转换等。

## 初始化

〔代码〕
```python
import numpy as np
```

## 三维直角坐标转化为球坐标

〔代码〕
```python
x1, x2, x3 = 2, 3, 6  # 直角坐标 (2, 3, 6)
```

〔代码〕
```python
r = np.sqrt(x1**2 + x2**2 + x3**2)  # 计算极径 r
r
```

〔代码〕
```python
theta = np.arccos(x3 / r) if r != 0 else 0  # 计算极角
theta
```

〔代码〕
```python
np.rad2deg(theta)
```

〔代码〕
```python
phi = np.arctan2(x2, x1)  # 计算方位角
phi
```

〔代码〕
```python
np.rad2deg(phi)
```

## 球坐标转化为三维直角坐标

〔代码〕
```python
x1_ = r * np.sin(theta) * np.cos(phi)
x1_
```

〔代码〕
```python
x2_ = r * np.sin(theta) * np.sin(phi)
x2_
```

〔代码〕
```python
x3_ = r * np.cos(theta)
x3_
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_05_06.ipynb

Chapter 01

# 可视化正球体
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学上展示了**单位球面在三维空间中的结构**以及**球面方向向量的彩色可视化**，使用的是极坐标到直角坐标的映射，并结合 HSV 色谱对方向进行编码。整段代码可拆为两个数学部分：一是球面构建与几何可视化，二是单位向量场的方向性彩色编码。

首先，我们通过两个角度变量来描述球面上的每一个点：经度角 $u$（从 $0$ 到 $2\pi$）与纬度角 $v$（从 $0$ 到 $\pi$）。通过张成二维网格 $\texttt{meshgrid}$，我们可以在参数空间 $[0, 2\pi] \times [0, \pi]$ 上定义一个规则网格，每个网格点 $(u_{ij}, v_{ij})$ 表示球面上的一个方向。

为了从这些角度构造出球面上的三维点，我们使用球坐标到笛卡尔坐标的转换公式：

$$
\begin{aligned}
x(u, v) &= r \cdot \cos(u) \cdot \sin(v) \\
y(u, v) &= r \cdot \sin(u) \cdot \sin(v) \\
z(u, v) &= r \cdot \cos(v)
\end{aligned}
$$

在这里我们取半径 $r = 1$，因此这些点 $(x, y, z)$ 就落在单位球面上，满足：

$$
x^2 + y^2 + z^2 = 1
$$

这部分对应于代码的“球面网格”可视化部分，用 `plot_wireframe()` 绘制球面经纬网格，展示了单位球面在三维空间中的几何结构。

第二部分是向量场的可视化，即从原点出发的单位向量，指向球面上的每一个方向 $(x_{ij}, y_{ij}, z_{ij})$。为了赋予这些箭头方向上的颜色感知，代码将经度角 $u$ 归一化为 $[0, 1]$ 区间，记作：

$$
u_{\text{norm}} = \frac{u}{2\pi}
$$

然后将 $u_{\text{norm}}$ 作为输入映射到 HSV 色谱中，使用 `matplotlib.cm.hsv` 这个色谱函数，它会将 $0$ 映射为红色，然后经过橙、黄、绿、蓝、紫最终回到红色，形成一个色环。也就是说，我们将球面上每个方向向量的颜色定义为它的经度角所对应的色调，从而在视觉上用颜色表示球面上的“方位”。

每一个箭头的起点是原点 $(0, 0, 0)$，终点是 $(x_{ij}, y_{ij}, z_{ij})$，它表示一个方向单位向量。在数学上，我们画出了如下向量集合：

$$
\vec{v}_{ij} = \begin{bmatrix}
x(u_{ij}, v_{ij}) \\
y(u_{ij}, v_{ij}) \\
z(u_{ij}, v_{ij})
\end{bmatrix}
\quad \text{其中 } \|\vec{v}_{ij}\| = 1
$$

这些向量构成了三维空间中的单位向量场，呈放射状从原点指向球面，颜色随着方向而变化。

总结来说，这段代码展示了如下数学结构：

1. 利用球坐标参数化构造单位球面；
2. 显示了球面上的方向单位向量；
3. 用 HSV 色谱编码方向的经度，实现视觉上的角度感知；
4. 从三维几何、向量分析与可视化技术多个层面融合了数学建模与直观图形表达。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.cm import hsv
```

## 创建球面数据

〔代码〕
```python
u = np.linspace(0, 2 * np.pi, 37)  # 生成经度角
v = np.linspace(0, np.pi, 19)      # 生成纬度角
uu, vv = np.meshgrid(u, v)         # 生成网格
r = 1 # 球半径

# 计算球面坐标
xx = r*np.cos(uu) * np.sin(vv)
yy = r*np.sin(uu) * np.sin(vv)
zz = r*np.cos(vv)
```

## 可视化

〔代码〕
```python
fig = plt.figure(figsize=(6, 6))
ax = fig.add_subplot(111, projection='3d')

# 绘制球面网格线
ax.plot_wireframe(xx, yy, zz, color='blue', linewidth=0.5)  # 只绘制网格边缘

# 设置坐标轴范围
ax.set_xlim([-1, 1])
ax.set_ylim([-1, 1])
ax.set_zlim([-1, 1])

# 隐藏坐标轴刻度
ax.set_xticks([])
ax.set_yticks([])
ax.set_zticks([])
ax.set_aspect('equal', 'box')
ax.set_proj_type('ortho')
```

![绘图输出：`LA_01_05_06` 第 7 单元](assets/notebooks/MadeEasy/LA_01_05_06_c7_0.png)

## 箭头图

〔代码〕
```python
fig = plt.figure(figsize=(6, 6))
ax = fig.add_subplot(111, projection='3d')

# 归一化经度角 u 到 [0, 1] 范围
u_norm = uu.ravel() / (2 * np.pi)  # 与 hsv colormap 对应

# 获取 hsv colormap 对应的 RGB 颜色
colors = hsv(u_norm)  # 返回 RGBA 格式

zeros = np.zeros_like(xx.ravel())
# 绘制箭头图
ax.quiver(zeros, zeros, zeros,
          xx.ravel(), yy.ravel(), zz.ravel(), 
          color=colors, length=1, 
          normalize=True, arrow_length_ratio=0)

# 设置坐标轴范围
ax.set_xlim([-1, 1])
ax.set_ylim([-1, 1])
ax.set_zlim([-1, 1])

# 隐藏坐标轴刻度
ax.set_xticks([])
ax.set_yticks([])
ax.set_zticks([])
ax.set_aspect('equal', 'box')
ax.set_proj_type('ortho')
```

![绘图输出：`LA_01_05_06` 第 9 单元](assets/notebooks/MadeEasy/LA_01_05_06_c9_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_06_01.ipynb

Chapter 01

# 向量内积
《线性代数》 | 鸢尾花书：数学不难

在这段代码中，我们计算了两个向量 $a_{\text{vec}}$ 和 $b_{\text{vec}}$ 的**内积（点积）**，并验证了计算过程。

---

### **向量的定义**
首先，代码使用 NumPy 进行向量运算，并定义两个三维向量：
$$
a_{\text{vec}} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}, \quad
b_{\text{vec}} = \begin{bmatrix} 4 \\ 5 \\ 6 \end{bmatrix}
$$
它们表示两个三维列向量。

---

### **向量内积的定义**
向量的**内积（点积）**定义为：
$$
a_{\text{vec}} \cdot b_{\text{vec}} = \sum_{i=1}^{n} a_i b_i
$$
其中，$a_i$ 和 $b_i$ 是两个向量在第 $i$ 维的分量。

对于三维向量：
$$
a_{\text{vec}} \cdot b_{\text{vec}} = (1 \times 4) + (2 \times 5) + (3 \times 6)
= 4 + 10 + 18 = 32
$$

---

### **代码计算**
代码使用 NumPy 计算内积：
```python
a_dot_b = np.dot(a_vec, b_vec)
```
这相当于直接计算公式：
$$
\text{np.dot}(a_{\text{vec}}, b_{\text{vec}}) = a_{\text{vec}} \cdot b_{\text{vec}} = 32
$$

同时，代码还进行了手动计算：
```python
a_vec * b_vec
```
这返回一个逐元素相乘的向量：
$$
a_{\text{vec}} * b_{\text{vec}} =
\begin{bmatrix} 1 \times 4 \\ 2 \times 5 \\ 3 \times 6 \end{bmatrix}
=\begin{bmatrix} 4 \\ 10 \\ 18 \end{bmatrix}
$$

最后，代码使用 `sum()` 计算这些元素的和：
```python
sum(a_vec * b_vec)
```
$$
\sum \begin{bmatrix} 4 \\ 10 \\ 18 \end{bmatrix} = 4 + 10 + 18 = 32
$$
这与 `np.dot()` 计算的结果一致，验证了点积计算的正确性。

---

### **总结**
- **`np.dot(a_vec, b_vec)`** 直接计算了向量的内积，得到 $32$。
- **`a_vec * b_vec`** 计算了向量的逐元素乘积，返回向量 $[4, 10, 18]$。
- **`sum(a_vec * b_vec)`** 计算了逐元素乘积的和，验证了点积公式的正确性。

最终，代码通过两种方式计算并验证了向量内积的正确性，确保了计算过程符合数学定义。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义两个向量

〔代码〕
```python
a_vec = np.array([1, 2, 3])
b_vec = np.array([4, 5, 6])
```

## 计算内积

〔代码〕
```python
a_dot_b = np.dot(a_vec, b_vec)
a_dot_b
```

〔代码〕
```python
a_vec * b_vec
```

〔代码〕
```python
sum(a_vec * b_vec)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_06_02.ipynb

Chapter 01

# 向量夹角
《线性代数》 | 鸢尾花书：数学不难

该代码的主要目的是计算两个三维向量 $ \mathbf{v}_1 $ 和 $ \mathbf{v}_2 $ 之间的夹角，使用了内积（点积）和范数（向量的模长），并通过余弦定理计算夹角的弧度值和角度值。

---

### **向量定义**
代码定义了两个向量：
$$
\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}, \quad
\mathbf{v}_2 = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}
$$
这两个向量位于三维空间中。

---

### **计算向量的内积**
向量的内积（点积）定义为：
$$
\mathbf{v}_1 \cdot \mathbf{v}_2 = v_{1x} v_{2x} + v_{1y} v_{2y} + v_{1z} v_{2z}
$$
代入具体值：
$$
1 \cdot 0 + 1 \cdot 1 + 0 \cdot 1 = 0 + 1 + 0 = 1
$$
因此，代码计算的点积值为：
$$
\text{dot\_product} = 1
$$

---

### **计算向量的范数**
向量的范数（模长）定义为：
$$
\|\mathbf{v}_1\| = \sqrt{v_{1x}^2 + v_{1y}^2 + v_{1z}^2}
$$
$$
\|\mathbf{v}_2\| = \sqrt{v_{2x}^2 + v_{2y}^2 + v_{2z}^2}
$$
分别计算：
$$
\|\mathbf{v}_1\| = \sqrt{1^2 + 1^2 + 0^2} = \sqrt{2}
$$
$$
\|\mathbf{v}_2\| = \sqrt{0^2 + 1^2 + 1^2} = \sqrt{2}
$$
所以，代码中计算的模长：
$$
\text{norm1} = \sqrt{2}, \quad \text{norm2} = \sqrt{2}
$$

---

### **计算余弦值**
根据余弦定理，两个向量夹角的余弦值可以表示为：
$$
\cos\theta = \frac{\mathbf{v}_1 \cdot \mathbf{v}_2}{\|\mathbf{v}_1\| \|\mathbf{v}_2\|}
$$
代入具体计算：
$$
\cos\theta = \frac{1}{\sqrt{2} \times \sqrt{2}} = \frac{1}{2}
$$
因此，代码中计算的余弦值为：
$$
\text{cos\_theta} = 0.5
$$

---

### **计算夹角（弧度）**
夹角 $\theta$ 的弧度值通过反余弦（$\arccos$）函数计算：
$$
\theta = \arccos(\cos\theta)
$$
代入具体值：
$$
\theta = \arccos(0.5)
$$
由反余弦函数的性质：
$$
\arccos(0.5) = \frac{\pi}{3} \text{（弧度）}
$$
因此，代码计算出的弧度值：
$$
\text{theta\_rad} = \frac{\pi}{3} \approx 1.047 \text{（单位：弧度）}
$$

---

### **计算夹角（角度）**
弧度转换为角度使用公式：
$$
\theta_{\text{deg}} = \theta_{\text{rad}} \times \frac{180}{\pi}
$$
代入计算：
$$
\theta_{\text{deg}} = \frac{\pi}{3} \times \frac{180}{\pi} = 60^\circ
$$
所以，代码计算出的角度值：
$$
\text{theta\_deg} = 60^\circ
$$

---

### **总结**
该代码的核心计算流程是：
1. 计算向量内积，结果为 $1$。
2. 计算两个向量的模长，均为 $\sqrt{2}$。
3. 计算夹角的余弦值，得到 $\cos\theta = 0.5$。
4. 通过反余弦函数求得夹角弧度值 $\frac{\pi}{3}$。
5. 将弧度转换为角度，得到 $\theta = 60^\circ$。

最终，该代码成功计算出 $\mathbf{v}_1$ 和 $\mathbf{v}_2$ 之间的夹角为 $60^\circ$，验证了向量运算在几何角度上的正确性。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义两个向量

〔代码〕
```python
vector1 = np.array([1, 1, 0])
vector2 = np.array([0, 1, 1])
```

## 计算内积

〔代码〕
```python
dot_product = np.dot(vector1, vector2)
```

## 计算向量长度

〔代码〕
```python
norm1 = np.linalg.norm(vector1)
norm2 = np.linalg.norm(vector2)
```

## 计算夹角的余弦值

〔代码〕
```python
cos_theta = dot_product / (norm1 * norm2)
```

## 计算夹角（弧度）

〔代码〕
```python
theta_rad = np.arccos(cos_theta)
theta_rad
```

## 计算夹角（角度）

〔代码〕
```python
theta_deg = np.degrees(theta_rad)
theta_deg
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_07_01.ipynb

Chapter 01

# 标量投影
《线性代数》 | 鸢尾花书：数学不难

该代码的数学本质是计算向量之间的点积、模长以及标量投影，以理解向量之间的投影关系。具体分析如下：

### **1. 点积计算**
点积（内积）定义为：
$$
\mathbf{a} \cdot \mathbf{b} = \sum_{i=1}^{n} a_i b_i
$$
也可以用几何定义：
$$
\mathbf{a} \cdot \mathbf{b} = \|\mathbf{a}\| \|\mathbf{b}\| \cos\theta
$$
其中$\theta$是两个向量之间的夹角。

代码中，定义了两个向量：
$$
\mathbf{a} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}, \quad \mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}
$$
计算点积：
$$
\mathbf{a} \cdot \mathbf{e}_1 = (3 \times 1) + (4 \times 0) = 3
$$
$$
\mathbf{e}_1 \cdot \mathbf{a} = (1 \times 3) + (0 \times 4) = 3
$$
由于点积满足交换律，即$\mathbf{a} \cdot \mathbf{b} = \mathbf{b} \cdot \mathbf{a}$，所以结果相同。

### **2. 计算模长**
向量的模（欧几里得范数）定义为：
$$
\|\mathbf{a}\| = \sqrt{\sum_{i=1}^{n} a_i^2}
$$
计算$\mathbf{a}$的模：
$$
\|\mathbf{a}\| = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5
$$
计算$\mathbf{e}_1$的模：
$$
\|\mathbf{e}_1\| = \sqrt{1^2 + 0^2} = \sqrt{1} = 1
$$

### **3. 计算标量投影**
向量$\mathbf{a}$在$\mathbf{e}_1$上的标量投影定义为：
$$
\text{scalar-proj}_{\mathbf{e}_1} \mathbf{a} = \frac{\mathbf{a} \cdot \mathbf{e}_1}{\|\mathbf{e}_1\|}
$$
代入计算：
$$
\text{scalar-proj}_{\mathbf{e}_1} \mathbf{a} = \frac{3}{1} = 3
$$
向量$\mathbf{e}_1$在$\mathbf{a}$上的标量投影定义为：
$$
\text{scalar-proj}_{\mathbf{a}} \mathbf{e}_1 = \frac{\mathbf{e}_1 \cdot \mathbf{a}}{\|\mathbf{a}\|}
$$
代入计算：
$$
\text{scalar-proj}_{\mathbf{a}} \mathbf{e}_1 = \frac{3}{5} = 0.6
$$

### **4. 结论**
- 向量$\mathbf{a}$在$\mathbf{e}_1$上的投影长度为$3$，表示$\mathbf{a}$在$x$轴上的分量。
- 向量$\mathbf{e}_1$在$\mathbf{a}$上的投影长度为$0.6$，表示单位向量$\mathbf{e}_1$相对于$\mathbf{a}$的贡献比例。
- 由于$\mathbf{e}_1$是标准基向量$(1,0)$，它的投影直接取决于向量$\mathbf{a}$的$x$分量。

该代码的核心思想是利用点积和范数计算投影，从而解析向量在不同方向上的分量。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量

〔代码〕
```python
a = np.array([3, 4])
e1 = np.array([1, 0])
```

## 计算点积

〔代码〕
```python
dot_a_e1 = np.dot(a, e1)
dot_a_e1
```

〔代码〕
```python
dot_e1_a = np.dot(e1, a)
dot_e1_a
```

## 计算向量模长

〔代码〕
```python
norm_a = np.linalg.norm(a)
norm_a
```

〔代码〕
```python
norm_e1 = np.linalg.norm(e1)
norm_e1
```

## 计算标量投影

〔代码〕
```python
scalar_proj_a_on_e1 = dot_a_e1 / norm_e1  # a 在 e1 上的投影
scalar_proj_a_on_e1
```

〔代码〕
```python
scalar_proj_e1_on_a = dot_e1_a / norm_a  # e1 在 a 上的投影
scalar_proj_e1_on_a
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_07_02.ipynb

Chapter 01

# 向量投影
《线性代数》 | 鸢尾花书：数学不难

该代码的数学核心是计算两个向量之间的 **点积**、**模长**、**标量投影** 以及 **向量投影**，从而分析它们在彼此方向上的投影关系。

---

### **1. 向量与点积**
已定义的向量：
$$
\mathbf{a} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}, \quad \mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}
$$
点积（内积）的定义为：
$$
\mathbf{a} \cdot \mathbf{b} = \sum_{i=1}^{n} a_i b_i
$$
也可以用几何定义：
$$
\mathbf{a} \cdot \mathbf{b} = \|\mathbf{a}\| \|\mathbf{b}\| \cos\theta
$$
其中 $\theta$ 是两个向量之间的夹角。

代码计算：
$$
\mathbf{a} \cdot \mathbf{e}_1 = (3 \times 1) + (4 \times 0) = 3
$$
$$
\mathbf{e}_1 \cdot \mathbf{a} = (1 \times 3) + (0 \times 4) = 3
$$
由于点积满足交换律，即 $\mathbf{a} \cdot \mathbf{b} = \mathbf{b} \cdot \mathbf{a}$，所以两者结果相同。

---

### **2. 向量的模长**
向量的欧几里得范数（模长）定义为：
$$
\|\mathbf{a}\| = \sqrt{\sum_{i=1}^{n} a_i^2}
$$
计算 $\mathbf{a}$ 的模：
$$
\|\mathbf{a}\| = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5
$$
计算 $\mathbf{e}_1$ 的模：
$$
\|\mathbf{e}_1\| = \sqrt{1^2 + 0^2} = \sqrt{1} = 1
$$

---

### **3. 标量投影**
标量投影指的是一个向量在另一个向量上的投影长度，计算公式如下：
$$
\text{scalar-sproj}_{\mathbf{b}} \mathbf{a} = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{b}\|}
$$
代入计算：
$$
\text{scalar-proj}_{\mathbf{e}_1} \mathbf{a} = \frac{3}{1} = 3
$$
$$
\text{scalar-proj}_{\mathbf{a}} \mathbf{e}_1 = \frac{3}{5} = 0.6
$$

标量投影的几何意义：
- $\mathbf{a}$ 在 $\mathbf{e}_1$ 上的标量投影 $3$ 代表 $\mathbf{a}$ 在 $x$ 轴上的分量。
- $\mathbf{e}_1$ 在 $\mathbf{a}$ 上的标量投影 $0.6$ 代表 $\mathbf{e}_1$ 在 $\mathbf{a}$ 方向的分量大小。

---

### **4. 向量投影**
向量投影不仅包括长度，还保持方向，计算公式：
$$
\text{proj}_{\mathbf{b}} \mathbf{a} = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{b}\|^2} \mathbf{b}
$$
计算 $\mathbf{a}$ 在 $\mathbf{e}_1$ 上的向量投影：
$$
\text{proj}_{\mathbf{e}_1} \mathbf{a} = \frac{3}{1^2} \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 3 \\ 0 \end{bmatrix}
$$
计算 $\mathbf{e}_1$ 在 $\mathbf{a}$ 上的向量投影：
$$
\text{proj}_{\mathbf{a}} \mathbf{e}_1 = \frac{3}{5^2} \begin{bmatrix} 3 \\ 4 \end{bmatrix} = \frac{3}{25} \begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 0.36 \\ 0.48 \end{bmatrix}
$$

---

### **5. 结论**
- **标量投影** 计算向量的投影长度，忽略方向性。
- **向量投影** 计算向量在另一向量方向上的投影，保持方向信息。
- 向量 $\mathbf{a}$ 在 $\mathbf{e}_1$ 上的投影是 $\begin{bmatrix} 3 \\ 0 \end{bmatrix}$，表示 $\mathbf{a}$ 的 $x$ 轴分量。
- 向量 $\mathbf{e}_1$ 在 $\mathbf{a}$ 上的投影是 $\begin{bmatrix} 0.36 \\ 0.48 \end{bmatrix}$，表示单位基向量 $\mathbf{e}_1$ 在 $\mathbf{a}$ 方向上的投影分量。

这些计算在 **计算机图形学、信号处理、机器学习和物理学** 等领域都有广泛应用，尤其是在 **正交分解、最小二乘回归、特征向量分析** 等问题中。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量

〔代码〕
```python
a = np.array([3, 4])
e1 = np.array([1, 0])
```

## 计算点积

〔代码〕
```python
dot_a_e1 = np.dot(a, e1)
dot_a_e1
```

〔代码〕
```python
dot_e1_a = np.dot(e1, a)
dot_e1_a
```

## 计算向量模长

〔代码〕
```python
norm_a = np.linalg.norm(a)
norm_a
```

〔代码〕
```python
norm_e1 = np.linalg.norm(e1)
norm_e1
```

## 计算标量投影

〔代码〕
```python
scalar_proj_a_on_e1 = dot_a_e1 / norm_e1  # a 在 e1 上的投影
scalar_proj_a_on_e1
```

〔代码〕
```python
scalar_proj_e1_on_a = dot_e1_a / norm_a  # e1 在 a 上的投影
scalar_proj_e1_on_a
```

## 计算向量投影

〔代码〕
```python
vector_proj_a_on_e1 = (dot_a_e1 / norm_e1**2) * e1  # 向量 a 在 e1 上的投影
vector_proj_a_on_e1
```

〔代码〕
```python
vector_proj_e1_on_a = (dot_e1_a / norm_a**2) * a  # 向量 e1 在 a 上的投影
vector_proj_e1_on_a
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_07_03.ipynb

Chapter 01

# 向量正交分解
《线性代数》 | 鸢尾花书：数学不难

这段代码的数学核心思想是：**将一个二维向量 $\mathbf{a}$ 沿任意旋转角 $\theta$ 所定义的正交基向量进行正交分解（orthogonal decomposition）**，即把 $\mathbf{a}$ 拆分成在这组正交基下的两个分量，并验证它们之和仍等于原始向量。

---

### 数学背景和目标

已知一个二维向量 $\mathbf{a} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}$，我们希望将它分解为两个正交方向上的分量：

- 方向一：与单位向量 $\mathbf{v}_1$ 方向相同，定义为  
  $$\mathbf{v}_1 = \begin{bmatrix} \cos\theta \\ \sin\theta \end{bmatrix}$$
- 方向二：与单位向量 $\mathbf{v}_2$ 方向相同，垂直于 $\mathbf{v}_1$，定义为  
  $$\mathbf{v}_2 = \begin{bmatrix} -\sin\theta \\ \cos\theta \end{bmatrix}$$

$\mathbf{v}_1$ 和 $\mathbf{v}_2$ 构成一个二维空间中的**标准正交基底（orthonormal basis）**。

我们要做的是将 $\mathbf{a}$ 写成两个正交向量的和，即：
$$
\mathbf{a} = \mathbf{a}_{\mathbf{v}_1} + \mathbf{a}_{\mathbf{v}_2}
$$
其中：

- $\mathbf{a}_{\mathbf{v}_1}$ 是 $\mathbf{a}$ 在 $\mathbf{v}_1$ 方向上的投影；
- $\mathbf{a}_{\mathbf{v}_2}$ 是 $\mathbf{a}$ 在 $\mathbf{v}_2$ 方向上的投影。

---

### 投影计算方法

对于任意向量 $\mathbf{a}$ 和单位向量 $\mathbf{v}$，其在 $\mathbf{v}$ 方向上的投影公式为：

- **标量投影（投影坐标）：**  
  $$
  \text{scalar\_proj}_{\mathbf{v}}(\mathbf{a}) = \mathbf{a} \cdot \mathbf{v}
  $$
- **向量投影：**  
  $$
  \text{proj}_{\mathbf{v}}(\mathbf{a}) = (\mathbf{a} \cdot \mathbf{v}) \cdot \mathbf{v}
  $$

因此我们得到两个向量投影：

$$
\mathbf{a}_{\mathbf{v}_1} = (\mathbf{a} \cdot \mathbf{v}_1) \cdot \mathbf{v}_1 \\
\mathbf{a}_{\mathbf{v}_2} = (\mathbf{a} \cdot \mathbf{v}_2) \cdot \mathbf{v}_2
$$

最终验证：
$$
\mathbf{a}_{\mathbf{v}_1} + \mathbf{a}_{\mathbf{v}_2} = \mathbf{a}
$$

---

### 数值代入说明

代码中 $\theta = 30^\circ$，被转化为弧度：
$$
\theta = \frac{30}{180} \pi = \frac{\pi}{6}
$$

代入后单位向量变为：
$$
\mathbf{v}_1 = \begin{bmatrix} \cos\left(\frac{\pi}{6}\right) \\ \sin\left(\frac{\pi}{6}\right) \end{bmatrix}
= \begin{bmatrix} \frac{\sqrt{3}}{2} \\ \frac{1}{2} \end{bmatrix}, \quad
\mathbf{v}_2 = \begin{bmatrix} -\frac{1}{2} \\ \frac{\sqrt{3}}{2} \end{bmatrix}
$$

然后进行点积、缩放、拼接，得到两个投影向量，其和正好等于原始向量 $\mathbf{a}$，即完成一次**二维向量在任意正交基下的分解**。

---

这段代码在数学上等价于对 $\mathbb{R}^2$ 中任意向量做一次基变换和投影运算，是线性代数中“正交投影”与“坐标变换”的经典操作。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量 a

〔代码〕
```python
a = np.array([3,4])
```

## 自定函数

〔代码〕
```python
def decompose(a, theta):
    v1 = np.array([np.cos(theta), np.sin(theta)])
    v2 = np.array([-np.sin(theta), np.cos(theta)])

    # 标量投影 (坐标)
    a_v1 = np.dot(a,v1)
    a_v2 = np.dot(a,v2)

    # 向量投影 (正交分解)
    proj_a_v1 = a_v1 * v1
    proj_a_v2 = a_v2 * v2

    return proj_a_v1,proj_a_v2
```

## 正交分解

〔代码〕
```python
theta = 30
theta = theta /180 * np.pi
```

〔代码〕
```python
proj_a_v1,proj_a_v2 = decompose(a, theta)
```

〔代码〕
```python
proj_a_v1
```

〔代码〕
```python
proj_a_v2
```

## 验证

〔代码〕
```python
proj_a_v1 + proj_a_v2
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_08_01.ipynb

Chapter 01

# L1范数
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目的是计算两个向量 $a$ 和 $b$ 的 $L_1$ 范数（曼哈顿距离范数）。在数学上，$L_1$ 范数定义为向量中所有元素的绝对值之和：

$$
\| x \|_1 = \sum_{i=1}^{n} |x_i|
$$

其中，$x$ 是 $n$ 维向量，$|x_i|$ 表示向量分量的绝对值。

---

### **步骤解析**

1. **初始化向量**：
   - 向量 $a$ 被定义为：
    $$
     a = \begin{bmatrix} 3 \\ -4 \end{bmatrix}
     $$
   - 向量 $b$ 被定义为：
    $$
     b = \begin{bmatrix} 0 \\ 5 \end{bmatrix}
     $$

2. **计算 $L_1$ 范数**：
   - 使用 `np.linalg.norm(a, ord=1)` 计算 $a$ 的 $L_1$ 范数：
    $$
     \| a \|_1 = |3| + |-4| = 3 + 4 = 7
     $$
   - 另一种计算方法是 `np.sum(np.abs(a))`，其数学表达式为：
    $$
     \sum_{i=1}^{2} |a_i| = |3| + |-4| = 7
     $$
   - 对于 $b$，使用 `np.linalg.norm(b, ord=1)` 计算：
    $$
     \| b \|_1 = |0| + |5| = 0 + 5 = 5
     $$
   - 同样， `np.sum(np.abs(b))` 计算：
    $$
     \sum_{i=1}^{2} |b_i| = |0| + |5| = 5
     $$

---

### **总结**
这段代码利用 NumPy 计算了向量 $L_1$ 范数，也可以直接使用绝对值求和的方式验证结果。数学上，$L_1$ 范数在很多领域（如优化问题、稀疏信号处理）中广泛应用，因为它在某些情况下比欧几里得范数更具鲁棒性（例如，$L_1$ 范数在异常点较多的数据中比 $L_2$ 范数更稳定）。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量

〔代码〕
```python
a = np.array([3, -4])
b = np.array([0, 5])
```

## 计算 L1 范数

〔代码〕
```python
L1_a = np.linalg.norm(a, ord=1)
```

〔代码〕
```python
np.sum(np.abs(a))
```

〔代码〕
```python
L1_b = np.linalg.norm(b, ord=1)
```

〔代码〕
```python
np.sum(np.abs(b))
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_08_02.ipynb

Chapter 01

# L1范数等距线
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度展示了 **L1 范数**（曼哈顿范数）的几何形状，并将其与标准基向量 $e_1 = (1, 0)$ 和 $e_2 = (0, 1)$ 一起在二维平面中可视化。

---

首先，L1 范数定义为向量 $\mathbf{x} = (x_1, x_2)$ 的绝对值和，即：

$$
\|\mathbf{x}\|_1 = |x_1| + |x_2|
$$

代码中的变量 `xx` 和 `yy` 构成了一个二维网格，覆盖了从 $[-8, 8] \times [-8, 8]$ 的平面区域。这相当于在平面上生成了 $1000 \times 1000$ 个点：

$$
(xx, yy) = \{(x, y) \mid x, y \in [-8, 8] \}
$$

接着，对网格上的每个点 $(x, y)$ 计算其对应的 L1 范数值：

$$
zz = |x| + |y|
$$

得到的是一个二维数组 `zz`，其中每个元素代表对应网格点的 L1 范数。

---

在几何上，**L1 范数的等距线（即 $\|\mathbf{x}\|_1 = c$ 的集合）是菱形**，其形状由以下等式描述：

$$
|x_1| + |x_2| = c, \quad c \in \mathbb{R}^+
$$

例如，当 $c = 1$ 时，等距线对应于一个以原点为中心、顶点在 $(1, 0), (0, 1), (-1, 0), (0, -1)$ 的正方形（旋转了45°，看起来像菱形）。

---

代码随后绘制了从 $c = 1$ 到 $c = 8$ 的一系列等高线：

$$
\{|x| + |y| = c \mid c = 1, 2, ..., 8\}
$$

这些等距线层层展开，形成一组菱形轮廓图，这正是 L1 范数等值集合的几何表示。

---

接下来绘制的是二维标准正交基向量：

- $e_1 = (1, 0)$，即 x 轴正方向的单位向量
- $e_2 = (0, 1)$，即 y 轴正方向的单位向量

使用 `plt.quiver` 函数从原点出发分别绘制这两个向量。这两个向量定义了二维空间中最基本的坐标方向。

---

最终图像将包括：

- 黑色的标准基向量箭头；
- 多个颜色渐变的 L1 范数等距线（等高线）；
- 坐标轴、网格线；
- 设置坐标轴范围为 $[-8, 8]$；
- 设置坐标轴比例为 1:1，以保真实几何形状（否则菱形会被拉伸）。

---

这段代码的核心思想是**用可视化方式展示 L1 范数的几何结构及其与标准基之间的关系**，非常适合用于教学“范数”概念、凸集几何结构或优化问题中的可行域展示。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 生成数据

〔代码〕
```python
xx, yy = np.meshgrid(np.linspace(-8, 8, 1000), 
                     np.linspace(-8, 8, 1000))
```

## 计算 L1 范数

〔代码〕
```python
zz = np.abs(xx) + np.abs(yy)  # L1 范数计算公式
```

## 定义标准基向量

〔代码〕
```python
e1 = np.array([1, 0])
e2 = np.array([0, 1])

# 定义颜色
color_e1 = [0, 0, 0]  # 黑色
color_e2 = [0, 0, 0]  # 黑色
```

## 可视化

〔代码〕
```python
plt.figure(figsize=(6, 6))

# 绘制标准基向量 e1 和 e2
plt.quiver(0, 0, e1[0], e1[1], 
           angles='xy', scale_units='xy', 
           scale=1, color=color_e1, 
           label='e1', zorder=1000)

plt.quiver(0, 0, e2[0], e2[1], 
           angles='xy', scale_units='xy', 
           scale=1, color=color_e2, 
           label='e2', zorder=1000)

# 绘制 L1 范数的等距线 
contour = plt.contour(xx, yy, zz,
                      levels=np.arange(1, 9), 
                      cmap='RdYlBu_r')  

# 添加 colorbar
cbar = plt.colorbar(contour)

# 设置坐标轴范围
plt.xlim(-8, 8)
plt.ylim(-8, 8)

# 绘制网格和坐标轴
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.xticks(np.arange(-8, 9, 2))
plt.yticks(np.arange(-8, 9, 2))
plt.grid(True, which='both', linestyle='--', linewidth=0.5, color='0.8')

# 设置等比例显示
plt.gca().set_aspect('equal', adjustable='box')
```

![绘图输出：`LA_01_08_02` 第 11 单元](assets/notebooks/MadeEasy/LA_01_08_02_c11_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_08_03.ipynb

Chapter 01

# L2范数
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目的是计算两个向量 $a$ 和 $b$ 的 $L_2$ 范数（欧几里得范数）。在数学上，$L_2$ 范数定义为向量中各元素平方和的平方根，即：

$$
\| x \|_2 = \sqrt{\sum_{i=1}^{n} x_i^2}
$$

其中，$x$ 是 $n$ 维向量，$x_i$ 是向量的各个分量。

---

### **步骤解析**

1. **初始化向量**：
   - 向量 $a$ 被定义为：
     $$
     a = \begin{bmatrix} 3 \\ -4 \end{bmatrix}
     $$
   - 向量 $b$ 被定义为：
     $$
     b = \begin{bmatrix} 0 \\ 5 \end{bmatrix}
     $$

2. **计算 $L_2$ 范数**：
   - 使用 `np.linalg.norm(a, ord=2)` 计算 $a$ 的 $L_2$ 范数：
     $$
     \| a \|_2 = \sqrt{3^2 + (-4)^2} = \sqrt{9 + 16} = \sqrt{25} = 5
     $$
   - 另一种等效的计算方式是 `np.sqrt(a[0]**2 + a[1]**2)`，其数学表达式为：
     $$
     \sqrt{3^2 + (-4)^2} = 5
     $$
   - 对于 $b$，使用 `np.linalg.norm(b, ord=2)` 计算：
     $$
     \| b \|_2 = \sqrt{0^2 + 5^2} = \sqrt{0 + 25} = \sqrt{25} = 5
     $$
   - 同样， `np.sqrt(b[0]**2 + b[1]**2)` 计算：
     $$
     \sqrt{0^2 + 5^2} = 5
     $$

---

### **总结**
这段代码计算的是 **欧几里得范数**，它表示向量从原点到终点的直线距离（即模长）。在二维情况下，它等价于使用 **勾股定理** 计算直角三角形的斜边长度。$L_2$ 范数在很多应用中具有重要意义，如最小二乘回归、信号处理和机器学习的损失计算。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量

〔代码〕
```python
a = np.array([3, -4])
b = np.array([0, 5])
```

## 计算 L2 范数

〔代码〕
```python
L2_a = np.linalg.norm(a, ord=2) # 默认
```

〔代码〕
```python
np.sqrt(a[0]**2 + a[1]**2)
```

〔代码〕
```python
L2_b = np.linalg.norm(b, ord=2) # 默认
```

〔代码〕
```python
np.sqrt(b[0]**2 + b[1]**2)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_08_04.ipynb

Chapter 01

# L2范数等距线
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学的角度，是在构建二维空间中 **$L^2$ 范数（欧几里得范数）** 的等距线图，并结合标准基向量 $e_1 = (1, 0)$ 与 $e_2 = (0, 1)$ 来可视化该范数下的几何结构。

---

首先，定义了一个二维平面区域，$x, y \in [-8, 8]$，并使用等间距的网格点将这个平面离散化。也就是说，我们在平面上构造了一个 $1000 \times 1000$ 的网格，对应的每个点可以表示为 $(x_i, y_j)$，其中 $x_i, y_j \in [-8, 8]$ 且等间距。

接下来，我们在每个网格点 $(x_i, y_j)$ 上计算它到原点 $(0, 0)$ 的 $L^2$ 范数，也就是欧几里得距离，其数学定义如下：

$$
\| (x, y) \|_2 = \left( x^2 + y^2 \right)^{1/2}
$$

代码中为了通用性，使用了一个变量 $p = 2$，并计算了如下形式的范数：

$$
zz = \left( |x|^p + |y|^p \right)^{1/p}
$$

由于 $p=2$，这正好就是欧几里得范数 $L^2$。如果换成 $p=1$，就是曼哈顿距离（$L^1$ 范数），换成 $p=\infty$ 就是最大值范数。

这样，`zz` 数组中存储的就是平面上每个点到原点的 $L^2$ 距离。

---

接下来，为了给这个范数的结构一个几何直观的展示，程序绘制了 **等范数线**（即等距线），也叫做 **范数球的等高线图**。这些等距线满足：

$$
\| (x, y) \|_2 = c
$$

其中 $c$ 是不同的常数，比如 $c = 1, 2, \dots, 8$。这对应的图形是以原点为圆心的同心圆，因为在 $L^2$ 范数下，满足距离为常数的点集合是一个圆。

---

此外，程序中还绘制了二维空间的两个标准基向量：

- $e_1 = \begin{bmatrix}1 \\ 0\end{bmatrix}$，指向 x 轴正方向；
- $e_2 = \begin{bmatrix}0 \\ 1\end{bmatrix}$，指向 y 轴正方向。

它们作为箭头从原点出发绘制在图上，表示二维空间中最基本的方向。

---

图像的坐标轴被设置为 $[-8, 8]$ 的范围，并启用了网格线、刻度、坐标轴线，使整个图更清晰。最后一行代码 `set_aspect('equal')` 保证了 x 轴和 y 轴的单位长度相同，从而保持几何形状的真实比例——在这种设置下，$L^2$ 范数的等高线就会真实地显示为圆形。

---

总之，这段代码完成了以下数学可视化工作：

1. 以原点为中心，计算每个点的 $L^2$ 范数；
2. 绘制出多个不同半径的 $L^2$ 范数“球”；
3. 展示了标准基向量在这种范数结构下的位置和方向；
4. 结合色彩与图形，把抽象的范数变成了直观的视觉图景。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 生成数据

〔代码〕
```python
xx, yy = np.meshgrid(np.linspace(-8, 8, 1000), 
                     np.linspace(-8, 8, 1000))
```

## 计算 L2范数

〔代码〕
```python
p = 2
zz = (xx**p + yy**p)**(1/p)
```

## 定义标准基向量

〔代码〕
```python
e1 = np.array([1, 0])
e2 = np.array([0, 1])

# 定义颜色
color_e1 = [0, 0, 0]  # 黑色
color_e2 = [0, 0, 0]  # 黑色
```

## 可视化

〔代码〕
```python
plt.figure(figsize=(6, 6))

# 绘制标准基向量 e1 和 e2
plt.quiver(0, 0, e1[0], e1[1], 
           angles='xy', scale_units='xy', 
           scale=1, color=color_e1, 
           label='e1', zorder=1000)

plt.quiver(0, 0, e2[0], e2[1], 
           angles='xy', scale_units='xy', 
           scale=1, color=color_e2, 
           label='e2', zorder=1000)

# 绘制 L1 范数的等距线 
contour = plt.contour(xx, yy, zz,
                      levels=np.arange(1, 9), 
                      cmap='RdYlBu_r')  

# 添加 colorbar
cbar = plt.colorbar(contour)

# 设置坐标轴范围
plt.xlim(-8, 8)
plt.ylim(-8, 8)

# 绘制网格和坐标轴
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.xticks(np.arange(-8, 9, 2))
plt.yticks(np.arange(-8, 9, 2))
plt.grid(True, which='both', linestyle='--', linewidth=0.5, color='0.8')

# 设置等比例显示
plt.gca().set_aspect('equal', adjustable='box')
```

![绘图输出：`LA_01_08_04` 第 11 单元](assets/notebooks/MadeEasy/LA_01_08_04_c11_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_01_08_05.ipynb

Chapter 01

# $L^{\infty}$ 范数
《线性代数》 | 鸢尾花书：数学不难

这段代码的主要目的是计算给定向量 $a$ 和 $b$ 的 $L^{\infty}$ 范数（最大范数，或称为切比雪夫范数）。我们从数学角度来详细解析其背后的概念和计算过程。

---

### 1. $L^p$ 范数的定义

在数学中，$L^p$ 范数（Minkowski 范数）用于衡量向量的大小，它的定义如下：

$$
\| x \|_p = \left( \sum_{i=1}^{n} |x_i|^p \right)^{\frac{1}{p}}
$$

当 $p = \infty$ 时，$L^\infty$ 范数定义为：

$$
\| x \|_{\infty} = \max_{i} |x_i|
$$

即向量中所有元素的绝对值的最大值。

---

### 2. 代码解析

#### **2.1 初始化向量**
```python
a = np.array([3, -4])
b = np.array([0, 5])
```
这里定义了两个向量：
- 向量 $a = (3, -4)$
- 向量 $b = (0, 5)$

#### **2.2 计算 $L^{\infty}$ 范数**
```python
L_inf_a = np.linalg.norm(a, ord=np.inf)
```
这一步计算向量 $a$ 的 $L^{\infty}$ 范数。根据定义：
$$
\| a \|_{\infty} = \max(|3|, |-4|) = 4
$$

同理：
```python
L_inf_b = np.linalg.norm(b, ord=np.inf)
```
计算向量 $b$ 的 $L^{\infty}$ 范数：
$$
\| b \|_{\infty} = \max(|0|, |5|) = 5
$$

#### **2.3 直接用 `np.max(np.abs(...))` 验证**
```python
np.max(np.abs(a))
np.max(np.abs(b))
```
`np.abs(a)` 计算向量中每个元素的绝对值：
$$
\text{abs}(a) = (3, 4)
$$
然后 `np.max(...)` 取最大值：
$$
\max(3, 4) = 4
$$
与 `np.linalg.norm(a, ord=np.inf)` 结果一致。

同样：
$$
\text{abs}(b) = (0, 5)
$$
$$
\max(0, 5) = 5
$$

---

### 3. 代码整体逻辑
1. **初始化向量 $a, b$**
2. **使用 `np.linalg.norm(..., ord=np.inf)` 计算 $L^{\infty}$ 范数**
3. **用 `np.max(np.abs(...))` 验证计算结果**

最终结果：
$$
\| a \|_{\infty} = 4, \quad \| b \|_{\infty} = 5
$$

这个范数在优化、信号处理和矩阵分析中常用于衡量向量的最大幅值，特别适用于考虑最坏情况的分析。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量

〔代码〕
```python
a = np.array([3, -4])
b = np.array([0, 5])
```

## 计算 $L^{\infty}$ 范数

〔代码〕
```python
L_inf_a = np.linalg.norm(a, ord=np.inf) # 默认
L2_a
```

〔代码〕
```python
np.max(np.abs(a))
```

〔代码〕
```python
L_inf_b = np.linalg.norm(b, ord=np.inf) # 默认
```

〔代码〕
```python
np.max(np.abs(b))
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_02_01_01.ipynb

Chapter 02

# 矩阵的索引切片
《线性代数，初阶》 | 鸢尾花书：数学不难

该代码的核心内容是对一个随机生成的矩阵$A$进行操作，包括可视化、行列索引、单个元素提取以及主对角线提取。我们可以从数学角度详细描述其实现原理。

---

### **1. 初始化**
代码首先导入了必要的库：
- `numpy` 用于数值计算
- `seaborn` 用于数据可视化
- `matplotlib.pyplot` 也是用于可视化，通常与 `seaborn` 配合使用

---

### **2. 矩阵 $A$ 的生成**
设 $A$ 为 $5 \times 12$ 的整数矩阵，其元素范围在 $[0,10)$ 内：

$$
A = \begin{bmatrix}
a_{1,1} & a_{1,2} & \dots & a_{1,12} \\
a_{2,1} & a_{2,2} & \dots & a_{2,12} \\
\vdots & \vdots & \ddots & \vdots \\
a_{5,1} & a_{5,2} & \dots & a_{5,12}
\end{bmatrix}
$$

其中，$a_{i,j} \in \{0,1,2,\dots,9\}$，由 `np.random.randint(0, 10, (5, 12))` 生成。

---

### **3. 矩阵属性**
- `A.shape` 返回矩阵的形状，即 $(5,12)$
- `A.ndim` 返回矩阵的维度，即 $2$（表示这是一个二维矩阵）

---

### **4. 矩阵可视化**
代码使用 `sns.heatmap` 可视化矩阵 $A$，其中：
- `cmap='RdYlBu_r'` 表示颜色映射采用红-黄-蓝的反向配色方案
- `square=True` 使得每个单元格为正方形
- `linecolor='w'` 和 `linewidths=0.25` 设定网格线颜色与宽度

---

### **5. 行索引**
从矩阵 $A$ 提取特定行：
- `A[[0],:]` 提取第一行，返回的是一个 **二维数组**，形状为 $(1,12)$
- `A[0,:]` 提取第一行，返回的是一个 **一维数组**，形状为 $(12,)$
- `A[[1],:]` 提取第二行，返回 $(1,12)$ 维度的数组
- `A[[-1],:]` 提取最后一行，即第五行，返回 $(1,12)$ 维度的数组

数学上，行索引可以表示为：
$$
A[i,:] = \begin{bmatrix} a_{i,1} & a_{i,2} & \dots & a_{i,12} \end{bmatrix}
$$

---

### **6. 列索引**
从矩阵 $A$ 提取特定列：
- `A[:,[0]]` 提取第一列，返回一个 **二维数组**，形状为 $(5,1)$
- `A[:,0]` 提取第一列，返回一个 **一维数组**，形状为 $(5,)$
- `A[:,[1]]` 提取第二列，返回 $(5,1)$ 维度的数组
- `A[:,[-1]]` 提取最后一列，返回 $(5,1)$ 维度的数组

数学上，列索引可以表示为：
$$
A[:,j] = \begin{bmatrix} a_{1,j} \\ a_{2,j} \\ \vdots \\ a_{5,j} \end{bmatrix}
$$

---

### **7. 元素访问**
代码使用 `(row_idx, col_idx)` 方式访问矩阵中的单个元素。例如：
- `A[0,0]` 访问第 $1$ 行，第 $1$ 列的元素，即 $a_{1,1}$
- `A[2,7]` 访问第 $3$ 行，第 $8$ 列的元素，即 $a_{3,8}$
- `A[2,-1]` 访问第 $3$ 行，最后一列的元素，即 $a_{3,12}$
- `A[-1,-1]` 访问最后一行，最后一列的元素，即 $a_{5,12}$

数学表示：
$$
a_{i,j} = A[i, j]
$$

---

### **8. 主对角线**
代码使用 `np.diag(A)` 提取矩阵的主对角线，即：
$$
\text{diag}(A) = \begin{bmatrix} a_{1,1} & a_{2,2} & a_{3,3} & a_{4,4} & a_{5,5} \end{bmatrix}
$$
这是一维数组，形状为 $(5,)$。

使用 `np.diag(np.diag(A))` 构造对角矩阵：
$$
D = \begin{bmatrix}
a_{1,1} & 0 & 0 & 0 & 0 \\
0 & a_{2,2} & 0 & 0 & 0 \\
0 & 0 & a_{3,3} & 0 & 0 \\
0 & 0 & 0 & a_{4,4} & 0 \\
0 & 0 & 0 & 0 & a_{5,5}
\end{bmatrix}
$$
该矩阵只保留了 $A$ 的主对角线元素，其他位置填充为 $0$。

---

### **总结**
- 代码主要处理一个 $5 \times 12$ 的随机整数矩阵，使用 `numpy` 进行索引和元素访问，并使用 `seaborn` 可视化矩阵。
- 代码展示了如何提取特定行、列、单个元素以及主对角线元素，并使用数学公式解释了每个操作的含义。

这样，你可以清晰地理解代码的数学本质！

## 初始化

〔代码〕
```python
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
```

## 创建矩阵

〔代码〕
```python
np.random.seed(88)  # 保证每次运行生成相同的随机数
A = np.random.randint(0, 10, (5, 12))
# 生成一个 5×12 的随机整数矩阵（数值范围 0~10）
A
```

〔代码〕
```python
A.shape
```

〔代码〕
```python
A.ndim
```

## 可视化

〔代码〕
```python
sns.heatmap(A, cmap = 'RdYlBu_r', square = True, 
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_01_01` 第 9 单元](assets/notebooks/MadeEasy/LA_02_01_01_c9_0.png)

## 行索引

〔代码〕
```python
a_row_1 = A[[0],:]
# 结果为二维数组
a_row_1
```

〔代码〕
```python
A[0,:]
# 结果为一维数组
```

〔代码〕
```python
a_row_2 = A[[1],:]
# 结果为二维数组
a_row_2
```

〔代码〕
```python
a_row_5 = A[[-1],:]
a_row_5
```

## 列索引

〔代码〕
```python
a_col_1 = A[:,[0]]
# 结果为二维数组
a_col_1
```

〔代码〕
```python
A[:,0]
```

〔代码〕
```python
a_col_2 = A[:,[1]]
# 结果为二维数组
a_col_2
```

〔代码〕
```python
A[:,1]
```

〔代码〕
```python
a_col_12 = A[:,[-1]]
# 结果为二维数组
a_col_12
```

〔代码〕
```python
A[:,-1]
```

## 元素

〔代码〕
```python
row_idx, col_idx = 0, 0
# 第1行、第1列元素
a_1_1 = A[row_idx, col_idx]
a_1_1
```

〔代码〕
```python
row_idx, col_idx = 2, 7
# 第3行、第8列元素
a_3_8 = A[row_idx, col_idx]
a_3_8
```

〔代码〕
```python
a_3_12 = A[2, -1]
# 第3行、第12列 (最后一列）
a_3_12
```

〔代码〕
```python
row_idx, col_idx = -1, -1
# 第5行 (最后一行)、第8列元素 (最后一列)
a_5_12 = A[row_idx, col_idx]
a_5_12
```

## 主对角线元素

〔代码〕
```python
np.diag(A)
```

〔代码〕
```python
np.diag(np.diag(A))
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_02_01_02.ipynb

Chapter 02

# 矩阵加减、数乘
《线性代数，初阶》 | 鸢尾花书：数学不难

该代码主要演示了矩阵的基本运算，包括矩阵的加法、减法、数乘以及零矩阵和单位矩阵的构造。我们从数学的角度详细描述每个步骤，并用数学公式表示。

---

### **1. 初始化**
代码首先导入 `numpy` 作为数学计算库，以便处理矩阵运算。

---

### **2. 矩阵 $A$ 和 $B$ 的定义**
代码使用 `np.random.randint(0, 10, (5,8))` 生成两个 $5 \times 8$ 的随机整数矩阵 $A$ 和 $B$，其元素范围在 $[0,10)$ 之间。

设 $A$ 和 $B$ 为：
$$
A = \begin{bmatrix}
a_{1,1} & a_{1,2} & \dots & a_{1,8} \\
a_{2,1} & a_{2,2} & \dots & a_{2,8} \\
\vdots & \vdots & \ddots & \vdots \\
a_{5,1} & a_{5,2} & \dots & a_{5,8}
\end{bmatrix}
$$

$$
B = \begin{bmatrix}
b_{1,1} & b_{1,2} & \dots & b_{1,8} \\
b_{2,1} & b_{2,2} & \dots & b_{2,8} \\
\vdots & \vdots & \ddots & \vdots \\
b_{5,1} & b_{5,2} & \dots & b_{5,8}
\end{bmatrix}
$$

其中 $a_{i,j}, b_{i,j} \in \{0,1,2,\dots,9\}$。

---

### **3. 矩阵加法**
代码计算 $A$ 和 $B$ 的矩阵加法：
$$
C = A + B
$$
即
$$
C = \begin{bmatrix}
a_{1,1} + b_{1,1} & a_{1,2} + b_{1,2} & \dots & a_{1,8} + b_{1,8} \\
a_{2,1} + b_{2,1} & a_{2,2} + b_{2,2} & \dots & a_{2,8} + b_{2,8} \\
\vdots & \vdots & \ddots & \vdots \\
a_{5,1} + b_{5,1} & a_{5,2} + b_{5,2} & \dots & a_{5,8} + b_{5,8}
\end{bmatrix}
$$
矩阵加法要求 $A$ 和 $B$ 形状相同，按 **逐元素** 相加。

---

### **4. 矩阵减法**
代码计算 $A$ 和 $B$ 的矩阵减法：
$$
D = A - B
$$
即
$$
D = \begin{bmatrix}
a_{1,1} - b_{1,1} & a_{1,2} - b_{1,2} & \dots & a_{1,8} - b_{1,8} \\
a_{2,1} - b_{2,1} & a_{2,2} - b_{2,2} & \dots & a_{2,8} - b_{2,8} \\
\vdots & \vdots & \ddots & \vdots \\
a_{5,1} - b_{5,1} & a_{5,2} - b_{5,2} & \dots & a_{5,8} - b_{5,8}
\end{bmatrix}
$$
矩阵减法与加法类似，按 **逐元素** 相减。

---

### **5. 矩阵的数乘**
代码计算 $A$ 的数乘：
$$
k \cdot A
$$
其中 $k = 2$，即：
$$
2 \times \begin{bmatrix}
a_{1,1} & a_{1,2} & \dots & a_{1,8} \\
a_{2,1} & a_{2,2} & \dots & a_{2,8} \\
\vdots & \vdots & \ddots & \vdots \\
a_{5,1} & a_{5,2} & \dots & a_{5,8}
\end{bmatrix}
=
\begin{bmatrix}
2a_{1,1} & 2a_{1,2} & \dots & 2a_{1,8} \\
2a_{2,1} & 2a_{2,2} & \dots & 2a_{2,8} \\
\vdots & \vdots & \ddots & \vdots \\
2a_{5,1} & 2a_{5,2} & \dots & 2a_{5,8}
\end{bmatrix}
$$
标量数乘就是将 $A$ 的每个元素都乘以 $2$。

此外，代码计算：
$$
0 \times A
$$
结果是一个 **全零矩阵**：
$$
\begin{bmatrix}
0 & 0 & \dots & 0 \\
0 & 0 & \dots & 0 \\
\vdots & \vdots & \ddots & \vdots \\
0 & 0 & \dots & 0
\end{bmatrix}
$$

---

### **6. 构造零矩阵**
`np.zeros_like(A)` 生成与 $A$ 形状相同的全零矩阵：
$$
\begin{bmatrix}
0 & 0 & \dots & 0 \\
0 & 0 & \dots & 0 \\
\vdots & \vdots & \ddots & \vdots \\
0 & 0 & \dots & 0
\end{bmatrix}
$$

---

### **7. 构造全 1 矩阵**
`np.ones_like(A)` 生成与 $A$ 形状相同的全 1 矩阵：
$$
\begin{bmatrix}
1 & 1 & \dots & 1 \\
1 & 1 & \dots & 1 \\
\vdots & \vdots & \ddots & \vdots \\
1 & 1 & \dots & 1
\end{bmatrix}
$$
这种矩阵在计算中通常用于 **元素加法的单位矩阵**，即：
$$
A + O = \begin{bmatrix}
a_{1,1} + 1 & a_{1,2} + 1 & \dots & a_{1,8} + 1 \\
a_{2,1} + 1 & a_{2,2} + 1 & \dots & a_{2,8} + 1 \\
\vdots & \vdots & \ddots & \vdots \\
a_{5,1} + 1 & a_{5,2} + 1 & \dots & a_{5,8} + 1
\end{bmatrix}
$$

---

### **总结**
1. **矩阵加法** 和 **矩阵减法** 都是 **逐元素** 计算，要求形状相同。
2. **数乘** 将矩阵的每个元素都乘以标量。
3. **零矩阵** 是所有元素为零的矩阵，通常用于初始化或作为加法的单位元。
4. **全 1 矩阵** 可以用于对矩阵所有元素进行平移（加 1）。

通过这些操作，可以构建更复杂的矩阵计算！

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义两个相同大小的矩阵 A 和 B

〔代码〕
```python
np.random.seed(88)  # 保证每次运行生成相同的随机数
A = np.random.randint(0, 10, (5, 8))
```

〔代码〕
```python
A
```

〔代码〕
```python
B = np.random.randint(0, 10, (5, 8))
```

〔代码〕
```python
B
```

## 矩阵加法：A + B

〔代码〕
```python
matrix_addition = A + B
matrix_addition
```

## 矩阵减法：A - B

〔代码〕
```python
matrix_subtraction = A - B
matrix_subtraction
```

## 矩阵的数乘

〔代码〕
```python
k = 2 # 标量
```

〔代码〕
```python
matrix_scalar_multiplication = k * A
matrix_scalar_multiplication
```

〔代码〕
```python
0 * A
```

〔代码〕
```python
np.zeros_like(A)
```

〔代码〕
```python
np.ones_like(A)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_02_02_01.ipynb

Chapter 02

# 矩阵转置
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心是对一个随机整数矩阵 $A$ 进行转置操作，并使用 `seaborn.heatmap` 进行可视化，以直观展示数据的结构及其变化。以下是详细的数学分析：

### **1. 矩阵 $A$ 的初始化**
代码首先使用 `numpy` 生成一个 $5 \times 12$ 的随机整数矩阵 $A$，其中元素的取值范围是 $[0,9]$：
\[
A = \begin{bmatrix} 
a_{11} & a_{12} & \dots & a_{1,12} \\ 
a_{21} & a_{22} & \dots & a_{2,12} \\ 
\vdots & \vdots & \ddots & \vdots \\ 
a_{51} & a_{52} & \dots & a_{5,12} 
\end{bmatrix}
\]
其中 $a_{ij} \in \mathbb{Z}, \quad 0 \leq a_{ij} \leq 9$。

代码使用 `np.random.seed(88)` 确保每次运行时 $A$ 的内容保持一致。然后利用 `seaborn.heatmap` 进行可视化，`cmap='RdYlBu_r'` 设置了颜色映射，使得数值较小的元素偏蓝色，数值较大的元素偏红色。

### **2. 矩阵的转置**
矩阵 $A$ 的转置 $A^T$ 是交换行列索引得到的矩阵：
\[
A^T = \begin{bmatrix} 
a_{11} & a_{21} & \dots & a_{51} \\ 
a_{12} & a_{22} & \dots & a_{52} \\ 
\vdots & \vdots & \ddots & \vdots \\ 
a_{1,12} & a_{2,12} & \dots & a_{5,12} 
\end{bmatrix}
\]
其形状从 $5 \times 12$ 变为 $12 \times 5$。代码 `A_T = A.T` 完成这个操作，并再次使用 `seaborn.heatmap` 进行可视化。

### **3. 行向量的提取及转置**
代码通过 `A[[i],:]` 提取第 $i$ 行（即形状保持为 $1 \times 12$），然后通过 `.T` 进行转置，得到形状为 $12 \times 1$ 的列向量：
\[
A[i,:] =
\begin{bmatrix} a_{i1} & a_{i2} & \dots & a_{i,12} \end{bmatrix}
\]
转置后变为：
\[
A[i,:]^T =
\begin{bmatrix} a_{i1} \\ a_{i2} \\ \vdots \\ a_{i,12} \end{bmatrix}
\]
可视化展示了这些行向量的不同表现形式。

### **4. 列向量的提取及转置**
代码通过 `A[:,[j]]` 提取矩阵的第 $j$ 列，生成形状为 $5 \times 1$ 的矩阵：
\[
A[:, j] =
\begin{bmatrix} a_{1j} \\ a_{2j} \\ \vdots \\ a_{5j} \end{bmatrix}
\]
转置后得到 $1 \times 5$ 的行向量：
\[
A[:, j]^T =
\begin{bmatrix} a_{1j} & a_{2j} & \dots & a_{5j} \end{bmatrix}
\]
代码依次对不同的列执行此操作，并使用 `seaborn.heatmap` 进行可视化。

### **5. 主要数学性质**
1. **转置的性质**
   - $(A^T)^T = A$
   - $(A + B)^T = A^T + B^T$
   - $(AB)^T = B^T A^T$（适用于可乘矩阵）

2. **矩阵索引**
   - $A[i,:]$ 提取第 $i$ 行，形状保持为 $1 \times n$。
   - $A[:,j]$ 提取第 $j$ 列，形状保持为 $m \times 1$。
   - 转置后行变列，列变行。

### **6. 可视化的作用**
使用 `seaborn.heatmap` 显示矩阵数据，使数据的模式和结构更加直观，特别是矩阵转置前后的形态变化。由于 `annot=True`，图中的每个单元格都会显示其具体的数值，以便观察不同数值的分布情况。

### **总结**
这段代码主要演示了：
- 生成一个 $5 \times 12$ 的随机整数矩阵；
- 计算其转置，并对比原矩阵和转置矩阵的结构；
- 提取不同的行向量和列向量，并研究它们的转置特性；
- 通过 `seaborn.heatmap` 进行可视化，增强数据的直观理解。

整体上，这是一组用于研究矩阵转置及其可视化方法的代码示例，在数据科学和线性代数学习中非常有价值。

## 初始化

〔代码〕
```python
import numpy as np
import seaborn as sns
```

〔代码〕
```python
np.random.seed(88)  # 保证每次运行生成相同的随机数
A = np.random.randint(0, 10, (5, 12))
A
```

〔代码〕
```python
sns.heatmap(A, cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 5 单元](assets/notebooks/MadeEasy/LA_02_02_01_c5_1.png)

## 计算矩阵 A 的转置

〔代码〕
```python
A_T = A.T
A_T
```

〔代码〕
```python
sns.heatmap(A_T, cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 8 单元](assets/notebooks/MadeEasy/LA_02_02_01_c8_1.png)

## 行向量的转置

〔代码〕
```python
A[[0],:]
```

〔代码〕
```python
sns.heatmap(A[[0],:], cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 11 单元](assets/notebooks/MadeEasy/LA_02_02_01_c11_1.png)

〔代码〕
```python
sns.heatmap(A[[0],:].T, cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 12 单元](assets/notebooks/MadeEasy/LA_02_02_01_c12_1.png)

〔代码〕
```python
A[[1],:]
```

〔代码〕
```python
sns.heatmap(A[[1],:], cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 14 单元](assets/notebooks/MadeEasy/LA_02_02_01_c14_1.png)

〔代码〕
```python
A[[-1],:]
```

〔代码〕
```python
sns.heatmap(A[[-1],:].T, cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 16 单元](assets/notebooks/MadeEasy/LA_02_02_01_c16_1.png)

## 列向量的转置

〔代码〕
```python
A[:,[0]]
```

〔代码〕
```python
sns.heatmap(A[:,[0]], cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 19 单元](assets/notebooks/MadeEasy/LA_02_02_01_c19_1.png)

〔代码〕
```python
sns.heatmap(A[:,[0]].T, cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 20 单元](assets/notebooks/MadeEasy/LA_02_02_01_c20_1.png)

〔代码〕
```python
A[:,[1]]
```

〔代码〕
```python
sns.heatmap(A[:,[1]], cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 22 单元](assets/notebooks/MadeEasy/LA_02_02_01_c22_1.png)

〔代码〕
```python
sns.heatmap(A[:,[1]].T, cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 23 单元](assets/notebooks/MadeEasy/LA_02_02_01_c23_1.png)

〔代码〕
```python
A[:,[7]]
```

〔代码〕
```python
sns.heatmap(A[:,[7]], cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 25 单元](assets/notebooks/MadeEasy/LA_02_02_01_c25_1.png)

〔代码〕
```python
sns.heatmap(A[:,[7]].T, cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 26 单元](assets/notebooks/MadeEasy/LA_02_02_01_c26_1.png)

〔代码〕
```python
A[:,[-1]]
```

〔代码〕
```python
sns.heatmap(A[:,[-1]], cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 28 单元](assets/notebooks/MadeEasy/LA_02_02_01_c28_1.png)

〔代码〕
```python
sns.heatmap(A[:,[0]].T, cmap = 'RdYlBu_r', square = True, 
            cbar = False, annot = True, vmin = 0, vmax = 9,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_02_01` 第 29 单元](assets/notebooks/MadeEasy/LA_02_02_01_c29_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_02_02_02.ipynb

Chapter 02

# 不同形状的矩阵转置
《线性代数》 | 鸢尾花书：数学不难

这段代码主要研究不同类型的向量和矩阵，并分析它们的转置性质。代码从基本的行向量、列向量到更复杂的矩阵（细高矩阵、扁平矩阵、方阵、对称矩阵）逐步展开，并使用 `.T` 进行转置操作。下面是详细的数学分析：

---

### **1. 行向量（1D 数组）**
代码首先定义了一个一维 NumPy 数组：
$$
\text{row\_vector\_1d} = \begin{bmatrix} 1 & 2 & 3 & 4 \end{bmatrix}
$$
在 NumPy 中，这是一个 **1D 数组**，其形状为 $(4,)$。尝试对其执行 `.T` 操作不会改变形状，因为 NumPy 认为它是一个 **扁平数组**，而不是严格意义上的矩阵。因此：
$$
\text{row\_vector\_1d}^T = \text{row\_vector\_1d}
$$
这表明对于 **1D 数组而言，转置没有作用**。

---

### **2. 行向量（2D 数组）**
为了保证转置的正确性，我们使用二维数组：
$$
\text{row\_vector\_2d} = \begin{bmatrix} 1 & 2 & 3 & 4 \end{bmatrix}
$$
其形状为 $(1,4)$。此时，对其执行 `.T` 转置操作，会变为列向量：
$$
\text{row\_vector\_2d}^T =
\begin{bmatrix} 1 \\ 2 \\ 3 \\ 4 \end{bmatrix}
$$
转置后的形状变为 $(4,1)$，即一个 **列向量**。

---

### **3. 列向量（2D 数组）**
定义一个 **列向量**：
$$
\text{col\_vector} =
\begin{bmatrix} 1 \\ 2 \\ 3 \\ 4 \end{bmatrix}
$$
其形状为 $(4,1)$。执行 `.T` 之后：
$$
\text{col\_vector}^T =
\begin{bmatrix} 1 & 2 & 3 & 4 \end{bmatrix}
$$
转置后的形状变为 $(1,4)$，即变为一个 **行向量**。

---

### **4. 细高矩阵（Tall Matrix）**
代码定义了一个 **细高矩阵**，即行数大于列数的矩阵：
$$
\text{tall\_matrix} =
\begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{bmatrix}
$$
形状为 $(3,2)$。执行 `.T` 转置后：
$$
\text{tall\_matrix}^T =
\begin{bmatrix} 1 & 3 & 5 \\ 2 & 4 & 6 \end{bmatrix}
$$
转置后的形状变为 $(2,3)$，行数和列数发生互换。

---

### **5. 扁平矩阵（Wide Matrix）**
定义一个 **扁平矩阵**，即列数大于行数：
$$
\text{wide\_matrix} =
\begin{bmatrix} 1 & 2 & 3 & 4 \\ 5 & 6 & 7 & 8 \end{bmatrix}
$$
形状为 $(2,4)$。执行 `.T` 转置后：
$$
\text{wide\_matrix}^T =
\begin{bmatrix} 1 & 5 \\ 2 & 6 \\ 3 & 7 \\ 4 & 8 \end{bmatrix}
$$
转置后的形状变为 $(4,2)$，行列互换。

---

### **6. 方阵（Square Matrix）**
方阵是行数等于列数的矩阵：
$$
\text{square\_matrix} =
\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{bmatrix}
$$
形状为 $(3,3)$。执行 `.T` 转置后：
$$
\text{square\_matrix}^T =
\begin{bmatrix} 1 & 4 & 7 \\ 2 & 5 & 8 \\ 3 & 6 & 9 \end{bmatrix}
$$
转置仍然是一个 $(3,3)$ 的方阵，但主对角线之外的元素发生了交换。

---

### **7. 对称矩阵（Symmetric Matrix）**
定义一个 **对称矩阵**：
$$
\text{symmetric\_matrix} =
\begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 5 \\ 3 & 5 & 6 \end{bmatrix}
$$
它的转置为：
$$
\text{symmetric\_matrix}^T =
\begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 5 \\ 3 & 5 & 6 \end{bmatrix}
$$
由于 $A^T = A$，所以该矩阵是**对称矩阵**。

---

### **总结**
1. **1D 数组（行向量）** 在 NumPy 中不能正确转置，仍然是 1D 数组。
2. **2D 行向量** 可以正确转置，变为列向量。
3. **2D 列向量** 也可以正确转置，变为行向量。
4. **矩阵的转置** 是将行和列互换：
   - 细高矩阵的转置变为扁平矩阵。
   - 扁平矩阵的转置变为细高矩阵。
   - 方阵的转置仍然是方阵，但元素交换。
5. **对称矩阵** 满足 $A^T = A$，因此转置后不变。

这些操作是线性代数和数据科学中的基础概念，广泛应用于机器学习、信号处理和图像分析中。

## 初始化

〔代码〕
```python
import numpy as np
```

## 行向量（1D 数组）

〔代码〕
```python
row_vector_1d = np.array([1, 2, 3, 4])  # 一维数组（行向量）
row_vector_1d
```

〔代码〕
```python
row_vector_1d.T
```

## 行向量（2D 数组）

〔代码〕
```python
row_vector_2d = np.array([[1, 2, 3, 4]])  # 2D 行向量
row_vector_2d
```

〔代码〕
```python
row_vector_2d.T
```

〔代码〕
```python
## 列向量（2D 数组）
```

〔代码〕
```python
col_vector = np.array([[1], [2], [3], [4]])
```

〔代码〕
```python
col_vector
```

〔代码〕
```python
col_vector.T
```

## 细高矩阵

〔代码〕
```python
tall_matrix = np.array([[1, 2], 
                        [3, 4], 
                        [5, 6]])
tall_matrix
```

〔代码〕
```python
tall_matrix.T
```

〔代码〕
```python
## 扁平矩阵（2x4）
wide_matrix = np.array([[1, 2, 3, 4], 
                        [5, 6, 7, 8]])
wide_matrix
```

〔代码〕
```python
wide_matrix.T
```

## 方阵（3x3）

〔代码〕
```python
square_matrix = np.array([[1, 2, 3], 
                          [4, 5, 6], 
                          [7, 8, 9]])
square_matrix
```

〔代码〕
```python
square_matrix.T
```

## 对称矩阵（3x3）

〔代码〕
```python
symmetric_matrix = np.array([[1, 2, 3], 
                             [2, 4, 5], 
                             [3, 5, 6]])
```

〔代码〕
```python
symmetric_matrix
```

〔代码〕
```python
symmetric_matrix.T
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_02_04_01.ipynb

Chapter 02

# 热图可视化矩阵乘法
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目标是执行两个矩阵 $A$ 和 $B$ 的矩阵乘法，并使用热图可视化矩阵的计算过程。矩阵乘法是线性代数的基础运算，在机器学习、统计建模和数据分析等领域具有广泛应用。

---

### 1. 生成随机矩阵

首先，代码生成了两个随机矩阵 $A$ 和 $B$。  
设 $A$ 为一个 $5 \times 8$ 的矩阵，$B$ 为一个 $8 \times 3$ 的矩阵。  
其中，每个元素都是 $[0, 10)$ 之间的随机整数。  
矩阵 $A$ 记作：
$$
A = \begin{bmatrix} 
a_{1,1} & a_{1,2} & \cdots & a_{1,8} \\ 
a_{2,1} & a_{2,2} & \cdots & a_{2,8} \\ 
a_{3,1} & a_{3,2} & \cdots & a_{3,8} \\ 
a_{4,1} & a_{4,2} & \cdots & a_{4,8} \\ 
a_{5,1} & a_{5,2} & \cdots & a_{5,8} 
\end{bmatrix}
$$
矩阵 $B$ 记作：
$$
B = \begin{bmatrix} 
b_{1,1} & b_{1,2} & b_{1,3} \\ 
b_{2,1} & b_{2,2} & b_{2,3} \\ 
\vdots & \vdots & \vdots \\ 
b_{8,1} & b_{8,2} & b_{8,3} 
\end{bmatrix}
$$
由于 $A$ 的列数（$8$）等于 $B$ 的行数（$8$），矩阵乘法 $C = A @ B$ 是可行的。

---

### 2. 计算矩阵乘法

矩阵乘法的计算规则是：  
$C$ 的每个元素 $c_{i,j}$ 由 $A$ 的第 $i$ 行与 $B$ 的第 $j$ 列的对应元素相乘后求和得到，即：
$$
C = A \times B
$$
其具体计算公式如下：
$$
c_{i,j} = \sum_{k=1}^{8} a_{i,k} \cdot b_{k,j}
$$
其中：
- $i$ 表示 $A$ 的行索引，取值范围 $1 \leq i \leq 5$
- $j$ 表示 $B$ 的列索引，取值范围 $1 \leq j \leq 3$
- $k$ 表示求和的索引，对应矩阵 $A$ 的列索引和矩阵 $B$ 的行索引

因此，矩阵 $C$ 的大小为 $5 \times 3$，即：
$$
C = \begin{bmatrix} 
c_{1,1} & c_{1,2} & c_{1,3} \\ 
c_{2,1} & c_{2,2} & c_{2,3} \\ 
c_{3,1} & c_{3,2} & c_{3,3} \\ 
c_{4,1} & c_{4,2} & c_{4,3} \\ 
c_{5,1} & c_{5,2} & c_{5,3} 
\end{bmatrix}
$$
其中每个元素 $c_{i,j}$ 是 $A$ 的第 $i$ 行与 $B$ 的第 $j$ 列的点积。

---

### 3. 可视化矩阵运算

代码使用 **Seaborn** 的 `heatmap` 函数来可视化矩阵 $A$、$B$ 和 $C$，并在中间插入 "=" 和 "@" 符号，使整个图像直观地展示矩阵乘法的过程。

#### 3.1 绘制矩阵 $C$
首先，绘制矩阵 $C$ 的热图，颜色表示元素大小，并隐藏坐标轴标签：
```python
sns.heatmap(C, cmap='RdYlBu_r', xticklabels=[], yticklabels=[], cbar_kws={"orientation": "horizontal"})
```

#### 3.2 插入等号 "="
在第二个子图中插入一个等号 `=`，表示矩阵计算的等式。

#### 3.3 绘制矩阵 $A$
类似方法绘制矩阵 $A$ 的热图，并在子图标题中标记 "A"。

#### 3.4 插入乘号 "@"
在第四个子图中插入矩阵乘法的符号 `"@"`，表示矩阵 $A$ 与 $B$ 相乘。

#### 3.5 绘制矩阵 $B$
最后，在第五个子图中绘制矩阵 $B$ 的热图，并标记其标题为 "B"。

---

### 4. 结果存储
最终，代码使用 `plt.savefig('AB heatmap.svg')` 将可视化结果保存为 `.svg` 文件，以便进一步查看或分享。

---

### 5. 代码总结
- 生成两个随机整数矩阵 $A \in \mathbb{R}^{5 \times 8}$ 和 $B \in \mathbb{R}^{8 \times 3}$。
- 计算矩阵乘积 $C = A @ B$，其大小为 $5 \times 3$。
- 使用 Seaborn 可视化矩阵 $A$、$B$ 和 $C$，并构建完整的计算表达式 $C = A @ B$ 的热图表示。

这段代码完整地展示了矩阵乘法的计算规则以及其可视化表达，使得矩阵计算的结果更加直观。

## 初始化

〔代码〕
```python
import numpy as np  # 导入数值计算库
import seaborn as sns  # 导入数据可视化库
from matplotlib import pyplot as plt  # 导入绘图库
```

## 创建矩阵A和B

〔代码〕
```python
np.random.seed(88)  # 保证每次运行生成相同的随机数
A = np.random.randint(0, 10, (5, 8))
# 生成一个 5×12 的随机整数矩阵（数值范围 0~10）
A
```

〔代码〕
```python
sns.heatmap(A, cmap = 'RdYlBu_r', square = True, 
            cbar = False,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_04_01` 第 6 单元](assets/notebooks/MadeEasy/LA_02_04_01_c6_1.png)

〔代码〕
```python
B = np.random.randint(0, 10, (8, 3))
# 生成一个 5×12 的随机整数矩阵（数值范围 0~10）
B
```

〔代码〕
```python
sns.heatmap(B, cmap = 'RdYlBu_r', square = True, 
            cbar = False,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_02_04_01` 第 8 单元](assets/notebooks/MadeEasy/LA_02_04_01_c8_1.png)

## 矩阵乘法 A@B

〔代码〕
```python
C = A @ B
C
```

## 可视化矩阵乘法

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(8, 3))  

plt.sca(axs[0])
ax = sns.heatmap(C, cmap='RdYlBu_r', 
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('C')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(A, cmap='RdYlBu_r', 
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('A')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(B, cmap='RdYlBu_r', 
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('B')
```

![绘图输出：`LA_02_04_01` 第 12 单元](assets/notebooks/MadeEasy/LA_02_04_01_c12_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_02_04_02.ipynb

Chapter 02

# 计算矩阵乘法的每个元素
《线性代数》 | 鸢尾花书：数学不难

这段代码主要演示了如何使用 Python 和 NumPy 进行矩阵运算，特别是矩阵乘法的计算和分块验证。具体来说，代码定义了两个矩阵 $A$ 和 $B$，其中 $A$ 是一个 $2 \times 3$ 的矩阵，$B$ 是一个 $3 \times 2$ 的矩阵，形式如下：

$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}, \quad
B = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

代码首先计算了矩阵 $A$ 和 $B$ 的乘积 $C = A @ B$，即：

$$
C = A \cdot B = \begin{bmatrix} 1 \cdot 1 + 2 \cdot 2 + 3 \cdot 3 & 1 \cdot 4 + 2 \cdot 5 + 3 \cdot 6 \\ 4 \cdot 1 + 5 \cdot 2 + 6 \cdot 3 & 4 \cdot 4 + 5 \cdot 5 + 6 \cdot 6 \end{bmatrix} = \begin{bmatrix} 14 & 32 \\ 32 & 77 \end{bmatrix}
$$

接下来，代码通过提取矩阵 $A$ 的行和矩阵 $B$ 的列，验证了矩阵乘法的分块计算。具体来说：

1. 提取矩阵 $A$ 的第一行 $a_1$ 和第二行 $a_2$：
   $$
   a_1 = \begin{bmatrix} 1 & 2 & 3 \end{bmatrix}, \quad
   a_2 = \begin{bmatrix} 4 & 5 & 6 \end{bmatrix}
   $$

2. 提取矩阵 $B$ 的第一列 $b_1$ 和第二列 $b_2$：
   $$
   b_1 = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}, \quad
   b_2 = \begin{bmatrix} 4 \\ 5 \\ 6 \end{bmatrix}
   $$

3. 计算 $a_1$ 和 $b_1$ 的乘积：
   $$
   a_1 \cdot b_1 = 1 \cdot 1 + 2 \cdot 2 + 3 \cdot 3 = 14
   $$

4. 计算 $a_1$ 和 $b_2$ 的乘积：
   $$
   a_1 \cdot b_2 = 1 \cdot 4 + 2 \cdot 5 + 3 \cdot 6 = 32
   $$

5. 计算 $a_2$ 和 $b_1$ 的乘积：
   $$
   a_2 \cdot b_1 = 4 \cdot 1 + 5 \cdot 2 + 6 \cdot 3 = 32
   $$

6. 计算 $a_2$ 和 $b_2$ 的乘积：
   $$
   a_2 \cdot b_2 = 4 \cdot 4 + 5 \cdot 5 + 6 \cdot 6 = 77
   $$

通过这些计算，代码验证了矩阵乘法的分块性质，即矩阵乘积 $C$ 的每个元素 $C_{ij}$ 可以通过 $A$ 的第 $i$ 行与 $B$ 的第 $j$ 列的点积得到。

最后，代码计算了矩阵 $B$ 和 $A$ 的乘积 $D = B @ A$，即：

$$
D = B \cdot A = \begin{bmatrix} 1 \cdot 1 + 4 \cdot 4 & 1 \cdot 2 + 4 \cdot 5 & 1 \cdot 3 + 4 \cdot 6 \\ 2 \cdot 1 + 5 \cdot 4 & 2 \cdot 2 + 5 \cdot 5 & 2 \cdot 3 + 5 \cdot 6 \\ 3 \cdot 1 + 6 \cdot 4 & 3 \cdot 2 + 6 \cdot 5 & 3 \cdot 3 + 6 \cdot 6 \end{bmatrix} = \begin{bmatrix} 17 & 22 & 27 \\ 22 & 29 & 36 \\ 27 & 36 & 45 \end{bmatrix}
$$

这段代码通过具体的数值计算，展示了矩阵乘法的定义、分块计算以及矩阵乘法的不可交换性（即 $A \cdot B \neq B \cdot A$）。

## 初始化

〔代码〕
```python
import numpy as np  # 导入 NumPy 库，用于矩阵运算
```

## 定义矩阵 A

〔代码〕
```python
A = np.array([[1, 2, 3],  # 创建一个 2x3 的矩阵 A
              [4, 5, 6]])  # 矩阵 A 的第二行
```

## 定义矩阵 B

〔代码〕
```python
B = np.array([[1, 4],  # 创建一个 3x2 的矩阵 B
              [2, 5],  # 矩阵 B 的第二行
              [3, 6]])  # 矩阵 B 的第三行
```

## 计算矩阵 A 和 B 的乘积

〔代码〕
```python
C = A @ B  # 使用 @ 运算符计算矩阵 A 和 B 的乘积
C # 打印矩阵乘积
```

## 提取矩阵 A 的第一行

〔代码〕
```python
a_1 = A[[0], :]  # 提取矩阵 A 的第一行，结果为 1x3 矩阵
a_1  # 打印 a_1
```

## 提取矩阵 A 的第二行

〔代码〕
```python
a_2 = A[[1], :]  # 提取矩阵 A 的第二行，结果为 1x3 矩阵
a_2  # 打印 a_2
```

## 提取矩阵 B 的第一列

〔代码〕
```python
b1 = B[:, [0]]  # 提取矩阵 B 的第一列，结果为 3x1 矩阵
b1  # 打印 b1
```

## 提取矩阵 B 的第二列

〔代码〕
```python
b2 = B[:, [1]]  # 提取矩阵 B 的第二列，结果为 3x1 矩阵
b2  # 打印 b2
```

## 计算 a_1 和 b1 的乘积

〔代码〕
```python
a_1 @ b1  # 计算 a_1 和 b1 的矩阵乘积，结果为 1x1 矩阵
```

## 计算 a_1 和 b2 的乘积

〔代码〕
```python
a_1 @ b2  # 计算 a_1 和 b2 的矩阵乘积，结果为 1x1 矩阵
```

## 计算 a_2 和 b1 的乘积

〔代码〕
```python
a_2 @ b1  # 计算 a_2 和 b1 的矩阵乘积，结果为 1x1 矩阵
```

## 计算 a_2 和 b2 的乘积

〔代码〕
```python
a_2 @ b2  # 计算 a_2 和 b2 的矩阵乘积，结果为 1x1 矩阵
```

## 计算矩阵 B 和 A 的乘积

〔代码〕
```python
B @ A  # 使用 @ 运算符计算矩阵 B 和 A 的乘积
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_02_04_03.ipynb

Chapter 02

# 自定义函数计算矩阵乘法
《线性代数》 | 鸢尾花书：数学不难

这段代码的主要任务是从数学角度实现**矩阵乘法**（Matrix Multiplication）的过程，并验证其在不同矩阵顺序下的结果。以下是对代码的详细数学解释：

---

### 1. **矩阵乘法的基本原理**

设有两个矩阵 $A \in \mathbb{R}^{m \times p}$ 和 $B \in \mathbb{R}^{p \times n}$，它们的乘积定义为一个新的矩阵 $C \in \mathbb{R}^{m \times n}$，满足：

$$
C_{ij} = \sum_{k=1}^{p} A_{ik} \cdot B_{kj}, \quad \text{其中 } 1 \leq i \leq m,\ 1 \leq j \leq n
$$

这意味着，$C$ 的第 $i$ 行第 $j$ 列的元素是 $A$ 的第 $i$ 行和 $B$ 的第 $j$ 列的**点积**。

---

### 2. **代码实现的数学对应**

定义的函数 `matrix_multiplication(A, B)` 实际上就是实现上述公式的计算方式：

- 首先获取矩阵 $A$ 和 $B$ 的形状分别为 $(m, p_A)$ 和 $(p_B, n)$。
- 然后检查是否满足矩阵乘法的条件，即 $p_A = p_B$，对应数学上的 $A \in \mathbb{R}^{m \times p}$ 和 $B \in \mathbb{R}^{p \times n}$。
- 接着创建零矩阵 $C \in \mathbb{R}^{m \times n}$。
- 使用三重循环实现：

$$
\text{for } i = 0 \text{ to } m-1:\\
\quad \text{for } j = 0 \text{ to } n-1:\\
\quad\quad \text{for } k = 0 \text{ to } p-1:\\
\quad\quad\quad C[i,j] \mathrel{+}= A[i,k] \cdot B[k,j]
$$

该循环逐元素计算并累加 $C_{ij}$ 的值，和上述数学定义完全一致。

---

### 3. **具体矩阵的构造与运算**

矩阵 $A$ 被定义为：

$$
A = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix} \in \mathbb{R}^{2 \times 3}
$$

然后取其转置得到：

$$
B = A^\top = \begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix} \in \mathbb{R}^{3 \times 2}
$$

再进行两次矩阵乘法：

#### (1) $A \cdot B$

$$
A \cdot B = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}
\cdot
\begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix}
= \begin{bmatrix}
1\cdot1 + 2\cdot2 + 3\cdot3 & 1\cdot4 + 2\cdot5 + 3\cdot6 \\
4\cdot1 + 5\cdot2 + 6\cdot3 & 4\cdot4 + 5\cdot5 + 6\cdot6
\end{bmatrix}
= \begin{bmatrix}
14 & 32 \\
32 & 77
\end{bmatrix}
$$

#### (2) $B \cdot A$

$$
B \cdot A = \begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix}
\cdot
\begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}
= \begin{bmatrix}
1\cdot1 + 4\cdot4 & 1\cdot2 + 4\cdot5 & 1\cdot3 + 4\cdot6 \\
2\cdot1 + 5\cdot4 & 2\cdot2 + 5\cdot5 & 2\cdot3 + 5\cdot6 \\
3\cdot1 + 6\cdot4 & 3\cdot2 + 6\cdot5 & 3\cdot3 + 6\cdot6
\end{bmatrix}
= \begin{bmatrix}
17 & 22 & 27 \\
22 & 29 & 36 \\
27 & 36 & 45
\end{bmatrix}
$$

---

### 4. **总结**

本代码实现的是基础线性代数中最核心的运算之一：**矩阵乘法**，其数学本质是将一个矩阵的行向量与另一个矩阵的列向量进行点积。由于使用的是纯 Python 的循环方式（而不是 NumPy 的矢量化计算），这也帮助我们直观理解矩阵乘法的底层运算逻辑，尤其对学习者理解以下公式至关重要：

$$
C_{ij} = \sum_{k=1}^{p} A_{ik} \cdot B_{kj}
$$

这个公式是整个函数 `matrix_multiplication` 的核心。

## 初始化

〔代码〕
```python
import numpy as np
```

## 自定义函数

〔代码〕
```python
def matrix_multiplication(A, B):

    # 获取矩阵 A 和 B 的形状
    m, p_A = A.shape
    p_B, n = B.shape

    # 检测矩阵形状是否符合矩阵乘法规则
    if p_A != p_B:
        raise ValueError('Dimensions do not match')

    # 初始化结果矩阵 C，形状 (m, n)，初始值设为 0
    C = np.zeros((m, n))

    # 进行矩阵乘法计算，使用三层 for 循环
    for i in range(m):        # 遍历 A 的行
        for j in range(n):    # 遍历 B 的列
            for k in range(p_A):  # 遍历 A 的列 / B 的行
                C[i, j] += A[i, k] * B[k, j]  # 逐元素累加

    return C
```

## 定义矩阵

〔代码〕
```python
A = np.array([[1, 2, 3],
              [4, 5, 6]])
A
```

〔代码〕
```python
B = A.T
B
```

## 矩阵乘法

〔代码〕
```python
matrix_multiplication(A, B)
```

〔代码〕
```python
matrix_multiplication(B, A)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_01_01.ipynb

Chapter 03

# 矩阵乘法第一视角
《线性代数》 | 鸢尾花书：数学不难

这段代码主要涉及矩阵的基本运算，包括矩阵转置、矩阵乘法，以及通过循环逐元素计算矩阵乘积的方式。以下是详细的数学解析：

### 1. 定义矩阵 $A$

代码首先定义了一个 $2 \times 3$ 矩阵 $A$：
$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}
$$
其中，$A$ 具有 2 行 3 列。

### 2. 计算 $A$ 的转置矩阵 $B$

转置操作将矩阵的行和列进行交换，即：
$$
B = A^T = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$
$B$ 是 $3 \times 2$ 矩阵。

### 3. 计算矩阵乘积 $C = A \times B$

矩阵 $C$ 由 $A$ 和 $B$ 进行矩阵乘法得到：
$$
C = A B
$$
根据矩阵乘法的定义，若 $A$ 为 $m \times n$ 矩阵，$B$ 为 $n \times p$ 矩阵，则矩阵乘法的结果是 $m \times p$ 维矩阵，其元素计算公式如下：
$$
C_{ij} = \sum_{k=1}^{n} A_{ik} B_{kj}
$$
具体计算：
$$
C = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}
    \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

计算各个元素：
$$
C_{11} = 1 \times 1 + 2 \times 2 + 3 \times 3 = 14
$$
$$
C_{12} = 1 \times 4 + 2 \times 5 + 3 \times 6 = 32
$$
$$
C_{21} = 4 \times 1 + 5 \times 2 + 6 \times 3 = 32
$$
$$
C_{22} = 4 \times 4 + 5 \times 5 + 6 \times 6 = 77
$$

最终得到：
$$
C = \begin{bmatrix} 14 & 32 \\ 32 & 77 \end{bmatrix}
$$

### 4. 计算 $C$ 的特定元素

代码提取 $A$ 的第一行：
$$
A_{1,:} = \begin{bmatrix} 1 & 2 & 3 \end{bmatrix}
$$
提取 $B$ 的第一列：
$$
B_{:,1} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}
$$
计算：
$$
A_{1,:} B_{:,1} = 1 \times 1 + 2 \times 2 + 3 \times 3 = 14
$$

### 5. 逐元素计算 $C$

代码通过两层循环遍历矩阵 $C$ 的每个元素，并使用矩阵乘法计算 $C_{ij}$：
$$
C_{ij} = A[i,:] \times B[:,j]
$$
这一过程等价于矩阵乘法的定义，验证了 $C$ 的计算正确性。

### 6. 计算 $D = B \times A$

接下来，代码计算 $B$ 和 $A$ 的矩阵乘法：
$$
D = B A
$$

$$
D = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
    \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}
$$

计算每个元素：
$$
D_{11} = 1 \times 1 + 4 \times 4 = 17, \quad
D_{12} = 1 \times 2 + 4 \times 5 = 22, \quad
D_{13} = 1 \times 3 + 4 \times 6 = 27
$$
$$
D_{21} = 2 \times 1 + 5 \times 4 = 22, \quad
D_{22} = 2 \times 2 + 5 \times 5 = 29, \quad
D_{23} = 2 \times 3 + 5 \times 6 = 36
$$
$$
D_{31} = 3 \times 1 + 6 \times 4 = 27, \quad
D_{32} = 3 \times 2 + 6 \times 5 = 36, \quad
D_{33} = 3 \times 3 + 6 \times 6 = 45
$$

最终：
$$
D = \begin{bmatrix} 17 & 22 & 27 \\ 22 & 29 & 36 \\ 27 & 36 & 45 \end{bmatrix}
$$

### 7. 计算 $D$ 的特定元素

代码提取 $B$ 的第一行：
$$
B_{1,:} = \begin{bmatrix} 1 & 4 \end{bmatrix}
$$
提取 $A$ 的第一列：
$$
A_{:,1} = \begin{bmatrix} 1 \\ 4 \end{bmatrix}
$$
计算：
$$
B_{1,:} A_{:,1} = 1 \times 1 + 4 \times 4 = 17
$$

### 8. 逐元素计算 $D$

同理，通过两层循环遍历 $D$ 的每个元素：
$$
D_{ij} = B[i,:] \times A[:,j]
$$
这再次验证了 $D$ 的正确性。

### 总结

- 代码展示了矩阵转置、矩阵乘法，以及如何手动计算矩阵乘法的每个元素。
- 通过遍历计算 $C$ 和 $D$，代码验证了 NumPy 矩阵乘法的正确性。
- 计算 $C$ 和 $D$ 的特定元素展示了矩阵乘法的计算原理。
- 数学上，$A B$ 和 $B A$ 由于矩阵维度不同，结果维度和数值均不同，即：
  $$
  A B \neq B A
  $$
  这表明矩阵乘法不是交换的（即 $A B \neq B A$ 一般不成立）。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义矩阵 A

〔代码〕
```python
A = np.array([[1, 2, 3], 
              [4, 5, 6]])
A
```

## 计算矩阵 B，即 A 的转置

〔代码〕
```python
B = A.T
B
```

## 计算矩阵乘法 A @ B

〔代码〕
```python
C = A @ B
C
```

## 计算 C 的第1行、第1列

〔代码〕
```python
A[[0],:]
```

〔代码〕
```python
B[:,[0]]
```

〔代码〕
```python
A[[0],:] @ B[:,[0]]
```

## 逐元素计算 C 的每个元素

〔代码〕
```python
rows, cols = C.shape
C_manual = np.zeros((rows, cols))  # 创建一个相同形状的零矩阵
```

〔代码〕
```python
for i in range(rows):
    for j in range(cols):
        c_ij = A[[i],:] @ B[:,[j]]
        c_ij = c_ij[0][0]
        C_manual[i, j] = c_ij
```

〔代码〕
```python
C_manual
```

## 计算 B @ A

〔代码〕
```python
D = B @ A
D
```

## 计算 D 的第1行、第1列

〔代码〕
```python
B[[0],:]
```

〔代码〕
```python
A[:,[0]]
```

〔代码〕
```python
B[[0],:] @ A[:,[0]]
```

## 逐元素计算 D 的每个元素

〔代码〕
```python
rows, cols = D.shape
D_manual = np.zeros((rows, cols))  # 创建一个相同形状的零矩阵
```

〔代码〕
```python
for i in range(rows):
    for j in range(cols):
        d_ij = B[[i],:] @ A[:,[j]]
        d_ij = d_ij[0][0]
        D_manual[i, j] = d_ij
```

〔代码〕
```python
D_manual
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_01_02.ipynb

Chapter 03

# Python自定义函数计算矩阵乘法，内积视角
《线性代数》 | 鸢尾花书：数学不难

这段代码实现的是**矩阵乘法**的几何解释与程序实现，特别强调了**第一视角**（即逐元素构造的视角），并通过 Python 中 `numpy` 模块中的数组操作来实现矩阵乘法的底层过程。下面从**数学角度**对这段代码进行详细解析，包含必要的数学公式，并解释各个步骤在数学中代表的含义。

---

### **1. 矩阵乘法的数学基础**

设有两个矩阵 $A \in \mathbb{R}^{m \times p}$ 和 $B \in \mathbb{R}^{p \times n}$，那么它们的乘积 $C = AB$ 是一个 $m \times n$ 的矩阵，其中第 $i$ 行第 $j$ 列元素 $C_{ij}$ 的计算方式是：

$$
C_{ij} = \sum_{k=1}^{p} A_{ik} B_{kj}
$$

这就是矩阵乘法的核心定义。

等价地，我们也可以将每个元素看作是：
$$
C_{ij} = \text{dot}(A_{i,:}, B_{:,j})
$$

其中：
- $A_{i,:}$ 是矩阵 $A$ 的第 $i$ 行（行向量）
- $B_{:,j}$ 是矩阵 $B$ 的第 $j$ 列（列向量）

它们的点积等价于上面的求和公式。

---

### **2. 代码功能解释**

函数 `matrix_multiplication(A, B)` 实现了上述的数学过程：

- 首先，它检查矩阵 $A$ 的列数是否等于矩阵 $B$ 的行数，即 $p_A = p_B$，这是矩阵乘法的基本条件。
- 然后，它初始化一个零矩阵 $C \in \mathbb{R}^{m \times n}$，用于存储结果。
- 最后，通过两层循环，对每一个位置 $(i,j)$，取出 $A$ 的第 $i$ 行向量 $A_{i,:}$ 和 $B$ 的第 $j$ 列向量 $B_{:,j}$，并用 `np.dot()` 计算内积，即 $C_{ij}$。

这种写法提供了“第一视角”的直观性：你可以看作每个元素 $C_{ij}$ 是通过对应的一行一列计算得来的，而不是整块矩阵乘起来的黑箱操作。

---

### **3. 示例分析**

定义矩阵：
$$
A = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix} \in \mathbb{R}^{2 \times 3}
$$

其转置为：
$$
B = A^T = \begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix} \in \mathbb{R}^{3 \times 2}
$$

#### **计算 $AB$：**

$A \in \mathbb{R}^{2 \times 3}$，$B \in \mathbb{R}^{3 \times 2}$，所以乘积 $C = AB \in \mathbb{R}^{2 \times 2}$，每个元素计算如下：

- $C_{11} = 1 \cdot 1 + 2 \cdot 2 + 3 \cdot 3 = 1 + 4 + 9 = 14$
- $C_{12} = 1 \cdot 4 + 2 \cdot 5 + 3 \cdot 6 = 4 + 10 + 18 = 32$
- $C_{21} = 4 \cdot 1 + 5 \cdot 2 + 6 \cdot 3 = 4 + 10 + 18 = 32$
- $C_{22} = 4 \cdot 4 + 5 \cdot 5 + 6 \cdot 6 = 16 + 25 + 36 = 77$

结果为：
$$
AB = \begin{bmatrix}
14 & 32 \\
32 & 77
\end{bmatrix}
$$

#### **计算 $BA$：**

$B \in \mathbb{R}^{3 \times 2}$，$A \in \mathbb{R}^{2 \times 3}$，所以乘积 $BA \in \mathbb{R}^{3 \times 3}$，每个元素也是按内积逐一计算。

比如第一个元素：
- $C_{11} = 1 \cdot 1 + 4 \cdot 4 = 1 + 16 = 17$

以此类推，可以手动验证其他元素，最终结果为：
$$
BA = \begin{bmatrix}
17 & 22 & 27 \\
22 & 29 & 36 \\
27 & 36 & 45
\end{bmatrix}
$$

---

### **4. 总结**

此函数从**线性代数中矩阵乘法的定义出发**，以编程方式逐一实现每个元素的计算。通过使用行向量和列向量的内积，本质上是在做**向量空间中的投影**操作，每个结果元素 $C_{ij}$ 都是 $A$ 的第 $i$ 行与 $B$ 的第 $j$ 列在 $p$ 维空间中的“相似度”或“相关性”。

该函数虽然不如 NumPy 的 `np.matmul` 或 `@` 运算符高效，但在教学和理解上是极其直观和有价值的。

## 初始化

〔代码〕
```python
import numpy as np
```

## 自定义函数，矩阵乘法第一视角

〔代码〕
```python
def matrix_multiplication_inner(A, B):
    
    # 获取矩阵 A 和 B 的形状
    m, p_A = A.shape
    p_B, n = B.shape

    # 检测矩阵形状是否符合矩阵乘法规则
    if p_A != p_B:
        raise ValueError('Dimensions do not match')

    # 初始化结果矩阵 C，形状 (m, n)，初始值设为 0
    C = np.zeros((m, n))

    # 计算每个元素
    for i in range(m):
        for j in range(n):
            row_i_A = A[i, :]        # A 的第 i 行（行向量）
            col_j_B = B[:, j]        # B 的第 j 列（列向量）
            C[i, j] = np.dot(row_i_A, col_j_B)  # 计算内积

    return C
```

## 矩阵乘法

〔代码〕
```python
A = np.array([[1, 2, 3],
              [4, 5, 6]])
A
```

〔代码〕
```python
B = A.T
B
```

## 矩阵乘法

〔代码〕
```python
matrix_multiplication_inner(A, B)
```

〔代码〕
```python
matrix_multiplication_inner(B, A)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_02_01.ipynb

Chapter 03

# 矩阵乘法第二视角
《线性代数》 | 鸢尾花书：数学不难

这段代码主要涉及矩阵运算，包括矩阵转置、矩阵乘法，以及对矩阵乘法的逐元素计算。接下来，从数学角度详细描述代码的计算过程，并结合数学公式进行解析。

---

### **1. 定义矩阵**
首先，定义一个 $2 \times 3$ 的矩阵 $A$：
$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}
$$
然后，计算 $A$ 的转置矩阵 $B = A^T$，得到：
$$
B = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

---

### **2. 计算矩阵乘法 $C = A B$**
矩阵 $C$ 由 $A$ 和 $B$ 相乘得到，即：
$$
C = A B = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix} \times \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$
按照矩阵乘法的定义：
$$
C_{ij} = \sum_{k=1}^{3} A_{ik} B_{kj}
$$
计算每个元素：
$$
C_{11} = 1 \times 1 + 2 \times 2 + 3 \times 3 = 14, \quad C_{12} = 1 \times 4 + 2 \times 5 + 3 \times 6 = 32
$$
$$
C_{21} = 4 \times 1 + 5 \times 2 + 6 \times 3 = 32, \quad C_{22} = 4 \times 4 + 5 \times 5 + 6 \times 6 = 77
$$
最终得到：
$$
C = \begin{bmatrix} 14 & 32 \\ 32 & 77 \end{bmatrix}
$$

---

### **3. 按列计算 $C$**
代码中逐列计算 $C$，即：
$$
C_1 = A_{[:, 0]} B_{[0, :]} = \begin{bmatrix} 1 \\ 4 \end{bmatrix} \times \begin{bmatrix} 1 & 4 \end{bmatrix} = \begin{bmatrix} 1 & 4 \\ 4 & 16 \end{bmatrix}
$$
$$
C_2 = A_{[:, 1]} B_{[1, :]} = \begin{bmatrix} 2 \\ 5 \end{bmatrix} \times \begin{bmatrix} 2 & 5 \end{bmatrix} = \begin{bmatrix} 4 & 10 \\ 10 & 25 \end{bmatrix}
$$
$$
C_3 = A_{[:, 2]} B_{[2, :]} = \begin{bmatrix} 3 \\ 6 \end{bmatrix} \times \begin{bmatrix} 3 & 6 \end{bmatrix} = \begin{bmatrix} 9 & 18 \\ 18 & 36 \end{bmatrix}
$$
叠加得到：
$$
C_1 + C_2 + C_3 = C
$$

---

### **4. 逐元素计算 $C$**
代码使用一个循环计算 $C$：
$$
C_{\text{manual}} = \sum_{k=1}^{3} C_k
$$
这是对矩阵乘法的分解计算方法，验证了矩阵乘法的正确性。

---

### **5. 计算 $D = B A$**
接下来计算矩阵 $D$：
$$
D = B A = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix} \times \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}
$$
同样按照矩阵乘法的定义：
$$
D_{ij} = \sum_{k=1}^{2} B_{ik} A_{kj}
$$
计算各元素：
$$
D_{11} = 1 \times 1 + 4 \times 4 = 17, \quad D_{12} = 1 \times 2 + 4 \times 5 = 22, \quad D_{13} = 1 \times 3 + 4 \times 6 = 27
$$
$$
D_{21} = 2 \times 1 + 5 \times 4 = 22, \quad D_{22} = 2 \times 2 + 5 \times 5 = 29, \quad D_{23} = 2 \times 3 + 5 \times 6 = 36
$$
$$
D_{31} = 3 \times 1 + 6 \times 4 = 27, \quad D_{32} = 3 \times 2 + 6 \times 5 = 36, \quad D_{33} = 3 \times 3 + 6 \times 6 = 45
$$
最终得到：
$$
D = \begin{bmatrix} 17 & 22 & 27 \\ 22 & 29 & 36 \\ 27 & 36 & 45 \end{bmatrix}
$$

---

### **6. 按列计算 $D$**
代码逐列计算 $D$：
$$
D_1 = B_{[:, 0]} A_{[0, :]} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} \times \begin{bmatrix} 1 & 2 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 3 & 6 & 9 \end{bmatrix}
$$
$$
D_2 = B_{[:, 1]} A_{[1, :]} = \begin{bmatrix} 4 \\ 5 \\ 6 \end{bmatrix} \times \begin{bmatrix} 4 & 5 & 6 \end{bmatrix} = \begin{bmatrix} 16 & 20 & 24 \\ 20 & 25 & 30 \\ 24 & 30 & 36 \end{bmatrix}
$$
$$
D_1 + D_2 = D
$$

---

### **7. 逐元素计算 $D$**
代码使用循环计算 $D$：
$$
D_{\text{manual}} = \sum_{k=1}^{2} D_k
$$
这个方法验证了矩阵乘法的正确性，并通过逐步相加的方式计算出最终的矩阵乘积。

---

### **总结**
这段代码的核心内容是：
1. 计算 $A$ 的转置 $B$，然后计算 $A B$ 和 $B A$。
2. 通过列向量的方式分解矩阵乘法，将矩阵乘法表示为多个外积的叠加。
3. 使用循环实现矩阵乘法的分解计算，进一步验证矩阵乘法的正确性。

这种方法有助于理解矩阵乘法的本质，即矩阵乘法可以看作多个列向量（或行向量）的外积之和。这种思路对于深入理解矩阵运算、优化计算、以及理解机器学习中的矩阵操作非常重要。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义矩阵 A

〔代码〕
```python
A = np.array([[1, 2, 3], 
              [4, 5, 6]])
```

## 计算矩阵 B，即 A 的转置

〔代码〕
```python
B = A.T
```

## 计算矩阵乘法 C = A @ B

〔代码〕
```python
C = A @ B
C
```

## $C_1$

〔代码〕
```python
A[:,[0]]
```

〔代码〕
```python
B[[0],:]
```

〔代码〕
```python
C_1 = A[:,[0]] @ B[[0],:]
C_1
```

## $C_2$

〔代码〕
```python
A[:,[1]]
```

〔代码〕
```python
B[[1],:]
```

〔代码〕
```python
C_2 = A[:,[1]] @ B[[1],:]
C_2
```

## $C_3$

〔代码〕
```python
A[:,[2]]
```

〔代码〕
```python
B[[2],:]
```

〔代码〕
```python
C_3 = A[:,[2]] @ B[[2],:]
C_3
```

## 叠加

〔代码〕
```python
C_1 + C_2 + C_3
```

## 逐元素计算 C 的每个元素

〔代码〕
```python
rows, cols = A.shape
C_manual = np.zeros_like(C)

for k in range(cols):
    C_k = A[:,[k]] @ B [[k],:]
    C_manual = C_manual + C_k

C_manual
```

## 计算B @ A

〔代码〕
```python
D = B @ A
D
```

## $D_k$

〔代码〕
```python
D_1 = B[:,[0]] @ A[[0],:]
D_1
```

〔代码〕
```python
D_2 = B[:,[1]] @ A[[1],:]
D_2
```

## 叠加

〔代码〕
```python
D_1 + D_2
```

## 逐元素计算 D 的每个元素

〔代码〕
```python
rows, cols = B.shape
D_manual = np.zeros_like(D)

for k in range(cols):
    D_k = B[:,[k]] @ A[[k],:]
    D_manual = D_manual + D_k
```

〔代码〕
```python
D_manual
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_02_02.ipynb

Chapter 03

# 用热图可视化矩阵乘法第二视角
《线性代数》 | 鸢尾花书：数学不难

这段代码主要实现了**两个随机矩阵的乘法**，并通过**热图（heatmap）**可视化矩阵及其计算过程，最后通过**逐项可视化矩阵乘法的计算过程**来展示矩阵乘法的构成。

---

### **1. 生成随机矩阵**
代码首先创建了两个随机矩阵 $A$ 和 $B$，其中：
- 矩阵 $A$ 是一个 $5 \times 12$ 的随机矩阵，其元素均在 $[-1,1]$ 之间：
  $$
  A = \begin{bmatrix} 
  a_{11} & a_{12} & \cdots & a_{1,12} \\ 
  a_{21} & a_{22} & \cdots & a_{2,12} \\ 
  a_{31} & a_{32} & \cdots & a_{3,12} \\ 
  a_{41} & a_{42} & \cdots & a_{4,12} \\ 
  a_{51} & a_{52} & \cdots & a_{5,12} 
  \end{bmatrix}
  $$
- 矩阵 $B$ 是一个 $12 \times 8$ 的随机矩阵，其元素同样在 $[-1,1]$ 之间：
  $$
  B = \begin{bmatrix} 
  b_{11} & b_{12} & \cdots & b_{1,8} \\ 
  b_{21} & b_{22} & \cdots & b_{2,8} \\ 
  \vdots & \vdots & \ddots & \vdots \\ 
  b_{12,1} & b_{12,2} & \cdots & b_{12,8} 
  \end{bmatrix}
  $$

**可视化**：用 `seaborn.heatmap` 生成两个矩阵的热图，使数据的大小通过颜色直观呈现。

---

### **2. 计算矩阵乘法**
矩阵乘法定义为：
$$
C = A \cdot B
$$
其中：
- $A$ 的**列数**（12）必须等于 $B$ 的**行数**（12）。
- 结果矩阵 $C$ 的**形状**是 $5 \times 8$，即：
  $$
  C = \begin{bmatrix} 
  c_{11} & c_{12} & \cdots & c_{1,8} \\ 
  c_{21} & c_{22} & \cdots & c_{2,8} \\ 
  c_{31} & c_{32} & \cdots & c_{3,8} \\ 
  c_{41} & c_{42} & \cdots & c_{4,8} \\ 
  c_{51} & c_{52} & \cdots & c_{5,8} 
  \end{bmatrix}
  $$
  其中：
  $$
  c_{ij} = \sum_{k=1}^{12} a_{ik} \cdot b_{kj}
  $$
  也就是说，每个元素 $c_{ij}$ 由 $A$ 的第 $i$ 行与 $B$ 的第 $j$ 列对应元素相乘后求和得到：
  $$
  C = A B = \left[
  \begin{array}{ccc}
  \sum_{k=1}^{12} a_{1k} b_{k1} & \sum_{k=1}^{12} a_{1k} b_{k2} & \cdots \\
  \sum_{k=1}^{12} a_{2k} b_{k1} & \sum_{k=1}^{12} a_{2k} b_{k2} & \cdots \\
  \vdots & \vdots & \ddots
  \end{array}
  \right]
  $$

**可视化**：
- 结果矩阵 $C$ 也被绘制成**热图**，显示计算后的矩阵值。
- 通过 `matplotlib`，结果矩阵 $C$ 的热图与运算符（=，@）并排显示，方便理解矩阵计算过程。

---

### **3. 逐步分解矩阵乘法**
矩阵乘法的计算本质上是逐列计算 $A$ 和逐行计算 $B$ 的**向量点积**。  
代码通过 `C_k = A[:,[k]] @ B [[k],:]` 逐列计算 $A$ 的每一列和 $B$ 的每一行的**外积**，即：
$$
C_k = A_{[:,k]} B_{[k,:]}
$$
其中：
- $A_{[:,k]}$ 是 $A$ 的第 $k$ 列，形状为 $5 \times 1$。
- $B_{[k,:]}$ 是 $B$ 的第 $k$ 行，形状为 $1 \times 8$。
- 结果 $C_k$ 具有形状 $5 \times 8$，表示 $A$ 的第 $k$ 列与 $B$ 的第 $k$ 行的外积。

最终，所有 $C_k$ **逐项相加**，得出最终的 $C$：
$$
C = \sum_{k=1}^{12} C_k
$$

**可视化**：
- 代码使用 `matplotlib` 创建了一个 $3 \times 4$ 的子图，每个子图对应一个 $C_k$，展示了矩阵乘法的逐步构成过程。

---

### **4. 结论**
这段代码展示了**矩阵乘法的直观计算过程**：
- 通过 `numpy` 生成随机矩阵 $A$ 和 $B$，并可视化它们。
- 计算矩阵乘积 $C = A B$，并绘制 $C$ 的热图。
- 逐步拆解矩阵乘法的构成，展示 $C_k$ 的累积贡献，使矩阵乘法的过程更加透明直观。

这一过程符合**线性代数**中的矩阵运算规则，并通过图像方式直观展示了矩阵计算的步骤，适用于**教学和理解矩阵乘法的计算过程**。

## 初始化

〔代码〕
```python
import numpy as np  # 导入数值计算库
import seaborn as sns  # 导入数据可视化库
from matplotlib import pyplot as plt  # 导入绘图库
```

## 创建矩阵A和B

〔代码〕
```python
np.random.seed(88)  # 保证每次运行生成相同的随机数
A = np.random.uniform(-1, 1, (5, 12))
# 生成一个 5×12 的随机整数矩阵（数值范围 0~10）
A
```

〔代码〕
```python
sns.heatmap(A, cmap = 'RdYlBu_r', square = True, 
            cbar = False,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_03_02_02` 第 6 单元](assets/notebooks/MadeEasy/LA_03_02_02_c6_1.png)

〔代码〕
```python
B =  np.random.uniform(-1, 1, (12, 8))
# 生成一个 5×12 的随机整数矩阵（数值范围 0~10）
B
```

〔代码〕
```python
sns.heatmap(B, cmap = 'RdYlBu_r', square = True, 
            cbar = False,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_03_02_02` 第 8 单元](assets/notebooks/MadeEasy/LA_03_02_02_c8_1.png)

## 矩阵乘法 A@B

〔代码〕
```python
C = A @ B
C
```

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(8, 3))  

plt.sca(axs[0])
ax = sns.heatmap(C, cmap='RdYlBu_r', 
                 linecolor = 'k', linewidths = '0.25',
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('C')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(A, cmap='RdYlBu_r', 
                 linecolor = 'k', linewidths = '0.25',
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('A')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(B, cmap='RdYlBu_r', 
                 linecolor = 'k', linewidths = '0.25',
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('B')
```

![绘图输出：`LA_03_02_02` 第 11 单元](assets/notebooks/MadeEasy/LA_03_02_02_c11_0.png)

## 叠加

〔代码〕
```python
A_shape = A.shape
A_shape
```

〔代码〕
```python
p = A_shape[1]
p
```

〔代码〕
```python
fig, axs = plt.subplots(3, 4, figsize=(8, 6))  
axs = axs.flatten()

for k in range(p):
    C_k = A[:,[k]] @ B [[k],:]

    plt.sca(axs[k])
    ax = sns.heatmap(C_k, cmap='RdYlBu_r', 
                     linecolor = 'k', linewidths = '0.25',
                     xticklabels = [], yticklabels = [],
                     cbar_kws={"orientation": "horizontal"})
    ax.set_aspect("equal")
    plt.title('C_' + str(k+1))
```

![绘图输出：`LA_03_02_02` 第 15 单元](assets/notebooks/MadeEasy/LA_03_02_02_c15_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_02_03.ipynb

Chapter 03

# Python自定义函数计算矩阵乘法，外积视角
《线性代数》 | 鸢尾花书：数学不难

这段代码从**矩阵乘法的“第二视角”——列-行外积展开（Outer Product Expansion）**出发，对标准矩阵乘法进行了实现。在第一视角中，我们强调**每个元素是如何由行与列的点积计算得出**；而这里的“第二视角”强调的是：**整个矩阵乘积是多个秩1矩阵（外积）的线性叠加**。下面从数学角度详细解析，并穿插相应的公式表示。

---

### **1. 数学背景：外积展开视角的矩阵乘法**

给定两个矩阵：

- $A \in \mathbb{R}^{m \times p}$
- $B \in \mathbb{R}^{p \times n}$

设：
- $A$ 的列向量表示为 $A = \left[ \mathbf{a}^{(1)}, \mathbf{a}^{(2)}, \dots, \mathbf{a}^{(p)} \right]$, 其中 $\mathbf{a}^{(k)} \in \mathbb{R}^m$
- $B$ 的行向量表示为 $B = \begin{bmatrix} (\mathbf{b}^{(1)})^T \\ (\mathbf{b}^{(2)})^T \\ \vdots \\ (\mathbf{b}^{(p)})^T \end{bmatrix}$，其中 $\mathbf{b}^{(k)} \in \mathbb{R}^n$

那么，矩阵乘积 $C = AB$ 可以表示为**外积求和的形式**：

$$
C = AB = \sum_{k=1}^{p} \mathbf{a}^{(k)} (\mathbf{b}^{(k)})^T
$$

其中每一项 $\mathbf{a}^{(k)} (\mathbf{b}^{(k)})^T$ 是一个 $m \times n$ 的**秩1矩阵**（即行 rank 为1 的矩阵），代表了矩阵 $A$ 第 $k$ 列与矩阵 $B$ 第 $k$ 行之间的**外积**。

- $\mathbf{a}^{(k)}$ 是一个列向量 $\in \mathbb{R}^{m \times 1}$
- $(\mathbf{b}^{(k)})^T$ 是一个行向量 $\in \mathbb{R}^{1 \times n}$
- 它们的乘积 $\mathbf{a}^{(k)} (\mathbf{b}^{(k)})^T \in \mathbb{R}^{m \times n}$

这个视角强调了**矩阵乘积是一系列“结构简单”的秩1矩阵的叠加**，在神经网络、图像重构和张量分解中有广泛的应用。

---

### **2. 代码实现逻辑**

- 程序首先检查维度匹配，即确保 $A$ 的列数等于 $B$ 的行数。
- 初始化结果矩阵 $C$ 为零矩阵，维度为 $m \times n$。
- 对于每一个 $k = 0, 1, \dots, p-1$：
  - 从矩阵 $A$ 中提取第 $k$ 列向量 $a_k = A[:, [k]]$，形状为 $(m, 1)$
  - 从矩阵 $B$ 中提取第 $k$ 行向量 $b_k = B[[k], :]$，形状为 $(1, n)$
  - 计算外积：$a_k \cdot b_k$（用 `@` 运算符表示矩阵乘法）
  - 将该秩1矩阵加到 $C$ 中：$C \mathrel{+}= a_k \cdot b_k$

最终，$C$ 中累加了所有秩1矩阵之和，得到结果 $AB$。

---

### **3. 实例计算分析**

仍然考虑矩阵：

$$
A = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}, \quad B = A^T = \begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix}
$$

则乘积 $C = AB$ 是：

$$
AB = \sum_{k=1}^{3} \mathbf{a}^{(k)} (\mathbf{b}^{(k)})^T
$$

每一项如下（逐项展示）：

- 第1项（$k=1$）：
  $$
  \mathbf{a}^{(1)} = \begin{bmatrix} 1 \\ 4 \end{bmatrix}, \quad \mathbf{b}^{(1)} = \begin{bmatrix} 1 & 4 \end{bmatrix} \Rightarrow
  \mathbf{a}^{(1)} (\mathbf{b}^{(1)})^T =
  \begin{bmatrix}
  1 \cdot 1 & 1 \cdot 4 \\
  4 \cdot 1 & 4 \cdot 4
  \end{bmatrix}
  =
  \begin{bmatrix}
  1 & 4 \\
  4 & 16
  \end{bmatrix}
  $$

- 第2项（$k=2$）：
  $$
  \mathbf{a}^{(2)} = \begin{bmatrix} 2 \\ 5 \end{bmatrix}, \quad \mathbf{b}^{(2)} = \begin{bmatrix} 2 & 5 \end{bmatrix} \Rightarrow
  \mathbf{a}^{(2)} (\mathbf{b}^{(2)})^T =
  \begin{bmatrix}
  4 & 10 \\
  10 & 25
  \end{bmatrix}
  $$

- 第3项（$k=3$）：
  $$
  \mathbf{a}^{(3)} = \begin{bmatrix} 3 \\ 6 \end{bmatrix}, \quad \mathbf{b}^{(3)} = \begin{bmatrix} 3 & 6 \end{bmatrix} \Rightarrow
  \mathbf{a}^{(3)} (\mathbf{b}^{(3)})^T =
  \begin{bmatrix}
  9 & 18 \\
  18 & 36
  \end{bmatrix}
  $$

求和得到最终结果：

$$
AB = \begin{bmatrix}
1 + 4 + 9 & 4 + 10 + 18 \\
4 + 10 + 18 & 16 + 25 + 36
\end{bmatrix}
= \begin{bmatrix}
14 & 32 \\
32 & 77
\end{bmatrix}
$$

这与标准矩阵乘法一致，但构造方式完全不同，强调结构性。

---

### **4. 总结**

这段代码展示了矩阵乘法的**外积展开法（Outer Product Expansion）**的数学实质：

- 如果说第一视角强调**元素的点积计算**（局部视角），
- 那么第二视角强调的是**矩阵整体是秩1矩阵的叠加**（全局视角）。

这种方法在许多应用中极具启发性，特别是在需要对矩阵进行**低秩近似（low-rank approximation）**、**奇异值分解（SVD）**、**神经网络权重分解**等操作时。它揭示了矩阵乘法中“结构的本质”：一个复杂的矩阵结果可以由多个简单的 rank-1 结构组合而成。

## 初始化

〔代码〕
```python
import numpy as np
```

## 自定义函数，矩阵乘法第二视角

〔代码〕
```python
def matrix_multiplication_outer(A, B):
    
    # 获取矩阵 A 和 B 的形状
    m, p_A = A.shape
    p_B, n = B.shape

    # 检测矩阵形状是否符合矩阵乘法规则
    if p_A != p_B:
        raise ValueError('Dimensions do not match')

    # 初始化结果矩阵 C，形状 (m, n)，初始值设为 0
    C = np.zeros((m, n))

    for k in range(p_A):
        a_k = A[:, [k]]      # A 的第 k 列，二维数组
        b_k = B[[k], :]      # B 的第 k 行，二维数组
        C += (a_k @ b_k)     # 每次计算外积并加到结果中

    return C
```

## 矩阵乘法

〔代码〕
```python
A = np.array([[1, 2, 3],
              [4, 5, 6]])
A
```

〔代码〕
```python
B = A.T
B
```

## 矩阵乘法

〔代码〕
```python
matrix_multiplication_outer(A, B)
```

〔代码〕
```python
matrix_multiplication_outer(B, A)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_03_01.ipynb

Chapter 03

# 矩阵乘法第三视角
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心任务是执行矩阵运算，特别是矩阵转置和矩阵乘法。我们详细分析各个步骤的数学意义，并给出相应的公式。

### **1. 初始化与矩阵定义**
代码首先使用 `numpy` 定义了一个 $2 \times 3$ 矩阵 $A$：
$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}
$$
然后计算其转置 $B$：
$$
B = A^T = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

### **2. 计算矩阵 $C = A B$**
矩阵 $C$ 的计算过程如下：
$$
C = A B = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}
\begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

逐列计算 $C$ 的每一列：
- 第一列：
  $$
  c_1 = A \cdot B_{[:,1]} = A \cdot \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}
 $$
  计算得：
  $$
  c_1 = \begin{bmatrix} 1 \cdot 1 + 2 \cdot 2 + 3 \cdot 3 \\ 4 \cdot 1 + 5 \cdot 2 + 6 \cdot 3 \end{bmatrix}
  = \begin{bmatrix} 14 \\ 32 \end{bmatrix}
 $$

- 第二列：
  $$
  c_2 = A \cdot B_{[:,2]} = A \cdot \begin{bmatrix} 4 \\ 5 \\ 6 \end{bmatrix}
 $$
  计算得：
  $$
  c_2 = \begin{bmatrix} 1 \cdot 4 + 2 \cdot 5 + 3 \cdot 6 \\ 4 \cdot 4 + 5 \cdot 5 + 6 \cdot 6 \end{bmatrix}
  = \begin{bmatrix} 32 \\ 77 \end{bmatrix}
 $$

拼接 $c_1$ 和 $c_2$，得到完整的矩阵 $C$：
$$
C = \begin{bmatrix} 14 & 32 \\ 32 & 77 \end{bmatrix}
$$

### **3. 计算矩阵 $D = B A$**
类似地，计算 $D = B A$：
$$
D = B A = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}
$$

逐列计算 $D$ 的每一列：
- 第一列：
  $$
  d_1 = B \cdot A_{[:,1]} = B \cdot \begin{bmatrix} 1 \\ 4 \end{bmatrix}
 $$
  计算得：
  $$
  d_1 = \begin{bmatrix} 1 \cdot 1 + 4 \cdot 4 \\ 2 \cdot 1 + 5 \cdot 4 \\ 3 \cdot 1 + 6 \cdot 4 \end{bmatrix}
  = \begin{bmatrix} 17 \\ 22 \\ 27 \end{bmatrix}
 $$

- 第二列：
  $$
  d_2 = B \cdot A_{[:,2]} = B \cdot \begin{bmatrix} 2 \\ 5 \end{bmatrix}
 $$
  计算得：
  $$
  d_2 = \begin{bmatrix} 1 \cdot 2 + 4 \cdot 5 \\ 2 \cdot 2 + 5 \cdot 5 \\ 3 \cdot 2 + 6 \cdot 5 \end{bmatrix}
  = \begin{bmatrix} 22 \\ 29 \\ 36 \end{bmatrix}
 $$

- 第三列：
  $$
  d_3 = B \cdot A_{[:,3]} = B \cdot \begin{bmatrix} 3 \\ 6 \end{bmatrix}
 $$
  计算得：
  $$
  d_3 = \begin{bmatrix} 1 \cdot 3 + 4 \cdot 6 \\ 2 \cdot 3 + 5 \cdot 6 \\ 3 \cdot 3 + 6 \cdot 6 \end{bmatrix}
  = \begin{bmatrix} 27 \\ 36 \\ 45 \end{bmatrix}
 $$

拼接 $d_1, d_2, d_3$ 得：
$$
D = \begin{bmatrix} 17 & 22 & 27 \\ 22 & 29 & 36 \\ 27 & 36 & 45 \end{bmatrix}
$$

### **4. 结论**
- $C = A A^T$ 是 $2 \times 2$ 的对称矩阵，它表示矩阵 $A$ 的行向量之间的内积。
- $D = A^T A$ 是 $3 \times 3$ 的对称矩阵，它表示矩阵 $A$ 的列向量之间的内积。

这两个矩阵分别出现在许多数学领域，例如：
- $A A^T$ 出现在协方差矩阵计算中，用于衡量不同样本（行）之间的关系。
- $A^T A$ 出现在主成分分析（PCA）中，用于衡量不同特征（列）之间的关系。

整个代码实际上是构建 $A A^T$ 和 $A^T A$，并详细拆解了其计算过程。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义矩阵 A

〔代码〕
```python
A = np.array([[1, 2, 3], 
              [4, 5, 6]])
```

## 计算矩阵 B，即 A 的转置

〔代码〕
```python
B = A.T
```

## 计算矩阵乘法 C = A @ B

〔代码〕
```python
C = A @ B
C
```

## 第一列 $c_1$

〔代码〕
```python
A
```

〔代码〕
```python
B[:,[0]]
```

〔代码〕
```python
c_1 = A @ B[:,[0]]
c_1
```

## 第二列 $c_2$

〔代码〕
```python
A
```

〔代码〕
```python
B[:,[1]]
```

〔代码〕
```python
c_2 = A @ B[:,[1]]
c_2
```

## 左右排列得到C

〔代码〕
```python
np.block([c_1, c_2])
```

## 计算B @ A

〔代码〕
```python
D = B @ A
D
```

## 第一列 $d_1$

〔代码〕
```python
B
```

〔代码〕
```python
A[:,[0]]
```

〔代码〕
```python
d_1 = B @ A[:,[0]]
d_1
```

## 第一列 $d_2$

〔代码〕
```python
B
```

〔代码〕
```python
A[:,[1]]
```

〔代码〕
```python
d_2 = B @ A[:,[1]]
d_2
```

## 第三列 $d_3$

〔代码〕
```python
B
```

〔代码〕
```python
A[:,[2]]
```

〔代码〕
```python
d_3 = B @ A[:,[2]]
d_3
```

## 左右排列得到D

〔代码〕
```python
np.block([d_1, d_2, d_3])
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_03_02.ipynb

Chapter 03

# 用热图可视化矩阵乘法第三视角
《线性代数》 | 鸢尾花书：数学不难

这段代码的主要目的是进行随机矩阵的生成、矩阵乘法运算，并通过热力图（heatmap）进行可视化展示。我们将从数学角度详细分析代码的操作过程，并提供相关的数学公式。

---

### **1. 矩阵初始化**
代码首先导入 `numpy` 进行数值计算，`seaborn` 用于可视化矩阵，`matplotlib.pyplot` 用于绘图。

定义矩阵 $A$ 和 $B$：
- $A$ 是一个 $5 \times 12$ 维的随机矩阵，元素从均匀分布 $U(-1,1)$ 采样：
  $$
  A = \begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1,12} \\ a_{21} & a_{22} & \cdots & a_{2,12} \\ \vdots & \vdots & \ddots & \vdots \\ a_{51} & a_{52} & \cdots & a_{5,12} \end{bmatrix}, \quad a_{ij} \sim U(-1,1)
  $$
- $B$ 是一个 $12 \times 8$ 维的随机矩阵，元素同样从 $U(-1,1)$ 采样：
  $$
  B = \begin{bmatrix} b_{11} & b_{12} & \cdots & b_{1,8} \\ b_{21} & b_{22} & \cdots & b_{2,8} \\ \vdots & \vdots & \ddots & \vdots \\ b_{12,1} & b_{12,2} & \cdots & b_{12,8} \end{bmatrix}, \quad b_{ij} \sim U(-1,1)
  $$

随后，使用 `seaborn.heatmap()` 可视化 $A$ 和 $B$，热力图能够直观地显示矩阵中各元素的数值分布。

---

### **2. 计算矩阵乘法 $C = A B$**
矩阵乘法的定义：
$$
C = A B
$$
其中：
- $A$ 的形状为 $(5,12)$
- $B$ 的形状为 $(12,8)$
- 结果 $C$ 的形状为 $(5,8)$

矩阵 $C$ 的元素计算如下：
$$
c_{ij} = \sum_{k=1}^{12} a_{ik} b_{kj}
$$
即：
$$
C = \begin{bmatrix} c_{11} & c_{12} & \cdots & c_{18} \\ c_{21} & c_{22} & \cdots & c_{28} \\ \vdots & \vdots & \ddots & \vdots \\ c_{51} & c_{52} & \cdots & c_{58} \end{bmatrix}
$$
其中：
$$
c_{ij} = a_{i1} b_{1j} + a_{i2} b_{2j} + \dots + a_{i,12} b_{12,j}
$$

---

### **3. 矩阵 $C$ 的可视化**
代码计算 $C$ 的最大值和最小值：
```python
C.max()
C.min()
```
然后，使用 `seaborn.heatmap()` 绘制 $C$ 的热力图，并通过 `vmin=C.min(), vmax=C.max()` 设置颜色范围，使颜色映射能直观地体现数值的相对大小。

接着，代码通过 `plt.subplots()` 组合可视化：
- `C` 的热力图
- `A` 的热力图
- `B` 的热力图
- 以及符号 "=" 和 "@" 用于直观表示矩阵乘法 $C = A B$

---

### **4. 按列计算 $C$ 的每一列**
由于 $C$ 由 $A$ 和 $B$ 的列向量计算得到，我们可以将其按列拆分，逐列计算：
$$
C_j = A \cdot B_{[:, j]}
$$
其中 $B_{[:, j]}$ 代表矩阵 $B$ 的第 $j$ 列，形状为 $(12,1)$，所以矩阵乘法 $A B_{[:, j]}$ 产生一个 $(5,1)$ 形状的列向量：
$$
c_j = \begin{bmatrix} c_{1j} \\ c_{2j} \\ c_{3j} \\ c_{4j} \\ c_{5j} \end{bmatrix}
$$
即：
$$
c_j = A \cdot \begin{bmatrix} b_{1j} \\ b_{2j} \\ \vdots \\ b_{12,j} \end{bmatrix} = \begin{bmatrix} \sum_{k=1}^{12} a_{1k} b_{kj} \\ \sum_{k=1}^{12} a_{2k} b_{kj} \\ \vdots \\ \sum_{k=1}^{12} a_{5k} b_{kj} \end{bmatrix}
$$

代码使用 `plt.subplots()` 生成多个子图，并在循环 `for j in range(n):` 中计算 $C_j$ 并绘制热力图，直观展示矩阵乘法如何通过 $B$ 的列向量逐列计算得到 $C$。

---

### **5. 结论**
这段代码通过：
1. **随机生成矩阵 $A$ 和 $B$**，并可视化它们的数值分布。
2. **计算矩阵乘法 $C = A B$**，并解析矩阵乘法的计算过程。
3. **绘制 $C$ 的热力图**，与 $A$ 和 $B$ 进行对比，直观展示矩阵乘法的结果。
4. **逐列计算 $C$**，解释矩阵乘法如何通过列向量形式拆解进行计算。

矩阵 $C$ 的结构反映了 $A$ 的行向量与 $B$ 的列向量的线性组合，这种计算方式在信号处理、深度学习（如全连接层的计算）、数据压缩（如奇异值分解 SVD）、物理模拟等领域广泛应用。

## 初始化

〔代码〕
```python
import numpy as np  # 导入数值计算库
import seaborn as sns  # 导入数据可视化库
from matplotlib import pyplot as plt  # 导入绘图库
```

## 创建矩阵A和B

〔代码〕
```python
np.random.seed(88)  # 保证每次运行生成相同的随机数
A = np.random.uniform(-1, 1, (5, 12))
# 生成一个 5×12 的随机整数矩阵（数值范围 0~10）
A
```

〔代码〕
```python
sns.heatmap(A, cmap = 'RdYlBu_r', square = True, 
            cbar = False,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_03_03_02` 第 6 单元](assets/notebooks/MadeEasy/LA_03_03_02_c6_1.png)

〔代码〕
```python
B =  np.random.uniform(-1, 1, (12, 8))
# 生成一个 5×12 的随机整数矩阵（数值范围 0~10）
B
```

〔代码〕
```python
sns.heatmap(B, cmap = 'RdYlBu_r', square = True, 
            cbar = False,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_03_03_02` 第 8 单元](assets/notebooks/MadeEasy/LA_03_03_02_c8_1.png)

## 矩阵乘法 A@B

〔代码〕
```python
C = A @ B
C
```

〔代码〕
```python
C.max()
```

〔代码〕
```python
C.min()
```

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(8, 3))  

plt.sca(axs[0])
ax = sns.heatmap(C, cmap='RdYlBu_r', 
                 linecolor = 'k', linewidths = '0.25',
                 vmin = C.min(), vmax = C.max(),
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('C')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(A, cmap='RdYlBu_r', 
                 linecolor = 'k', linewidths = '0.25',
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('A')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(B, cmap='RdYlBu_r', 
                 linecolor = 'k', linewidths = '0.25',
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('B')
```

![绘图输出：`LA_03_03_02` 第 13 单元](assets/notebooks/MadeEasy/LA_03_03_02_c13_1.png)

## 左右排列

〔代码〕
```python
B_shape = B.shape
B_shape
```

〔代码〕
```python
n = B_shape[1]
n
```

〔代码〕
```python
fig, axs = plt.subplots(2, 4, figsize=(8, 6))  
axs = axs.flatten()

for j in range(n):
    C_j = A @ B [:,[j]]

    plt.sca(axs[j])
    ax = sns.heatmap(C_j, cmap='RdYlBu_r', 
                     linecolor = 'k', linewidths = '0.25',
                     vmin = C.min(), vmax = C.max(),
                     xticklabels = [], yticklabels = [],
                     cbar_kws={"orientation": "horizontal"})
    ax.set_aspect("equal")
    plt.title('c_' + str(j + 1))
```

![绘图输出：`LA_03_03_02` 第 17 单元](assets/notebooks/MadeEasy/LA_03_03_02_c17_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_03_03.ipynb

Chapter 03

# Python自定义函数计算矩阵乘法，列向量线性组合视角
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目的是**用列向量的线性组合来重新诠释矩阵乘法的本质**，并实现了两个矩阵乘积的计算过程：$AB$ 和 $BA$。我们从数学角度来解释整个过程。

---

### 一、矩阵乘法的列向量解释

我们知道，矩阵乘法 $C = AB$（设 $A$ 为 $m \times p$ 矩阵，$B$ 为 $p \times n$ 矩阵）可以从不同的角度理解：
- 按 **行与列点积** 来看，$C_{ij}$ 是 $A$ 第 $i$ 行与 $B$ 第 $j$ 列的点积；
- 本段代码采用的是另一种等价的思维方式：**列向量线性组合**。

具体来说，我们将 $B$ 的每一列 $\mathbf{b}_j$（$j = 1, \dots, n$）作为一组**线性组合系数**，将其作用在矩阵 $A$ 的列向量上：
$$
C[:, j] = A \cdot \mathbf{b}_j = \sum_{k=1}^p b_{kj} \cdot A[:, k]
$$

也就是说，第 $j$ 列的结果是由 $A$ 的列向量 $\{A[:, 1], \dots, A[:, p]\}$ 加权相加得到的。

---

### 二、函数解释：`col_LC`

函数 `col_LC(A, coefficients)` 的数学含义是：

> 给定一个矩阵 $A \in \mathbb{R}^{m \times p}$ 和一个系数向量 $\mathbf{c} \in \mathbb{R}^p$，输出向量
$$
\mathbf{v} = \sum_{k=1}^p c_k \cdot \mathbf{a}_k
$$
其中 $\mathbf{a}_k = A[:, k]$ 是 $A$ 的第 $k$ 列。

这是线性代数中最基础的线性组合的定义。

---

### 三、函数解释：`matrix_multiplication_col_LC`

这个函数的目标是用线性组合的方法实现矩阵乘法 $C = AB$，其中：
- $A \in \mathbb{R}^{m \times p}$
- $B \in \mathbb{R}^{p \times n}$
- 结果 $C \in \mathbb{R}^{m \times n}$

具体过程如下：

对于 $j = 1$ 到 $n$：
- 取出 $B$ 的第 $j$ 列 $\mathbf{b}_j$
- 用 $A$ 的列向量加权组合：
$$
C[:, j] = A \cdot \mathbf{b}_j = \sum_{k=1}^p b_{kj} \cdot A[:, k]
$$

这个思想把矩阵乘法分解为 **多个列向量组合问题**。

---

### 四、矩阵示例：$A$, $B = A^T$

代码中具体的矩阵如下：

$$
A = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix} \in \mathbb{R}^{2 \times 3}
$$

则它的转置为：

$$
B = A^T = \begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix} \in \mathbb{R}^{3 \times 2}
$$

---

### 五、计算 $AB$

使用 `matrix_multiplication_col_LC(A, B)`，相当于计算：

$$
C = AB = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}
\begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix}
= 
\begin{bmatrix}
14 & 32 \\
32 & 77
\end{bmatrix}
$$

计算过程如下：

- 第1列：$A$ 的列向量组合，权重为 $[1, 2, 3]$
  $$
  A[:,1]*1 + A[:,2]*2 + A[:,3]*3 =
  \begin{bmatrix} 1 \\ 4 \end{bmatrix}*1 +
  \begin{bmatrix} 2 \\ 5 \end{bmatrix}*2 +
  \begin{bmatrix} 3 \\ 6 \end{bmatrix}*3 =
  \begin{bmatrix} 14 \\ 32 \end{bmatrix}
  $$

- 第2列：权重为 $[4, 5, 6]$
  $$
  A[:,1]*4 + A[:,2]*5 + A[:,3]*6 =
  \begin{bmatrix} 32 \\ 77 \end{bmatrix}
  $$

---

### 六、计算 $BA$

再看另一个方向的乘法 `matrix_multiplication_col_LC(B, A)` 相当于计算：

$$
BA = \begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix}
\begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}
=
\begin{bmatrix}
17 & 22 & 27 \\
22 & 29 & 36 \\
27 & 36 & 45
\end{bmatrix}
$$

计算原理同样是：把 $A$ 的列作为系数，作用于 $B$ 的列向量。

---

### 七、总结

这段代码把经典的矩阵乘法公式
$$
C = AB \quad\text{其中 } C_{ij} = \sum_{k=1}^p A_{ik} B_{kj}
$$
重新表达为**列向量线性组合的方式**：
$$
C[:, j] = \sum_{k=1}^p B_{kj} \cdot A[:, k]
$$

这种方式不仅加深对矩阵乘法本质的理解，还特别适合教学和理论推导（如在表示线性变换、特征空间、张量表示时）。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义列向量线性组合函数

〔代码〕
```python
def col_LC(A, coefficients):

    m, p = A.shape
    col_LC_result = np.zeros(m)  # 初始化组合结果
    
    for k in range(p):
        col_LC_result += coefficients[k] * A[:, k]  
        # A (左侧) 每列乘系数并相加
    return col_LC_result
```

## 定义矩阵乘法函数，列向量组合

〔代码〕
```python
def matrix_multiplication_col_LC(A, B):
    # 获取矩阵 A 和 B 的形状
    m, p_A = A.shape
    p_B, n = B.shape

    # 检测矩阵形状是否符合矩阵乘法规则
    if p_A != p_B:
        raise ValueError('Dimensions do not match')

    # 初始化结果矩阵 C，形状 (m, n)，初始值设为 0
    C = np.zeros((m, n))

    for j in range(n):
        coeffs = B[:, j]             
        # 取出 B 的第 j 列，作为线性组合的系数
        C[:, j] = col_LC(A, coeffs)  
        # 计算 A 的列的线性组合
    
    return C
```

## 矩阵乘法

〔代码〕
```python
A = np.array([[1, 2, 3],
              [4, 5, 6]])
A
```

〔代码〕
```python
B = A.T
B
```

## 矩阵乘法

〔代码〕
```python
matrix_multiplication_col_LC(A, B)
```

〔代码〕
```python
A @ B
```

〔代码〕
```python
matrix_multiplication_col_LC(B, A)
```

〔代码〕
```python
B @ A
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_04_01.ipynb

Chapter 03

# 矩阵乘法第四视角
《线性代数》 | 鸢尾花书：数学不难

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义矩阵 A

〔代码〕
```python
A = np.array([[1, 2, 3], 
              [4, 5, 6]])
```

## 计算矩阵 B，即 A 的转置

〔代码〕
```python
B = A.T
```

## 计算矩阵乘法 C = A @ B

〔代码〕
```python
C = A @ B
C
```

## 第一行 $c^{(1)}$

〔代码〕
```python
A[[0],:]
```

〔代码〕
```python
B
```

〔代码〕
```python
c_1_row = A[[0],:] @ B
c_1_row
```

## 第二行 $c^{(2)}$

〔代码〕
```python
A[[1],:]
```

〔代码〕
```python
B
```

〔代码〕
```python
c_2_row = A[[1],:] @ B
c_2_row
```

## 上下排列得到C

〔代码〕
```python
np.block([[c_1_row], [c_2_row]])
```

## 计算B @ A

〔代码〕
```python
D = B @ A
D
```

## 第一行 $d^{(1)}$

〔代码〕
```python
B[[0],:]
```

〔代码〕
```python
A
```

〔代码〕
```python
d_1_row = B[[0],:] @ A
d_1_row
```

## 第二行 $d^{(2)}$

〔代码〕
```python
B[[1],:]
```

〔代码〕
```python
A
```

〔代码〕
```python
d_2_row = B[[1],:] @ A
d_2_row
```

## 第三行 $d^{(2)}$

〔代码〕
```python
B[[2],:]
```

〔代码〕
```python
A
```

〔代码〕
```python
d_3_row = B[[2],:] @ A
d_3_row
```

## 上下排列得到D

〔代码〕
```python
np.block([[d_1_row], [d_2_row], [d_2_row]])
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_04_02.ipynb

Chapter 03

# 用热图可视化矩阵乘法第四视角
《线性代数》 | 鸢尾花书：数学不难

## 初始化

〔代码〕
```python
import numpy as np  # 导入数值计算库
import seaborn as sns  # 导入数据可视化库
from matplotlib import pyplot as plt  # 导入绘图库
```

## 创建矩阵A和B

〔代码〕
```python
np.random.seed(88)  # 保证每次运行生成相同的随机数
A = np.random.uniform(-1, 1, (5, 12))
# 生成一个 5×12 的随机整数矩阵（数值范围 0~10）
A
```

〔代码〕
```python
sns.heatmap(A, cmap = 'RdYlBu_r', square = True, 
            cbar = False,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_03_04_02` 第 6 单元](assets/notebooks/MadeEasy/LA_03_04_02_c6_1.png)

〔代码〕
```python
B =  np.random.uniform(-1, 1, (12, 8))
# 生成一个 5×12 的随机整数矩阵（数值范围 0~10）
B
```

〔代码〕
```python
sns.heatmap(B, cmap = 'RdYlBu_r', square = True, 
            cbar = False,
            linecolor = 'w', linewidths = 0.25)
```

![绘图输出：`LA_03_04_02` 第 8 单元](assets/notebooks/MadeEasy/LA_03_04_02_c8_1.png)

## 矩阵乘法 A@B

〔代码〕
```python
C = A @ B
C
```

〔代码〕
```python
C.max()
```

〔代码〕
```python
C.min()
```

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(8, 3))  

plt.sca(axs[0])
ax = sns.heatmap(C, cmap='RdYlBu_r', 
                 linecolor = 'k', linewidths = '0.25',
                 vmin = C.min(), vmax = C.max(),
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('C')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(A, cmap='RdYlBu_r', 
                 linecolor = 'k', linewidths = '0.25',
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('A')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(B, cmap='RdYlBu_r', 
                 linecolor = 'k', linewidths = '0.25',
                 xticklabels = [], yticklabels = [],
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('B')
```

![绘图输出：`LA_03_04_02` 第 13 单元](assets/notebooks/MadeEasy/LA_03_04_02_c13_1.png)

## 上下排列

〔代码〕
```python
A_shape = A.shape
A_shape
```

〔代码〕
```python
m = A_shape[0]
m
```

〔代码〕
```python
fig, axs = plt.subplots(5, 1, figsize=(3, 8))  
axs = axs.flatten()

for i in range(m):
    C_i_row = A[[i],:] @ B

    plt.sca(axs[i])
    ax = sns.heatmap(C_i_row, cmap='RdYlBu_r', 
                     linecolor = 'k', linewidths = '0.25',
                     vmin = C.min(), vmax = C.max(),
                     xticklabels = [], yticklabels = [],
                     cbar_kws={"orientation": "horizontal"})
    ax.set_aspect("equal")
    plt.title('c_' + str(i + 1) + '_row')
```

![绘图输出：`LA_03_04_02` 第 17 单元](assets/notebooks/MadeEasy/LA_03_04_02_c17_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_03_04_03.ipynb

Chapter 03

# Python自定义函数计算矩阵乘法，行向量线性组合视角
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度重新阐释了**矩阵乘法的行向量线性组合视角**，本质上与传统的矩阵乘法是一致的，但提供了另一种对“线性运算”的理解方式。代码分为两个主要部分：一个用于实现**行向量的线性组合**，另一个用于基于该组合思想完成矩阵乘法 $AB$。

---

### 一、矩阵乘法的行向量解释

设矩阵 $A \in \mathbb{R}^{m \times p}$，$B \in \mathbb{R}^{p \times n}$，矩阵乘积 $C = AB \in \mathbb{R}^{m \times n}$ 的第 $i$ 行可以表示为：

$$
C[i, :] = \sum_{k=1}^p A[i, k] \cdot B[k, :]
$$

也就是说，**$C$ 的第 $i$ 行**是由 $B$ 的行向量 $\{B[1,:], B[2,:], \dots, B[p,:]\}$ 加权组合得到的，其中权重是 $A$ 的第 $i$ 行。

换句话说，把 $A$ 的第 $i$ 行视为一组线性组合系数，作用在 $B$ 的行上，得到 $C$ 的第 $i$ 行。

---

### 二、函数 `row_LC` 的数学含义

函数 `row_LC(B, coefficients)` 所做的事是：

> 给定一个矩阵 $B \in \mathbb{R}^{p \times n}$，和一个系数向量 $\mathbf{a} \in \mathbb{R}^{p}$，计算线性组合：
$$
\mathbf{v} = \sum_{k=1}^p a_k \cdot \mathbf{b}_k
$$
其中 $\mathbf{b}_k = B[k, :]$ 是 $B$ 的第 $k$ 行。

这个过程本质上是将 $B$ 看作由 $p$ 个 $n$ 维行向量组成，对这些行向量进行线性加权。

---

### 三、函数 `matrix_multiplication_row_LC` 的数学含义

该函数的目的是用**行向量线性组合的方式计算矩阵乘积**，即：

设 $A \in \mathbb{R}^{m \times p}$，$B \in \mathbb{R}^{p \times n}$，则对每个 $i = 1, \dots, m$：

- 取 $A$ 的第 $i$ 行 $\mathbf{a}_i = A[i, :]$
- 结果 $C$ 的第 $i$ 行是：
$$
C[i, :] = \sum_{k=1}^p a_{ik} \cdot B[k, :]
$$

从而得到整个矩阵乘积：
$$
C = AB \in \mathbb{R}^{m \times n}
$$

这实际上是对矩阵乘法
$$
C_{ij} = \sum_{k=1}^p A_{ik} B_{kj}
$$
的**按行视角重写**。

---

### 四、具体矩阵示例

我们定义：

$$
A = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix} \in \mathbb{R}^{2 \times 3}, \quad
B = A^T = \begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix} \in \mathbb{R}^{3 \times 2}
$$

---

### 五、计算 $AB$（行组合）

通过 `matrix_multiplication_row_LC(A, B)` 得到：
$$
AB = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}
\begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix}
=
\begin{bmatrix}
14 & 32 \\
32 & 77
\end{bmatrix}
$$

计算细节：

- 第1行组合权重为 $[1, 2, 3]$：
  $$
  1 \cdot B[0,:] + 2 \cdot B[1,:] + 3 \cdot B[2,:] =
  1 \cdot [1, 4] + 2 \cdot [2, 5] + 3 \cdot [3, 6] =
  [14, 32]
  $$

- 第2行组合权重为 $[4, 5, 6]$：
  $$
  4 \cdot [1, 4] + 5 \cdot [2, 5] + 6 \cdot [3, 6] =
  [32, 77]
  $$

这验证了矩阵乘法 $AB$ 可以通过 **行向量组合 $B$ 的行** 得到。

---

### 六、计算 $BA$（行组合）

我们再反过来看 `matrix_multiplication_row_LC(B, A)`，即：

$$
BA = \begin{bmatrix}
1 & 4 \\
2 & 5 \\
3 & 6
\end{bmatrix}
\begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}
=
\begin{bmatrix}
17 & 22 & 27 \\
22 & 29 & 36 \\
27 & 36 & 45
\end{bmatrix}
$$

这里每一行结果是将 $A$ 的行向量 $[1, 2, 3], [4, 5, 6]$ 作为**加权对象**，使用 $B$ 的行作为权重。

例如，第1行组合是：
$$
1 \cdot [1, 2, 3] + 4 \cdot [4, 5, 6] = [17, 22, 27]
$$

---

### 七、总结

整个过程本质上是通过**行向量线性组合**来理解矩阵乘法：

- 每一行结果是组合 $B$ 的行向量得到的；
- 线性组合系数是来自矩阵 $A$ 的行；
- 和传统矩阵乘法结果一致，但提供了**更强的直观性与结构感知**。

公式表达如下：

$$
(AB)[i, :] = \sum_{k=1}^p A[i, k] \cdot B[k, :] \quad \forall i = 1, \dots, m
$$

这种方式有助于从**行空间**理解线性变换，尤其在深度学习中（如前向传播中的仿射变换）具有良好解释力。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义行向量线性组合函数

〔代码〕
```python
def row_LC(B, coefficients):

    p, n = B.shape
    row_LC_result = np.zeros(n)  # 初始化组合结果
    
    for k in range(p):
        row_LC_result += coefficients[k] * B[k,:]  
        # 每行乘系数并相加
    return row_LC_result
```

## 定义矩阵乘法函数（行线性组合法）

〔代码〕
```python
def matrix_multiplication_row_LC(A, B):
    # 获取矩阵 A 和 B 的形状
    m, p_A = A.shape
    p_B, n = B.shape

    # 检测矩阵形状是否符合矩阵乘法规则
    if p_A != p_B:
        raise ValueError('Dimensions do not match')

    # 初始化结果矩阵 C，形状 (m, n)，初始值设为 0
    C = np.zeros((m, n))

    for i in range(m):
        coeffs = A[i, :]             
        # 取出 A 的第 i 列，作为线性组合的系数
        C[i,:] = row_LC(B, coeffs)  
        # 计算 B 行向量的线性组合
    
    return C
```

## 矩阵乘法

〔代码〕
```python
A = np.array([[1, 2, 3],
              [4, 5, 6]])
A
```

〔代码〕
```python
B = A.T
B
```

## 矩阵乘法

〔代码〕
```python
matrix_multiplication_row_LC(A, B)
```

〔代码〕
```python
A @ B
```

〔代码〕
```python
matrix_multiplication_row_LC(B, A)
```

〔代码〕
```python
B @ A
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_04_01_01.ipynb

Chapter 04

# 2 x 2方阵行列式对应平行四边形面积
《线性代数》 | 鸢尾花书：数学不难

好的，我们来重新从**行列式与面积的关系**这一角度，详细解释这段代码的数学意义。

---

设有二维矩阵 $A$：

$$
A = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}
$$

我们记其两列向量为：

- $\mathbf{a}_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$
- $\mathbf{a}_2 = \begin{bmatrix} 1 \\ 3 \end{bmatrix}$

代码的核心目标是用图形方式**展示矩阵 $A$ 的行列式 $\det(A)$ 对应的几何含义**：即由向量 $\mathbf{a}_1$ 和 $\mathbf{a}_2$ 构成的**平行四边形的有向面积**。

---

从数学上讲，二维空间中，两个向量 $\mathbf{a}_1, \mathbf{a}_2$ 构成的平行四边形，其面积为：

$$
\text{Area} = |\det(A)|
$$

而矩阵 $A$ 的行列式为：

$$
\det(A) = 2 \times 3 - 1 \times 1 = 6 - 1 = 5
$$

因此，代码绘制出的黄色平行四边形，其面积正是 $|\det(A)| = 5$。

---

平行四边形的四个顶点为：

- $P_1 = \mathbf{0}$（原点）
- $P_2 = \mathbf{a}_1$
- $P_3 = \mathbf{a}_1 + \mathbf{a}_2$
- $P_4 = \mathbf{a}_2$

这四点顺序围成了由 $\mathbf{a}_1$ 和 $\mathbf{a}_2$ 生成的平行四边形。其面积为：

$$
|\mathbf{a}_1 \times \mathbf{a}_2| = |\det(A)| = 5
$$

其中 $\mathbf{a}_1 \times \mathbf{a}_2$ 是二维向量的“拟叉积”，其绝对值给出平面图形的有向面积。

---

从几何上看：

- 红色箭头表示 $\mathbf{a}_1$，
- 绿色箭头表示 $\mathbf{a}_2$，
- 黄色阴影区域就是这两个向量生成的平行四边形，对应的面积即 $\det(A)$。

此外，`set_aspect('equal')` 保证图像不失真，面积视觉上真实地反映了几何意义。

---

因此，这段代码可视化的本质目的在于：  
👉 **直观展示二维矩阵的行列式与面积之间的关系：行列式的绝对值即为其列向量生成的平行四边形的面积。**

这不仅揭示了行列式的几何含义，也帮助理解线性变换对面积的缩放作用。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 定义一个 2×2 的矩阵 A

〔代码〕
```python
A = np.array([[2, 1],
              [1, 3]])
```

## 提取两列向量`

〔代码〕
```python
a1 = A[:, 0]  # 第一列向量
a2 = A[:, 1]  # 第二列向量
```

## 构建平行四边形

〔代码〕
```python
origin = np.array([0, 0])
# 起点为原点
P1 = origin
P2 = a1
P3 = a1 + a2
P4 = a2
parallelogram = np.array([P1, P2, P3, P4])
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots()

# 绘制向量箭头
ax.arrow(*origin, *a1, head_width=0.2, 
         length_includes_head=True, color='red')
ax.arrow(*origin, *a2, head_width=0.2, 
         length_includes_head=True, color='green')

# 绘制平行四边形
ax.fill(parallelogram[:, 0], parallelogram[:, 1], 
        edgecolor = 'k', linestyle = '--',
        alpha=0.3, facecolor='yellow')

# 图像装饰
ax.set_aspect('equal')
ax.set_xlim(-1, max(P3[0], P2[0], P4[0]) + 1)
ax.set_ylim(-1, max(P3[1], P2[1], P4[1]) + 1)
ax.axhline(0, color='k', lw=1)
ax.axvline(0, color='k', lw=1)
ax.grid(True, color = '0.88')
```

![绘图输出：`LA_04_01_01` 第 11 单元](assets/notebooks/MadeEasy/LA_04_01_01_c11_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_04_02_01.ipynb

Chapter 04

# 3 x 3方阵行列式对应平行六面体体积
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学的角度，旨在构造并可视化一个由三维空间中三个向量张成的**平行六面体（Parallelepiped）**。具体过程涉及线性代数中向量、矩阵、向量加法和几何可视化的核心概念。

---

### 一、向量空间与矩阵列向量

首先，定义了一个 $3 \times 3$ 的实矩阵：
$$
A = \begin{bmatrix}
2 & 0 & 2 \\
2 & 2 & 0 \\
0 & 2 & 2
\end{bmatrix}
$$

矩阵 $A$ 的每一列向量分别定义为：
- $ \mathbf{a}_1 = A[:, 0] = \begin{bmatrix} 2 \\ 2 \\ 0 \end{bmatrix} $
- $ \mathbf{a}_2 = A[:, 1] = \begin{bmatrix} 0 \\ 2 \\ 2 \end{bmatrix} $
- $ \mathbf{a}_3 = A[:, 2] = \begin{bmatrix} 2 \\ 0 \\ 2 \end{bmatrix} $

这三个向量 $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$ 构成了三维欧几里得空间 $\mathbb{R}^3$ 中的一个向量组，它们线性无关，因此可以张成一个三维体积 —— 即平行六面体。

---

### 二、平行六面体的几何构造

平行六面体是由原点 $O = (0, 0, 0)$ 及上述三个向量经过向量加法构造出的八个顶点：

- $P_1 = \mathbf{a}_1$
- $P_2 = \mathbf{a}_2$
- $P_3 = \mathbf{a}_3$
- $P_4 = \mathbf{a}_1 + \mathbf{a}_2$
- $P_5 = \mathbf{a}_1 + \mathbf{a}_3$
- $P_6 = \mathbf{a}_2 + \mathbf{a}_3$
- $P_7 = \mathbf{a}_1 + \mathbf{a}_2 + \mathbf{a}_3$

这 8 个顶点构成了平行六面体的结构，其六个面由 4 个顶点构成的平行四边形组成，具体如下：

- 底面：$[O, P_1, P_4, P_2]$
- 前侧面：$[O, P_2, P_6, P_3]$
- 右侧面：$[O, P_1, P_5, P_3]$
- 顶面：$[P_7, P_4, P_1, P_5]$
- 左后侧面：$[P_7, P_4, P_2, P_6]$
- 背面：$[P_7, P_5, P_3, P_6]$

---

### 三、几何解释与体积

该平行六面体的体积等于这三个向量所张成的**混合积**（triple scalar product）的绝对值：
$$
V = |\mathbf{a}_1 \cdot (\mathbf{a}_2 \times \mathbf{a}_3)|
$$
这是一个标量，反映了这三个向量张成的有向体积。

---

### 四、图像可视化与三维渲染

代码最后使用 Matplotlib 的三维绘图工具 `mpl_toolkits.mplot3d` 来绘制：

- 以原点为起点画出三根向量 $\mathbf{a}_1$（红色）、$\mathbf{a}_2$（绿色）、$\mathbf{a}_3$（蓝色）
- 构建一个透明的黄色平行六面体，用于表示这三个向量张成的空间区域
- 设置三维坐标轴的范围与标签，使得图像清晰显示向量关系及几何体的构造
- 使用正投影（`ax.set_proj_type('ortho')`）以及调整视角增强空间感

---

总结而言，这段代码将一个 $3 \times 3$ 矩阵 $A$ 看作由三个列向量组成的向量组，并利用它们在三维空间中构造一个几何体（平行六面体），进而通过三维图形方式可视化它们的空间组合关系。这不仅展示了线性代数中“张成空间”的概念，也提供了几何直观认知。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
```

## 定义一个 3×3 矩阵 A

〔代码〕
```python
A = np.array([[2, 0, 2],
              [2, 2, 0],
              [0, 2, 2]])
```

## 提取列向量

〔代码〕
```python
a1 = A[:, 0]
a2 = A[:, 1]
a3 = A[:, 2]
```

## 构造平行六面体的8个顶点

〔代码〕
```python
O = np.array([0, 0, 0])
P1 = a1
P2 = a2
P3 = a3
P4 = a1 + a2
P5 = a1 + a3
P6 = a2 + a3
P7 = a1 + a2 + a3

vertices = [O, P1, P2, P4, P3, P5, P6, P7]
```

## 定义六个面

〔代码〕
```python
# 每个面是4个点
faces = [
    [O, P1, P4, P2],  # 底面
    [O, P2, P6, P3],  # 侧面
    [O, P1, P5, P3],  # 侧面
    [P7, P4, P1, P5], # 上面
    [P7, P4, P2, P6], # 侧面
    [P7, P5, P3, P6]  # 背面
]
```

## 可视化

〔代码〕
```python
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# 绘制向量箭头
ax.quiver(0, 0, 0, *a1, color='red', linewidth=2)
ax.quiver(0, 0, 0, *a2, color='green', linewidth=2)
ax.quiver(0, 0, 0, *a3, color='blue', linewidth=2)

# 绘制平行六面体
face_collection = Poly3DCollection(faces, alpha=0.3, 
                                   facecolor='yellow', 
                                   edgecolor='black', ls = '--')
ax.add_collection3d(face_collection)

# 图像装饰
ax.set_xlim([0, 3])
ax.set_ylim([0, 3])
ax.set_zlim([0, 3])
ax.set_xlabel("x1")
ax.set_ylabel("x2")
ax.set_zlabel("x3")
ax.view_init(elev=30, azim=30)  # 设置视角
ax.set_proj_type('ortho')
ax.set_box_aspect([1,1,1])
```

![绘图输出：`LA_04_02_01` 第 13 单元](assets/notebooks/MadeEasy/LA_04_02_01_c13_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_04_04_01.ipynb

Chapter 04

# 伴随矩阵法求解逆矩阵
《线性代数》 | 鸢尾花书：数学不难

该代码实现了计算矩阵的**行列式（determinant）**的方法，使用的是**Laplace展开（Laplace Expansion）**，即按某一行或某一列展开计算行列式。

---

### **1. 余子矩阵（Minor Matrix）**
给定一个$n \times n$矩阵 $A$，其某个元素 $A_{ij}$ 的**余子矩阵（minor matrix）** $M_{ij}$ 是删除该元素所在的第 $i$ 行和第 $j$ 列后得到的 $(n-1) \times (n-1)$ 矩阵。代码中的 `get_minor(matrix, row, col)` 函数通过 `np.delete` 删除指定行和列来获取余子矩阵：

$$
M_{ij} = \text{Minor}(A, i, j)
$$

---

### **2. Laplace 展开计算行列式**
对于 $n \times n$ 矩阵 $A$，行列式 $\det(A)$ 递归地按第一行展开（也可以按任意一行或一列展开，但本代码按第一行展开）：

$$
\det(A) = \sum_{j=0}^{n-1} (-1)^j A_{0j} \det(M_{0j})
$$

其中：
- $A_{0j}$ 是矩阵 $A$ 第一行的第 $j$ 个元素。
- $M_{0j}$ 是 $A_{0j}$ 对应的余子矩阵。
- $(-1)^j$ 是交替的符号，用于计算**代数余子式（cofactor）**。

代码中 `determinant(matrix)` 递归地调用自己来计算 $\det(M_{0j})$，最终得到 $\det(A)$。

---

### **3. 递归终止条件**
在 `determinant(matrix)` 中：
- 如果 $n=1$，即 $A$ 仅为 $1 \times 1$ 矩阵，则 $\det(A) = A_{00}$。
- 如果 $n=2$，即 $A$ 为 $2 \times 2$ 矩阵，则直接使用公式：

$$
\det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc
$$

- 对于 $n \geq 3$，使用 Laplace 展开进行递归计算。

---

### **4. 计算示例**
给定矩阵：
$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 3 & 0 & 1 \\ 1 & 2 & 1 \end{bmatrix}
$$

展开计算：
1. 按第一行展开：

$$
\det(A) = 1 \cdot \det \begin{bmatrix} 0 & 1 \\ 2 & 1 \end{bmatrix} - 2 \cdot \det \begin{bmatrix} 3 & 1 \\ 1 & 1 \end{bmatrix} + 3 \cdot \det \begin{bmatrix} 3 & 0 \\ 1 & 2 \end{bmatrix}
$$

2. 计算 $2 \times 2$ 子矩阵的行列式：

$$
\det \begin{bmatrix} 0 & 1 \\ 2 & 1 \end{bmatrix} = 0 \cdot 1 - 1 \cdot 2 = -2
$$

$$
\det \begin{bmatrix} 3 & 1 \\ 1 & 1 \end{bmatrix} = 3 \cdot 1 - 1 \cdot 1 = 2
$$

$$
\det \begin{bmatrix} 3 & 0 \\ 1 & 2 \end{bmatrix} = 3 \cdot 2 - 0 \cdot 1 = 6
$$

3. 代入计算：

$$
\det(A) = 1 \cdot (-2) - 2 \cdot (2) + 3 \cdot (6)
$$

$$
\det(A) = -2 - 4 + 18 = 12
$$

因此，最终的行列式结果为 **12**。

---

### **总结**
- 代码实现了 **递归计算行列式**，基于 Laplace 展开，选择第一行进行展开计算。
- 通过 `get_minor()` 计算余子矩阵，再通过递归调用 `determinant()` 计算行列式。
- 终止条件：$1 \times 1$ 或 $2 \times 2$ 矩阵直接计算。
- 计算复杂度为 $O(n!)$，随着矩阵大小增长，计算量呈指数增长，因此适用于小矩阵。

最终，代码计算出矩阵 $A$ 的行列式值为 $12$。

## 初始化

〔代码〕
```python
import numpy as np
```

## 自定义函数，提取余子矩阵

〔代码〕
```python
def cal_minor(A, row_idx, col_idx):
    A_ij = np.delete(np.delete(A, row_idx, axis=0), col_idx, axis=1)
    # 去掉指定的行、列
    return A_ij
```

## 用Laplace展开递归计算行列式

〔代码〕
```python
def determinant(matrix):

    n = matrix.shape[0]
    if n == 1:
        return matrix[0, 0]
    if n == 2:
        return matrix[0, 0] * matrix[1, 1] - matrix[0, 1] * matrix[1, 0]
    
    det = 0
    for col_idx in range(n):
        minor = cal_minor(matrix, 0, col_idx)  # 沿第一行展开
        cofactor = ((-1) ** col_idx) * determinant(minor)  # 计算代数余子式
        # 相当于 (-1) ** ((col_idx + 1) + 1) = (-1) ** col_idx
        det += matrix[0, col] * cofactor  # 计算行列式
    
    return det
```

## 测试

〔代码〕
```python
A = np.array([[1, 2, 3], 
              [3, 0, 1], 
              [1, 2, 1]])
A_det = determinant(A)
A_det
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_05_01_01.ipynb

Chapter 05

# 2 x 2矩阵求逆
《线性代数》 | 鸢尾花书：数学不难

这段代码的主要目标是计算一个 $2 \times 2$ 矩阵的逆矩阵。假设我们有矩阵：

$$
A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}
$$

要计算 $A$ 的逆矩阵 $A^{-1}$，首先需要计算矩阵的 **行列式**（determinant）。行列式是一个标量值，它用于判断矩阵是否可逆，计算公式如下：

$$
\det(A) = ad - bc
$$

如果 $\det(A) = 0$，那么矩阵是**不可逆的**，即不存在 $A^{-1}$。在代码中，这一步通过 `det = a * d - b * c` 计算，并用 `if det == 0:` 判断是否可逆。如果行列式为零，函数会打印 "矩阵不可逆，行列式为零"，并返回 `None`，终止计算。

如果矩阵是可逆的，即 $\det(A) \neq 0$，则可以按照标准公式计算逆矩阵：

$$
A^{-1} = \frac{1}{\det(A)} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

在代码中，首先创建矩阵：

$$
\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

然后，将其除以 $\det(A)$ 来得到最终的逆矩阵。这一步在代码里是 `inv_A = np.array([[d, -b], [-c, a]]) / det`。

代码示例中，矩阵 $A$ 被定义为：

$$
A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}
$$

其行列式计算如下：

$$
\det(A) = (1 \times 4) - (2 \times 3) = 4 - 6 = -2
$$

因此，$A$ 是可逆的，按照逆矩阵公式计算：

$$
A^{-1} = \frac{1}{-2} \begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix}
= \begin{bmatrix} -2 & 1 \\ 1.5 & -0.5 \end{bmatrix}
$$

最终，`inverse_2x2_A(A)` 计算并返回了这个逆矩阵。该方法利用 `numpy` 进行矩阵运算，并确保只对可逆矩阵进行计算，从而避免错误。

## 初始化

〔代码〕
```python
import numpy as np
```

## 自定义函数

〔代码〕
```python
def inverse_2x2_A(A):
    """
    A = [[a, b],
         [c, d]]
    """
    # 提取矩阵元素
    a, b = A[0]
    c, d = A[1]
    
    # 计算行列式 det(A) = ad - bc
    det = a * d - b * c
    
    # 判断行列式是否为零
    if det == 0:
        print("矩阵不可逆，行列式为零")
        return None
    
    # 计算逆矩阵
    inv_A = np.array([[d, -b], [-c, a]]) / det
    return inv_A
```

## 定义矩阵

〔代码〕
```python
A = [[1, 2], 
     [3, 4]]  # 示例矩阵
A = np.array(A)
A
```

## 计算逆矩阵

〔代码〕
```python
inverse_2x2_A(A)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_05_01_02.ipynb

Chapter 05

# NumPy计算逆矩阵
《线性代数》 | 鸢尾花书：数学不难

这段代码的目标是计算一个 \(2 \times 2\) 矩阵 \( K \) 的逆矩阵 \( K^{-1} \)。在数学上，给定一个可逆矩阵 \( K \)，它的逆矩阵满足：

$$
K K^{-1} = K^{-1} K = I
$$

其中 \( I \) 是单位矩阵：

$$
I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$

### 1. 定义矩阵 \( K \)
代码首先定义了矩阵 \( K \)：
$$
K = \begin{bmatrix} 1 & 0.5 \\ 0 & 1 \end{bmatrix}
$$
这里使用 `numpy` 的 `np.array()` 来创建矩阵，这种方式能够用于高效的数值计算。

### 2. 计算矩阵的逆
代码使用 `np.linalg.inv(K)` 计算矩阵 \( K \) 的逆矩阵。这是 `numpy` 提供的标准方法，适用于任何可逆矩阵。如果矩阵不可逆（即行列式为零），`numpy` 会抛出错误。

### 3. 计算逆矩阵
矩阵 \( K \) 的逆矩阵可以按照标准公式计算。对于 \( 2 \times 2 \) 矩阵：
$$
K = \begin{bmatrix} a & b \\ c & d \end{bmatrix}
$$
如果矩阵可逆，它的逆矩阵公式为：
$$
K^{-1} = \frac{1}{\det(K)} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$
其中行列式：
$$
\det(K) = ad - bc
$$

对于当前矩阵：
$$
K = \begin{bmatrix} 1 & 0.5 \\ 0 & 1 \end{bmatrix}
$$
行列式计算如下：
$$
\det(K) = (1 \times 1) - (0.5 \times 0) = 1
$$

因此，矩阵 \( K \) 是可逆的，其逆矩阵计算如下：
$$
K^{-1} = \frac{1}{1} \begin{bmatrix} 1 & -0.5 \\ 0 & 1 \end{bmatrix}
= \begin{bmatrix} 1 & -0.5 \\ 0 & 1 \end{bmatrix}
$$

### 4. 代码的数学意义
代码利用 `np.linalg.inv(K)` 计算矩阵 \( K \) 的逆，并返回：
$$
K^{-1} = \begin{bmatrix} 1 & -0.5 \\ 0 & 1 \end{bmatrix}
$$
这意味着如果我们将 \( K \) 乘以它的逆矩阵 \( K^{-1} \)，就会得到单位矩阵 \( I \)：
$$
K K^{-1} = \begin{bmatrix} 1 & 0.5 \\ 0 & 1 \end{bmatrix} 
\begin{bmatrix} 1 & -0.5 \\ 0 & 1 \end{bmatrix} 
= \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I
$$
这验证了矩阵逆的正确性。

### 5. 代码的作用
这段代码提供了一种简洁的方法来计算可逆矩阵的逆矩阵，并确保计算结果满足数学定义，即 \( K K^{-1} = I \)。如果矩阵不可逆，则 `numpy` 会抛出错误，使用户可以避免错误计算。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义矩阵

〔代码〕
```python
K = np.array([[1, 0.5],
              [0, 1]])
```

〔代码〕
```python
K_inv = np.linalg.inv(K)
K_inv
```

## 检查

〔代码〕
```python
K @ K_inv
```

〔代码〕
```python
K_inv @ K
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_05_01_03.ipynb

Chapter 05

# SymPy计算逆矩阵
《线性代数》 | 鸢尾花书：数学不难

这段代码的目标是计算矩阵 $ K $ 的逆矩阵 $ K^{-1} $，并通过矩阵乘法验证逆矩阵的正确性。计算矩阵的逆在数学上是一个重要的操作，通常用于解线性方程组、坐标变换和优化问题。

### 1. 初始化并定义矩阵

代码首先导入 `sympy` 库，它是 Python 的符号计算库，可以用于精确的代数计算。然后，代码定义了一个 $2 \times 2$ 矩阵：

$$
K = \begin{bmatrix} 1 & 0.5 \\ 0 & 1 \end{bmatrix}
$$

这里使用 `sp.Matrix([...])` 语法来创建 `sympy` 矩阵，它与 `numpy` 数组类似，但支持符号计算，不会自动转换为浮点数。

### 2. 计算矩阵的逆

计算矩阵的逆 $ K^{-1} $ 需要先判断 $ K $ 是否可逆。一个 $ 2 \times 2 $ 矩阵 

$$
A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}
$$

的逆矩阵公式为：

$$
A^{-1} = \frac{1}{\det(A)} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

其中行列式（determinant）为：

$$
\det(A) = ad - bc
$$

对于矩阵 $ K $，行列式计算如下：

$$
\det(K) = (1 \times 1) - (0.5 \times 0) = 1
$$

因为 $\det(K) \neq 0$，矩阵 $ K $ 可逆，其逆矩阵计算如下：

$$
K^{-1} = \frac{1}{1} \begin{bmatrix} 1 & -0.5 \\ 0 & 1 \end{bmatrix}
= \begin{bmatrix} 1 & -0.5 \\ 0 & 1 \end{bmatrix}
$$

代码中的 `K_inv = K.inv()` 直接调用 `sympy` 的 `.inv()` 方法，它自动检查矩阵是否可逆，并计算其逆矩阵。

### 3. 验证逆矩阵的正确性

代码使用 `K @ K_inv` 计算矩阵 $ K $ 与其逆矩阵 $ K^{-1} $ 的乘积。矩阵乘法定义为：

$$
K K^{-1} = \begin{bmatrix} 1 & 0.5 \\ 0 & 1 \end{bmatrix} 
\begin{bmatrix} 1 & -0.5 \\ 0 & 1 \end{bmatrix}
$$

通过矩阵乘法计算：

$$
\begin{bmatrix} (1 \times 1 + 0.5 \times 0) & (1 \times -0.5 + 0.5 \times 1) \\ (0 \times 1 + 1 \times 0) & (0 \times -0.5 + 1 \times 1) \end{bmatrix}
=
\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$

即单位矩阵 $ I $，证明 $ K^{-1} $ 确实是 $ K $ 的逆。

同样，计算 $ K^{-1} K $：

$$
K^{-1} K = \begin{bmatrix} 1 & -0.5 \\ 0 & 1 \end{bmatrix} 
\begin{bmatrix} 1 & 0.5 \\ 0 & 1 \end{bmatrix}
$$

计算得到：

$$
\begin{bmatrix} (1 \times 1 + (-0.5) \times 0) & (1 \times 0.5 + (-0.5) \times 1) \\ (0 \times 1 + 1 \times 0) & (0 \times 0.5 + 1 \times 1) \end{bmatrix}
=
\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$

这再次证明 $ K^{-1} $ 是 $ K $ 的正确逆矩阵。

### 4. 代码的数学意义

这段代码使用 `sympy` 符号计算库，确保计算的准确性，并提供了逆矩阵的验证方法。在数学上，若矩阵 $ K $ 可逆，则满足：

$$
K K^{-1} = K^{-1} K = I
$$

其中 $ I $ 是单位矩阵。代码不仅计算了 $ K^{-1} $，还通过矩阵乘法验证了其正确性。

## 初始化

〔代码〕
```python
import sympy as sp
```

## 定义矩阵

〔代码〕
```python
K = sp.Matrix([[1, 0.5],
               [0, 1]])
K
```

〔代码〕
```python
K_inv = K.inv()
K_inv
```

## 检验

〔代码〕
```python
K @ K_inv
```

〔代码〕
```python
K_inv @ K
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_05_03_01.ipynb

Chapter 05

# 伴随矩阵法求解逆矩阵
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目的是从数学角度推导并实现一个矩阵的逆矩阵计算过程，遵循的是线性代数中的经典方法，即通过余子式和伴随矩阵的计算得到逆矩阵。以下是详细的数学描述。

---

### 1. 余子矩阵的提取

对于一个 $n \times n$ 的方阵 $A = [a_{ij}]$，其某个元素 $a_{ij}$ 对应的**余子矩阵**（Minor）是删除该元素所在的第 $i$ 行和第 $j$ 列后得到的 $(n-1) \times (n-1)$ 矩阵。代码中的 `get_minor(matrix, row, col)` 实现了这一操作。

如果矩阵 $A$ 为：
$$
A =
\begin{bmatrix}
a_{11} & a_{12} & a_{13} \\
a_{21} & a_{22} & a_{23} \\
a_{31} & a_{32} & a_{33}
\end{bmatrix}
$$
则删除第一行第二列 ($a_{12}$) 后的余子矩阵为：
$$
M_{12} =
\begin{bmatrix}
a_{21} & a_{23} \\
a_{31} & a_{33}
\end{bmatrix}
$$

---

### 2. 行列式的计算（Laplace 展开）

代码的 `determinant(matrix)` 递归实现了 **Laplace 展开** 计算行列式：

1. 对于 $1 \times 1$ 矩阵，行列式为矩阵唯一元素：
   $$
   \det(A) = a_{11}
   $$
2. 对于 $2 \times 2$ 矩阵：
   $$
   \det(A) = a_{11} a_{22} - a_{12} a_{21}
   $$
3. 对于一般的 $n \times n$ 矩阵，采用 Laplace 展开：
   $$
   \det(A) = \sum_{j=1}^{n} (-1)^{1+j} a_{1j} \det(M_{1j})
   $$
   其中，$M_{1j}$ 是删除第 1 行第 $j$ 列后的余子矩阵，$(-1)^{1+j}$ 是符号调整项。

代码中的 `determinant(matrix)` 通过递归方式计算这个展开式。

---

### 3. 代数余子式矩阵（Cofactor Matrix）

代数余子式（Cofactor）是余子式 $M_{ij}$ 乘以符号调整项：
$$
C_{ij} = (-1)^{i+j} \det(M_{ij})
$$
代码 `cofactor_matrix(matrix)` 计算了整个矩阵的代数余子式矩阵：
$$
C =
\begin{bmatrix}
C_{11} & C_{12} & C_{13} \\
C_{21} & C_{22} & C_{23} \\
C_{31} & C_{32} & C_{33}
\end{bmatrix}
$$

---

### 4. 伴随矩阵（Adjugate Matrix）

伴随矩阵（Adjugate 或 Adjoint）是代数余子式矩阵 $C$ 的转置：
$$
\operatorname{adj}(A) = C^T
$$
代码 `adjugate_matrix(matrix)` 通过 `.T` 计算这个转置操作。

---

### 5. 逆矩阵的计算

当行列式 $\det(A) \neq 0$ 时，矩阵 $A$ 可逆，逆矩阵由：
$$
A^{-1} = \frac{1}{\det(A)} \operatorname{adj}(A)
$$
代码 `inverse_matrix(matrix)` 计算了这个公式。如果 $\det(A) = 0$，则抛出异常，表示矩阵不可逆。

〔代码〕
```python
import numpy as np
```

〔代码〕
```python
def get_minor(matrix, row, col):
    """
    提取余子矩阵，去掉指定的行和列
    """
    return np.delete(np.delete(matrix, row, axis=0), col, axis=1)
```

〔代码〕
```python
def determinant(matrix):
    """
    递归计算行列式（Laplace 展开）
    """
    n = matrix.shape[0]
    if n == 1:
        return matrix[0, 0]
    if n == 2:
        return matrix[0, 0] * matrix[1, 1] - matrix[0, 1] * matrix[1, 0]
    
    det = 0
    for col in range(n):
        minor = get_minor(matrix, 0, col)  # 提取余子矩阵
        cofactor = ((-1) ** col) * determinant(minor)  # 计算代数余子式
        det += matrix[0, col] * cofactor  # 计算行列式
    
    return det
```

〔代码〕
```python
def cofactor_matrix(matrix):
    """
    计算代数余子式矩阵
    """
    n = matrix.shape[0]
    cof_matrix = np.zeros((n, n))
    
    for row in range(n):
        for col in range(n):
            minor = get_minor(matrix, row, col)  # 提取余子矩阵
            cof_matrix[row, col] = ((-1) ** (row + col)) * determinant(minor)  # 计算代数余子式
    
    return cof_matrix
```

〔代码〕
```python
def adjugate_matrix(matrix):
    """
    计算伴随矩阵，即代数余子式矩阵的转置
    """
    return cofactor_matrix(matrix).T
```

〔代码〕
```python
def inverse_matrix(matrix):
    """
    计算矩阵的逆矩阵（如果存在）
    """
    det = determinant(matrix)
    if det == 0:
        raise ValueError("矩阵不可逆（行列式为0）")
    
    adj = adjugate_matrix(matrix)  # 计算伴随矩阵
    return adj / det  # 计算逆矩阵
```

## 测试

〔代码〕
```python
A = np.array([[1, 2, 3], 
              [3, 0, 1], 
              [1, 2, 1]])
```

〔代码〕
```python
A_inv = inverse_matrix(A)
A_inv
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_06_01_01.ipynb

Chapter 06

# 秩
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目的是利用线性代数的方法，分析不同矩阵的秩（rank），即它们的列向量是否线性相关或独立。代码主要通过构造不同的列向量矩阵，然后计算其秩，来验证线性代数中的基本概念。

---

### **初始化标准基向量**
代码首先定义了标准基向量 $e_1, e_2, e_3$，这些向量是 $\mathbb{R}^3$ 空间中的单位列向量：
$$
e_1 = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \quad
e_2 = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}, \quad
e_3 = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}
$$
这些向量构成了 $\mathbb{R}^3$ 的标准正交基。

---

### **计算矩阵 $A$ 的秩**
矩阵 $A$ 由 $e_1, e_2, e_3$ 作为列向量构成：
$$
A = \begin{bmatrix} e_1 & e_2 & e_3 \end{bmatrix} =
\begin{bmatrix}
1 & 0 & 0 \\
0 & 1 & 0 \\
0 & 0 & 1
\end{bmatrix}
$$
这是 $3 \times 3$ 的单位矩阵（即标准基向量组成的矩阵），它的列向量是线性无关的，因此矩阵 $A$ 的秩为：
$$
\text{rank}(A) = 3
$$

---

### **计算矩阵 $B$ 的秩**
矩阵 $B$ 由 $e_1, e_2, e_1 + e_2$ 作为列向量构成：
$$
B = \begin{bmatrix} e_1 & e_2 & e_1 + e_2 \end{bmatrix} =
\begin{bmatrix}
1 & 0 & 1+0 \\
0 & 1 & 0+1 \\
0 & 0 & 0+0
\end{bmatrix}
=
\begin{bmatrix}
1 & 0 & 1 \\
0 & 1 & 1 \\
0 & 0 & 0
\end{bmatrix}
$$
这个矩阵的第三列是前两列的线性组合：
$$
e_1 + e_2 = 1 \cdot e_1 + 1 \cdot e_2
$$
因此，矩阵 $B$ 的秩为 $2$，即：
$$
\text{rank}(B) = 2
$$
因为它只有两个线性无关的列向量。

---

### **计算矩阵 $C$ 的秩**
矩阵 $C$ 由 $e_1, e_2$ 作为列向量构成：
$$
C = \begin{bmatrix} e_1 & e_2 \end{bmatrix} =
\begin{bmatrix}
1 & 0 \\
0 & 1 \\
0 & 0
\end{bmatrix}
$$
该矩阵只有两列，它们是线性无关的，因此秩为：
$$
\text{rank}(C) = 2
$$

---

### **计算矩阵 $D$ 的秩**
矩阵 $D$ 由 $e_1, -e_1, \frac{1}{2} e_1$ 作为列向量构成：
$$
D = \begin{bmatrix} e_1 & -e_1 & \frac{1}{2} e_1 \end{bmatrix} =
\begin{bmatrix}
1 & -1 & \frac{1}{2} \\
0 & 0 & 0 \\
0 & 0 & 0
\end{bmatrix}
$$
由于第二、第三行全为零，该矩阵的秩仅由第一行决定。观察其列向量：
- 第二列是第一列的 $-1$ 倍。
- 第三列是第一列的 $\frac{1}{2}$ 倍。

因此，矩阵 $D$ 只有一个线性无关的列向量，它的秩为：
$$
\text{rank}(D) = 1
$$

---

### **总结**
- $A$ 是单位矩阵，列向量线性无关，$\text{rank}(A) = 3$。
- $B$ 中的第三列是前两列的线性组合，$\text{rank}(B) = 2$。
- $C$ 只有两个独立的列向量，$\text{rank}(C) = 2$。
- $D$ 的三列是线性相关的，秩降为 $1$，即 $\text{rank}(D) = 1$。

通过这四个案例，我们验证了线性代数中的基本秩概念，包括：
1. 单位矩阵的秩等于维数。
2. 向量线性相关时会导致秩降低。
3. 线性组合不会增加秩。

这一分析在高维空间、特征分析、降维（如 PCA）等问题中有广泛应用。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义列向量

〔代码〕
```python
e_1 = np.array([[1],
                [0],
                [0]])

e_2 = np.array([[0],
                [1],
                [0]])

e_3 = np.array([[0],
                [0],
                [1]])
```

## 计算秩

〔代码〕
```python
A = np.column_stack([e_1, e_2, e_3])
A
```

〔代码〕
```python
np.linalg.matrix_rank(A)
```

〔代码〕
```python
B = np.column_stack([e_1, e_2, e_1 + e_2])
B
```

〔代码〕
```python
np.linalg.matrix_rank(B)
```

〔代码〕
```python
C = np.column_stack([e_1, e_2])
C
```

〔代码〕
```python
np.linalg.matrix_rank(C)
```

〔代码〕
```python
D = np.column_stack([e_1, -e_1, e_1/2])
D
```

〔代码〕
```python
np.linalg.matrix_rank(D)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_06_03_01.ipynb

Chapter 06

# 计算坐标
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心思想是**将向量 $\boldsymbol{a}$ 从标准基坐标系转换到一个新的基底 $A$ 所定义的坐标系中**，即在给定基底 $A$ 下求向量 $\boldsymbol{a}$ 的坐标表示（即其坐标向量）。

---

### 1. 向量的标准坐标表示

首先，我们定义了一个二维列向量：

$$
\boldsymbol{a} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}
$$

这个向量是用标准正交基 $\{ \boldsymbol{e}_1, \boldsymbol{e}_2 \}$ 表示的，其中 $\boldsymbol{e}_1 = \begin{bmatrix}1 \\ 0\end{bmatrix}$，$\boldsymbol{e}_2 = \begin{bmatrix}0 \\ 1\end{bmatrix}$。换句话说，$\boldsymbol{a}$ 是在标准坐标系下的表示形式。

---

### 2. 变换到新基底下的目标

我们希望表示同一个几何向量 $\boldsymbol{a}$，但在一个新的基底 $A = [\boldsymbol{v}_1 \ \boldsymbol{v}_2]$（即列向量 $\boldsymbol{v}_1$ 和 $\boldsymbol{v}_2$ 组成的矩阵）下。换句话说，我们想找到新的坐标向量 $\boldsymbol{a}'$，使得：

$$
\boldsymbol{a} = A \cdot \boldsymbol{a}'
$$

这里，$\boldsymbol{a}'$ 是 $\boldsymbol{a}$ 在基底 $A$ 下的坐标向量。

---

### 3. 求解方法

我们将上述等式两边左乘 $A^{-1}$（即基底变换矩阵的逆）来解出 $\boldsymbol{a}'$：

$$
A^{-1} \boldsymbol{a} = A^{-1} A \cdot \boldsymbol{a}' = \boldsymbol{a}'
$$

因此，新的坐标向量为：

$$
\boldsymbol{a}' = A^{-1} \boldsymbol{a}
$$

代码中用 `np.linalg.inv(A)` 计算了基底矩阵 $A$ 的逆矩阵，然后通过 `A_inv @ a` 执行矩阵乘法，得到了向量 $\boldsymbol{a}$ 在新基底下的坐标表达。

---

### 4. 示例：当前选用的基底

在这段代码中选用的基底 $A$ 是一个规范正交基（实际上是标准正交基的每个向量取了反向）：

$$
A = \begin{bmatrix}
-1 & 0 \\
0 & -1
\end{bmatrix}
$$

由于该矩阵是对标准基的简单反转，其逆矩阵为其自身（即 $A^{-1} = A$），因此：

$$
\boldsymbol{a}' = A^{-1} \boldsymbol{a} = A \cdot \boldsymbol{a} = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} -3 \\ -4 \end{bmatrix}
$$

这表示：**在该新基底下，向量 $\boldsymbol{a}$ 的表示是 $\begin{bmatrix} -3 \\ -4 \end{bmatrix}$**。

---

### 总结

这段代码完成了一个标准的**基底变换**过程，目标是将一个向量 $\boldsymbol{a}$ 从标准坐标系转换为任意基底 $A$ 下的坐标表示。通用公式是：

$$
\text{new coordinates} = A^{-1} \cdot \boldsymbol{a}
$$

它在数值线性代数、计算机图形学、数据科学的特征空间变换中具有广泛的应用。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义向量

〔代码〕
```python
a = np.array([[3],
              [4]])
```

## 定义不同基底

〔代码〕
```python
# 规范正交基
A = np.array([[-1, 0],
              [0, -1]])

# 规范正交基
# A = np.array([[3/5, -4/5],
#               [4/5, 3/5]])

# 正交基
# A = np.array([[-4/5, -3/2],
#               [3/5, -2]])

# 非正交基
# A = np.array([[2, 1],
#               [1, 3]])
```

## 计算逆矩阵

〔代码〕
```python
A_inv = np.linalg.inv(A)
A_inv
```

## 计算坐标

〔代码〕
```python
A_inv @ a
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_06_03_02.ipynb

Chapter 06

# 绘制规范正交基网格
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心任务是**构造并可视化二维欧几里得空间中一组经过旋转变换后的规范正交基向量和相应的格点结构**，展示一个由单位圆、基底向量及其张成的网格组成的几何图像。下面我们从数学角度逐步详细解释整个流程。

---

首先，定义旋转角 $\theta = \frac{\pi}{3}$，也就是 $60^\circ$。基于该角度构造了一个二维的**正交变换矩阵**（也是一个**旋转矩阵**）：

$$
A = \begin{bmatrix}
\cos\theta & -\sin\theta \\
\sin\theta & \cos\theta
\end{bmatrix}
$$

矩阵 $A$ 代表在二维平面上**绕原点逆时针旋转 $\theta$ 弧度的线性变换**。这种矩阵具有以下两个性质：

1. $A^\top A = I$，即 $A$ 是一个正交矩阵；
2. $\det(A) = 1$，说明它是一个**保距离、保面积**的旋转。

我们从矩阵 $A$ 中提取其两列向量：

- $a_1 = A[:, 0] = \begin{bmatrix} \cos\theta \\ \sin\theta \end{bmatrix}$
- $a_2 = A[:, 1] = \begin{bmatrix} -\sin\theta \\ \cos\theta \end{bmatrix}$

这两个向量构成了二维空间中一组新的**规范正交基（orthonormal basis）**。它们长度为 1，彼此正交，且由单位正交基 $\{\mathbf{e}_1, \mathbf{e}_2\}$ 通过线性变换 $A$ 得到。

---

接下来，代码生成了单位圆上 721 个点，对应角度在 $[0, 2\pi]$ 区间均匀分布：

- $x_1 = \cos\theta$
- $x_2 = \sin\theta$

这些点构成了单位圆上的参数化轨迹，可以用来直观展示欧氏空间中“长度为 1” 的所有向量构成的集合。

---

在图像中，我们绘制了以下元素：

1. **单位圆**：展示原始坐标系中所有模长为 1 的向量集合，形状为标准圆。
2. **基底向量 $\mathbf{a}_1$ 与 $\mathbf{a}_2$**：
   - 以原点为起点，向量方向分别为 $a_1$ 和 $a_2$；
   - 可视化的红色和绿色箭头表示旋转后的基向量。
3. **旋转后的网格结构**：
   - 任意点 $\mathbf{v}$ 可以写成线性组合：$\mathbf{v} = i a_1 + j a_2$，其中 $i, j \in \mathbb{Z}$；
   - 所以格点是 $\{i a_1 + j a_2\ |\ i,j\in\mathbb{Z}\}$ 的集合；
   - 为了绘制这个格子，代码枚举了 $i, j \in [-10, 10]$，并绘制两组平行直线：
     - 一组沿 $a_2$ 方向，起点随着 $a_1$ 的倍数平移；
     - 一组沿 $a_1$ 方向，起点随着 $a_2$ 的倍数平移。

从而构成了一个由新基底张成的二维晶格（lattice），形状与原始直角网格不同，具有旋转后的平行结构。

---

**最终图像**是一个非常直观的几何展示：

- 单位圆表明了“长度不变”的旋转特性；
- 两个新基底显示了旋转角度和正交性；
- 网格结构展示了由这组新基底张成的平面，凸显出旋转后的坐标系统结构。

这个图不仅是对线性代数中“变换基底”的可视化演示，也体现了正交矩阵保持向量长度与夹角的性质（即保持欧几里得结构不变）。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 定义规范正交基

〔代码〕
```python
theta = np.pi/3
A = np.array([[np.cos(theta), -np.sin(theta)],
              [np.sin(theta),  np.cos(theta)]])
```

## 提取基底向量

〔代码〕
```python
a1 = A[:, 0]  # 第一列向量
a2 = A[:, 1]  # 第二列向量
```

## 单位圆

〔代码〕
```python
theta_array = np.linspace(0, 2*np.pi, 721)
x1_array = np.cos(theta_array)
x2_array = np.sin(theta_array)
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots()

# 绘制单位圆
ax.plot(x1_array, x2_array, lw = 0.2, c = 'k', ls = '--')

# 绘制箭头
ax.quiver(0, 0, a1[0], a1[1], 
          angles='xy', scale_units='xy', 
          scale=1, color='r')
ax.quiver(0, 0, a2[0], a2[1], 
          angles='xy', scale_units='xy', 
          scale=1, color='#92D050')

# 绘制旋转网格，请思考有其他方法绘制网格
grid_range = np.arange(-10, 11)
for i in grid_range:
    start = i * a1 + grid_range[0] * a2
    end = i * a1 + grid_range[-1] * a2
    ax.plot([start[0], end[0]], [start[1], end[1]], color='k', lw=0.2)  # a2 方向线

for j in grid_range:
    start = grid_range[0] * a1 + j * a2
    end = grid_range[-1] * a1 + j * a2
    ax.plot([start[0], end[0]], [start[1], end[1]], color='k', lw=0.2)  # a1 方向线
    
# 装饰
ax.set_xlim(-4, 4)
ax.set_ylim(-4, 4)
ax.set_aspect('equal')
ax.axhline(0, color='k', linewidth=1)
ax.axvline(0, color='k', linewidth=1)
ax.grid(c = '0.88')
```

![绘图输出：`LA_06_03_02` 第 11 单元](assets/notebooks/MadeEasy/LA_06_03_02_c11_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_06_03_03.ipynb

Chapter 06

# 基底转换
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心任务是研究**向量在线性变换下的坐标变换**，并将其在两个不同基底中进行表示：一个是**标准正交基**，另一个是一个**非标准但正交的基底 $V$**。整个过程结合了**线性变换**、**基变换**与**向量坐标表示**等概念，下面我们从数学视角详细解读各步骤。

---

首先，定义了一个线性变换矩阵：

$$
A = \begin{bmatrix}
-1 & 0 \\
0 & -1
\end{bmatrix}
$$

这个矩阵是一个**中心对称变换（central inversion）**，它将任意二维向量 $\mathbf{v} \in \mathbb{R}^2$ 映射到其相反向量 $-\mathbf{v}$，也就是关于原点的对称。该变换具有如下性质：

- 是正交矩阵：$A^\top A = I$
- 行列式为正：$\det(A) = 1$
- 自伴算子：$A = A^\top$

接下来定义一个向量 $\mathbf{a}$，其在基底 $A$ 所对应的坐标为：

$$
\mathbf{x}_A = \begin{bmatrix} -3 \\ -4 \end{bmatrix}
$$

这里的“在 $A$ 中的坐标”其实指的是 $\mathbf{a}$ 在标准正交基下的坐标值，尚未变基。我们接下来用 $A \cdot \mathbf{x}_A$ 得到该向量在**标准正交基**下被 $A$ 作用后的结果：

$$
A \mathbf{x}_A = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} -3 \\ -4 \end{bmatrix} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}
$$

也就是说，$\mathbf{x}_A$ 表示的是原始向量 $\mathbf{a}$，而 $A \mathbf{x}_A$ 是它变换后的向量（即被 $A$ 作用之后的向量）。

---

接下来引入了一个新的正交基底 $V$，定义为：

$$
V = \begin{bmatrix}
\frac{3}{5} & -\frac{4}{5} \\
\frac{4}{5} & \frac{3}{5}
\end{bmatrix}
$$

这个矩阵满足 $V^\top V = I$，即它是一个**正交矩阵**，可以看作是将标准基 $\{\mathbf{e}_1, \mathbf{e}_2\}$ 旋转一定角度得到的一组新基底 $\{\mathbf{v}_1, \mathbf{v}_2\}$，并且这组基底保持正交与单位长度。

由于 $V$ 是正交矩阵，其逆矩阵 $V^{-1}$ 等于其转置矩阵：

$$
V^{-1} = V^\top = \begin{bmatrix}
\frac{3}{5} & \frac{4}{5} \\
-\frac{4}{5} & \frac{3}{5}
\end{bmatrix}
$$

---

最后，计算 $\mathbf{a}$ 在新的基底 $V$ 中的坐标。为了得到这个坐标，先应用线性变换 $A$，再将结果从标准基转换为 $V$ 基。变换过程如下：

1. 计算变换后向量：$\mathbf{a}' = A \cdot \mathbf{x}_A$
2. 将其投影到新基底 $V$ 中：$\mathbf{x}_V = V^{-1} \cdot \mathbf{a}'$

综上，计算过程为：

$$
\mathbf{x}_V = V^{-1} A \mathbf{x}_A
$$

代入具体数值进行计算：

$$
\mathbf{x}_V = \begin{bmatrix}
\frac{3}{5} & \frac{4}{5} \\
-\frac{4}{5} & \frac{3}{5}
\end{bmatrix}
\begin{bmatrix}
-1 & 0 \\
0 & -1
\end{bmatrix}
\begin{bmatrix}
-3 \\
-4
\end{bmatrix}
= \begin{bmatrix}
\frac{3}{5} & \frac{4}{5} \\
-\frac{4}{5} & \frac{3}{5}
\end{bmatrix}
\begin{bmatrix}
3 \\
4
\end{bmatrix}
= \begin{bmatrix}
\frac{25}{5} \\
0
\end{bmatrix}
= \begin{bmatrix}
5 \\
0
\end{bmatrix}
$$

这意味着，在新的基底 $V$ 中，向量 $\mathbf{a}$（在 $A$ 作用后）只包含第一个基向量方向的分量，完全落在 $\mathbf{v}_1$ 的方向上。

---

从几何意义上，这段代码演示了一个经典的线性代数操作流程：

1. 给定一个线性变换 $A$；
2. 给定一个向量 $\mathbf{a}$；
3. 在标准正交基下施加 $A$；
4. 切换到一个新的正交基底 $V$；
5. 计算向量在该新基底下的表示。

它把抽象的矩阵乘法具体化为“坐标变化 + 基变换”的组合，体现了线性代数中坐标、基底、线性变换之间的深刻联系。

## 初始化

〔代码〕
```python
import numpy as np
```

## 定义基底 A

〔代码〕
```python
A = np.array([[-1, 0],
             [0, -1]])
```

## 向量 a 在 A 中坐标

〔代码〕
```python
x_A = np.array([[-3],
                [-4]])
```

〔代码〕
```python
A @ x_A
# 在标准正交基坐标
```

## 定义基底 V

〔代码〕
```python
V = np.array([[3/5, -4/5],
              [4/5, 3/5]])
```

〔代码〕
```python
V_inv = np.linalg.inv(V)
V_inv
```

## 计算向量 a 在 V 中坐标

〔代码〕
```python
x_V = V_inv @ A @ x_A
x_V
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_07_01_01.ipynb

Chapter 07

# 鸡兔同笼-矩阵乘法
《线性代数》 | 鸢尾花书：数学不难

该代码使用线性代数的方法解决经典的“鸡兔同笼”问题。本质上，该问题可以被建模为一个 $2 \times 2$ 线性方程组，并通过矩阵求逆的方法进行求解。

---

### **1. 设定线性方程组**
设鸡的数量为 $x_1$，兔的数量为 $x_2$，我们得到如下两个方程：
$$
x_1 + x_2 = 35
$$
$$
2x_1 + 4x_2 = 94
$$
这个方程组可以用矩阵的形式表示为：
$$
A \mathbf{x} = \mathbf{b}
$$
其中：
$$
A = \begin{bmatrix} 1 & 1 \\ 2 & 4 \end{bmatrix}, \quad
\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}, \quad
\mathbf{b} = \begin{bmatrix} 35 \\ 94 \end{bmatrix}
$$
矩阵 $A$ 是系数矩阵，向量 $\mathbf{x}$ 是未知数，向量 $\mathbf{b}$ 是右侧的常数列向量。

---

### **2. 计算矩阵 $A$ 的逆**
解方程 $\mathbf{x} = A^{-1} \mathbf{b}$ 需要先计算矩阵 $A$ 的逆：
$$
A^{-1} = \frac{1}{\det(A)} \operatorname{adj}(A)
$$
行列式 $\det(A)$ 计算如下：
$$
\det(A) = 1 \cdot 4 - 1 \cdot 2 = 2
$$
伴随矩阵（余子式矩阵的转置）：
$$
\operatorname{adj}(A) = \begin{bmatrix} 4 & -1 \\ -2 & 1 \end{bmatrix}
$$
因此，矩阵 $A$ 的逆为：
$$
A^{-1} = \frac{1}{2} \begin{bmatrix} 4 & -1 \\ -2 & 1 \end{bmatrix}
= \begin{bmatrix} 2 & -0.5 \\ -1 & 0.5 \end{bmatrix}
$$

---

### **3. 验证逆矩阵**
代码通过计算 $A^{-1} A$ 和 $A A^{-1}$ 来验证矩阵 $A$ 的逆是否正确：
$$
A^{-1} A = \begin{bmatrix} 2 & -0.5 \\ -1 & 0.5 \end{bmatrix}
\begin{bmatrix} 1 & 1 \\ 2 & 4 \end{bmatrix} = 
\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$
$$
A A^{-1} = \begin{bmatrix} 1 & 1 \\ 2 & 4 \end{bmatrix}
\begin{bmatrix} 2 & -0.5 \\ -1 & 0.5 \end{bmatrix} = 
\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$
这表明 $A^{-1}$ 计算正确。

---

### **4. 计算最终解**
最终，使用 $A^{-1} b$ 计算未知数 $\mathbf{x}$：
$$
\mathbf{x} = A^{-1} \mathbf{b} = 
\begin{bmatrix} 2 & -0.5 \\ -1 & 0.5 \end{bmatrix}
\begin{bmatrix} 35 \\ 94 \end{bmatrix}
$$
进行矩阵乘法：
$$
x_1 = 2 \times 35 + (-0.5) \times 94 = 70 - 47 = 23
$$
$$
x_2 = -1 \times 35 + 0.5 \times 94 = -35 + 47 = 12
$$
因此，鸡的数量是 **23**，兔的数量是 **12**。

---

### **总结**
本代码基于矩阵运算求解 $2 \times 2$ 线性方程组，核心步骤如下：
1. 设定矩阵方程 $A \mathbf{x} = \mathbf{b}$。
2. 计算 $A$ 的逆矩阵 $A^{-1}$。
3. 验证 $A^{-1}$ 是否正确。
4. 计算 $A^{-1} b$ 得到未知数的值，即 **鸡 23 只，兔 12 只**。

这个方法是利用矩阵求逆来解线性方程组的一种常见方式，但在高维情况下，通常采用高斯消元法或 LU 分解等更高效的数值方法。

## 初始化

〔代码〕
```python
import numpy as np
```

## 鸡兔同笼系数矩阵

〔代码〕
```python
A = np.array([[1, 1], 
              [2, 4]])
# a_1, chicken 
# a_2, rabbit
```

## 常数列向量

〔代码〕
```python
b = np.array([[35],
              [94]])
```

## 矩阵A的逆

〔代码〕
```python
A_inv = np.linalg.inv(A)
A_inv
```

〔代码〕
```python
# 验证
A_inv @ A
```

〔代码〕
```python
A @ A_inv
```

## 求解

〔代码〕
```python
A_inv @ b
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_07_01_02.ipynb

Chapter 07

# 鸡兔同笼-用numpy.linalg.solve()求解
《线性代数》 | 鸢尾花书：数学不难

该代码利用线性代数的方法求解“鸡兔同笼”问题，这是一个典型的线性方程组求解问题。

---

## **数学建模**
设鸡的数量为 \( x_1 \)，兔的数量为 \( x_2 \)。根据问题描述，我们可以列出如下方程组：

$$
\begin{cases}
x_1 + x_2 = 35 \quad &\text{(总数量方程)} \\
2x_1 + 4x_2 = 94 \quad &\text{(总腿数方程)}
\end{cases}
$$

该方程组可用矩阵形式表示为：

$$
A \mathbf{x} = \mathbf{b}
$$

其中：
$$
A = \begin{bmatrix} 1 & 1 \\ 2 & 4 \end{bmatrix}, \quad
\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}, \quad
\mathbf{b} = \begin{bmatrix} 35 \\ 94 \end{bmatrix}
$$

目标是求解向量 \( \mathbf{x} \)，即：

$$
\mathbf{x} = A^{-1} \mathbf{b}
$$

---

## **代码解析**
1. **定义系数矩阵 $A$ 和常数向量 $b$**：
   - $A$ 表示系数矩阵，描述变量 $x_1, x_2$ 在方程中的系数。
   - $b$ 是常数列向量，表示等式右侧的数值。

2. **调用 `numpy.linalg.solve(A, b)`**：
   - `numpy.linalg.solve(A, b)` 通过高斯消元或 LU 分解的方式求解线性方程组 $A\mathbf{x} = \mathbf{b}$。
   - 该方法的计算过程等价于计算：
     $$
     \mathbf{x} = A^{-1} \mathbf{b}
     $$
     但 `numpy.linalg.solve` 采用更高效的数值方法，而非直接计算矩阵逆。

3. **得到解 $x$**：
   - 计算得到 $x = [x_1, x_2]^T$，即鸡的数量和兔的数量。

---

## **矩阵求解过程**
通过高斯消元法或 LU 分解，矩阵 $A$ 可分解为：

$$
A = L U
$$

其中：
- $L$ 是一个下三角矩阵。
- $U$ 是一个上三角矩阵。

然后利用前代回代的方法求解 \( A\mathbf{x} = \mathbf{b} \)，最终得到 \( \mathbf{x} \)。

如果直接计算逆矩阵：
$$
A^{-1} = \begin{bmatrix} 2 & -0.5 \\ -1 & 0.5 \end{bmatrix}
$$

那么：
$$
\mathbf{x} = A^{-1} \mathbf{b} = \begin{bmatrix} 2 & -0.5 \\ -1 & 0.5 \end{bmatrix} \begin{bmatrix} 35 \\ 94 \end{bmatrix}
$$

计算得到：
$$
\mathbf{x} = \begin{bmatrix} 23 \\ 12 \end{bmatrix}
$$

这表明鸡的数量为 23 只，兔的数量为 12 只，即：

$$
x_1 = 23, \quad x_2 = 12
$$

---

## **总结**
该代码使用 `numpy.linalg.solve(A, b)` 直接求解线性方程组，而不计算矩阵的逆。这样可以提高计算效率，并避免数值误差。最终，我们得到的解是：

$$
x_1 = 23, \quad x_2 = 12
$$

这意味着在鸡兔同笼问题中，共有 23 只鸡和 12 只兔子。

## 初始化

〔代码〕
```python
import numpy as np
```

## 鸡兔同笼系数矩阵

〔代码〕
```python
A = np.array([[1, 1], 
              [2, 4]])
# a_1, chicken 
# a_2, rabbit
```

## 常数列向量

〔代码〕
```python
b = np.array([[35],
              [94]])
```

## 用numpy.linalg.solve()

〔代码〕
```python
x = np.linalg.solve(A, b)
x
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_07_01_03.ipynb

Chapter 07

# 鸡兔同笼-用SymPy求解
《线性代数》 | 鸢尾花书：数学不难

该代码利用 **符号计算（Symbolic Computation）** 方法求解“鸡兔同笼”问题，这是一个 **线性方程组求解问题**，其中 **未知数 $x_1$ 和 $x_2$** 代表鸡和兔的数量。不同于数值计算，这里的 **符号计算** 允许我们得到**精确解析解**，避免浮点数误差。

---

## **数学建模**
设鸡的数量为 $x_1$，兔的数量为 $x_2$，问题可以转换为如下的线性方程组：

$$
\begin{cases}
x_1 + x_2 = 35 \quad &\text{(总数量方程)} \\
2x_1 + 4x_2 = 94 \quad &\text{(总腿数方程)}
\end{cases}
$$

将其写成矩阵形式：

$$
A \mathbf{x} = \mathbf{b}
$$

其中：
$$
A = \begin{bmatrix} 1 & 1 \\ 2 & 4 \end{bmatrix}, \quad
\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}, \quad
\mathbf{b} = \begin{bmatrix} 35 \\ 94 \end{bmatrix}
$$

目标是求解向量 $\mathbf{x}$，即：

$$
\mathbf{x} = A^{-1} \mathbf{b}
$$

---

## **代码解析**
### **1. 定义系数矩阵 $A$ 和常数向量 $b$**
代码使用 `sympy.Matrix` 定义 **符号矩阵** $A$ 和向量 $b$，不同于 `numpy` 的浮点运算，`sympy` 采用**符号表达式**存储数据，允许精确求解。

$$
A = \begin{bmatrix} 1 & 1 \\ 2 & 4 \end{bmatrix}, \quad
b = \begin{bmatrix} 35 \\ 94 \end{bmatrix}
$$

---

### **2. 使用 LU 分解求解**
代码调用 `A.LUsolve(b)`，它基于 **LU 分解（LU Decomposition）** 方法来解线性方程组。LU 分解的步骤如下：

#### **(1) 分解矩阵 $A$**
矩阵 $A$ 可以被分解为 **下三角矩阵** $L$ 和 **上三角矩阵** $U$，即：
$$
A = LU
$$

其中：
$$
L = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}, \quad
U = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}
$$

#### **(2) 先解 $L \mathbf{y} = b$**
引入中间变量 $\mathbf{y}$，我们先解：

$$
\begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}
\begin{bmatrix} y_1 \\ y_2 \end{bmatrix}
=
\begin{bmatrix} 35 \\ 94 \end{bmatrix}
$$

通过前代回代（Forward Substitution）得到：

$$
y_1 = 35, \quad y_2 = 94 - 2 \times 35 = 24
$$

#### **(3) 再解 $U \mathbf{x} = \mathbf{y}$**
$$
\begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
=
\begin{bmatrix} 35 \\ 24 \end{bmatrix}
$$

通过后代回代（Backward Substitution）得到：

$$
x_2 = \frac{24}{2} = 12
$$
$$
x_1 = 35 - x_2 = 23
$$

最终求得：
$$
x_1 = 23, \quad x_2 = 12
$$

---

## **结论**
该代码使用 `sympy` 进行符号计算，避免了浮点误差，并利用 **LU 分解** 逐步求解线性方程组。最终，我们得到了**解析解**：

$$
x_1 = 23, \quad x_2 = 12
$$

这表明在鸡兔同笼问题中，共有 **23 只鸡，12 只兔子**。

## 初始化

〔代码〕
```python
from sympy import Matrix
```

## 鸡兔同笼系数矩阵

〔代码〕
```python
A = Matrix([[1, 1], 
            [2, 4]])
A
```

## 常数列向量

〔代码〕
```python
b = Matrix([[35],
            [94]])
b
```

## 使用符号计算求解 Ax = b

〔代码〕
```python
# 使用符号计算求解 Ax = b
x = A.LUsolve(b)
x
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_07_01_04.ipynb

Chapter 07

# 可视化线性方程组
《线性代数》 | 鸢尾花书：数学不难

该代码的目的是**可视化**一个 **二维线性方程组** 的解集，即两条直线在平面上的交点。我们从数学角度分析代码的计算过程，并解释其核心思想。

---

## **数学建模**
代码涉及一个线性方程组的几何表示。一般而言，**线性方程组**可以表示为：
$$
A \mathbf{x} = \mathbf{b}
$$
其中：
$$
A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}, \quad
\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}, \quad
\mathbf{b} = \begin{bmatrix} b_1 \\ b_2 \end{bmatrix}
$$

展开后，即：
$$
\begin{cases}
a_{11} x_1 + a_{12} x_2 = b_1 \\
a_{21} x_1 + a_{22} x_2 = b_2
\end{cases}
$$

这表示两条直线在二维平面上的方程。代码的作用是 **绘制这两条直线**，并观察它们的交点。

---

## **代码解析**
### **1. 定义绘图范围**
代码使用 `np.linspace(-4, 4, 400)` 定义变量 $x_1$ 和 $x_2$ 的取值范围，即在 $[-4,4]$ 之间均匀取 400 个点。然后，`np.meshgrid(x1, x2)` 生成一个 **网格点矩阵** $(xx_1, xx_2)$，用于计算方程的值。

### **2. 计算两个方程的值**
代码使用：
$$
zz_1 = a_{11} x_1 + a_{12} x_2 - b_1
$$
$$
zz_2 = a_{21} x_1 + a_{22} x_2 - b_2
$$

来计算两个方程的等高值。等高值为 $0$ 的地方，即：
$$
a_{11} x_1 + a_{12} x_2 = b_1
$$
$$
a_{21} x_1 + a_{22} x_2 = b_2
$$
就是直线的方程。

### **3. 绘制等高线**
代码使用 `plt.contour()` 绘制等高线：
- **第一条直线（红色）：** $a_{11} x_1 + a_{12} x_2 = b_1$
- **第二条直线（蓝色）：** $a_{21} x_1 + a_{22} x_2 = b_2$

等高线 `levels=[0]` 表示绘制**值为 0 的等高线**，即原方程的解。

---

## **几何解释**
### **交点的计算**
若两条直线相交，即方程组有唯一解，则交点 $(x_1, x_2)$ 为：
$$
\mathbf{x} = A^{-1} \mathbf{b}
$$
其中：
$$
A^{-1} = \frac{1}{\det(A)} \begin{bmatrix} a_{22} & -a_{12} \\ -a_{21} & a_{11} \end{bmatrix}
$$
$$
\det(A) = a_{11} a_{22} - a_{12} a_{21}
$$

如果 $\det(A) \neq 0$，则交点唯一。如果 $\det(A) = 0$，则可能**无解或无穷多解**。

---

## **示例：具体数值计算**
在代码中，我们设定：
$$
A = \begin{bmatrix} 1 & -1 \\ 3 & 3 \end{bmatrix}, \quad
b = \begin{bmatrix} 2 \\ 0 \end{bmatrix}
$$

对应方程：
$$
\begin{cases}
x_1 - x_2 = 2 \\
3x_1 + 3x_2 = 0
\end{cases}
$$

计算行列式：
$$
\det(A) = (1)(3) - (-1)(3) = 3 + 3 = 6 \neq 0
$$

因此，该方程组有**唯一解**。使用矩阵求解：
$$
A^{-1} = \frac{1}{6} \begin{bmatrix} 3 & 1 \\ -3 & 1 \end{bmatrix}
$$

$$
\mathbf{x} = A^{-1} \mathbf{b} = \frac{1}{6} \begin{bmatrix} 3 & 1 \\ -3 & 1 \end{bmatrix} \begin{bmatrix} 2 \\ 0 \end{bmatrix}
$$

计算：
$$
x_1 = \frac{3 \times 2 + 1 \times 0}{6} = \frac{6}{6} = 1
$$
$$
x_2 = \frac{-3 \times 2 + 1 \times 0}{6} = \frac{-6}{6} = -1
$$

即交点为：
$$
(x_1, x_2) = (1, -1)
$$

---

## **可视化分析**
1. **代码绘制了两条直线的等高线（红色和蓝色）。**
2. **直线的交点即为方程组的解**，在图上可以清晰地看到。
3. 如果两条直线**平行（无交点）或重合（无穷多交点）**，代码仍能正确绘制相应情况。

---

## **总结**
该代码的核心目标是 **可视化一个线性方程组的几何解**，通过绘制方程的 **等高线** 来显示解集的结构：
- **唯一解**：两条直线相交，交点即为解。
- **无解**：两条直线平行，没有交点。
- **无穷多解**：两条直线重合，存在无穷多个解。

本质上，该代码利用 **数值网格计算和等高线绘制** 方法，把抽象的代数问题转化为 **直观的几何图像**，帮助理解线性方程组的解。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 自定义函数求交点

〔代码〕
```python
def intersect(a_11, a_12, b_1, a_21, a_22, b_2):
    # 系数矩阵
    A = np.array([[a_11, a_12], 
                  [a_21, a_22]])  
    
    # 常数列向量
    b = np.array([b_1, b_2])  
    
    # 判断方程组是否有唯一解
    if np.linalg.det(A) != 0:
        x_intersection = np.linalg.solve(A, b)  # 计算交点
        x1_intersect, x2_intersect = x_intersection[0], x_intersection[1]
    else:
        x1_intersect, x2_intersect = None, None  # 线性无关情况

    return x1_intersect, x2_intersect
```

## 自定义可视化函数

〔代码〕
```python
def visualize(a_11, a_12, b_1, a_21, a_22, b_2):
    # 定义绘图范围
    x1 = np.linspace(-4, 4, 400)  # x1 取值范围
    x2 = np.linspace(-4, 4, 400)  # x2 取值范围
    xx1, xx2 = np.meshgrid(x1, x2)  # 生成网格点
    
    # 计算两个方程的值
    zz1 = a_11 * xx1 + a_12 * xx2 - b_1  # 第一条直线等高线值
    zz2 = a_21 * xx1 + a_22 * xx2 - b_2  # 第二条直线等高线值
    
    # 绘制等高线
    plt.figure(figsize=(5, 5))
    
    # 红色等高线
    plt.contour(xx1, xx2, zz1, levels=[0], colors='red', 
                linewidths=2, linestyles='solid')  

    # 蓝色等高线
    plt.contour(xx1, xx2, zz2, levels=[0], colors='blue', 
                linewidths=2, linestyles='solid')  

    # 计算交点
    x1_intersect, x2_intersect = intersect(a_11, a_12, b_1, a_21, a_22, b_2)
    
    # 绘制交点
    if x1_intersect is not None and x2_intersect is not None:
        plt.scatter(x1_intersect, x2_intersect, color='black', 
                    marker='o', s=100, label='Intersection')  # 绘制交点
    
    # 图像装饰
    plt.xlabel('$x_1$', fontsize=12)
    plt.ylabel('$x_2$', fontsize=12)
    plt.grid(True, linestyle='--', color = '0.8')
    plt.axhline(0, color='black', linewidth=1)
    plt.axvline(0, color='black', linewidth=1)
    plt.gca().set_aspect('equal', adjustable='box')
```

## 定义参数

〔代码〕
```python
a_11, a_12, b_1 = 1, -1, 2  # 第一条直线的参数
a_21, a_22, b_2 = 3, 3, 0   # 第二条直线的参数
```

## 可视化

〔代码〕
```python
visualize(a_11, a_12, b_1, a_21, a_22, b_2)
```

![绘图输出：`LA_07_01_04` 第 11 单元](assets/notebooks/MadeEasy/LA_07_01_04_c11_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_07_03_01.ipynb

Chapter 07

# 初等行变换求解线性方程组
《线性代数》 | 鸢尾花书：数学不难

该代码实现了高斯消元法（Gaussian Elimination）来求解线性方程组 $Ax = b$，其中 $A$ 是系数矩阵，$b$ 是右端项向量，$x$ 是待求解向量。高斯消元的核心思想是通过行变换将增广矩阵化为上三角矩阵，然后通过回代（Back Substitution）求解未知数。下面从数学角度详细描述代码执行的数学过程。

---

### **1. 形成增广矩阵**
首先，将线性方程组 $Ax = b$ 组装成增广矩阵：
$$
[A | b] =
\begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1n} & | b_1 \\
a_{21} & a_{22} & \cdots & a_{2n} & | b_2 \\
\vdots & \vdots & \ddots & \vdots & | \vdots \\
a_{n1} & a_{n2} & \cdots & a_{nn} & | b_n
\end{bmatrix}
$$
其中，$A$ 是 $n \times n$ 的系数矩阵，$b$ 是 $n \times 1$ 的列向量。代码通过 `np.hstack([A, b.reshape(-1, 1)])` 来构造这个增广矩阵。

---

### **2. 高斯消元**
高斯消元的目标是通过一系列初等行变换，将增广矩阵转换为上三角矩阵：
$$
\begin{bmatrix}
1 & * & * & \cdots & * & | * \\
0 & 1 & * & \cdots & * & | * \\
0 & 0 & 1 & \cdots & * & | * \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & 0 & \cdots & 1 & | *
\end{bmatrix}
$$
在此过程中，主要涉及以下步骤：

#### **(a) 选取主元并交换行**
在第 $i$ 步时，代码使用 `np.argmax(np.abs(Ab[i:, i])) + i` 选择当前列中绝对值最大的元素作为主元，并交换当前行 $i$ 和主元所在行 `max_row`：
$$
\text{若 } |a_{pi}| = \max\{|a_{ji}|, j \geq i\}, \text{则交换 } i \text{ 行和 } p \text{ 行}
$$
这一操作可以减少数值误差，提高计算稳定性。

#### **(b) 归一化主元**
将当前主元归一化为 1，即对当前行的所有元素进行除法运算：
$$
\frac{A[i, j]}{A[i, i]}, \quad \forall j \geq i
$$
代码执行：
```python
Ab[i] = Ab[i] / Ab[i, i]
```

#### **(c) 消去主元下方元素**
对所有 $j > i$ 的行执行消元：
$$
\text{令 } m_{ji} = \frac{A[j,i]}{A[i,i]}, \quad A[j, k] = A[j, k] - m_{ji} A[i, k] \quad \forall k \geq i
$$
等价于用第 $i$ 行的倍数消去第 $i$ 列下方的元素：
```python
Ab[j] = Ab[j] - Ab[j, i] * Ab[i]
```
最终，增广矩阵被化为上三角矩阵：
$$
\begin{bmatrix}
1 & a_{12}' & a_{13}' & \cdots & a_{1n}' & | b_1' \\
0 & 1 & a_{23}' & \cdots & a_{2n}' & | b_2' \\
0 & 0 & 1 & \cdots & a_{3n}' & | b_3' \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & 0 & \cdots & 1 & | b_n'
\end{bmatrix}
$$

---

### **3. 回代求解**
已得到上三角矩阵，接下来使用回代法计算 $x$：
对于最后一行：
$$
x_n = b_n'
$$
对前面的行，逐步计算：
$$
x_i = b_i' - \sum_{j=i+1}^{n} a_{ij}' x_j, \quad \forall i = n-1, n-2, \dots, 1
$$
代码执行：
```python
x[i] = Ab[i, -1] - np.dot(Ab[i, i+1:n], x[i+1:n])
```
最终得到解向量：
$$
x = \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}
$$

---

### **4. 示例计算**
设：
$$
A = \begin{bmatrix} 1 & 3 & 6 \\ 2 & 7 & 14 \\ 0 & 2 & 5 \end{bmatrix}, \quad
b = \begin{bmatrix} 25 \\ 58 \\ 19 \end{bmatrix}
$$
执行高斯消元后得到：
$$
\begin{bmatrix} 1 & 3.5 & 7 & | 29 \\ 0 & 1 & 2.5 & | 9.5 \\ 0 & 0 & 1 & | 3 \end{bmatrix}
$$
回代计算：
$$
x_3 = 3, \quad x_2 = 9.5 - 2.5 \times 3 = 2, \quad x_1 = 29 - 3.5 \times 2 - 7 \times 3 = 1
$$
最终解为：
$$
x = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}
$$

---

### **5. 结论**
代码实现了高斯消元法，先通过选取主元、行交换、归一化和消元操作，将增广矩阵转化为上三角形式，再使用回代求解线性方程组。该方法适用于求解具有唯一解的方程组，且数值稳定性较好。

## 初始化

〔代码〕
```python
import numpy as np
```

## 自定义函数

〔代码〕
```python
def gauss_elimination(A, b):
    # 确保使用浮点数计算
    A = A.astype(float)  
    b = b.astype(float)
    n = len(b)

    # 构造增广矩阵 [A|b]
    Ab = np.hstack([A, b.reshape(-1, 1)])

    # 原始矩阵A > 上三角
    for i in range(n):
        # 1) 行交换，选择绝对值最大为主元
        # 主元：主对角线元素
        max_row = np.argmax(np.abs(Ab[i:, i])) + i
        Ab[[i, max_row]] = Ab[[max_row, i]]  
        # 交换行, 行 i <> 行 max_row

        # 2) 行数乘，归一化主元，主元变为 1
        Ab[i] = Ab[i] / Ab[i, i]

        # 3) 行倍加，消元，使主元下面所有行的 i列变为 0
        for j in range(i+1, n):
            # Ab[j] -= Ab[j, i] * Ab[i]
            Ab[j] = Ab[j] - Ab[j, i] * Ab[i]

    # 回代求解，上三角矩阵 > 单位矩阵
    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        x[i] = Ab[i, -1] - np.dot(Ab[i, i+1:n], x[i+1:n])

    return x
```

## 定义矩阵 A 和向量 b

〔代码〕
```python
A = np.array([[1, 3, 6], 
              [2, 7, 14],
              [0, 2, 5]])
b = np.array([25, 58, 19])
```

## 求解 Ax = b

〔代码〕
```python
x = gauss_elimination(A, b)
x
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_07_03_02.ipynb

Chapter 07

# 初等行变换求逆矩阵
《线性代数》 | 鸢尾花书：数学不难

该代码实现了 **利用初等行变换计算方阵的逆矩阵**，其核心思想基于**高斯-约当消元法** (Gauss-Jordan elimination)。我们希望找到一个矩阵 $A$ 的逆矩阵 $A^{-1}$，即满足：
$$
A A^{-1} = I
$$
其中 $I$ 是单位矩阵。

---

### **步骤 1：检查矩阵是否可逆**
首先，我们确保 $A$ 是一个方阵，即 $A$ 的行数 $n$ 和列数 $m$ 相等：
$$
A \in \mathbb{R}^{n \times n}
$$
如果 $A$ 不是方阵，则它没有逆矩阵，直接返回错误。

然后，我们计算 $A$ 的行列式：
$$
\det(A)
$$
如果 $\det(A) = 0$，那么 $A$ 是**奇异矩阵 (singular matrix)**，即 $A$ 不可逆。因此，如果 $\det(A) = 0$，则返回错误。

---

### **步骤 2：构造增广矩阵**
为了计算 $A^{-1}$，我们构造一个增广矩阵，将单位矩阵 $I$ 附加到 $A$ 的右侧：
$$
[A | I] = \begin{bmatrix} A & I \end{bmatrix} \in \mathbb{R}^{n \times 2n}
$$
例如，对于一个 $3 \times 3$ 矩阵：
$$
\left[ \begin{array}{ccc|ccc}
1 & 3 & 6 & 1 & 0 & 0 \\
2 & 7 & 14 & 0 & 1 & 0 \\
0 & 2 & 5 & 0 & 0 & 1
\end{array} \right]
$$
目标是通过行变换把左侧的 $A$ 变为单位矩阵 $I$，这样右侧部分就变成了 $A^{-1}$。

---

### **步骤 3：高斯-约当消元法**
高斯-约当消元法的目标是**逐步将矩阵转换为单位矩阵**，其核心包括三个操作：

1. **选取主元并交换行**：
   - 在当前列中，选择**绝对值最大**的元素作为主元，并交换该行与当前行。
   - 这一操作保证主元尽可能远离零，以避免数值计算中的不稳定性。

2. **归一化主元**：
   - 通过行数乘法，将主元归一化为 1：
   $$
   A_{ii} \leftarrow \frac{A_{ii}}{A_{ii}}
   $$
   - 这意味着当前行的所有元素都会除以主元。

3. **消去其他行的该列元素**：
   - 对于矩阵中的每一行 $j \neq i$，进行消元：
   $$
   A_{j} \leftarrow A_{j} - A_{ji} \cdot A_i
   $$
   - 这个操作确保主元列中除了主元外的其他元素都变成 $0$。

经过这三个步骤，最终 $A$ 的位置变成单位矩阵 $I$，而单位矩阵 $I$ 的位置变成 $A^{-1}$。

---

### **步骤 4：提取逆矩阵**
在增广矩阵 $[I | A^{-1}]$ 形成后，我们从右侧提取逆矩阵：
$$
A^{-1} = A_I[:, n:]
$$
这样就得到了 $A$ 的逆矩阵。

---

### **总结**
- **时间复杂度**：该算法的时间复杂度为 $O(n^3)$，与高斯消元法相同。
- **数值稳定性**：通过选取主元的策略减少数值不稳定性（如除零问题）。
- **适用性**：仅适用于**可逆方阵**，如果 $A$ 是奇异矩阵，则无法求逆。

最终，该代码实现了一种**基于行变换的矩阵求逆方法**，能够将任意可逆方阵转换为其逆矩阵。

## 初始化

〔代码〕
```python
import numpy as np
```

## 自定义函数

〔代码〕
```python
def inverse_matrix(A):

    # 确保 A 是 NumPy 数组并转换为浮点数类型
    A = np.array(A, dtype=float)
    
    # 获取矩阵的行数和列数
    n, m = A.shape

    # 判断是否为方阵
    if n != m:
        print("错误：矩阵不是方阵，无法求逆。")
        return None

    # 计算行列式，判断是否可逆
    if np.linalg.det(A) == 0:
        print("错误：矩阵的行列式为 0，无法求逆。")
        return None

    # 创建单位矩阵 I
    I = np.eye(n)

    # 构造增广矩阵 [A | I]
    A_I = np.hstack((A, I))

    # 进行高斯-约当消元法
    for i in range(n):
        # 1) 选取主元（最大值交换行）
        max_row = np.argmax(np.abs(A_I[i:, i])) + i
        A_I[[i, max_row]] = A_I[[max_row, i]]

        # 2) 归一化主元（主对角线元素变为 1）
        A_I[i] = A_I[i] / A_I[i, i]

        # 3) 消元（使主元列的其他元素变为 0）
        for j in range(n):
            if i != j:
                A_I[j] -= A_I[j, i] * A_I[i]

    # 提取逆矩阵
    A_inv = A_I[:, n:]

    return A_inv
```

## 定义矩阵 A

〔代码〕
```python
A = np.array([[1, 3, 6], 
              [2, 7, 14],
              [0, 2, 5]])
```

## 计算逆矩阵

〔代码〕
```python
A_inv = inverse_matrix(A)
A_inv
```

## 回顾求解线性方程组

〔代码〕
```python
b = np.array([[25], 
              [58], 
              [19]])
```

〔代码〕
```python
A_inv @ b
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_08_01_01.ipynb

Chapter 08

# 线性变换
《线性代数》 | 鸢尾花书：数学不难

这段代码的核心目的是**可视化一个二维线性变换** $A \in \mathbb{R}^{2 \times 2}$ 对不同几何对象的作用：包括单位正方形、单位圆、标准基向量、以及整个二维网格的变形，从而帮助理解线性变换如何“拉伸”、“旋转”、“剪切”等操作作用在空间上。

---

我们从数学角度详细解析各部分含义：

---

### 一、输入矩阵 $A$

```python
A = np.array([[1, 2],
              [2, 1]])
```

设定一个线性变换矩阵 $A$，其形式为：

$$
A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}
$$

它定义了一个从 $\mathbb{R}^2$ 到 $\mathbb{R}^2$ 的线性映射：$T(\mathbf{x}) = A\mathbf{x}$，其中 $\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$。

---

### 二、变换整个二维网格

函数 `grid(A)` 用来将一张二维网格变换到新坐标系下：

$$
\text{令 } \mathbf{X}_{\text{grid}} = \{ (x_1, x_2) \mid x_1, x_2 \in [-10, 10] \cap \mathbb{Z} \}
$$

原始网格是所有整数点组成的二维笛卡尔坐标格，经过线性变换后，每一个点都会被变换为：

$$
\mathbf{x}' = A \mathbf{x}
$$

并组成新的图像坐标。变换形式是：

$$
\begin{bmatrix}
x_1' \\
x_2'
\end{bmatrix}
=
\begin{bmatrix}
1 & 2 \\
2 & 1
\end{bmatrix}
\begin{bmatrix}
x_1 \\
x_2
\end{bmatrix}
$$

---

### 三、变换单位圆

函数 `circle(A)` 创建单位圆上 $[0, 2\pi]$ 范围内的 $721$ 个点：

$$
\mathbf{x}(\theta) = \begin{bmatrix} \cos \theta \\ \sin \theta \end{bmatrix}, \quad \theta \in [0, 2\pi]
$$

单位圆的所有点满足 $\|\mathbf{x}\|_2 = 1$，即 $x_1^2 + x_2^2 = 1$。

经过线性变换后：

$$
\mathbf{x}'(\theta) = A \mathbf{x}(\theta)
$$

变换后不再是圆，而是一个椭圆，体现了线性变换对方向的非均匀伸缩。

---

### 四、变换单位正方形

函数 `unit_sqaure(A)` 变换单位正方形四个顶点：

$$
\mathbf{x}_i \in \left\{ (0,0), (1,0), (1,1), (0,1) \right\}
$$

变换后成为一个四边形：

$$
\mathbf{x}_i' = A \mathbf{x}_i
$$

从视觉上体现线性变换对形状的“剪切”和“伸缩”。

---

### 五、变换标准基向量与对角向量

函数 `vectors(A)` 考察变换前的以下向量：

- $\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$
- $\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$
- $\mathbf{e}_1 + \mathbf{e}_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$

它们分别经过 $A$ 的作用后变为：

- $A\mathbf{e}_1$
- $A\mathbf{e}_2$
- $A(\mathbf{e}_1 + \mathbf{e}_2)$

这三条向量表示了线性变换在**基向量方向**和**对角方向**的“投影”效果。

---

### 六、可视化：`visualize(A)`

最终绘图过程展示了所有这些被 $A$ 作用后的对象：

1. **网格线的扭曲**，显示空间结构如何变形；
2. **单位圆变为椭圆**，显示变换对不同方向的缩放比；
3. **单位正方形变形为平行四边形**；
4. **坐标轴方向的变换向量**（红为 $A\mathbf{e}_1$，绿为 $A\mathbf{e}_2$，黑为 $A(\mathbf{e}_1 + \mathbf{e}_2)$）；
5. **以原点为中心的坐标系、背景网格、图像坐标轴等辅助结构**，保持图像整洁。

这些对象的线性变换在几何上提供了关于 $A$ 的非常直观的理解，例如是否具有旋转、剪切、拉伸，以及是否可逆（如果变换后没有退化为低维）。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 自定义函数，网格数据

〔代码〕
```python
def grid(A):

    x1_grids = np.arange(-10,10+1)  # 横轴网格点
    x2_grids = np.arange(-10,10+1)  # 纵轴网格点
    xx1, xx2 = np.meshgrid(x1_grids, x2_grids)  # 生成网格
    X_grid = np.stack([xx1, xx2], axis=2)  # 将网格堆叠为3维数组
    A_X_grid = X_grid @ A.T # A线性变换

    return A_X_grid
```

## 自定义函数，单位圆数据

〔代码〕
```python
def circle(A):

    theta_array = np.linspace(0,2*np.pi,721)
    # 极坐标到直角坐标
    x1_array = np.cos(theta_array)
    x2_array = np.sin(theta_array)
    unit_circle = np.column_stack([x1_array,x2_array])

    A_unit_circle = unit_circle @ A.T # A线性变换

    return A_unit_circle
```

## 自定义函数，单位正方形数据

〔代码〕
```python
def unit_square(A):
    unit_square = np.array([[0, 0],
                            [1, 0],
                            [1, 1],
                            [0, 1]])

    A_unit_square = unit_square @ A.T # A线性变换
    return A_unit_square
```

## 自定义函数，三个列向量

〔代码〕
```python
def vectors(A):
    e1 = np.array([[1],
                   [0]])
    Ae1 = A@e1 # A线性变换

    e2 = np.array([[0],
                   [1]])
    Ae2 = A@e2 # A线性变换

    all_1 = e1 + e2
    A_all_1 = A@all_1 # A线性变换

    return Ae1, Ae2, A_all_1
```

## 定义可视化函数

〔代码〕
```python
def visualize(A):
    fig, ax = plt.subplots()  

    # 调用自定义函数创建数据
    A_X_grid = grid(A)
    A_unit_square = unit_square(A)
    A_unit_circle = circle(A)
    Ae1,Ae2,A_all_1 = vectors(A)

    # 绘制变换后的网格
    for i in range(A_X_grid.shape[0]):
        plt.plot(A_X_grid[i, :, 0], 
                 A_X_grid[i, :, 1], 
                 'k-', linewidth=0.5)  # 绘制网格行
    for j in range(A_X_grid.shape[1]):
        plt.plot(A_X_grid[:, j, 0], 
                 A_X_grid[:, j, 1], 
                 'k-', linewidth=0.5)  # 绘制网格列
    
    # 绘制变换后的列向量
    plt.quiver(0, 0, Ae1[0], Ae1[1], 
               angles='xy', scale_units='xy', 
               scale=1, color=[1, 0, 0], zorder = 1e5)
    plt.quiver(0, 0, Ae2[0], Ae2[1], 
               angles='xy', scale_units='xy', 
               scale=1, color=[0, 1, 0], zorder = 1e5)
    plt.quiver(0, 0, A_all_1[0], A_all_1[1], 
               angles='xy', scale_units='xy', 
               scale=1, color=[0, 0, 0], zorder = 1e5)

    # 绘制变换后单位圆
    plt.plot(A_unit_circle[:,0],A_unit_circle[:,1], c = 'k', ls = '--')

    # 绘制变换后单位正方形
    plt.fill(A_unit_square[:,0],A_unit_square[:,1], c = '#FFFFCC', ls = '--', zorder = 1)

    # 装饰
    plt.axvline(x=0, color='k', zorder=0)
    plt.axhline(y=0, color='k', zorder=0)
    ax.tick_params(axis='both', which='both', length=0, labelbottom=False, labelleft=False)
    ax.set_aspect(1)
    lim = 3; ax.set_xlim([-lim, lim]); ax.set_ylim([-lim, lim])
    plt.xticks(np.arange(-lim, lim)); plt.yticks(np.arange(-lim, lim))
    ax.grid(linestyle='--', linewidth=0.15, color=[0.8, 0.8, 0.8])  # 添加网格
```

## 可视化

〔代码〕
```python
A = np.array([[1, 2],
              [2, 1]])
visualize(A)
```

![绘图输出：`LA_08_01_01` 第 15 单元](assets/notebooks/MadeEasy/LA_08_01_01_c15_0.png)

## 文件：LA_08_02_01.ipynb

Chapter 08

# 平面缩放
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度展示了线性变换如何作用于单位正方形以及标准基向量 $\mathbf{e}_1 = \begin{bmatrix}1 \\ 0\end{bmatrix}$ 与 $\mathbf{e}_2 = \begin{bmatrix}0 \\ 1\end{bmatrix}$，并以图形方式呈现其变换后的结果。

---

### 线性变换矩阵

我们设定了一个二维线性变换矩阵 $A$，定义如下：
$$
A = \begin{bmatrix}
2 & 0 \\
0 & 2
\end{bmatrix}
$$
该矩阵是一个**各向同性缩放矩阵（isotropic scaling matrix）**，它会将所有向量的长度放大为原来的两倍，且保持方向不变。

---

### 单位正方形的顶点与其变换

接下来定义单位正方形的五个顶点，依次是左下角、右下角、右上角、左上角，并最后闭合回左下角。这些点构成一个边长为 1 的正方形，其矩阵表示为：
$$
\text{square} =
\begin{bmatrix}
0 & 0 \\
1 & 0 \\
1 & 1 \\
0 & 1 \\
0 & 0
\end{bmatrix}
$$

由于我们需要对这些二维坐标进行线性变换，因此通过右乘 $A^\top$ 实现：
$$
\text{transformed\_square} = \text{square} \cdot A^\top
$$
这是因为 NumPy 默认每一行是一个二维向量（即点），所以右乘转置矩阵 $A^\top$ 等价于标准左乘$A$：
$$
\text{square}[i] \mapsto A \cdot \text{square}[i]^\top
$$

在当前例子中，由于 $A$ 是对称矩阵，有 $A^\top = A$，故此转置不会改变运算结果。

变换的几何含义是：单位正方形被整体缩放，新的顶点变为原来的两倍距离，即每个点 $\mathbf{p}$ 被映射为 $A \cdot \mathbf{p}$。

---

### 单位向量的变换

单位向量定义为：
$$
\mathbf{e}_1 = \begin{bmatrix}1 \\ 0\end{bmatrix}, \quad \mathbf{e}_2 = \begin{bmatrix}0 \\ 1\end{bmatrix}
$$
它们分别表示二维坐标轴的 x 和 y 方向。在变换 $A$ 下，它们分别变为：
$$
A \cdot \mathbf{e}_1 = \begin{bmatrix}2 \\ 0\end{bmatrix}, \quad
A \cdot \mathbf{e}_2 = \begin{bmatrix}0 \\ 2\end{bmatrix}
$$
这意味着原本单位长度的基向量被放大为长度为 2，方向不变。

---

### 图像可视化与解释

绘图部分使用 `matplotlib` 来展示变换前后的形状：

- 使用虚线 `k--` 绘制原始单位正方形。
- 使用实线 `k-` 和 `fill()` 填充变换后的正方形，表现其新形状。
- 使用 `quiver()` 绘制变换后的 $\mathbf{e}_1$ 和 $\mathbf{e}_2$，颜色分别为绿色和黑色，起点均为原点 $(0,0)$。
- 添加 x 轴与 y 轴参考线，保持图形长宽比例一致，设定坐标范围和网格，增强图像清晰度。

---

### 总结

该程序通过如下数学过程展示线性变换的几何效果：

- $$\mathbf{v} \mapsto A \cdot \mathbf{v}$$，对单位正方形顶点和单位向量进行仿射变换；
- 当 $A$ 是一个缩放矩阵时，图形大小按比例放大或缩小；
- 变换保持图形形状为平行四边形（对于一般线性变换），或矩形（对于对角矩阵），并改变大小、方向或角度。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 线性变换矩阵

〔代码〕
```python
A = np.array([[2, 0],
              [0, 1/2]])
```

## 单位正方形顶点数据

〔代码〕
```python
square_data = np.array([[0, 0],
                        [1, 0],
                        [1, 1],
                        [0, 1],
                        [0, 0]])
```

## 定义单位向量 e1 和 e2

〔代码〕
```python
e1 = np.array([[1], 
               [0]]) 

e2 = np.array([[0], 
               [1]])
```

## 线性变换

〔代码〕
```python
transformed_square = square_data @ A.T 
transformed_e1 = A @ e1
transformed_e2 = A @ e2
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots(figsize=(6, 6))

ax.plot(square_data[:,0], square_data[:,1], c = 'k', lw = '0.5',
        marker = 'o', markerfacecolor = '#0066FF', ls = '--')
ax.plot(transformed_square[:,0], transformed_square[:,1], c = 'k', lw = '0.5',
        marker = 'o', markerfacecolor = '#0066FF', ls = '-')
ax.fill(transformed_square[:,0], transformed_square[:,1], color='lightblue')

ax.set_aspect('equal')
ax.axhline(y = 0, c = 'k')
ax.axvline(x = 0, c = 'k')
ax.set_xlim(-3, 3)
ax.set_ylim(-3, 3)
ax.grid(True, c = '0.8')
plt.savefig('1.svg')
```

![绘图输出：`LA_08_02_01` 第 13 单元](assets/notebooks/MadeEasy/LA_08_02_01_c13_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_08_03_01.ipynb

Chapter 08

# 三维绕轴旋转
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度展示了**三维旋转变换**对单位立方体的几何影响，使用了经典的三维旋转矩阵，分别绕$x_1$轴、$x_2$轴、$x_3$轴旋转一个固定角度 $\theta = \frac{\pi}{6}$（即30度）。核心思想是：**将立方体的所有顶点作为三维向量，通过矩阵乘法实现旋转**。我们用三维线性代数中的旋转矩阵将单位立方体的点集 $\mathbf{p}$ 映射为新坐标系下的点集 $\mathbf{p'}$，即：

$$
\mathbf{p'} = R \cdot \mathbf{p}
$$

这里 $R$ 是旋转矩阵，$\mathbf{p}$ 是一个 $8 \times 3$ 的矩阵，每一行是立方体的一个顶点。



首先，使用 `numpy` 和 `matplotlib` 进行初始化，其中 `cube` 定义了单位立方体的8个顶点，坐标为 $[0, 0, 0]$ 到 $[1, 1, 1]$，排列顺序遵循标准三维空间立方体的角点布局。



然后，对立方体依次施加三种不同的旋转。每一次旋转都定义了一个旋转矩阵 $R$，该矩阵是一个 $3 \times 3$ 的标准**正交矩阵**，用来表达绕某个轴的刚性变换。具体形式如下：

- 绕 $x_1$（x 轴）旋转 $\theta$，使用的旋转矩阵是：

$$
R_{x_1} = \begin{bmatrix}
1 & 0 & 0 \\
0 & \cos\theta & -\sin\theta \\
0 & \sin\theta & \cos\theta
\end{bmatrix}
$$

这个矩阵作用在每个顶点上时，只会改变其 $x_2$ 和 $x_3$ 坐标，而 $x_1$ 分量保持不变。直观上，整个立方体绕水平轴进行旋转。


- 绕 $x_2$（y 轴）旋转 $\theta$，使用矩阵：

$$
R_{x_2} = \begin{bmatrix}
\cos\theta & 0 & \sin\theta \\
0 & 1 & 0 \\
-\sin\theta & 0 & \cos\theta
\end{bmatrix}
$$

这会保留 $x_2$ 分量，旋转 $x_1$ 与 $x_3$ 方向。立方体绕竖直方向横向旋转，表现为从正面斜向转动。



- 绕 $x_3$（z 轴）旋转 $\theta$，使用矩阵：

$$
R_{x_3} = \begin{bmatrix}
\cos\theta & -\sin\theta & 0 \\
\sin\theta & \cos\theta & 0 \\
0 & 0 & 1
\end{bmatrix}
$$

这是二维旋转矩阵在三维空间中的扩展，保留 $x_3$ 分量，只旋转平面 $x_1$ 和 $x_2$ 方向，立方体在视图中绕自身垂直轴转动。



每个旋转过程都将原始立方体点集与旋转矩阵 $R^\top$ 进行矩阵乘法，即：

$$
\mathbf{P}_{\text{rotated}} = \mathbf{P}_{\text{original}} \cdot R^\top
$$

这里用 `.T` 是因为原始点按“每一行一个点”组织，为了与列向量形式的线性代数一致，需使用转置。



函数 `plot_cube` 统一用于可视化旋转前后的立方体。它绘制了两个立方体的框线：变换前为灰色虚线，变换后为黑色实线；每个顶点也被用彩色圆点标出。边的连接方式由 `edges` 列表定义，确保12条边按逻辑连接8个顶点。



坐标轴被设置为正交投影 (`ortho`)，防止透视造成的视觉扭曲；三轴范围固定在 $[-2, 2]$，统一视角角度方便对比变换效果。



总结来看，这段代码以三维立方体为例，从数值和图形两方面生动演示了**绕三轴旋转的几何效果**，帮助理解三维旋转矩阵的结构与作用，是线性代数与图形学融合的经典案例。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 可视化函数

〔代码〕
```python
def plot_cube(ax, original_cube, transformed_cube):
    colors = original_cube

    # 定义每个卦限的框线顶点对
    edges = [[0, 1], [1, 2], [2, 3], [3, 0], 
             [0, 4], [1, 5], [2, 6], [3, 7],
             [4, 5], [5, 6], [6, 7], [7, 4]]
    
    # 绘制原始立方体框线
    for edge in edges:
        ax.plot(*zip(*original_cube[edge]), color="gray", linestyle="dotted")
    
    # 绘制变换后的立方体框线
    for edge in edges:
        ax.plot(*zip(*transformed_cube[edge]), color="black", linestyle="-")
    
    # 绘制顶点
    ax.scatter(original_cube[:,0], original_cube[:,1], original_cube[:,2], 
               facecolor=colors, s=50, marker='o', edgecolor='k')
    ax.scatter(transformed_cube[:,0], transformed_cube[:,1], transformed_cube[:,2], 
               facecolor=colors, s=50, marker='o', edgecolor='k')    

    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_zlim(-2, 2)
    ax.axis(False)
    ax.set_box_aspect([1, 1, 1])  # 确保 x, y, z 轴比例相同
    ax.view_init(elev=30, azim=30)  # 统一视角
    ax.set_proj_type('ortho')  # 设置为正交投影
    ax.plot((-2,2),(0,0),(0,0),color = 'k')
    ax.plot((0,0),(-2,2),(0,0),color = 'k')
    ax.plot((0,0),(0,0),(-2,2),color = 'k')
```

## 定义单位立方体的 8 个顶点坐标

〔代码〕
```python
cube = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],
                 [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]])
```

## 绕 x1 轴旋转

〔代码〕
```python
fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(111, projection='3d')

theta_1 = np.pi / 6
R_x1 = np.array([[1, 0, 0], 
                 [0, np.cos(theta_1), -np.sin(theta_1)], 
                 [0, np.sin(theta_1), np.cos(theta_1)]])

rotated_cube = cube @ R_x1.T 

plot_cube(ax, cube, rotated_cube)
plt.savefig('1.svg')
```

![绘图输出：`LA_08_03_01` 第 9 单元](assets/notebooks/MadeEasy/LA_08_03_01_c9_0.png)

## 绕 x2 轴旋转

〔代码〕
```python
fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(111, projection='3d')

theta_2 = np.pi / 6
R_x2 = np.array([[np.cos(theta_2), 0, np.sin(theta_2)], 
                 [0, 1, 0], 
                 [-np.sin(theta_2), 0, np.cos(theta_2)]])
rotated_cube = cube @ R_x2.T 
plot_cube(ax, cube, rotated_cube)
plt.savefig('2.svg')
```

![绘图输出：`LA_08_03_01` 第 11 单元](assets/notebooks/MadeEasy/LA_08_03_01_c11_0.png)

## 绕 x3 轴旋转

〔代码〕
```python
fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(111, projection='3d')

theta_3 = np.pi / 6
R_x3 = np.array([[np.cos(theta_3), -np.sin(theta_3), 0], 
                 [np.sin(theta_3), np.cos(theta_3), 0], 
                 [0, 0, 1]])

rotated_cube = cube @ R_x3.T 
plot_cube(ax, cube, rotated_cube)
```

![绘图输出：`LA_08_03_01` 第 13 单元](assets/notebooks/MadeEasy/LA_08_03_01_c13_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_09_04_01.ipynb

Chapter 09

# 施密特正交化
《线性代数》 | 鸢尾花书：数学不难

这段代码实现的是三维向量的 **格拉姆-施密特正交化（Gram-Schmidt Orthogonalization）**，目的是将矩阵 $A$ 的列向量 $\boldsymbol{a}_1, \boldsymbol{a}_2, \boldsymbol{a}_3$ 转换为一组单位正交基 $\boldsymbol{q}_1, \boldsymbol{q}_2, \boldsymbol{q}_3$，使得 $Q = [\boldsymbol{q}_1\ \boldsymbol{q}_2\ \boldsymbol{q}_3]$ 满足 $Q^\top Q = I$，即每个向量长度为1且两两正交。

---

### 初始化与列向量提取

首先定义一个矩阵  
$$
A = \begin{bmatrix}
2 & 2 & 0 \\
2 & 0 & 2 \\
0 & 2 & 2
\end{bmatrix}
$$  
随后提取其三列，分别命名为 $\boldsymbol{a}_1, \boldsymbol{a}_2, \boldsymbol{a}_3$，用于后续正交化处理。

---

### 第一步：构造 $\boldsymbol{q}_1$

$$
\boldsymbol{q}_1 = \frac{\boldsymbol{a}_1}{\|\boldsymbol{a}_1\|}
$$

这一步将 $\boldsymbol{a}_1$ 单位化，得到 $\boldsymbol{q}_1$。此时 $\boldsymbol{q}_1$ 是一个单位向量，方向与 $\boldsymbol{a}_1$ 相同。验证 $\boldsymbol{q}_1^\top \boldsymbol{q}_1 = 1$ 说明其已标准化。

---

### 第二步：构造 $\boldsymbol{q}_2$

将 $\boldsymbol{a}_2$ 在 $\boldsymbol{q}_1$ 方向上投影并减去：

$$
\boldsymbol{\eta}_2 = \boldsymbol{a}_2 - (\boldsymbol{q}_1 \boldsymbol{q}_1^\top)\boldsymbol{a}_2
$$

其中，$\boldsymbol{q}_1 \boldsymbol{q}_1^\top$ 是一个**投影矩阵**，将任意向量投影到 $\boldsymbol{q}_1$ 所张成的一维子空间上。

然后将残差向量单位化：

$$
\boldsymbol{q}_2 = \frac{\boldsymbol{\eta}_2}{\|\boldsymbol{\eta}_2\|}
$$

这样得到的 $\boldsymbol{q}_2$ 与 $\boldsymbol{q}_1$ 正交，且是单位向量。验证 $\boldsymbol{q}_2^\top \boldsymbol{q}_2 = 1$ 和 $\boldsymbol{q}_1^\top \boldsymbol{q}_2 = 0$，分别说明单位化和正交性成立。

---

### 第三步：构造 $\boldsymbol{q}_3$

从 $\boldsymbol{a}_3$ 中减去它在 $\boldsymbol{q}_1$ 和 $\boldsymbol{q}_2$ 上的投影：

$$
\boldsymbol{\eta}_3 = \boldsymbol{a}_3 - (\boldsymbol{q}_1 \boldsymbol{q}_1^\top)\boldsymbol{a}_3 - (\boldsymbol{q}_2 \boldsymbol{q}_2^\top)\boldsymbol{a}_3
$$

然后单位化：

$$
\boldsymbol{q}_3 = \frac{\boldsymbol{\eta}_3}{\|\boldsymbol{\eta}_3\|}
$$

此时 $\boldsymbol{q}_3$ 与前两个向量都正交且单位长度。验证 $\boldsymbol{q}_1^\top \boldsymbol{q}_3 = 0$，$\boldsymbol{q}_2^\top \boldsymbol{q}_3 = 0$ 即可确认三向量两两正交。

---

### 向量投影补充

代码中也单独计算了 $\boldsymbol{a}_3$ 在 $\boldsymbol{q}_1$ 与 $\boldsymbol{q}_2$ 上的投影：

- 在 $\boldsymbol{q}_1$ 上的投影为：
  $$
  \text{proj}_{\boldsymbol{q}_1}(\boldsymbol{a}_3) = \boldsymbol{q}_1 \boldsymbol{q}_1^\top \boldsymbol{a}_3
  $$

- 在 $\boldsymbol{q}_2$ 上的投影为：
  $$
  \text{proj}_{\boldsymbol{q}_2}(\boldsymbol{a}_3) = \boldsymbol{q}_2 \boldsymbol{q}_2^\top \boldsymbol{a}_3
  $$

合并起来，$\boldsymbol{a}_3$ 在子空间 $\text{span}(\boldsymbol{q}_1, \boldsymbol{q}_2)$ 上的投影是两者的和。

---

### 总结

最终通过格拉姆-施密特过程，将原始矩阵 $A$ 的三列向量正交化，得到三列单位正交向量 $[\boldsymbol{q}_1\ \boldsymbol{q}_2\ \boldsymbol{q}_3]$，它们组成一个正交矩阵 $Q$，满足：

$$
Q^\top Q = I,\quad Q Q^\top = I
$$

这组向量构成了 $\mathbb{R}^3$ 中的一个正交基，适合用于QR分解、正交投影、最小二乘等计算。

## 初始化

〔代码〕
```python
import numpy as np
```

## 创建数据

〔代码〕
```python
A = np.array([
    [2, 2, 0],
    [2, 0, 2],
    [0, 2, 2]])
```

〔代码〕
```python
a1 = A[:,[0]]
a2 = A[:,[1]]
a3 = A[:,[2]]
```

## 第一步

〔代码〕
```python
q1 = a1/np.linalg.norm(a1)
q1
```

〔代码〕
```python
# 验证，单位化
q1.T @ q1
```

## 第二步

〔代码〕
```python
np.eye(3) - q1 @ q1.T
```

〔代码〕
```python
eta_2 = a2 - q1 @ q1.T @ a2
eta_2
```

〔代码〕
```python
q2 = eta_2/np.linalg.norm(eta_2)
q2
```

〔代码〕
```python
a2_proj_q1 = q1 @ q1.T @ a2
a2_proj_q1
```

〔代码〕
```python
# 验证，单位化
q2.T @ q2
```

〔代码〕
```python
I = np.eye(3)
I - q1 @ q1.T- q2 @ q2.T
```

〔代码〕
```python
# 验证，正交，
q1.T @ q2
```

## 第三步

〔代码〕
```python
eta_3 = a3 - q1 @ q1.T @ a3 - q2 @ q2.T @ a3
```

〔代码〕
```python
eta_3
```

〔代码〕
```python
q3 = eta_3/np.linalg.norm(eta_3)
q3
```

〔代码〕
```python
# 验证，正交，
q1.T @ q3
```

〔代码〕
```python
# 验证，正交，
q2.T @ q3
```

〔代码〕
```python
a3_proj_q1_q2 = q1 @ q1.T @ a3 + q2 @ q2.T @ a3
```

〔代码〕
```python
a3_proj_q1 = q1 @ q1.T @ a3
a3_proj_q1
```

〔代码〕
```python
a3_proj_q2 = q2 @ q2.T @ a3
a3_proj_q2
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_09_04_02.ipynb

Chapter 09

# 施密特正交化，自定义函数
《线性代数》 | 鸢尾花书：数学不难

这段代码通过 Gram-Schmidt 过程对一个实数矩阵 $A$ 进行正交化，完成 **QR 分解**：将矩阵 $A$ 分解为正交矩阵 $Q$ 和上三角矩阵 $R$，满足 $A = QR$。这一分解在数值分析、最小二乘法、特征值计算等领域具有重要意义。

---

首先导入 NumPy，并定义一个函数 `gram_schmidt_qr(A)`，用于执行格拉姆-施密特正交化过程。这个函数适用于任意形状为 $m \times n$ 的实矩阵 $A$，其中 $m \geq n$ 且 $A$ 的列向量线性无关。

整个正交化过程的核心思想是将原始的 $A$ 按列处理，将每个列向量 $\boldsymbol{a}_i$ 转换为单位正交向量 $\boldsymbol{q}_i$，并用这些 $\boldsymbol{q}_i$ 构成矩阵 $Q$。每列向量的处理分为两个步骤：**去除投影分量（正交化）** 和 **单位化**。

---

在第 $i$ 步中，我们处理矩阵 $A$ 的第 $i$ 列向量 $\boldsymbol{a}_i$：

1. 先依次从 $\boldsymbol{a}_i$ 中减去它在先前所有 $\boldsymbol{q}_j\ (j < i)$ 上的投影：
   $$
   \boldsymbol{a}_i' = \boldsymbol{a}_i - \sum_{j=0}^{i-1} R_{ji} \boldsymbol{q}_j,\quad\text{其中}\ R_{ji} = \boldsymbol{q}_j^\top \boldsymbol{a}_i
   $$
   这一过程确保了 $\boldsymbol{a}_i'$ 与所有之前的 $\boldsymbol{q}_j$ 都正交。

2. 然后将这个结果单位化：
   $$
   \boldsymbol{q}_i = \frac{\boldsymbol{a}_i'}{\|\boldsymbol{a}_i'\|},\quad R_{ii} = \|\boldsymbol{a}_i'\|
   $$
   从而得到新的单位正交向量 $\boldsymbol{q}_i$。

最终得到的矩阵 $Q = [\boldsymbol{q}_1\ \boldsymbol{q}_2\ \dots\ \boldsymbol{q}_n]$ 满足列向量两两正交且范数为 1，即：

$$
Q^\top Q = I_n
$$

而矩阵 $R$ 是上三角矩阵，记录了每个原始向量在正交基上的投影系数。这样就得到了：

$$
A = QR
$$

---

在本例中，构造了如下 $3 \times 3$ 的矩阵 $A$：

$$
A = \begin{bmatrix}
2 & 2 & 0 \\
2 & 0 & 2 \\
0 & 2 & 2
\end{bmatrix}
$$

调用函数 `gram_schmidt_qr(A)` 后，返回的 $Q$ 为列正交矩阵，$R$ 为上三角矩阵。用 `np.round(Q.T @ Q, 6)` 验证 $Q^\top Q$ 的结果是否为单位矩阵，确保向量组是单位正交组，说明正交化过程成功。

---

这套流程不仅实现了 QR 分解，还保留了每一步中的投影和归一化结构，有助于理解 QR 的几何意义：每一列是“去掉前面分量并重新归一化”后的新基向量。这个过程也为最小二乘法提供了核心工具。

## 初始化

〔代码〕
```python
import numpy as np
```

## 自定义函数

〔代码〕
```python
def gram_schmidt_qr(A):
    """
    对实数矩阵 A 执行格拉姆-施密特正交化，返回 Q, R，使 A = Q @ R
    Q 为单位正交列向量矩阵，R 为上三角矩阵

    参数：
    A : np.ndarray，形状 (m, n)，m ≥ n

    返回：
    Q : np.ndarray，形状 (m, n)，单位正交列向量
    R : np.ndarray，形状 (n, n)，上三角矩阵
    """
    m, n = A.shape
    Q = np.zeros((m, n))
    R = np.zeros((n, n))

    for i in range(n):
        ai = A[:, i].reshape(-1, 1)
        for j in range(i):
            qj = Q[:, j].reshape(-1, 1)
            R[j, i] = (qj.T @ ai).item()
            ai = ai - R[j, i] * qj      # 执行正交投影剔除

        norm = np.linalg.norm(ai)
        if norm < 1e-10:
            raise ValueError(f"第 {i+1} 列向量线性相关，无法正交化")

        Q[:, i] = (ai / norm).flatten()
        R[i, i] = norm                # 对角线元素

    return Q, R
```

## 创建数据

〔代码〕
```python
A = np.array([
    [2, 2, 0],
    [2, 0, 2],
    [0, 2, 2]])
```

## 调用函数

〔代码〕
```python
Q,R = gram_schmidt_qr(A)
```

〔代码〕
```python
Q
```

〔代码〕
```python
R
```

〔代码〕
```python
# 验证正交性
np.round(Q.T @ Q, 6)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_09_05_01.ipynb

Chapter 09

# 完全型QR分解
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度完整演示了**完全型 QR 分解（Complete QR Decomposition）**的结构性质与正交矩阵的基本性质，并借助热图可视化每一个关键矩阵的结构特征。

---

首先，代码生成一个形状为 $12 \times 8$ 的随机实矩阵 $A$，即：
$$
A \in \mathbb{R}^{12 \times 8}
$$
这意味着矩阵 $A$ 有 12 行、8 列，是一个列满秩的“高瘦型”矩阵。

然后，执行 **完全型 QR 分解**：
$$
A = Q_c R_c
$$
其中：

- $Q_c \in \mathbb{R}^{12 \times 12}$ 是一个 **正交矩阵**，即满足：
  $$
  Q_c^T Q_c = Q_c Q_c^T = I_{12}
  $$
  它的前8列构成 $A$ 的列空间的一个正交基，其后4列构成其正交补（列空间的补空间），所以 $Q_c$ 是在标准 QR 分解基础上通过补全列向量而获得的 **完整正交矩阵**。

- $R_c \in \mathbb{R}^{12 \times 8}$ 是一个 **上三角矩阵**扩展为 $12$ 行的形式，只有前 $8$ 行是非零的上三角结构，下面是 $4$ 行全零。

因此，$Q_c R_c$ 实现了对矩阵 $A$ 的完全型 QR 分解，不仅满足 $A = Q_c R_c$，而且使得 $Q_c$ 具备完备的正交基结构。

---

接下来代码对这些矩阵进行可视化：

- 第一组图像展示了等式：
  $$
  A = Q_c R_c
  $$
  利用热图（Heatmap）显示矩阵 $A$、$Q_c$ 和 $R_c$ 的结构，从图像中我们可以看到 $Q_c$ 明显拥有正交结构（行列之间的颜色分布非常均衡），$R_c$ 具有明显的上三角特征（上半部分有颜色，下半部分接近零）。

---

第二部分是验证 $Q_c$ 的正交性。

首先可视化：
$$
Q_c^T Q_c = I
$$
这表明矩阵 $Q_c$ 的列向量是单位正交的，即两两正交且每个向量范数为 $1$，这也是正交矩阵的核心定义。热图显示主对角线为红色（代表 $1$），其他元素为蓝色或白色（接近 $0$），正是单位矩阵的结构。

然后反转顺序，再次验证：
$$
Q_c Q_c^T = I
$$
这进一步验证 $Q_c$ 的**行向量**也是单位正交的，说明 $Q_c$ 作为一个正交矩阵，其左乘和右乘均保持向量长度和角度不变。

---

整体来看，这段代码以图像方式清晰展示了：

1. 完全型 QR 分解如何将任意矩阵分解为一个正交矩阵与一个上三角矩阵的乘积；
2. 正交矩阵 $Q_c$ 的基本性质（左右乘转置都为单位矩阵）；
3. 利用热图可视化帮助理解矩阵结构 —— 如正交矩阵的对称、稀疏、分布均匀等性质。

## 初始化

〔代码〕
```python
import numpy as np  # 导入数值计算库
import seaborn as sns  # 导入数据可视化库
from matplotlib import pyplot as plt  # 导入绘图库
```

## 生成矩阵A

〔代码〕
```python
np.random.seed(88888)
A = np.random.randn(12, 8)
```

## 完全型QR分解

〔代码〕
```python
Q_complete, R_complete = np.linalg.qr(A, mode='complete')
```

## 可视化

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(12, 3))  # 创建子图

plt.sca(axs[0])
ax = sns.heatmap(A, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制矩阵 X 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('A')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(Q_complete, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制完整正交矩阵 Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Qc')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(R_complete, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制上三角矩阵 Rc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Rc')
```

![绘图输出：`LA_09_05_01` 第 9 单元](assets/notebooks/MadeEasy/LA_09_05_01_c9_1.png)

## Q为正交矩阵

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(12, 3))  # 创建子图

plt.sca(axs[0])
ax = sns.heatmap(Q_complete.T @ Q_complete, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc.T @ Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('I')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(Q_complete.T, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc.T 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Qc.T')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(Q_complete, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Qc')
```

![绘图输出：`LA_09_05_01` 第 11 单元](assets/notebooks/MadeEasy/LA_09_05_01_c11_1.png)

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(12, 3))  # 创建子图

plt.sca(axs[0])
ax = sns.heatmap(Q_complete @ Q_complete.T, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc.T @ Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('I')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(Q_complete, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc.T 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Qc')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(Q_complete.T, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Qc.T')
```

![绘图输出：`LA_09_05_01` 第 12 单元](assets/notebooks/MadeEasy/LA_09_05_01_c12_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)  ·

## 文件：LA_09_05_02.ipynb

Chapter 09

# 经济型QR分解
《线性代数》 | 鸢尾花书：数学不难

这段代码完整地展示了**经济型 QR 分解（Economy QR Decomposition）**的数学结构和正交矩阵 $Q$ 的基本性质，并通过热图可视化了整个过程，帮助建立直观理解。

---

我们首先生成一个 $12 \times 8$ 的随机实矩阵 $A$，即：
$$
A \in \mathbb{R}^{12 \times 8}
$$
矩阵 $A$ 的列数小于行数，通常被称为“瘦矩阵”或“高瘦矩阵”。随后，进行经济型 QR 分解：
$$
A = QR
$$
其中：

- $Q \in \mathbb{R}^{12 \times 8}$ 是一个列向量两两正交且范数为 $1$ 的**正交矩阵的一部分**，即 $Q$ 的列向量满足
  $$
  Q^\top Q = I_8
  $$
  它的每一列构成 $A$ 的列空间的一个正交基。

- $R \in \mathbb{R}^{8 \times 8}$ 是一个**上三角矩阵**，它记录了将原始列向量投影到正交基上的系数。

这种分解方式保留了必要的信息（因为 $A$ 的秩至多为 $8$），同时节省了存储空间——$Q$ 并不是 $12 \times 12$ 的完整正交矩阵，而是只保留了 $A$ 列空间所需的 $8$ 列。

---

随后，代码通过热图展示以下矩阵结构：

1. 矩阵 $A$ 的热图；
2. 正交矩阵 $Q$ 的热图；
3. 上三角矩阵 $R$ 的热图；
4. 利用等式 $A = Q @ R$ 展示三者的分解关系。

通过颜色分布我们可以直观观察到：

- $R$ 的下三角区域接近全零；
- $Q$ 的列结构均衡、对称，符合正交性特征；
- $A$ 本身的列结构在 $Q$ 的基础上被重新编码为 $R$ 的列系数。

---

接下来，为了验证 $Q$ 的正交性，代码分别绘制了：
$$
Q^\top Q = I, \quad QQ^\top \neq I
$$

从数学角度，这说明：

- $Q^\top Q = I_8$ 成立，因为 $Q$ 的列向量是单位正交的；
- $QQ^\top$ 是一个 $12 \times 12$ 的**投影矩阵**，其作用是将任意向量投影到 $A$ 的列空间；
- 所以：
  $$
  QQ^\top \neq I_{12}
  $$
  但 $QQ^\top$ 是一个**幂等矩阵**，即满足：
  $$
  (QQ^\top)^2 = QQ^\top
  $$

这正体现了**经济型 QR 分解与完全型 QR 分解的区别**：前者只提供构造 $A$ 所需的最小维度正交基，而后者扩展为方阵，使得 $Q$ 是真正意义上的正交矩阵（满足 $QQ^\top = I$ 且 $Q^\top Q = I$）。

---

整体来看，这段代码从数学角度展示了：

- 如何对一个矩阵 $A \in \mathbb{R}^{m \times n}$ ($m > n$) 执行经济型 QR 分解；
- 正交矩阵的核心性质 $Q^\top Q = I$；
- 投影矩阵 $QQ^\top$ 在几何上的含义；
- 可视化角度如何辅助理解矩阵结构与运算效果。

## 初始化

〔代码〕
```python
import numpy as np  # 导入数值计算库
import seaborn as sns  # 导入数据可视化库
from matplotlib import pyplot as plt  # 导入绘图库
```

## 生成矩阵A

〔代码〕
```python
np.random.seed(88888)
A = np.random.randn(12, 8)
```

## 经济型QR分解

〔代码〕
```python
Q, R = np.linalg.qr(A)
```

## 可视化

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(12, 3))  # 创建子图

plt.sca(axs[0])
ax = sns.heatmap(A, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制矩阵 X 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('A')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(Q, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制完整正交矩阵 Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Q')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(R, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制上三角矩阵 Rc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('R')
```

![绘图输出：`LA_09_05_02` 第 9 单元](assets/notebooks/MadeEasy/LA_09_05_02_c9_1.png)

## Q为正交矩阵

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(12, 3))  # 创建子图

plt.sca(axs[0])
ax = sns.heatmap(Q.T @ Q, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc.T @ Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('I')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(Q.T, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc.T 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Q.T')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(Q, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Q')
```

![绘图输出：`LA_09_05_02` 第 11 单元](assets/notebooks/MadeEasy/LA_09_05_02_c11_1.png)

〔代码〕
```python
fig, axs = plt.subplots(1, 5, figsize=(12, 3))  # 创建子图

plt.sca(axs[0])
ax = sns.heatmap(Q @ Q.T, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc.T @ Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('I')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')

plt.sca(axs[2])
ax = sns.heatmap(Q, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc.T 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Q')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(Q.T, cmap='bwr', vmax=2.5, vmin=-2.5,  # 绘制 Qc 的热图
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Q.T')
```

![绘图输出：`LA_09_05_02` 第 12 单元](assets/notebooks/MadeEasy/LA_09_05_02_c12_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_10_01_01.ipynb

Chapter 10

# 一元线性回归
《线性代数》 | 鸢尾花书：数学不难

这段代码实现了**一元线性回归（Ordinary Least Squares, OLS）** 的完整过程，从数学角度，它展示了如何通过最小化误差平方和来拟合一条直线。

---

### 一、建模目标与模型形式

我们假设数据集包含 $n$ 个样本点，每个样本点包括一个自变量 $x_i$ 和一个因变量 $y_i$，回归目标是拟合如下形式的线性函数：

$$
\hat{y} = b_0 + b_1 x
$$

这个表达式也可以写成矩阵形式：

$$
\hat{\boldsymbol{y}} = X \boldsymbol{b}
$$

其中：

- $X \in \mathbb{R}^{n \times 2}$ 是**设计矩阵**，每行是一个样本的输入特征，第一列为全1（对应截距项 $b_0$），第二列为自变量 $x$；
- $\boldsymbol{b} \in \mathbb{R}^{2 \times 1}$ 是回归参数列向量，包含截距 $b_0$ 和斜率 $b_1$；
- $\hat{\boldsymbol{y}}$ 是对观测值 $\boldsymbol{y}$ 的预测值。

---

### 二、最小二乘解的推导

最小二乘法的目标是最小化预测值和真实值之间的残差平方和：

$$
\min_{\boldsymbol{b}} \|\boldsymbol{y} - X \boldsymbol{b}\|_2^2
$$

通过求导并令导数为零，可得正规方程（normal equation）：

$$
X^\top X \boldsymbol{b} = X^\top \boldsymbol{y}
$$

从而得到回归系数的封闭解：

$$
\boldsymbol{b} = (X^\top X)^{-1} X^\top \boldsymbol{y}
$$

这就是代码中这句所实现的操作：

```python
b = np.linalg.inv(X.T @ X) @ X.T @ y
```

---

### 三、格拉姆矩阵与其逆

表达式 $X^\top X$ 是**格拉姆矩阵（Gram Matrix）**，在一元线性回归中，它是一个 $2 \times 2$ 对称正定矩阵。它的形式为：

$$
X^\top X = 
\begin{bmatrix}
n & \sum x_i \\
\sum x_i & \sum x_i^2
\end{bmatrix}
$$

这个矩阵反映了输入特征之间的内积关系，其逆矩阵 $(X^\top X)^{-1}$ 被用于求解最小二乘解。

---

### 四、预测与误差分析

计算预测值的操作：

$$
\hat{\boldsymbol{y}} = X \boldsymbol{b}
$$

用于训练数据的预测是：

```python
y_pred = X @ b
```

而对新的输入区间（如 0 到 10）生成预测曲线：

```python
y_array_pred = X_array @ b
```

其中 `X_array` 是将新输入值添加全1列后的新设计矩阵。

接着计算训练集上的误差向量：

$$
\boldsymbol{e} = \boldsymbol{y} - \hat{\boldsymbol{y}}
$$

代码为：

```python
error = y - y_pred
```

误差的平方和：

$$
\|\boldsymbol{e}\|_2^2 = \boldsymbol{e}^\top \boldsymbol{e}
$$

这就是线性回归的损失函数（Residual Sum of Squares, RSS），也就是最小化的目标函数。

---

### 总结：

这段代码实现了以下数学过程：

1. 构造设计矩阵 $X$；
2. 根据正规方程计算最小二乘解 $\boldsymbol{b}$；
3. 利用 $\boldsymbol{b}$ 生成预测值 $\hat{\boldsymbol{y}}$；
4. 计算误差向量 $\boldsymbol{e} = \boldsymbol{y} - \hat{\boldsymbol{y}}$；
5. 计算误差的 $L^2$ 范数平方 $\|\boldsymbol{e}\|_2^2$，用于评估拟合质量。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 数据

〔代码〕
```python
x = np.array([1,2,3,5,6,7,8,9]).reshape(-1,1)   # 自变量 x
y = np.array([3,1,4,6,5,8,7,8]).reshape(-1,1)   # 因变量 y
```

〔代码〕
```python
# 构造设计矩阵，增加全1列向量
X = np.column_stack((np.ones_like(x), x))
```

## 计算参数

〔代码〕
```python
b = np.linalg.inv(X.T @ X) @ X.T @ y
b
```

〔代码〕
```python
# 格拉姆矩阵
X.T @ X
```

〔代码〕
```python
# 格拉姆矩阵的逆
np.linalg.inv(X.T @ X)
```

〔代码〕
```python
X.T @ y
```

## 计算预测值

〔代码〕
```python
x_array = np.linspace(0,10)
X_array = np.column_stack((np.ones_like(x_array), x_array))

y_array_pred = X_array @ b
y_pred = X @ b
```

## 误差向量

〔代码〕
```python
error = y - y_pred
error
```

〔代码〕
```python
# 误差向量的L2范数的平方
error.T @ error
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots(figsize=(5,5))

# 绘制样本数据
ax.scatter(x, y, marker = 'x', color = 'b')

# 绘制回归直线
ax.plot(x_array, y_array_pred, color='r')

# 绘制预测值
ax.scatter(x, y_pred, marker = 'x', color='r')

# 绘制误差
ax.plot(([i for i in x.squeeze()], [i for i in x.squeeze()]),
        ([j for j in y_pred.squeeze()], [j for j in y.squeeze()]),
         c='#FFC000', alpha = 0.5)

# 装饰
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_xlim(0,10)
ax.set_ylim(0,10)
ax.set_xticks(np.arange(11))
ax.set_yticks(np.arange(11))
ax.grid(True, c = '0.8')
ax.set_aspect('equal', 'box')
```

![绘图输出：`LA_10_01_01` 第 18 单元](assets/notebooks/MadeEasy/LA_10_01_01_c18_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_10_01_02.ipynb

Chapter 10

# 使用scikit-learn完成一元线性回归
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学上完整演示了**一元线性回归（Univariate Linear Regression）** 的建模过程，包括参数拟合、预测、误差计算与可视化。它使用的是 Scikit-learn 提供的 `LinearRegression` 工具，自动完成了模型训练与预测步骤，背后的数学原理与最小二乘法完全一致。

---

从数学角度看，我们的目标是：给定一组输入输出数据点 $(x_i, y_i)$，$i = 1, \dots, n$，我们假设它们之间存在线性关系：

$$
\hat{y}_i = b_0 + b_1 x_i
$$

其中 $b_0$ 是截距项，$b_1$ 是斜率。用向量和矩阵记法，可以把所有数据点的预测值写成一个向量形式：

$$
\hat{\boldsymbol{y}} = X \boldsymbol{b}
$$

这里的 $X$ 是 $n \times 2$ 的**设计矩阵**，第一列为全1（对应 $b_0$），第二列为自变量 $x_i$：

$$
X =
\begin{bmatrix}
1 & x_1 \\
1 & x_2 \\
\vdots & \vdots \\
1 & x_n
\end{bmatrix}
$$

参数向量 $\boldsymbol{b}$ 包括截距和斜率：

$$
\boldsymbol{b} =
\begin{bmatrix}
b_0 \\
b_1
\end{bmatrix}
$$

---

通过最小化预测值与真实值之间的残差平方和，即损失函数：

$$
J(\boldsymbol{b}) = \|\boldsymbol{y} - X \boldsymbol{b}\|_2^2 = \sum_{i=1}^n (y_i - \hat{y}_i)^2
$$

我们可以推导出一个封闭形式的最优解：

$$
\boldsymbol{b} = (X^\top X)^{-1} X^\top \boldsymbol{y}
$$

在这段代码中，这一过程被 `model.fit(x, y)` 内部自动完成。此时 `x` 只有一列，所以 scikit-learn 会自动添加常数项并计算出参数 $b_0$ 与 $b_1$，它们分别可以通过 `model.intercept_` 和 `model.coef_` 得到。

---

完成拟合后，我们使用模型在原始训练数据上进行预测：

$$
\hat{\boldsymbol{y}} = X \boldsymbol{b}
$$

这在代码中通过 `model.predict(x)` 得到预测向量 `y_pred`。

接着，代码生成了新的输入值 $x \in [0, 10]$ 上的预测结果 `y_array_pred`，用来绘制平滑的回归直线：

$$
\hat{y}_{\text{new}} = b_0 + b_1 x_{\text{new}}
$$

---

随后，我们计算预测误差：

$$
\boldsymbol{e} = \boldsymbol{y} - \hat{\boldsymbol{y}}
$$

并进一步计算它的 L2 范数的平方：

$$
\|\boldsymbol{e}\|_2^2 = \boldsymbol{e}^\top \boldsymbol{e}
$$

这表示我们拟合结果的总残差，是衡量模型好坏的重要指标。

---

最后，代码用可视化方式展示了整个回归过程：

- 用蓝色叉点 (`x`) 显示原始观测点 $(x_i, y_i)$；
- 用红色叉点 (`x`) 显示预测值 $(x_i, \hat{y}_i)$；
- 用红色线段画出拟合直线 $\hat{y} = b_0 + b_1 x$；
- 用橙色半透明线段连接每个预测值与真实值，表示残差（预测误差）；
- 图形范围固定在 $[0, 10] \times [0, 10]$，并设置了网格与坐标轴标签。

---

整体来看，这段代码完整实现了线性回归建模的每个步骤，并且在图形上明确展现了拟合质量与误差，是最小二乘思想的直观体现。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
```

## 数据

〔代码〕
```python
x = np.array([1,2,3,5,6,7,8,9]).reshape(-1,1)   # 自变量 x
y = np.array([3,1,4,6,5,8,7,8]).reshape(-1,1)   # 因变量 y
```

## 建立线性回归模型

〔代码〕
```python
model = LinearRegression()         # 初始化模型
model.fit(x, y)                    # 拟合模型
```

## 获取回归系数和截距

〔代码〕
```python
b1 = model.coef_                  # 斜率（形状为 (1, 1)）
b0 = model.intercept_            # 截距（形状为 (1,)）

print("参数向量 b =", np.vstack([b0, b1]))     # 与之前手动求解的 b 对比
```

## 计算预测值（用于训练集）

〔代码〕
```python
y_pred = model.predict(x)         # 预测值
```

## 预测新的 x 区间上的 y 值

〔代码〕
```python
x_array = np.linspace(0, 10).reshape(-1,1)
y_array_pred = model.predict(x_array)
```

## 计算误差向量

〔代码〕
```python
error = y - y_pred
```

## 计算误差向量的 L2 范数的平方

〔代码〕
```python
squared_L2_norm = error.T @ error
print("误差平方和 =", squared_L2_norm)
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots(figsize=(5,5))

# 绘制样本数据
ax.scatter(x, y, marker = 'x', color = 'b')

# 绘制回归直线
ax.plot(x_array, y_array_pred, color='r')

# 绘制预测值
ax.scatter(x, y_pred, marker = 'x', color='r')

# 绘制误差
ax.plot(([i for i in x.squeeze()], [i for i in x.squeeze()]),
        ([j for j in y_pred.squeeze()], [j for j in y.squeeze()]),
         c='#FFC000', alpha = 0.5)

# 装饰
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_xlim(0,10)
ax.set_ylim(0,10)
ax.set_xticks(np.arange(11))
ax.set_yticks(np.arange(11))
ax.grid(True, c = '0.8')
ax.set_aspect('equal', 'box')
```

![绘图输出：`LA_10_01_02` 第 19 单元](assets/notebooks/MadeEasy/LA_10_01_02_c19_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_10_01_03.ipynb

Chapter 10

# 截距为0的一元线性回归模型
《线性代数》 | 鸢尾花书：数学不难

这段代码完整地实现了**通过原点的一元线性回归模型**的建立、参数估计、误差分析与可视化。不同于带截距的线性模型，这里我们**显式地假设回归直线通过原点**，即没有常数项 $b_0$，模型形式是：

$$
\hat{y} = b_1 x
$$

从数学角度来看，我们的目标是：给定样本数据点 $(x_1, y_1), \dots, (x_n, y_n)$，在假设 $b_0 = 0$ 的前提下，找到一个斜率参数 $b_1$，使得预测值 $\hat{y}_i = b_1 x_i$ 尽可能接近实际观测值 $y_i$，即使得残差平方和最小。

---

设向量形式的自变量为 $X \in \mathbb{R}^{n \times 1}$，因变量为 $\boldsymbol{y} \in \mathbb{R}^{n \times 1}$，我们拟合的模型为：

$$
\hat{\boldsymbol{y}} = X b
$$

其中 $b \in \mathbb{R}^{1 \times 1}$ 是我们要求的斜率参数。最小二乘法的目标是最小化预测值与真实值之间的 $L^2$ 距离，即最小化下式：

$$
J(b) = \| \boldsymbol{y} - X b \|_2^2
$$

对 $b$ 求导并令导数为零，可得到最优解满足正规方程：

$$
X^\top X b = X^\top \boldsymbol{y}
$$

从而斜率 $b$ 的显式表达为：

$$
b = (X^\top X)^{-1} X^\top \boldsymbol{y}
$$

这是代码中使用 `np.linalg.inv(X.T @ X) @ X.T @ y` 这一行所求出的参数。

---

为了进一步理解这个过程，代码还分别打印或计算了：

- $X^\top X$：这个是**格拉姆矩阵（Gram matrix）**，本质上是 $x_i$ 自身的平方和；
- $X^\top \boldsymbol{y}$：输入与输出的“协变量积”，即 $\sum x_i y_i$；
- $(X^\top X)^{-1}$：格拉姆矩阵的逆，是参数计算中不可或缺的部分；
- 最终参数 $b$，表示最佳拟合斜率。

---

接着，代码构造了一个新的 $x$ 数值范围（从 0 到 10 的等距点），用于在该区间内生成预测值 $\hat{y}_{\text{new}} = b x_{\text{new}}$，从而可以绘制一条完整的回归直线。

训练集上的预测值则为：

$$
\hat{\boldsymbol{y}} = X b
$$

预测误差向量为：

$$
\boldsymbol{e} = \boldsymbol{y} - \hat{\boldsymbol{y}}
$$

并进一步计算其 $L^2$ 范数的平方：

$$
\|\boldsymbol{e}\|_2^2 = \boldsymbol{e}^\top \boldsymbol{e}
$$

这个值即为残差平方和（Residual Sum of Squares, RSS），用于衡量拟合效果的好坏，越小代表模型预测越精确。

---

在可视化部分，代码通过以下方式直观展现了模型：

- 蓝色叉点 (`x`) 表示原始观测数据 $(x_i, y_i)$；
- 红色直线是预测函数 $\hat{y} = b x$ 在 $[0, 10]$ 区间上的图像；
- 红色叉点是训练集上预测值 $(x_i, \hat{y}_i)$；
- 每个样本的预测值与真实值之间的橙色线段表示误差（残差）；
- 图像添加了坐标轴标签、网格与等比例比例尺，美观且清晰。

---

总之，这段代码展示的是**不含截距项的最小二乘回归**，数学上简洁，直观上表现为一条穿过原点的最佳拟合直线，通过矩阵计算与可视化清楚地揭示了误差最小化的几何含义。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 数据

〔代码〕
```python
x = np.array([1,2,3,5,6,7,8,9]).reshape(-1,1)   # 自变量 x
y = np.array([3,1,4,6,5,8,7,8]).reshape(-1,1)   # 因变量 y
```

〔代码〕
```python
# 构造设计矩阵，截距项为0，不需要全1列向量
X = x
```

## 计算参数

〔代码〕
```python
b = np.linalg.inv(X.T @ X) @ X.T @ y
b
```

〔代码〕
```python
# 格拉姆矩阵
X.T @ X
```

〔代码〕
```python
# 格拉姆矩阵的逆
np.linalg.inv(X.T @ X)
```

〔代码〕
```python
X.T @ y
```

## 计算预测值

〔代码〕
```python
x_array = np.linspace(0,10).reshape(-1,1)
X_array = x_array

y_array_pred = X_array @ b
y_pred = X @ b
```

## 误差向量

〔代码〕
```python
error = y - y_pred
error
```

〔代码〕
```python
# 误差向量的L2范数的平方
error.T @ error
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots(figsize=(5,5))

# 绘制样本数据
ax.scatter(x, y, marker = 'x', color = 'b')

# 绘制回归直线
ax.plot(x_array, y_array_pred, color='r')

# 绘制预测值
ax.scatter(x, y_pred, marker = 'x', color='r')

# 绘制误差
ax.plot(([i for i in x.squeeze()], [i for i in x.squeeze()]),
        ([j for j in y_pred.squeeze()], [j for j in y.squeeze()]),
         c='#FFC000', alpha = 0.5)

# 装饰
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_xlim(0,10)
ax.set_ylim(0,10)
ax.set_xticks(np.arange(11))
ax.set_yticks(np.arange(11))
ax.grid(True, c = '0.8')
ax.set_aspect('equal', 'box')
```

![绘图输出：`LA_10_01_03` 第 18 单元](assets/notebooks/MadeEasy/LA_10_01_03_c18_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_10_02_01.ipynb

Chapter 10

# 二元线性回归
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学的角度实现了**多元线性回归模型的拟合与三维可视化**。我们以二维输入变量 $x_1$ 与 $x_2$ 为例，生成了样本数据并构建回归平面 $\hat{y} = b_0 + b_1 x_1 + b_2 x_2$。下面逐段详细解析其中的数学原理。

---

首先，使用 `np.random.randn` 生成了一个包含 $100$ 个样本的二维输入矩阵 $x_{12} \in \mathbb{R}^{100 \times 2}$，每一行代表一个二维输入向量 $(x_{1i}, x_{2i})$。目标变量 $y \in \mathbb{R}^{100}$ 是通过线性关系生成的，包含高斯噪声项：

$$
y_i = -3 x_{1i} + 2 x_{2i} + 1 + \epsilon_i \quad \text{其中} \quad \epsilon_i \sim \mathcal{N}(0, 0.25^2)
$$

这模拟了真实世界中，因变量 $y$ 是输入变量 $x_1$ 和 $x_2$ 的线性组合，并受微小扰动的情况。

---

接下来构造**设计矩阵** $X \in \mathbb{R}^{100 \times 3}$，每一行是：

$$
X_i = [1, x_{1i}, x_{2i}]
$$

这一步通过在 $x_{12}$ 左侧添加一列常数 $1$ 完成，用以引入截距项 $b_0$，使得回归模型具有形式：

$$
\hat{y} = X \mathbf{b} = b_0 + b_1 x_1 + b_2 x_2
$$

---

然后使用**正规方程（Normal Equation）**求解回归系数向量 $\mathbf{b}$：

$$
\mathbf{b} = (X^\top X)^{-1} X^\top y
$$

这是一种解析解法，基于最小二乘原理，目标是最小化残差平方和：

$$
\min_{\mathbf{b}} \| X \mathbf{b} - y \|_2^2
$$

得出的系数 $\mathbf{b} = [b_0, b_1, b_2]^\top$ 即为最佳拟合的平面参数。

---

随后，构建一个 $10 \times 10$ 的二维网格 $(x_1, x_2)$：

$$
(x_1, x_2) \in [-3, 3] \times [-3, 3]
$$

并将其展平为 $100$ 个二维点，构成 $X_{\text{grid}}$，同样增加一列全 $1$ 用于计算模型预测值：

$$
\hat{y}_{\text{grid}} = X_{\text{grid}} \mathbf{b}
$$

然后将预测值 $\hat{y}_{\text{grid}}$ 重新 reshape 为二维形状，用于绘制回归平面。

---

最后使用 `matplotlib` 的 3D 绘图工具，绘制以下两类图像：

1. 三维散点图：展示原始样本点 $(x_1, x_2, y)$，体现真实分布。
2. 回归线框图：展示拟合出的平面 $\hat{y} = b_0 + b_1 x_1 + b_2 x_2$。

通过这种方式，可以**直观地观察拟合效果**，理解回归平面是如何“穿过”点云，并体现其在三维空间中的“最佳近似”。

---

整体上，这段代码从头构建了一个**二维输入变量的线性回归模型**，并以几何视角展示了线性模型的拟合过程，是线性回归教学中的典型范例。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 创建数据

〔代码〕
```python
# 随机生成数据集
np.random.seed(0)
n_samples = 100
x_12 = np.random.randn(n_samples, 2)
y = -3 * x_12[:,0] + 2 * x_12[:,1] + 1 + 0.25*np.random.randn(n_samples)
```

〔代码〕
```python
# 构造设计矩阵，增加全1列向量
X = np.column_stack((np.ones_like(y), x_12))
```

## 创建线性回归模型并拟合数据

〔代码〕
```python
b = np.linalg.inv(X.T @ X) @ X.T @ y
b
```

## 拟合

〔代码〕
```python
# 生成回归平面的数据点
x1_grid, x2_grid = np.meshgrid(np.linspace(-3, 3, 10), 
                               np.linspace(-3, 3, 10))
X_grid=np.column_stack((x1_grid.flatten(),x2_grid.flatten()))
```

〔代码〕
```python
X_grid = np.column_stack((np.ones_like(X_grid[:,[0]]), X_grid))
# 预测回归平面上的响应变量
y_pred = X_grid @ b
y_pred = y_pred.reshape(x1_grid.shape)
```

## 可视化

〔代码〕
```python
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
# 绘制三维样本散点
ax.scatter(x_12[:,0], x_12[:,1], y, marker = 'x')

# 绘制回归平面
ax.plot_wireframe(x1_grid, x2_grid, y_pred, colors = 'r')

ax.set_xlabel('$x_1$'); ax.set_ylabel('$x_2$')
ax.set_zlabel('y')
ax.set_xlim([-3,3]); ax.set_ylim([-3,3])
ax.set_zlim([-15,15])
ax.set_proj_type('ortho'); ax.view_init(azim=-120, elev=30)
```

![绘图输出：`LA_10_02_01` 第 13 单元](assets/notebooks/MadeEasy/LA_10_02_01_c13_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_10_02_02.ipynb

Chapter 10

# 使用scikit-learn完成二元线性回归
《线性代数》 | 鸢尾花书：数学不难

这段代码完整地实现了一个**二维输入变量的多元线性回归建模与三维可视化过程**。我们从数学角度深入剖析它的意义与实现逻辑，尤其关注数据生成、模型拟合和几何解释。

---

首先，代码通过以下公式生成 $100$ 个带噪声的二维样本数据：

$$
x = \begin{bmatrix} x_{11} & x_{12} \\ x_{21} & x_{22} \\ \vdots & \vdots \\ x_{n1} & x_{n2} \end{bmatrix} \in \mathbb{R}^{n \times 2}, \quad n=100
$$

响应变量 $y$ 是 $x_1, x_2$ 的线性组合加上高斯噪声 $\varepsilon$：

$$
y_i = -3x_{i1} + 2x_{i2} + 1 + \varepsilon_i, \quad \varepsilon_i \sim \mathcal{N}(0, 0.25^2)
$$

这等价于生成一个**真实模型为**

$$
y = \beta_1 x_1 + \beta_2 x_2 + \beta_0 + \varepsilon, \quad \text{其中} \ \beta_1 = -3,\ \beta_2 = 2,\ \beta_0 = 1
$$

---

随后，代码调用 `sklearn.linear_model.LinearRegression` 模型对 $x_1, x_2$ 与 $y$ 之间的关系进行建模。这一步本质上是在求解如下的最小二乘问题：

$$
\min_{\beta_0, \beta_1, \beta_2} \sum_{i=1}^n (y_i - \hat{y}_i)^2, \quad \text{其中} \ \hat{y}_i = \beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2}
$$

其解为解析形式的正规方程：

$$
\boldsymbol{\beta} = (\mathbf{X}^\top \mathbf{X})^{-1} \mathbf{X}^\top \mathbf{y}
$$

其中，$\mathbf{X} \in \mathbb{R}^{n \times 3}$ 是加入截距项后的设计矩阵，每行为 $[1, x_{i1}, x_{i2}]$。在 `sklearn` 中，该过程自动完成，并返回：

- $\texttt{slope} = [\beta_1, \beta_2]$
- $\texttt{intercept} = \beta_0$

它们共同确定了一个**二维平面**在三维空间中的位置和方向。

---

可视化部分的核心思想是通过一个二维网格：

$$
(x_1, x_2) \in [-3, 3] \times [-3, 3]
$$

生成 100 个待预测点 $X_{\text{grid}}$，预测其对应的响应值：

$$
\hat{y}_{\text{grid}} = \beta_0 + \beta_1 x_1 + \beta_2 x_2
$$

最后，将原始样本点和预测得到的回归平面 $\hat{y} = \beta_0 + \beta_1 x_1 + \beta_2 x_2$ 一起绘制在三维坐标系中。

---

总结而言，这段代码实现了如下数学流程：

1. 构造了一个包含噪声的线性模型：$y = -3x_1 + 2x_2 + 1 + \varepsilon$
2. 使用最小二乘方法估计参数 $\hat{\beta}_0, \hat{\beta}_1, \hat{\beta}_2$
3. 将估计得到的回归平面 $\hat{y} = \hat{\beta}_0 + \hat{\beta}_1 x_1 + \hat{\beta}_2 x_2$ 可视化出来

这使我们能够**从三维角度直观理解回归模型的拟合效果**，并验证所学参数与真实生成机制的一致性。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
```

## 创建数据

〔代码〕
```python
# 随机生成数据集
np.random.seed(0)
n_samples = 100
x_12 = np.random.randn(n_samples, 2)
y = -3 * x_12[:,0] + 2 * x_12[:,1] + 1 + 0.25*np.random.randn(n_samples)
```

## 创建线性回归模型并拟合数据

〔代码〕
```python
LR = LinearRegression()
y_predicted = LR.fit(x_12, y)
```

〔代码〕
```python
slope = LR.coef_ # 斜率
intercept = LR.intercept_ # 截距
```

〔代码〕
```python
slope
```

〔代码〕
```python
intercept
```

## 可视化

〔代码〕
```python
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
# 绘制三维样本散点
ax.scatter(x_12[:,0], x_12[:,1], y, marker = 'x')

# 生成回归平面的数据点
x1_grid, x2_grid = np.meshgrid(np.linspace(-3, 3, 10), 
                               np.linspace(-3, 3, 10))
X_grid=np.column_stack((x1_grid.flatten(),x2_grid.flatten()))

# 预测回归平面上的响应变量
y_pred = LR.predict(X_grid)
y_pred = y_pred.reshape(x1_grid.shape)

# 绘制回归平面
ax.plot_wireframe(x1_grid, x2_grid, y_pred, colors = 'r')

ax.set_xlabel('$x_1$'); ax.set_ylabel('$x_2$')
ax.set_zlabel('y')
ax.set_xlim([-3,3]); ax.set_ylim([-3,3])
ax.set_zlim([-15,15])
ax.set_proj_type('ortho'); ax.view_init(azim=-120, elev=30)
```

![绘图输出：`LA_10_02_02` 第 12 单元](assets/notebooks/MadeEasy/LA_10_02_02_c12_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_10_03_01.ipynb

Chapter 10

# 一元多项式回归
《线性代数》 | 鸢尾花书：数学不难

这段代码完整地实现了**一元三次多项式回归**的建模、拟合、预测和可视化过程。下面我们从数学角度详细描述这段代码背后在做什么，并结合公式帮助理解。

---

首先，代码使用 `numpy` 构造了一个二维数据集，表示一组散点数据。输入变量为 $x$，是一个 $8 \times 1$ 的列向量；输出变量为 $y$，是对应的目标值。它们的关系即为我们要拟合的对象。

$$
x = \begin{bmatrix}1 \\ 2 \\ 4 \\ 5 \\ 6 \\ 7 \\ 8 \\ 9 \end{bmatrix}, \quad
y = \begin{bmatrix}1 \\ 7 \\ 8 \\ 6 \\ 5 \\ 2 \\ 2 \\ 4 \end{bmatrix}
$$

为了在一张图上画出平滑的回归曲线，代码使用 `np.linspace` 在区间 $[0, 10]$ 上生成了 101 个点构成的向量 $x_\text{array}$，作为可视化时的横坐标。

---

### 一、设计矩阵构造

为了进行三次多项式回归，代码根据变量 $x$ 构造了一个设计矩阵 $X_\text{poly}$。该设计矩阵包含如下列：

- 第1列：常数项 1，对应偏置 $b_0$
- 第2列：$x$，对应一次项系数 $b_1$
- 第3列：$x^2$，对应二次项系数 $b_2$
- 第4列：$x^3$，对应三次项系数 $b_3$

因此，设计矩阵的数学形式为：

$$
X = 
\begin{bmatrix}
1 & x_1 & x_1^2 & x_1^3 \\
1 & x_2 & x_2^2 & x_2^3 \\
\vdots & \vdots & \vdots & \vdots \\
1 & x_n & x_n^2 & x_n^3 \\
\end{bmatrix}
$$

其中 $n = 8$ 是样本个数。

---

### 二、最小二乘法求解参数

代码使用正规方程（Normal Equation）求解最小二乘解：

$$
\mathbf{b} = (X^\top X)^{-1} X^\top y
$$

向量 $\mathbf{b}$ 为模型参数，包含了常数项 $b_0$ 和多项式系数 $b_1, b_2, b_3$，即：

$$
\mathbf{b} = 
\begin{bmatrix}
b_0 \\
b_1 \\
b_2 \\
b_3
\end{bmatrix}
$$

---

### 三、模型拟合与预测

用训练集数据 $X_\text{poly}$ 去预测回归值：

$$
\hat{y} = X_\text{poly} \cdot \mathbf{b}
$$

同时，为绘制回归曲线，需要对 101 个新的点 $x_\text{array}$ 执行相同的特征扩展，并构造矩阵 $X_{\text{array, poly}}$，结构与 $X_\text{poly}$ 相同。然后执行：

$$
\hat{y}_{\text{array}} = X_{\text{array, poly}} \cdot \mathbf{b}
$$

这样就得到一条连续平滑的回归曲线，用于图形展示。

---

### 四、图形可视化

最后，代码使用 `matplotlib` 进行绘图，主要展示了三类内容：

1. 原始数据点（蓝色叉号）
2. 模型预测点 $\hat{y}$（红色叉号）
3. 真实值和预测值之间的误差线（黄色透明线段）

此外，通过画出 $(x_\text{array}, \hat{y}_\text{array})$ 的连续点连接线，得到红色的三次回归曲线。

为了增强几何直观性，图像设置了相等比例，网格、坐标轴刻度均对称，确保读者能直观理解模型是如何拟合这些数据点的。

---

### 总结

从数学视角看，这段代码通过将输入数据 $x$ 构造为多项式特征矩阵 $X$，并利用正规方程求解最小二乘解 $\mathbf{b}$，实现了一个完整的三次多项式回归建模过程。其核心是把非线性的回归问题转化为线性模型在高维特征空间上的线性拟合过程。整个过程体现了**线性模型 + 非线性特征变换 = 非线性拟合能力**这一关键思想。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 构造数据

〔代码〕
```python
data = np.array([[1, 1],
                 [2, 7],
                 [4, 8],
                 [5, 6],
                 [6, 5],
                 [7, 2],
                 [8, 2],
                 [9, 4]])
x = data[:,[0]]
y = data[:,[1]]
```

〔代码〕
```python
# 用于绘制回归曲线
x_array = np.linspace(0,10,101).reshape(-1,1)
```

## 设计矩阵

〔代码〕
```python
degree = 3 # 设定阶数

# 增加不同阶数的数据
X_poly = [x**d for d in range(1, degree + 1)]
X_poly = np.hstack(X_poly)

# 最左侧加一列全1
X_poly = np.hstack([np.ones_like(x), X_poly])
```

〔代码〕
```python
X_poly
```

## 求解模型

〔代码〕
```python
b = np.linalg.inv(X_poly.T @ X_poly) @ X_poly.T @ y
b
```

〔代码〕
```python
# 提取参数
coef = b[1:,:]
intercept = b[0,:]
```

〔代码〕
```python
intercept
```

〔代码〕
```python
coef[0][0]
```

## 拟合

〔代码〕
```python
y_poly_pred = X_poly @ b
y_poly_pred
```

〔代码〕
```python
X_array_poly = [x_array**d for d in range(1, degree + 1)]
X_array_poly = np.hstack(X_array_poly)
X_array_poly = np.hstack([np.ones_like(x_array), X_array_poly])  # 最左侧加一列全1
```

〔代码〕
```python
# 多项式回归曲线纵轴预测值
y_array_pred = X_array_poly @ b
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots(figsize=(5,5))

# 绘制散点图
ax.scatter(x, y, marker = 'x', color = 'b')
ax.scatter(x, y_poly_pred, marker = 'x', color='r')

# 绘制误差
data_ = np.column_stack([x,y_poly_pred])
ax.plot(([i for (i,j) in data_], [i for (i,j) in data]),
        ([j for (i,j) in data_], [j for (i,j) in data]),
         c='#FFC000', alpha = 0.5)

# 绘制回归曲线
ax.plot(x_array, y_array_pred, color='r')
ax.set_title('Degree = %d' % degree)

ax.set_aspect('equal', adjustable='box')
ax.set_xticks(np.arange(11))
ax.set_yticks(np.arange(11))
ax.set_xlim(0,10)
ax.grid(True, c = '0.8')
ax.set_ylim(0,10)
```

![绘图输出：`LA_10_03_01` 第 20 单元](assets/notebooks/MadeEasy/LA_10_03_01_c20_1.png)

## 回归解析式

〔代码〕
```python
equation = '$y = {:.3f}'.format(intercept[0])
for j in range(0, len(coef[:,0])):
    equation += ' + {:.3f}x^{}'.format(coef[j][0], j+1)
equation += '$'
equation = equation.replace("+ -", "-")
print(equation)
print(str(b))
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_10_03_02.ipynb

Chapter 10

# 使用scikit-learn完成一元多项式回归
《线性代数》 | 鸢尾花书：数学不难

这段代码完整地实现了**一元八次多项式回归**的训练、预测与可视化过程，核心思想是在一维自变量 $x$ 上构造高阶多项式特征，并使用线性回归进行拟合。本质上，它利用了**特征升维 + 线性模型 = 非线性拟合能力增强**这一思路。我们从数学角度逐步解释每部分在做什么。

---

首先，代码读取了一组二维数据点，并将其分成输入 $x$ 和输出 $y$。形式如下：

$$
x = \begin{bmatrix} 1 \\ 2 \\ 4 \\ 5 \\ 6 \\ 7 \\ 8 \\ 9 \end{bmatrix}, \quad
y = \begin{bmatrix} 1 \\ 7 \\ 8 \\ 6 \\ 5 \\ 2 \\ 2 \\ 4 \end{bmatrix}
$$

---

### 一、特征构造（Polynomial Features）

设定多项式阶数为 $8$，通过 `PolynomialFeatures(degree=8)` 构造一个新的设计矩阵 $X_{\text{poly}}$，其每一行包含如下内容：

$$
X_{\text{poly}} = 
\begin{bmatrix}
1 & x & x^2 & x^3 & \dots & x^8
\end{bmatrix}
$$

例如，对于 $x = 2$，构造出的特征向量为：

$$
[1, 2, 4, 8, 16, 32, 64, 128, 256]
$$

因此，对于每个样本点，特征维度从原来的 $1$ 升到了 $9$。这一步的核心是将原始一维变量 $x$ 投射到高维的特征空间中，使模型具有拟合复杂曲线的能力。

---

### 二、模型训练（最小二乘线性回归）

使用 `LinearRegression()` 对构造出的特征进行拟合，目标是最小化平方误差，即求解以下最优化问题：

$$
\min_{\mathbf{b}} \| X_{\text{poly}} \cdot \mathbf{b} - y \|^2
$$

其解析解为正规方程形式：

$$
\mathbf{b} = (X^\top X)^{-1} X^\top y
$$

这里 $\mathbf{b}$ 是一个 $9 \times 1$ 的参数向量：

$$
\mathbf{b} = 
\begin{bmatrix}
b_0 \\ b_1 \\ b_2 \\ \dots \\ b_8
\end{bmatrix}
$$

回归预测值为：

$$
\hat{y} = X_{\text{poly}} \cdot \mathbf{b}
$$

---

### 三、预测与可视化

为了绘制回归曲线，代码在区间 $[0,10]$ 上生成了101个等距点，并用训练好的模型对这些点进行预测：

$$
\hat{y}_{\text{curve}} = \text{poly\_reg.predict}(X_{\text{array}})
$$

其中 $X_{\text{array}}$ 是新的输入点构造成的多项式特征。

最终图像中：

- 蓝色叉号为原始数据点 $(x_i, y_i)$；
- 红色叉号为预测点 $(x_i, \hat{y}_i)$；
- 黄色半透明线段连接真实值与预测值，表示残差；
- 红色曲线为八次多项式拟合出的函数图像。

---

### 四、模型表达式（回归公式）

回归系数保存在 `coef` 中，常数项为 `intercept`，它们共同构成了最终回归模型的表达式：

$$
\hat{y} = b_0 + b_1 x + b_2 x^2 + \cdots + b_8 x^8
$$

代码将其格式化为 LaTeX 形式，并打印如下公式：

```python
y = 0.518 + 3.733x - 3.695x^2 + 1.082x^3 - 0.123x^4 + ...
```

注意：由于模型是高阶多项式，它的表达能力极强，可以拟合各种非线性趋势，但也容易出现“过拟合”，即模型过度追踪训练数据，导致泛化能力下降。

---

### 总结

从数学视角看，这段代码实现了将一元非线性问题通过高阶多项式特征转化为线性模型，并通过最小二乘法拟合参数，从而完成对数据的建模。高阶多项式提供了强大的拟合能力，图像展示也很好地体现了拟合精度与模型复杂度之间的平衡关系。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
```

〔代码〕
```python
data = np.array([[1, 1],
                 [2, 7],
                 [4, 8],
                 [5, 6],
                 [6, 5],
                 [7, 2],
                 [8, 2],
                 [9, 4]])
x = data[:,[0]]
y = data[:,[1]]
```

## 回归模型

〔代码〕
```python
x_array = np.linspace(0,10,101).reshape(-1,1)
```

〔代码〕
```python
degree_idx = 8
poly = PolynomialFeatures(degree = degree_idx)
X_poly = poly.fit_transform(x.reshape(-1, 1))
```

〔代码〕
```python
# 训练线性回归模型
poly_reg = LinearRegression()
poly_reg.fit(X_poly, y)
y_poly_pred = poly_reg.predict(X_poly)
data_ = np.column_stack([x,y_poly_pred])

y_array_pred = poly_reg.predict(
                   poly.fit_transform(x_array))
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots(figsize=(5,5))

# 绘制散点图
ax.scatter(x, y, marker = 'x', color = 'b')
ax.scatter(x, y_poly_pred, marker = 'x', color='r')

ax.plot(([i for (i,j) in data_], [i for (i,j) in data]),
        ([j for (i,j) in data_], [j for (i,j) in data]),
         c='#FFC000', alpha = 0.5)

ax.plot(x_array, y_array_pred, color='r')
ax.set_title('Degree = %d' % degree_idx)

# 提取参数
coef = poly_reg.coef_
intercept = poly_reg.intercept_
# 回归解析式

ax.set_aspect('equal', adjustable='box')
ax.set_xticks(np.arange(11))
ax.set_yticks(np.arange(11))
ax.set_xlim(0,10)
ax.grid(True, c = '0.8')
ax.set_ylim(0,10)
```

![绘图输出：`LA_10_03_02` 第 10 单元](assets/notebooks/MadeEasy/LA_10_03_02_c10_1.png)

〔代码〕
```python
equation = '$y = {:.3f}'.format(intercept[0])
for j in range(1, len(coef[0])):
    equation += ' + {:.3f}x^{}'.format(coef[0][j], j)
equation += '$'
equation = equation.replace("+ -", "-")
print(equation)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_11_01_01.ipynb

Chapter 11

# 特征值分解
《线性代数》 | 鸢尾花书：数学不难

这段代码从头到尾，围绕**矩阵的特征值分解（Eigendecomposition）**展开，辅以几何可视化手段，展示了矩阵 $A$ 如何将单位圆变换为一个椭圆，并指出该椭圆的主轴方向即为 $A$ 的特征向量，主轴的长度则由特征值决定。

---

首先，定义了一个对称实矩阵：

$$
A = \begin{bmatrix} 1.25 & -0.75 \\ -0.75 & 1.25 \end{bmatrix}
$$

这是一个 $2\times 2$ 的对称矩阵，其特征值必为实数，特征向量可以正交化。

接着使用 `np.linalg.eig(A)` 对矩阵 $A$ 进行特征值分解，得到两个部分：

- $V$：由两个特征向量 $v_1, v_2$ 组成的矩阵，满足 $A v_i = \lambda_i v_i$。
- $\Lambda$：一个对角矩阵，包含对应的特征值 $\lambda_1, \lambda_2$：

$$
\Lambda = \operatorname{diag}(\lambda_1, \lambda_2), \quad
A = V \Lambda V^{-1}
$$

然后，分别提取了第一组和第二组特征值与特征向量，并验证了：

$$
A v_1 = \lambda_1 v_1, \quad A v_2 = \lambda_2 v_2
$$

这验证了特征值分解的定义。

---

下面是几何可视化部分。

首先，构造单位圆上 721 个点：

$$
(x_1, x_2) = (\cos\theta, \sin\theta), \quad \theta \in [0, 2\pi]
$$

这些点组成单位圆：

$$
\text{unit\_circle} = \left[ \begin{array}{c}
\cos\theta_1 \ \sin\theta_1 \\
\cos\theta_2 \ \sin\theta_2 \\
\vdots \\
\cos\theta_n \ \sin\theta_n \\
\end{array} \right]
$$

接着对单位圆中的每个点应用线性变换 $A$，即对每个点 $x$ 计算 $Ax$，几何上是将单位圆通过 $A$ 线性变换为一个椭圆。变换形式为右乘 $A^\top$：

$$
A_{\text{unit circle}} = \text{unit\_circle} \cdot A^\top
$$

注意是 $A^\top$，因为 NumPy 中是按行操作的。

---

然后绘制两个主要内容：

1. 原始单位圆（虚线）
2. 被 $A$ 变换后的椭圆（虚线）

除此之外，还绘制了：

- 特征向量 $v_1, v_2$（从原点出发的箭头）
- 对应的变换结果 $A v_1, A v_2$

由于特征向量在变换后只是被“拉伸”或“压缩”，方向保持不变，因此箭头 $v_i$ 和 $A v_i$ 是共线的。这种共线现象是特征向量的核心几何性质：

$$
A v_i = \lambda_i v_i \quad \Rightarrow \quad A \text{作用在} v_i \text{上仅改变其长度，不改变方向}
$$

---

最终图形展示：

- 原始单位圆被 $A$ 拉伸成椭圆
- 椭圆的主轴方向是 $A$ 的两个特征向量
- 椭圆的半轴长度是对应特征值的大小

这体现了特征值分解在几何中的作用：它告诉我们一个对称矩阵在空间中“变形”的本质结构，是将单位圆**沿着特征向量方向拉伸/压缩**，拉伸系数就是对应的特征值。

---

总的来说，这段代码用图像揭示了以下数学思想：

- 线性变换 $A$ 如何作用于整个空间（特别是单位圆）
- 特征值/特征向量的几何意义
- 实对称矩阵总能正交对角化，所形成的椭圆主轴是特征向量方向

它是连接**代数结构**（$A = V\Lambda V^{-1}$）与**几何直观**（椭圆、方向、长度）的经典例子。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt
```

## 构造矩阵

〔代码〕
```python
A = np.array([[1.25,-0.75],
              [-0.75,1.25]])
```

## 特征值分解

〔代码〕
```python
lambdas, V = np.linalg.eig(A)
```

〔代码〕
```python
lambdas
```

〔代码〕
```python
Lambda = np.diag(lambdas)
Lambda
```

## 第一组特征值、特征向量

〔代码〕
```python
# 特征值
lambda_1 = lambdas[0]
lambda_1
```

〔代码〕
```python
# 特征向量
v_1 = V[:,[0]]
v_1
```

〔代码〕
```python
A @ v_1
```

〔代码〕
```python
lambda_1 * v_1
```

## 第二组特征值、特征向量

〔代码〕
```python
# 特征值
lambda_2 = lambdas[1]
lambda_2
```

〔代码〕
```python
# 特征向量
v_2 = V[:,[1]]
v_2
```

〔代码〕
```python
A @ v_2
```

〔代码〕
```python
lambda_2 * v_2
```

## 特征值分解

〔代码〕
```python
V @ Lambda @ np.linalg.inv(V)
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots()  

theta_array = np.linspace(0,2*np.pi,721)
# 极坐标到直角坐标
x1_array = np.cos(theta_array)
x2_array = np.sin(theta_array)
unit_circle = np.column_stack([x1_array,x2_array])

A_unit_circle = unit_circle @ A.T # A线性变换
A_v1 = A@v_1
A_v2 = A@v_2

# 第一特征向量
plt.quiver(0, 0, A_v1[0], A_v1[1], 
           angles='xy', scale_units='xy', 
           scale=1, color='#FF00CF', zorder = 1e5)
plt.quiver(0, 0, v_1[0], v_1[1], 
           angles='xy', scale_units='xy', 
           scale=1, color='#FF00CF', zorder = 1e5)

# 第二特征向量
plt.quiver(0, 0, A_v2[0], A_v2[1], 
           angles='xy', scale_units='xy', 
           scale=1, color='#FFBD00', zorder = 1e5)
plt.quiver(0, 0, v_2[0], v_2[1], 
           angles='xy', scale_units='xy', 
           scale=1, color='#FFBD00', zorder = 1e5)

# 绘制变换前后单位圆
plt.plot(A_unit_circle[:,0],A_unit_circle[:,1], c = 'k', ls = '--')
plt.plot(unit_circle[:,0],unit_circle[:,1], c = 'k', ls = '--')

# 装饰
plt.axvline(x=0, color='k', zorder=0)
plt.axhline(y=0, color='k', zorder=0)
ax.tick_params(axis='both', which='both', length=0, labelbottom=False, labelleft=False)
ax.set_aspect(1)
lim = 2; ax.set_xlim([-lim, lim]); ax.set_ylim([-lim, lim])
plt.xticks(np.arange(-lim, lim)); plt.yticks(np.arange(-lim, lim))
ax.grid(linestyle='--', linewidth=0.15, color=[0.8, 0.8, 0.8])  # 添加网格
```

![绘图输出：`LA_11_01_01` 第 23 单元](assets/notebooks/MadeEasy/LA_11_01_01_c23_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_12_01_01.ipynb

Chapter 12

# 数据矩阵分析
《线性代数》 | 鸢尾花书：数学不难

这段代码完整地展示了从**原始数据读取、预处理、中心化、标准化到协方差矩阵与相关系数矩阵的构建与可视化**的全过程，涉及了多个线性代数核心概念。下面从数学角度详细分段解析：

---

$1.$ **数据矩阵构建与可视化**

代码首先加载鸢尾花数据集的前四列，构成一个 $n \times 4$ 的数据矩阵 $X$，其中 $n = 150$，每行代表一朵花，每列分别表示萼片长度、萼片宽度、花瓣长度、花瓣宽度，单位均为厘米。

$$
X = \begin{bmatrix}
x_{11} & x_{12} & x_{13} & x_{14} \\
x_{21} & x_{22} & x_{23} & x_{24} \\
\vdots & \vdots & \vdots & \vdots \\
x_{n1} & x_{n2} & x_{n3} & x_{n4}
\end{bmatrix}
$$

通过 `heatmap` 和 `pairplot`，直观展现了数据的整体分布和特征间的成对关系。

---

$2.$ **均值计算与质心绘制**

定义均值向量（质心）$\mu$：

$$
\mu = \frac{1}{n} \sum_{i=1}^n x_i = \frac{1}{n} \mathbf{1}^T X
$$

其中 $\mathbf{1}$ 是 $n \times 1$ 的全 1 列向量。均值作为质心，用红色叉号标记在每个特征二维投影的散点图中。

---

$3.$ **中心化操作（去除均值）**

对原始数据中心化，得到 $X_{\text{demean}}$：

$$
X_{\text{demean}} = X - \mathbf{1} \mu
$$

中心化后，所有特征的均值为 0，即：

$$
\frac{1}{n} \sum_{i=1}^n (x_i - \mu) = 0
$$

这一步是后续协方差计算和PCA分析的基础。

---

$4.$ **协方差矩阵计算**

协方差矩阵 $\Sigma$ 是中心化矩阵与自身的归一化乘积：

$$
\Sigma = \frac{1}{n - 1} X_{\text{demean}}^T X_{\text{demean}}
$$

$\Sigma$ 是一个 $4 \times 4$ 对称矩阵，其第 $i, j$ 项表示第 $i$ 个特征与第 $j$ 个特征之间的协方差，单位是 $\text{cm}^2$。

---

$5.$ **方差与标准差**

方差为协方差矩阵的对角元素：

$$
\text{Var}(x_i) = \Sigma_{ii}
$$

标准差为其平方根：

$$
\text{Std}(x_i) = \sqrt{\Sigma_{ii}}
$$

再将标准差构成对角矩阵 $D$：

$$
D = \text{diag}(\text{Std}(x_1), \dots, \text{Std}(x_4))
$$

---

$6.$ **标准化处理**

将中心化矩阵右乘标准差矩阵的逆，得到标准化矩阵 $Z$：

$$
Z = X_{\text{demean}} D^{-1}
$$

标准化后，每一列特征的均值为0，标准差为1，得到无单位（unitless）特征数据，便于比较不同量纲的特征。

---

$7.$ **标准化后协方差矩阵**

标准化后的协方差矩阵变成相关性矩阵：

$$
Z^T Z / (n - 1) = P
$$

每个元素 $P_{ij}$ 表示标准化后的第 $i$ 与第 $j$ 特征之间的皮尔逊相关系数，取值范围为 $[-1, 1]$，是对协方差的归一化。

---

$8.$ **相关性矩阵与可视化**

最后通过 `X_df.corr()` 直接计算相关性矩阵 $P$，该矩阵等价于标准化数据的协方差矩阵，即：

$$
P = \frac{\text{Cov}(x_i, x_j)}{\text{Std}(x_i)\text{Std}(x_j)}
$$

相关系数矩阵通过热图展示，便于观察特征之间的线性强相关性或负相关性。

---

总结来说，这段代码是线性代数中围绕数据矩阵 $X$ 进行的一系列变换与分析操作：均值（质心）计算、中心化、协方差构建、标准差矩阵、标准化处理与相关性评估，构成主成分分析（PCA）等技术的数学基础。

## 初始化

〔代码〕
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
```

## 导入鸢尾花数据集

〔代码〕
```python
X_df_iris = pd.read_pickle('X_df_iris.pkl')
```

〔代码〕
```python
X_df_iris.head()
```

〔代码〕
```python
X_df_iris.tail()
```

〔代码〕
```python
X_df_iris.columns
```

## 处理数据

〔代码〕
```python
# 只取前四特征列，忽略标签列
X_df = X_df_iris.iloc[:,:4]

# 修改列名称
X_df.columns = ['Sepal length (cm)', 
                'Sepal width (cm)', 
                'Petal length (cm)', 
                'Petal width (cm)']
```

〔代码〕
```python
X_df.head()
```

## 可视化

〔代码〕
```python
fig, ax = plt.subplots(figsize = (3,6))
sns.heatmap(X_df.iloc[:,0:4], ax = ax, 
            # vmin = 0.2, vmax = -0.2,
            yticklabels = [],
            annot=False,
            cmap = 'viridis', 
            square = False,
            cbar_kws={'shrink': 0.5})
```

![绘图输出：`LA_12_01_01` 第 13 单元](assets/notebooks/MadeEasy/LA_12_01_01_c13_1.png)

〔代码〕
```python
# 成对特征散点图
sns.pairplot(X_df, diag_kind = 'kde')
```

![绘图输出：`LA_12_01_01` 第 14 单元](assets/notebooks/MadeEasy/LA_12_01_01_c14_1.png)

## 均值

〔代码〕
```python
mean_X = X_df.mean()
mean_X
```

〔代码〕
```python
n = len(X_df)
all_ones_n = np.ones((n,1))
```

〔代码〕
```python
all_ones_n.T @ X_df
```

〔代码〕
```python
all_ones_n.T @ X_df/n
```

〔代码〕
```python
# 成对特征散点图
g = sns.pairplot(X_df)

# 在每个子图上画上质心
for i in range(len(g.axes)):         # 遍历行
    for j in range(len(g.axes)):     # 遍历列
        if i != j:  # 只在非对角线图上添加（对角线是分布图）
            ax = g.axes[i, j]
            ax.scatter(mean_X.iloc[j], mean_X.iloc[i], 
                       color='red', marker='x', s=188, zorder=5)
            ax.axhline(y = mean_X.iloc[i], c = 'r', ls = '--')
            ax.axvline(x = mean_X.iloc[j], c = 'r', ls = '--')

        else:
            ax = g.axes[i, j]
            ax.axvline(x = mean_X.iloc[j], c = 'r', ls = '--')
```

![绘图输出：`LA_12_01_01` 第 20 单元](assets/notebooks/MadeEasy/LA_12_01_01_c20_0.png)

## 中心化

〔代码〕
```python
X_df_demean = X_df - X_df.mean()
X_df_demean.columns = ['Sepal length, demean (cm)', 
                       'Sepal width, demean (cm)', 
                       'Petal length, demean (cm)', 
                       'Petal width, demean (cm)']
```

〔代码〕
```python
mean_X_demean = X_df_demean.mean()
mean_X_demean
```

〔代码〕
```python
fig, ax = plt.subplots(figsize = (3,6))
sns.heatmap(X_df_demean, ax = ax, 
            yticklabels = [],
            annot=False,
            cmap = 'viridis', 
            square = False,
            cbar_kws={'shrink': 0.5})
```

![绘图输出：`LA_12_01_01` 第 24 单元](assets/notebooks/MadeEasy/LA_12_01_01_c24_1.png)

〔代码〕
```python
# 成对特征散点图`
g = sns.pairplot(X_df_demean)

# 在每个子图上画上质心
for i in range(len(g.axes)):         # 遍历行
    for j in range(len(g.axes)):     # 遍历列
        if i != j:  # 只在非对角线图上添加（对角线是分布图）
            ax = g.axes[i, j]
            ax.scatter(mean_X_demean.iloc[j], mean_X_demean.iloc[i], 
                       color='red', marker='x', s=188, zorder=5)
```

![绘图输出：`LA_12_01_01` 第 25 单元](assets/notebooks/MadeEasy/LA_12_01_01_c25_0.png)

## 协方差矩阵

〔代码〕
```python
Sigma = X_df.cov()
Sigma.columns = Sigma.columns.str.replace(' (cm)', '', regex=False)
Sigma.index = Sigma.index.str.replace(' (cm)', '', regex=False)
Sigma
```

〔代码〕
```python
Sigma
```

〔代码〕
```python
X_df_demean.T @ X_df_demean/(n-1)
```

〔代码〕
```python
fig, ax = plt.subplots(figsize = (3,3))
sns.heatmap(Sigma, ax = ax, 
            annot=True,
            cmap = 'viridis', 
            square = True)
# 数值的单位是 cm**2
```

![绘图输出：`LA_12_01_01` 第 30 单元](assets/notebooks/MadeEasy/LA_12_01_01_c30_1.png)

## 方差、标准差

〔代码〕
```python
variance = np.diag(Sigma)
variance
```

〔代码〕
```python
std = np.sqrt(variance)
std
```

## 标准化

〔代码〕
```python
D = np.diag(std)
D
```

〔代码〕
```python
fig, ax = plt.subplots(figsize = (3,3))
sns.heatmap(D, ax = ax, 
            annot=True,
            cmap = 'viridis', 
            square = True)
# 数值的单位是 cm**2
```

![绘图输出：`LA_12_01_01` 第 36 单元](assets/notebooks/MadeEasy/LA_12_01_01_c36_0.png)

〔代码〕
```python
Z_df = (X_df - X_df.mean()) @ np.linalg.inv(D)
Z_df.columns = ['Sepal length, standardized', 
                'Sepal width, standardized', 
                'Petal length, standardized', 
                'Petal width, standardized']
```

〔代码〕
```python
fig, ax = plt.subplots(figsize = (3,6))
sns.heatmap(Z_df, ax = ax, 
            yticklabels = [],
            annot=False,
            cmap = 'viridis', 
            square = False,
            cbar_kws={'shrink': 0.5})
```

![绘图输出：`LA_12_01_01` 第 38 单元](assets/notebooks/MadeEasy/LA_12_01_01_c38_0.png)

〔代码〕
```python
Z_df.head()
```

〔代码〕
```python
mean_Z = Z_df.mean()
mean_Z
```

〔代码〕
```python
Z_df.cov()
```

〔代码〕
```python
# 成对特征散点图
g = sns.pairplot(Z_df, diag_kind = 'kde')

# 在每个子图上画上质心
for i in range(len(g.axes)):         # 遍历行
    for j in range(len(g.axes)):     # 遍历列
        if i != j:  # 只在非对角线图上添加（对角线是分布图）
            ax = g.axes[i, j]
            ax.scatter(mean_Z.iloc[j], mean_Z.iloc[i], 
                       color='red', marker='x', s=188, zorder=5)
```

![绘图输出：`LA_12_01_01` 第 42 单元](assets/notebooks/MadeEasy/LA_12_01_01_c42_0.png)

## 线性相关性系数矩阵

〔代码〕
```python
P = X_df.corr()
P.columns = P.columns.str.replace(' (cm)', '', regex=False)
P.index = P.index.str.replace(' (cm)', '', regex=False)
P
```

〔代码〕
```python
fig, ax = plt.subplots(figsize = (3,3))
sns.heatmap(P, ax = ax, 
            annot=True,
            cmap = 'viridis', 
            square = True)
```

![绘图输出：`LA_12_01_01` 第 45 单元](assets/notebooks/MadeEasy/LA_12_01_01_c45_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_12_02_01.ipynb

Chapter 12

# 椭圆视角看主成分分析
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度展示了**二维高斯分布样本的生成、马氏距离的等高线图绘制、数据中心化、协方差矩阵特征值分解、以及在不同方向上的线性投影效果**，结合可视化，揭示主成分分析（PCA）背后的核心思想。下面分段讲解代码背后的数学逻辑：

---

$数据生成$  
代码首先从二维高斯分布中采样 $300$ 个样本点，均值向量为 $\mu = [4, 3]$，协方差矩阵为  
$$
\Sigma = \begin{bmatrix} 1 & 0.5 \\ 0.5 & 1 \end{bmatrix}
$$  
生成的数据服从 $X \sim \mathcal{N}(\mu, \Sigma)$，即一个形状为椭圆的二维正态分布数据云。变量 `data` 存储的是这些二维样本。

---

$马氏距离计算$  
接着定义了一个函数用于计算马氏距离。马氏距离度量的是一个点 $x$ 到中心 $\mu$ 的距离，考虑了变量之间的协方差结构，其定义为：  
$$
D_M(x) = \sqrt{(x - \mu)^T \Sigma^{-1} (x - \mu)}
$$  
代码中通过 `cov_inv = np.linalg.inv(cov)` 计算协方差矩阵的逆，然后对网格上的每一个点计算其到中心点的马氏距离，并绘制等高线。等高线为马氏距离的等值线，表示距离中心 $\mu$ 相同的点组成的集合，这在二维空间下形成的是一组椭圆线，形状由 $\Sigma$ 决定。

---

$二维数据与马氏距离可视化$  
在第一个图中，绘制了：
- 马氏距离的等高线（以 $\mu$ 为中心）
- 实际生成的数据点（黑色圆点）
- 中心点横纵坐标线（以 $\mu$ 为交点）

这一步展现的是数据分布在原坐标系下的几何特征，特别是协方差矩阵决定的“椭圆形状”。

---

$中心化$  
通过将原始数据减去其均值 $\mu$，实现了数据的中心化：  
$$
X_c = X - \mu
$$  
这一步在几何上相当于将整个数据云平移，使其质心移动到原点 $(0,0)$。中心化不会改变数据的协方差结构和马氏距离等值线的形状。代码在新的图中重新绘制了中心化后的数据分布和马氏距离等高线，展示了“椭圆”如何围绕原点分布。

---

$协方差矩阵特征值分解$  
之后，代码对协方差矩阵 $\Sigma$ 进行特征值分解：  
$$
\Sigma = V \Lambda V^{-1}
$$  
其中：
- $V$ 是协方差矩阵的特征向量矩阵，每一列是一个方向向量
- $\Lambda$ 是对角矩阵，包含对应的特征值，反映每个方向的方差大小

这一步揭示了马氏距离等高线（椭圆）轴线的方向（特征向量）和长度（特征值）。

---

$在方向 v_1 上投影$  
代码定义一个角度为 $45^\circ$ 的单位向量 $v_1$：
$$
v_1 = \begin{bmatrix} \cos(\pi/4) \\ \sin(\pi/4) \end{bmatrix}
$$  
然后构造一个投影矩阵：
$$
T_1 = v_1 v_1^T
$$  
每个中心化样本 $x$ 投影到该方向上得到：
$$
z = x^T v_1
$$  
这是在该方向上进行一次线性投影的标准做法。最后将一维投影结果映射回二维平面，用于可视化投影点与原点的连线，从而展现数据在该方向的“压缩”效果。

---

$在方向 v_2 上投影$  
同理，第二部分定义了另一个方向 $v_2$，其角度为 $-45^\circ$，重复上述投影过程。这一步的目的是比较两个方向的投影效果，展示不同投影方向对数据压缩程度的影响。

---

$几何意义总结$  
整个代码组合在一起展现了主成分分析的核心思想：  
- 通过协方差矩阵 $\Sigma$ 获得数据主要变化方向（特征向量）
- 不同方向的投影会导致不同程度的信息保留
- 方向对应的特征值越大，说明该方向上的数据变化越大，投影效果越好

换句话说，主成分分析实际上寻找的是使数据投影后方差最大的方向，而马氏距离提供了一种自然的方式度量不同方向的数据“形状”。

## 初始化

〔代码〕
```python
import numpy as np
import matplotlib.pyplot as plt 
import pandas as pd  
import seaborn as sns 
from scipy.stats import multivariate_normal
```

## 创建二维数据

〔代码〕
```python
np.random.seed(0)
mean = [4, 3]
cov = [[1, 0.5], 
       [0.5, 1]]
data = np.random.multivariate_normal(mean, cov, 300)
cov_used = np.array(cov) 
# 注意，准确来说，cov_used应该通过data计算
```

## 马氏距离自定义函数

〔代码〕
```python
def mahalanobis_distance(x, mean, cov_inv):
    delta = x - mean
    return np.sqrt(np.dot(np.dot(delta, cov_inv), delta.T))
```

## 网格数据

〔代码〕
```python
x, y = np.meshgrid(
            np.linspace(0,10, 100),
            np.linspace(0,10, 100),)
pos = np.c_[x.ravel(), y.ravel()]
```

## 计算马氏距离

〔代码〕
```python
cov_inv = np.linalg.inv(cov_used)

Mahal_dd = np.diag((pos - mean) @ cov_inv @ (pos - mean).T)
Mahal_dd = np.sqrt(Mahal_dd)
Mahal_dd = np.reshape(Mahal_dd,x.shape)
```

## 可视化二维散点数据

〔代码〕
```python
fig, ax = plt.subplots(figsize = (6,6))

# 绘制马氏距离等高线
plt.contourf(x, y, Mahal_dd, cmap='YlGnBu_r', levels=np.linspace(0,3,13))

# 绘制样本数据散点
ax = sns.scatterplot(x=data[:,0], y=data[:,1], 
                     marker = 'o', zorder = 1e3, 
                     color = 'k', size = 3)

ax.axvline(x = 0, c = 'k')
ax.axhline(y = 0, c = 'k')
ax.axvline(x = data[:,0].mean(), c = 'k')
ax.axhline(y = data[:,1].mean(), c = 'k')
ax.axis('scaled')
ax.set_xbound(lower = 0, upper = 8)
ax.set_ybound(lower = 0, upper = 6)
ax.xaxis.set_ticks([])
ax.yaxis.set_ticks([])
```

![绘图输出：`LA_12_02_01` 第 13 单元](assets/notebooks/MadeEasy/LA_12_02_01_c13_1.png)

## 中心化数据

〔代码〕
```python
Xc = data - mean
```

〔代码〕
```python
fig, ax = plt.subplots(figsize = (6,6))

# 绘制马氏距离等高线
plt.contourf(x-mean[0], y-mean[1], Mahal_dd, cmap='YlGnBu_r', levels=np.linspace(0,3,13))

# 绘制样本数据散点
ax = sns.scatterplot(x=Xc[:,0], y=Xc[:,1], 
                     marker = 'o', zorder = 1e3, 
                     color = 'k', size = 3)

ax.axvline(x = 0, c = 'k')
ax.axhline(y = 0, c = 'k')
ax.axvline(x = data[:,0].mean(), c = 'k')
ax.axhline(y = data[:,1].mean(), c = 'k')
ax.axis('scaled')
ax.set_xbound(lower = -4, upper = 4)
ax.set_ybound(lower = -3, upper = 3)
ax.xaxis.set_ticks([])
ax.yaxis.set_ticks([])
```

![绘图输出：`LA_12_02_01` 第 16 单元](assets/notebooks/MadeEasy/LA_12_02_01_c16_1.png)

## 特征值分解

〔代码〕
```python
eig_values, V = np.linalg.eig(cov)
```

〔代码〕
```python
eig_values
```

〔代码〕
```python
V
```

〔代码〕
```python
Lambda = np.diag(eig_values)
Lambda
```

## 投影

〔代码〕
```python
theta = np.pi/4
v1 = np.array([[np.cos(theta)],
               [np.sin(theta)]])

T1 = v1@v1.T
z1_1D = Xc@v1
# 一次投影，得到投影点在v1向量上坐标

z1_2D = Xc@T1
```

〔代码〕
```python
fig, ax = plt.subplots(figsize = (6,6))

# 绘制马氏距离等高线
plt.contourf(x-mean[0], y-mean[1], Mahal_dd, cmap='YlGnBu_r', levels=np.linspace(0,3,13))
# plt.contour(xx_maha, yy_maha, mahal_d_Xc, colors='k', levels=[1,2,3])

# 绘制样本数据散点
ax = sns.scatterplot(x=Xc[:,0], y=Xc[:,1], 
                     marker = 'o', zorder = 1e3, 
                     color = 'k', size = 3)

# 绘制投影点
plt.plot(z1_2D[:,0],z1_2D[:,1], marker = 'x', markersize = 3, color = 'k')

# 绘制原始数据、投影点之间的连线
plt.plot(([i for (i,j) in z1_2D], [i for (i,j) in Xc]),
         ([j for (i,j) in z1_2D], [j for (i,j) in Xc]),c=[0.6,0.6,0.6])

ax.axvline(x = 0, c = 'k')
ax.axhline(y = 0, c = 'k')
ax.axvline(x = data[:,0].mean(), c = 'k')
ax.axhline(y = data[:,1].mean(), c = 'k')
ax.axis('scaled')
ax.set_xbound(lower = -4, upper = 4)
ax.set_ybound(lower = -3, upper = 3)
ax.xaxis.set_ticks([])
ax.yaxis.set_ticks([])
```

![绘图输出：`LA_12_02_01` 第 24 单元](assets/notebooks/MadeEasy/LA_12_02_01_c24_1.png)

〔代码〕
```python
theta = -np.pi/4
v2 = np.array([[np.cos(theta)],
               [np.sin(theta)]])

T2 = v2@v2.T
z2_1D = Xc@v2
# 一次投影，得到投影点在v2向量上坐标

z2_2D = Xc@T2
```

〔代码〕
```python
fig, ax = plt.subplots(figsize = (6,6))

# 绘制马氏距离等高线
plt.contourf(x-mean[0], y-mean[1], Mahal_dd, cmap='YlGnBu_r', levels=np.linspace(0,3,13))
# plt.contour(xx_maha, yy_maha, mahal_d_Xc, colors='k', levels=[1,2,3])

# 绘制样本数据散点
ax = sns.scatterplot(x=Xc[:,0], y=Xc[:,1], 
                     marker = 'o', zorder = 1e3, 
                     color = 'k', size = 3)

# 绘制投影点
plt.plot(z2_2D[:,0],z2_2D[:,1], marker = 'x', markersize = 3, color = 'k')

# 绘制原始数据、投影点之间的连线
plt.plot(([i for (i,j) in z2_2D], [i for (i,j) in Xc]),
         ([j for (i,j) in z2_2D], [j for (i,j) in Xc]),c=[0.6,0.6,0.6])

ax.axvline(x = 0, c = 'k')
ax.axhline(y = 0, c = 'k')
ax.axvline(x = data[:,0].mean(), c = 'k')
ax.axhline(y = data[:,1].mean(), c = 'k')
ax.axis('scaled')
ax.set_xbound(lower = -4, upper = 4)
ax.set_ybound(lower = -3, upper = 3)
ax.xaxis.set_ticks([])
ax.yaxis.set_ticks([])
```

![绘图输出：`LA_12_02_01` 第 26 单元](assets/notebooks/MadeEasy/LA_12_02_01_c26_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_12_03_01.ipynb

Chapter 12

# 主成分分析
《线性代数》 | 鸢尾花书：数学不难

这段代码系统地演示了主成分分析（PCA）在多维时间序列数据上的完整流程。以下从数学角度对整个过程逐步进行解释，并嵌入必要公式。

---

$【数据加载与可视化】$

首先，从 pickle 文件中加载数据 $X_{df}$，这是一个形状为 $n \times p$ 的数据矩阵，其中 $n$ 是样本数量，$p$ 是特征数量。原始数据通过子图（subplots）可视化，用统一的 $y$ 轴范围比较各列数据走势，接着用成对特征散点图（PairPlot）查看特征之间的关系。

---

$【中心化（去均值）】$

对数据进行中心化处理：

$$
X_c = X - \mu
$$

其中 $\mu$ 是每列（特征）的均值，$X_c$ 是中心化后的数据。这一步是为了使得每一维特征的均值为 $0$，便于后续分析。

---

$【协方差矩阵】$

计算中心化数据的协方差矩阵：

$$
\Sigma = \frac{1}{n-1} X_c^\top X_c
$$

这是一个 $p \times p$ 对称矩阵，每个元素 $\Sigma_{ij}$ 表示第 $i$ 和第 $j$ 个特征之间的协方差。

---

$【标准差与标准化】$

协方差矩阵对角线上的元素为各特征的方差，取平方根后得到标准差向量 $\mathbf{d}$。再构造对角矩阵 $D = \text{diag}(\mathbf{d})$。

标准化操作如下：

$$
Z = X_c D^{-1}
$$

标准化后的数据 $Z$ 是无量纲的，其协方差矩阵即为相关性系数矩阵（correlation matrix）：

$$
P = \frac{1}{n-1} Z^\top Z
$$

这一步确保了每列的方差为 $1$，消除了单位和尺度的影响。

---

$【特征值分解（谱分解）】$

对相关性矩阵 $P$ 进行特征值分解：

$$
P = V \Lambda V^\top
$$

其中，$V$ 是特征向量矩阵，$\Lambda$ 是对角线为特征值的矩阵。按特征值从大到小排序，最大特征值所对应的特征向量代表最主要的方向。

热图可视化了谱分解的三部分：

$$
P = V \Lambda V^\top
$$

---

$【主成分投影】$

将标准化后的数据 $Z$ 投影到特征向量构成的新坐标系中：

$$
Y = Z V
$$

这里 $Y$ 是主成分得分矩阵，其列为各主成分的线性组合，行仍为每个样本的表示。

---

$【方差解释与陡坡图】$

各特征值表示每个主成分所解释的方差：

$$
\text{explained variance ratio} = \frac{\lambda_i}{\sum_j \lambda_j}
$$

画出每个主成分的解释能力（陡坡图）以及累计解释比例曲线，用于确定选择前几个主成分保留大部分信息。

---

$【数据还原】$

选择前 $k$ 个主成分进行近似重建，构造加载矩阵：

$$
\text{loadings} = V_{[:, :k]}
$$

再将 $Y$ 的前 $k$ 列投影回原空间：

1. 还原标准化数据：

$$
Z_{\text{hat}} = Y_{[:, :k]} V_{[:, :k]}^\top
$$

2. 缩放与平移还原原数据：

$$
X_{\text{hat}} = Z_{\text{hat}} D + \mu^\top
$$

---

$【还原数据、原始数据对比】$

绘制原始数据 $X$、近似数据 $X_{\text{hat}}$ 和它们之间的误差，观察还原效果。同时画出 $X_{\text{hat}}$ 的 PairPlot，并绘制散点图对比每一维：

$$
\text{scatter}(X_{\text{hat}}^i, X^i)
$$

若近似还原效果好，则散点应靠近 $y = x$ 的红线。

## 初始化

〔代码〕
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
```

## 加载数据

〔代码〕
```python
X_df = pd.read_pickle('X_df.pkl')
```

〔代码〕
```python
X_df
```

〔代码〕
```python
len(X_df)
```

## 可视化数据

〔代码〕
```python
# 统一y轴范围：获取整个X_df的最小值和最大值
y_min = X_df.min().min()
y_max = X_df.max().max()

fig, axes = plt.subplots(4, 2, figsize=(8, 8), sharex = True, sharey = True)  # 可以根据需要调整figsize
axes = axes.flatten()  # 展平成一维，方便循环索引

# 遍历X_df的每一列
for i, col in enumerate(X_df.columns):
    sns.lineplot(data=X_df[col], 
                 markers=False, 
                 dashes=False, 
                 ax=axes[i])
    axes[i].set_title(col)  # 每张子图标题设置为列名
    axes[i].legend([col], loc='upper right', ncol=1)  # 设置图例
    axes[i].set_ylim(y_min, y_max)  # 设置统一y轴范围
    axes[i].set_xlim(X_df.index[0], X_df.index[-1]) 
    axes[i].tick_params(axis='x', rotation=30)  # 旋转标签避免重叠
# 调整子图布局，防止重叠
plt.tight_layout()
```

![绘图输出：`LA_12_03_01` 第 9 单元](assets/notebooks/MadeEasy/LA_12_03_01_c9_0.png)

〔代码〕
```python
# 成对特征散点图
g = sns.pairplot(X_df, corner=True, diag_kind="kde", plot_kws={'s': 12})
# 设置图片大小（单位是英寸）
g.fig.set_size_inches(8, 8)
```

![绘图输出：`LA_12_03_01` 第 10 单元](assets/notebooks/MadeEasy/LA_12_03_01_c10_0.png)

## 中心化

〔代码〕
```python
mean = X_df.mean()
mean = np.array(mean).reshape(-1,1)
mean
```

〔代码〕
```python
X_df_c = X_df - X_df.mean()
```

## 协方差矩阵

〔代码〕
```python
cov = X_df.cov()
```

〔代码〕
```python
fig, ax = plt.subplots()
sns.heatmap(cov, ax = ax, 
            annot=True,
            annot_kws={"size": 8},
            linecolor='k', linewidths= '0.1',
            cmap = 'viridis', 
            square = True)
```

![绘图输出：`LA_12_03_01` 第 16 单元](assets/notebooks/MadeEasy/LA_12_03_01_c16_1.png)

## 标准差

〔代码〕
```python
D_sq = np.sqrt(np.diag(cov))
D_sq
```

〔代码〕
```python
D_sq_df = X_df.std()
D_sq_df
```

〔代码〕
```python
D_sq_df.plot(kind='bar')
plt.ylim(0.02, 0.045)
```

![绘图输出：`LA_12_03_01` 第 20 单元](assets/notebooks/MadeEasy/LA_12_03_01_c20_1.png)

〔代码〕
```python
D = np.diag(D_sq)
D
```

## 标准化

〔代码〕
```python
Z_df = (X_df - X_df.mean()) @ np.linalg.inv(D)
Z_df.columns = X_df.columns
Z_df
```

〔代码〕
```python
# 统一y轴范围：获取整个Z_df的最小值和最大值
y_min = Z_df.min().min()
y_max = Z_df.max().max()

fig, axes = plt.subplots(4, 2, figsize=(8, 8), sharex = True, sharey = True)  # 可以根据需要调整figsize
axes = axes.flatten()  # 展平成一维，方便循环索引

# 遍历X_df的每一列
for i, col in enumerate(Z_df.columns):
    sns.lineplot(data=Z_df[col], 
                 markers=False, 
                 dashes=False, 
                 ax=axes[i])
    axes[i].set_title(col)  # 每张子图标题设置为列名
    axes[i].legend([col], loc='upper right', ncol=1)  # 设置图例
    axes[i].set_ylim(y_min, y_max)  # 设置统一y轴范围
    axes[i].set_xlim(Z_df.index[0], Z_df.index[-1]) 
    axes[i].tick_params(axis='x', rotation=30)  # 旋转标签避免重叠
# 调整子图布局，防止重叠
plt.tight_layout()
```

![绘图输出：`LA_12_03_01` 第 24 单元](assets/notebooks/MadeEasy/LA_12_03_01_c24_0.png)

〔代码〕
```python
# 成对特征散点图
g = sns.pairplot(Z_df, corner=True, diag_kind="kde", plot_kws={'s': 12})
# 设置图片大小（单位是英寸）
g.fig.set_size_inches(8, 8)
```

![绘图输出：`LA_12_03_01` 第 25 单元](assets/notebooks/MadeEasy/LA_12_03_01_c25_0.png)

## 相关性系数矩阵

〔代码〕
```python
P = X_df.corr()
P
```

〔代码〕
```python
n = len(Z_df)
Z_df.T @ Z_df/(n-1)
# 检验
```

〔代码〕
```python
fig, ax = plt.subplots()
sns.heatmap(P, ax = ax, 
            annot=True,
            annot_kws={"size": 8},
            linecolor='k', linewidths= '0.1',
            cmap = 'viridis', 
            square = True)
```

![绘图输出：`LA_12_03_01` 第 29 单元](assets/notebooks/MadeEasy/LA_12_03_01_c29_1.png)

## 特征值分解 (谱分解)

〔代码〕
```python
lambdas, V = np.linalg.eig(P)
# 按特征值从大到小排序的索引
idx = np.argsort(-lambdas)  # 注意是负号，表示降序排序

# 排列特征值
lambdas_sorted = lambdas[idx]

# 按相应顺序排列特征向量的列
V = V[:, idx]
Lambda = np.diag(lambdas_sorted)
# Lambda
```

〔代码〕
```python
fig, ax = plt.subplots()
sns.heatmap(Lambda, ax = ax, 
            annot=True,
            cmap = 'viridis', 
            square = True)
```

![绘图输出：`LA_12_03_01` 第 32 单元](assets/notebooks/MadeEasy/LA_12_03_01_c32_1.png)

〔代码〕
```python
fig, axs = plt.subplots(1, 7, figsize=(12, 3))  # 创建子图

plt.sca(axs[0])
ax = sns.heatmap(P, cmap='viridis', 
                 # vmax=vmax, vmin=vmin, 
                 # vmax=8, vmin=-8,  # 绘制矩阵 X 的热图
                 # vmax=15, vmin=-15, 
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('P')

plt.sca(axs[1])
plt.title('=')  # 绘制等号
plt.axis('off')


plt.sca(axs[2])
ax = sns.heatmap(V, cmap='viridis',
                 # vmax=vmax, vmin=vmin, 
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('V')

plt.sca(axs[3])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[4])
ax = sns.heatmap(Lambda, cmap='viridis', 
                 # vmax=vmax, vmin=vmin, 
                 # vmax=15, vmin=-15, 
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('Lambda')

plt.sca(axs[5])
plt.title('@')  # 绘制乘号
plt.axis('off')

plt.sca(axs[6])
ax = sns.heatmap(V.T, cmap='viridis', 
                 # vmax=vmax, vmin=vmin, 
                 linecolor = 'k',linewidths = 0.1,
                 cbar_kws={"orientation": "horizontal"})
ax.set_aspect("equal")
plt.title('V.T')
plt.savefig('4.svg')
```

![绘图输出：`LA_12_03_01` 第 33 单元](assets/notebooks/MadeEasy/LA_12_03_01_c33_0.png)

〔代码〕
```python
lambdas_sorted
```

## 数据投影

〔代码〕
```python
Y = Z_df @ V
Y
```

## 方差解释比例

〔代码〕
```python
variance_V = lambdas_sorted
variance_V
# 计算主成分的方差解释比例
```

〔代码〕
```python
explained_var_ratio = variance_V / variance_V.sum()
```

〔代码〕
```python
PC_range = np.arange(len(variance_V)) + 1
```

〔代码〕
```python
labels = ['$PC_' + str(index) + '$' for index in PC_range]
```

〔代码〕
```python
# 陡坡图
fig, ax = plt.subplots(figsize = (6,3))

ax.plot(PC_range, variance_V, 'b', marker = 'x')
ax.set_xlabel(r'Principal component')
ax.set_ylabel(r'Eigenvalue $\lambda$ (PC variance)')
ax.set_ylim(0,7); ax.set_xticks(PC_range)
ax.set_xlim(PC_range.min() - 0.1,PC_range.max() + 0.1)
```

![绘图输出：`LA_12_03_01` 第 42 单元](assets/notebooks/MadeEasy/LA_12_03_01_c42_1.png)

〔代码〕
```python
# 陡坡图
fig, ax = plt.subplots(figsize = (6,3))
ax.plot(PC_range, np.cumsum(explained_var_ratio)*100, 
         'r', marker = 'x')
ax.set_ylabel('Cumulative ratio of explained variance (%)')
ax.set_ylim(20,100)
ax.set_xlim(PC_range.min() - 0.1,PC_range.max() + 0.1)
ax.set_xlabel('Principal component')
```

![绘图输出：`LA_12_03_01` 第 43 单元](assets/notebooks/MadeEasy/LA_12_03_01_c43_1.png)

## 还原原始数据

〔代码〕
```python
# 主元数量
num_p = 1 # 2, 3
```

〔代码〕
```python
loadings= V[:,0:num_p]
```

〔代码〕
```python
# 近似还原Z
Z_df_hat = Y.iloc[:,:num_p] @ loadings.T
```

〔代码〕
```python
# Z_df @ loadings @ loadings.T
```

〔代码〕
```python
# 近似还原X
X_df_hat = Z_df_hat @ D + mean.T # 先缩放，再平移
```

〔代码〕
```python
X_df_hat.columns = X_df.columns
X_df_hat
```

〔代码〕
```python
# 比较原始数据和还原数据

# 统一y轴范围：获取整个X_df_hat的最小值和最大值
y_min = X_df.min().min()
y_max = X_df.max().max()

fig, axes = plt.subplots(4, 2, figsize=(8, 8), sharex = True, sharey = True)  # 可以根据需要调整figsize
axes = axes.flatten()  # 展平成一维，方便循环索引

# 遍历X_df的每一列
for i, col in enumerate(X_df.columns):
    # 原数据
    sns.lineplot(data=X_df[col], 
                 markers=False, 
                 dashes=False, 
                 ax=axes[i])
    # 近似数据
    sns.lineplot(data=X_df_hat[col], 
                 markers=False, 
                 dashes=False, 
                 ax=axes[i])
    # 误差
    sns.lineplot(X_df[col] - X_df_hat[col], 
                 c = 'k', ax = axes[i]) 

    axes[i].set_title(col)  # 每张子图标题设置为列名
    axes[i].legend([col], loc='upper right', ncol=1)  # 设置图例
    axes[i].set_ylim(y_min, y_max)  # 设置统一y轴范围
    axes[i].set_xlim(X_df_hat.index[0], X_df_hat.index[-1]) 
    axes[i].tick_params(axis='x', rotation=30)  # 旋转标签避免重叠
# 调整子图布局，防止重叠
plt.tight_layout()
```

![绘图输出：`LA_12_03_01` 第 51 单元](assets/notebooks/MadeEasy/LA_12_03_01_c51_0.png)

〔代码〕
```python
# 成对特征散点图
g = sns.pairplot(X_df_hat, corner=True, diag_kind="kde", plot_kws={'s': 12})
# 设置图片大小（单位是英寸）
g.fig.set_size_inches(8, 8)
```

![绘图输出：`LA_12_03_01` 第 52 单元](assets/notebooks/MadeEasy/LA_12_03_01_c52_0.png)

〔代码〕
```python
# 散点图
fig, axes = plt.subplots(2,4,figsize=(8,4))
axes = axes.flatten()

for col_idx, ax_idx in zip(list(X_df_hat.columns),axes):
    sns.scatterplot(x = X_df_hat[col_idx],
                    y = X_df[col_idx], 
                    marker = '.',
                    ax = ax_idx)
    ax_idx.plot([-0.3, 0.3],[-0.3, 0.3],c = 'r')
    ax_idx.set_aspect('equal', adjustable='box')
    ax_idx.set_xlim(-0.3, 0.3); ax_idx.set_ylim(-0.3, 0.3)

plt.tight_layout()
```

![绘图输出：`LA_12_03_01` 第 53 单元](assets/notebooks/MadeEasy/LA_12_03_01_c53_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_12_03_02.ipynb

Chapter 12

# 利用statsmodels.multivariate.pca完成主成分分析
《线性代数》 | 鸢尾花书：数学不难

这段代码以主成分分析（PCA）为核心，完整实现了对高维数据的降维、可视化、解释方差计算和低维近似还原等步骤，具有严密的数学逻辑。下面我们按步骤详细分析其数学意义，并穿插相应公式。

---

首先，导入所需的库，其中 `statsmodels.multivariate.pca` 模块用于执行PCA分析。然后读取数据集 $X$，我们记作：

$X \in \mathbb{R}^{n \times d}$，其中 $n$ 表示样本个数，$d$ 表示原始特征维度。

---

接着计算的是数据的**线性相关性系数矩阵**，即：

$P = \text{corr}(X)$

该矩阵 $P \in \mathbb{R}^{d \times d}$ 中的第 $(i,j)$ 元素是第 $i$ 和第 $j$ 个特征的皮尔逊相关系数，度量的是它们之间的线性关系，范围在 $[-1, 1]$ 之间。

---

随后进入主成分分析部分：

```python
pca_model = pca.PCA(X_df, standardize=True)
```

执行了以下数学操作：

- 首先对数据 $X$ 做标准化，即对每一列特征 $x_j$ 减去其均值 $\mu_j$ 并除以标准差 $\sigma_j$：

$$
\tilde{X}_{ij} = \frac{X_{ij} - \mu_j}{\sigma_j}
$$

- 然后计算标准化数据 $\tilde{X}$ 的协方差矩阵：

$$
\Sigma = \frac{1}{n-1} \tilde{X}^T \tilde{X}
$$

- 对协方差矩阵进行**特征值分解（谱分解）**：

$$
\Sigma = V \Lambda V^T
$$

其中 $\Lambda$ 是一个对角矩阵，包含从大到小排列的特征值 $\lambda_1, \lambda_2, ..., \lambda_d$，$V$ 是其对应的特征向量矩阵，每一列是一个主成分方向。

---

代码中：

```python
variance_V = pca_model.eigenvals
```

表示 $\Lambda$ 中的各个 $\lambda_k$，即每个主成分对应的方差。

解释方差占比为：

$$
\text{explained\_var\_ratio}_k = \frac{\lambda_k}{\sum_{j=1}^{d} \lambda_j}
$$

该比值反映了第 $k$ 个主成分对整体数据方差的解释能力。

---

陡坡图（Scree Plot）通过蓝线显示每个主成分的方差（即特征值），通过红线显示累计解释方差百分比：

$$
\text{Cumulative}_k = \sum_{j=1}^{k} \text{explained\_var\_ratio}_j \times 100\%
$$

这个图用于判断选取前几个主成分作为主要表示空间是否足够。

---

```python
loadings = pca_model.loadings[['comp_0','comp_1']]
```

这一行输出了前两个主成分的**载荷矩阵（Loadings）**：

$$
L = V[:,0:2]
$$

载荷矩阵表示原始变量在新坐标系（主成分轴）上的投影系数，即主成分是如何由原始变量线性组合而成的。

---

最后，用前两个主成分还原数据：

```python
X_df_ = pca_model.project(2)
```

这是在执行降维投影：

$$
Z = \tilde{X} V_{[:,1:2]} \in \mathbb{R}^{n \times 2}
$$

其中 $Z$ 是降到二维后的新表示。在教学和可视化中，这种还原是非常常见的做法，用来查看是否低维空间可以“近似重构”原始数据的结构。

## 初始化

〔代码〕
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.multivariate.pca as pca
```

## 加载数据

〔代码〕
```python
X_df = pd.read_pickle('X_df.pkl')
```

## 相关性系数矩阵

〔代码〕
```python
P = X_df.corr()
```

## 主成分分析

〔代码〕
```python
pca_model = pca.PCA(X_df, standardize=True)
```

〔代码〕
```python
variance_V = pca_model.eigenvals 
# 计算主成分的方差解释比例
```

〔代码〕
```python
explained_var_ratio = variance_V / variance_V.sum()
```

〔代码〕
```python
PC_range = np.arange(len(variance_V)) + 1
```

〔代码〕
```python
labels = ['$PC_' + str(index) + '$' for index in PC_range]
```

〔代码〕
```python
# 陡坡图
fig, ax1 = plt.subplots(figsize = (6,3))

ax1.plot(PC_range, variance_V, 'b', marker = 'x')
ax1.set_xlabel('Principal Component')
ax1.set_ylabel(r'Eigen value $\lambda$ (PC variance)', color='b')
ax1.set_ylim(0,1600); ax1.set_xticks(PC_range)

ax2 = ax1.twinx()
ax2.plot(PC_range, np.cumsum(explained_var_ratio)*100, 
         'r', marker = 'x')
ax2.set_ylabel(r'Cumulative ratio of explained variance (%)',
               color='r')
ax2.set_ylim(20,100)
ax2.set_xlim(PC_range.min() - 0.1,PC_range.max() + 0.1)
```

![绘图输出：`LA_12_03_02` 第 14 单元](assets/notebooks/MadeEasy/LA_12_03_02_c14_1.png)

## PCA载荷

〔代码〕
```python
loadings= pca_model.loadings[['comp_0','comp_1']]
```

〔代码〕
```python
loadings
```

## 用前2主成分获得还原数据

〔代码〕
```python
X_df_ = pca_model.project(2)
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_14_01_01.ipynb

Chapter 14

# 两个格拉姆矩阵的谱分解还原SVD
《线性代数》 | 鸢尾花书：数学不难

这段代码完整演示了如何手动实现一个实矩阵 $A$ 的奇异值分解（Singular Value Decomposition, 简称 SVD），并用分解结果重构原始矩阵。整个过程从数学角度可以分为几个核心步骤：

---

### $1.$ 初始化矩阵 $A$

首先，定义一个 $3 \times 2$ 的原始矩阵 $A$：

$$
A = \begin{bmatrix}
0 & 1 \\
1 & 1 \\
1 & 0
\end{bmatrix}
$$

该矩阵是一个非方阵，因此不能直接进行特征值分解，但可以进行奇异值分解。

---

### $2.$ 计算 $A^\top A$ 并进行特征值分解

接下来，计算对称矩阵 $A^\top A$：

$$
A^\top A = \begin{bmatrix}
0 & 1 & 1 \\
1 & 1 & 0
\end{bmatrix}
\begin{bmatrix}
0 & 1 \\
1 & 1 \\
1 & 0
\end{bmatrix}
= \begin{bmatrix}
2 & 1 \\
1 & 2
\end{bmatrix}
$$

然后对 $A^\top A$ 进行特征值分解（使用 `np.linalg.eigh`），由于 $A^\top A$ 是对称正半定矩阵，其特征值为实数，且对应的特征向量构成一个正交基。记这些特征值为 $\lambda_1 \geq \lambda_2$，对应特征向量为 $v_1, v_2$，它们将组成矩阵 $V$：

$$
A^\top A = V \Lambda V^\top
$$

其中 $\Lambda = \mathrm{diag}(\lambda_1, \lambda_2)$。

---

### $3.$ 计算奇异值 $\sigma_i$

奇异值 $\sigma_i$ 是 $A^\top A$ 的特征值平方根：

$$
\sigma_i = \sqrt{\lambda_i}, \quad i = 1, 2
$$

代码中通过 `np.sqrt(np.maximum(eigvals_V, 0))` 计算，确保在数值不稳定时不会对负数开根。

---

### $4.$ 构造矩阵 $S$

根据奇异值构造对角矩阵 $S$，其尺寸与 $A$ 一致，即 $3 \times 2$，主对角线填入奇异值（从大到小排列）：

$$
S = \begin{bmatrix}
\sigma_1 & 0 \\
0 & \sigma_2 \\
0 & 0
\end{bmatrix}
$$

---

### $5.$ 计算 $A A^\top$ 并进行特征值分解

类似地，计算另一个对称矩阵 $A A^\top$：

$$
A A^\top = \begin{bmatrix}
0 & 1 \\
1 & 1 \\
1 & 0
\end{bmatrix}
\begin{bmatrix}
0 & 1 & 1 \\
1 & 1 & 0
\end{bmatrix}
= \begin{bmatrix}
1 & 1 & 0 \\
1 & 2 & 1 \\
0 & 1 & 1
\end{bmatrix}
$$

对 $A A^\top$ 也进行特征值分解，得到特征向量矩阵 $U$，其列为 $u_1, u_2, u_3$：

$$
A A^\top = U \Lambda' U^\top
$$

其中 $\Lambda'$ 为 $A A^\top$ 的特征值对角矩阵，且前两个非零特征值与 $A^\top A$ 一致。

---

### $6.$ 重构原始矩阵 $A$

根据 SVD 定理，任何实矩阵 $A$ 都可表示为：

$$
A = U S V^\top
$$

此处：
- $U$ 是 $A A^\top$ 的特征向量矩阵（$3 \times 3$）；
- $V$ 是 $A^\top A$ 的特征向量矩阵（$2 \times 2$）；
- $S$ 是构造的 $3 \times 2$ 矩阵，主对角线上是奇异值。

最后，矩阵重构如下：

$$
A_{\text{reconstructed}} = U S V^\top
$$

该结果应近似等于原始矩阵 $A$，允许浮点误差。

---

### 总结

这段代码利用特征值分解间接构造了 SVD，实现了从：

$$
A \longrightarrow U, S, V \longrightarrow A_{\text{reconstructed}}
$$

的完整流程，是理解奇异值分解几何结构的良好起点。

## 初始化

〔代码〕
```python
import numpy as np
```

## 原始矩阵

〔代码〕
```python
A = np.array([[0, 1],
              [1, 1],
              [1, 0]])
```

## 计算 A^T A

〔代码〕
```python
ATA = A.T @ A
```

〔代码〕
```python
eigvals_V, V = np.linalg.eigh(ATA)  # eigh 返回升序的特征值和正交特征向量
```

〔代码〕
```python
eigvals_V
```

〔代码〕
```python
# 按特征值从大到小排序的索引
idx = np.argsort(-eigvals_V)  # 注意是负号，表示降序排序

# 排列特征值
eigvals_V = eigvals_V[idx]

# 按相应顺序排列特征向量的列
V = V[:, idx]
```

〔代码〕
```python
V
```

〔代码〕
```python
singular_vals = np.sqrt(np.maximum(eigvals_V, 0))  # 计算奇异值，防止负数取根
```

〔代码〕
```python
singular_vals
```

## 构造 S

〔代码〕
```python
S = np.zeros_like(A, dtype=float)
```

〔代码〕
```python
np.fill_diagonal(S, singular_vals)  
# 奇异值应按从大到小排列
S
```

## 计算 A A^T

〔代码〕
```python
AAT = A @ A.T
```

〔代码〕
```python
eigvals_U, U = np.linalg.eigh(AAT)
```

〔代码〕
```python
eigvals_U
```

〔代码〕
```python
# 按特征值从大到小排序的索引
idx = np.argsort(-eigvals_U)  # 注意是负号，表示降序排序

# 排列特征值
eigvals_U = eigvals_U[idx]

# 按相应顺序排列特征向量的列
U = U[:, idx]
```

〔代码〕
```python
idx
```

〔代码〕
```python
U
```

## 用 U @ S @ V.T 重构原始矩阵 A

〔代码〕
```python
A_reconstructed = U @ S @ V.T
np.round(A_reconstructed,5)
```

## 使用numpy.linalg.svd

〔代码〕
```python
U, S, V = np.linalg.svd(A, full_matrices = True)
```

〔代码〕
```python
U
```

〔代码〕
```python
S
```

〔代码〕
```python
V
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_15_01_01.ipynb

Chapter 15

# 用Networkx绘制无向图
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度出发，展示了如何使用 NetworkX 构建一个简单的**无向图**，并以平面图的形式将其可视化。整个过程包含图的定义、节点与边的添加、坐标设定与图形绘制几个核心步骤，每一步都可以在图论中找到相应的数学意义。

---

$第一步$，定义一个无向图对象 `undirected_G = nx.Graph()`，这在数学上表示我们将构建一个无向图 $G = (V, E)$，其中 $V$ 是节点集合，$E$ 是边集合。无向图的特点是边 $(u, v) \in E$ 不区分顺序，即 $(u,v)$ 与 $(v,u)$ 等价。

$第二步$，添加节点集合：
$$
V = \{a, b, c, d\}
$$
每个节点是图的一个顶点，在这个例子中以字符串形式表示。图的节点可以是任意可哈希对象，数学上通常用集合来描述。

$第三步$，添加边集合：
$$
E = \{(a,b), (a,c), (a,d), (b,c), (c,d)\}
$$
每条边连接两个节点，表示这两个节点之间存在一种关系或路径。由于这是一个无向图，上述边都是无向边。

$第四步$，通过字典 `pos` 明确每个节点在二维空间中的位置坐标：
$$
\text{pos}(a) = (0,0),\quad \text{pos}(b) = (1,0),\quad \text{pos}(c) = (1,1),\quad \text{pos}(d) = (0,1)
$$
从几何角度看，这相当于将图嵌入到二维平面中，使其成为一个几何图形 $G = (V, E, \text{pos})$，其中 $\text{pos}: V \rightarrow \mathbb{R}^2$ 是一个从节点映射到平面坐标的函数。

$第五步$，使用 `nx.draw_networkx()` 函数结合 Matplotlib 进行可视化。这一步从图形角度将无向图描绘出来，其中：
- 节点的位置由 `pos` 决定；
- 每条边绘制为连接相应两个节点的线段；
- `node_size=188` 指定节点的大小，增强图形辨识度；
- 图像大小设为 $6 \times 6$ 英寸，是为了使图形更均衡居中。

---

综合来看，这段代码从集合和几何视角构建了一个简单的无向图：
- 节点集合 $V$ 有 4 个元素；
- 边集合 $E$ 有 5 条边；
- 坐标集合 $\text{pos}$ 定义了图在平面中的嵌入方式；
- 绘图函数将抽象的图变为直观可视的对象。

这样的图可以用于分析节点间的关系结构，如度数、路径长度、是否连通、是否存在三角形结构（如 $a-b-c-a$ 组成的环）等图论概念。

## 初始化

〔代码〕
```python
import matplotlib.pyplot as plt
import networkx as nx
```

## 无向图

〔代码〕
```python
undirected_G = nx.Graph()
```

## 添加节点

〔代码〕
```python
undirected_G.add_nodes_from(['a','b','c','d'])
```

## 添加无向边

〔代码〕
```python
undirected_G.add_edges_from([('a','b'),
                             ('a','c'),
                             ('a','d'),
                             ('b','c'),
                             ('c','d')])
```

## 定义节点坐标

〔代码〕
```python
pos = {'a':[0, 0], 
       'b':[1, 0],
       'c':[1, 1],
       'd':[0, 1]}
```

## 可视化

〔代码〕
```python
plt.figure(figsize = (6,6))
nx.draw_networkx(undirected_G, pos = pos, node_size = 188)
```

![绘图输出：`LA_15_01_01` 第 13 单元](assets/notebooks/MadeEasy/LA_15_01_01_c13_0.png)

## 邻接矩阵

〔代码〕
```python
A = nx.adjacency_matrix(undirected_G).toarray()
A
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_15_01_02.ipynb

Chapter 15

# 从邻接矩阵到无向图
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度完整展示了如何用**邻接矩阵 (adjacency matrix)**来创建一个无向图，并将其可视化。我们一步步来理解每个操作的数学含义。

首先，定义了一个 $4 \times 4$ 的邻接矩阵：

$$
A = \begin{bmatrix}
0 & 1 & 1 & 1 \\
1 & 0 & 1 & 0 \\
1 & 1 & 0 & 1 \\
1 & 0 & 1 & 0 \\
\end{bmatrix}
$$

这个矩阵 $A$ 是一个对称矩阵，即 $A = A^T$，因此它表示的是一个**无向图**。矩阵中第 $i$ 行第 $j$ 列的元素 $A_{ij}$ 等于 $1$，表示节点 $i$ 和节点 $j$ 之间有一条无向边；$A_{ij} = 0$ 表示两节点之间没有连接。

$A$ 中每一行（或列）表示一个节点与其他节点的连接情况。例如第 0 行是 `[0, 1, 1, 1]`，说明第 0 个节点与第 1、2、3 个节点都有边相连。

接着，代码使用 `networkx.Graph(adjacency_matrix)` 创建一个图对象 `undirected_G`，这个图的节点初始编号是整数 $0, 1, 2, 3$，与邻接矩阵的行列编号一致。

随后通过一个映射 `mapping = {0:'a', 1:'b', 2:'c', 3:'d'}`，将节点编号重命名为更具可读性的字符 `'a', 'b', 'c', 'd'`。数学上这相当于定义了一个**节点重标记函数** $f: \{0,1,2,3\} \to \{\text{a,b,c,d}\}$，在图结构不变的情况下，更改节点标签。

然后，代码定义了每个节点的二维坐标：

$$
\text{pos} = \{
\text{a}: (0, 0),\;
\text{b}: (1, 0),\;
\text{c}: (1, 1),\;
\text{d}: (0, 1)
\}
$$

这相当于给图中每个节点指定一个平面上的坐标，用于图形可视化。你可以将这个操作看作是把抽象的图嵌入到二维欧几里得空间 $\mathbb{R}^2$ 中。

最后一步调用 `nx.draw_networkx(...)`，把图画出来。这是一个可视化函数，它根据邻接关系 $A$ 画出节点之间的连线；并根据位置 `pos` 确定每个节点的绘制位置。节点大小设置为 188，`with_labels=True` 表示将节点名称显示出来。

总结来说，这段代码实现了以下数学过程：

- 通过邻接矩阵 $A$ 表示一个无向图 $G$；
- 定义了一个从整数编号到字母标签的映射；
- 将图嵌入到 $\mathbb{R}^2$ 中；
- 以图形方式展现图结构。

换句话说，它把一个抽象的图 $G = (V, E)$ 转换成了一个可视化对象，其中：

- 顶点集合 $V = \{\text{a, b, c, d}\}$，
- 边集合 $E = \{(\text{a,b}), (\text{a,c}), (\text{a,d}), (\text{b,c}), (\text{c,d})\}$。

这种基于邻接矩阵的表示方法，在图论、网络分析、线性代数与组合优化等领域广泛使用。

## 初始化

〔代码〕
```python
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
```

## 定义邻接矩阵

〔代码〕
```python
adjacency_matrix = np.array([[0, 1, 1, 1],
                             [1, 0, 1, 0],
                             [1, 1, 0, 1],
                             [1, 0, 1, 0]])
```

## 创建无向图

〔代码〕
```python
undirected_G = nx.Graph(adjacency_matrix, nodetype=int)
# 用邻接矩阵创建无向图

# 构造节点映射
mapping = {0: 'a', 1: 'b', 2: 'c', 3: 'd'}

# 重命名节点
undirected_G = nx.relabel_nodes(undirected_G, mapping)
```

## 定义节点坐标

〔代码〕
```python
pos = {'a':[0, 0], 
       'b':[1, 0],
       'c':[1, 1],
       'd':[0, 1]}
```

## 可视化

〔代码〕
```python
plt.figure(figsize = (6,6))
nx.draw_networkx(undirected_G, pos = pos, node_size = 188, with_labels=True)
```

![绘图输出：`LA_15_01_02` 第 11 单元](assets/notebooks/MadeEasy/LA_15_01_02_c11_0.png)

## 邻接矩阵

〔代码〕
```python
A = nx.adjacency_matrix(undirected_G).toarray()
A
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_15_01_03.ipynb

Chapter 15

# 度矩阵
《线性代数》 | 鸢尾花书：数学不难

这段代码从图论的角度出发，借助 `networkx` 库构建了一个无向图，并计算了该图的**邻接矩阵**与**度矩阵**。下面我们从数学视角详细解读这段代码的核心思想与数学含义，适合配合线性代数和图论课程理解图结构的代数表示。

---

首先定义的邻接矩阵为：

$$
A = \begin{bmatrix}
0 & 1 & 1 & 1 \\
1 & 0 & 1 & 0 \\
1 & 1 & 0 & 1 \\
1 & 0 & 1 & 0
\end{bmatrix}
$$

$A_{ij}$ 表示节点 $i$ 与节点 $j$ 是否连接；如果连接则为 1，否则为 0。由于该图是**无向图**，邻接矩阵满足对称性：$A = A^T$。

---

然后通过 `nx.Graph(adjacency_matrix)` 将这个邻接矩阵转换成一个无向图对象，并通过 `nx.relabel_nodes` 将原本的节点 0, 1, 2, 3 映射为更具可读性的标签 'a', 'b', 'c', 'd'。这一步没有数学计算，但有利于理解节点之间的关系。

---

接下来定义的 `pos` 是节点在平面上的位置，用于可视化绘图。通过 `nx.draw_networkx` 展示图结构，用户可以从图形直观看到每对相邻节点之间是否存在边连接。

---

接下来的核心部分是计算邻接矩阵和度矩阵。

再次从 `undirected_G` 得到邻接矩阵 $A$（其实和之前定义的是一样的），用 `.toarray()` 得到 NumPy 格式。然后构造了一个全为 1 的列向量：

$$
\mathbf{1} = \begin{bmatrix}1 \\ 1 \\ 1 \\ 1\end{bmatrix}
$$

这个列向量是计算节点度数（degree）的关键工具：

- $A \cdot \mathbf{1}$ 代表每一行的元素和，即每个节点的度（连接的边数）：
  $$
  A \cdot \mathbf{1} = \begin{bmatrix}
  3 \\
  2 \\
  3 \\
  2
  \end{bmatrix}
  $$

- $\mathbf{1}^T \cdot A$ 是对称的，也就是每列的和（也表示节点的度），因为 $A$ 是对称矩阵，所以这两个结果相同。

---

然后用 `np.diag` 把每个节点的度放到对角线构造**度矩阵** $D$：

$$
D = \begin{bmatrix}
3 & 0 & 0 & 0 \\
0 & 2 & 0 & 0 \\
0 & 0 & 3 & 0 \\
0 & 0 & 0 & 2
\end{bmatrix}
$$

这个矩阵在图论中非常重要，因为它结合邻接矩阵可以用来定义**图拉普拉斯矩阵**：

$$
L = D - A
$$

图拉普拉斯矩阵 $L$ 在**图的连通性、谱聚类、图信号处理**等领域有重要作用。虽然本段代码没有显式计算 $L$，但度矩阵和邻接矩阵的准备已经为其铺平了道路。

---

最后的 `D_ = np.diag(A.sum(axis = 1))` 是另一种写法，也构造了度矩阵。由于 $A$ 是对称的，按行求和和按列求和是一样的，所以 $D$ 和 $D_$ 是相同的矩阵。

---

综上，这段代码完整地展示了如何从图的结构出发，用线性代数中的矩阵形式表示图的拓扑特征，并通过计算邻接矩阵与度矩阵，为后续图论中的谱分析、路径分析和聚类分析等打下数学基础。

## 初始化

〔代码〕
```python
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
```

## 定义邻接矩阵

〔代码〕
```python
adjacency_matrix = np.array([[0, 1, 1, 1],
                             [1, 0, 1, 0],
                             [1, 1, 0, 1],
                             [1, 0, 1, 0]])
```

## 创建无向图

〔代码〕
```python
undirected_G = nx.Graph(adjacency_matrix, nodetype=int)
# 用邻接矩阵创建无向图

# 构造节点映射
mapping = {0: 'a', 1: 'b', 2: 'c', 3: 'd'}

# 重命名节点
undirected_G = nx.relabel_nodes(undirected_G, mapping)
```

## 定义节点坐标

〔代码〕
```python
pos = {'a':[0, 0], 
       'b':[1, 0],
       'c':[1, 1],
       'd':[0, 1]}
```

## 可视化

〔代码〕
```python
plt.figure(figsize = (6,6))
nx.draw_networkx(undirected_G, pos = pos, node_size = 188, with_labels=True)
```

![绘图输出：`LA_15_01_03` 第 11 单元](assets/notebooks/MadeEasy/LA_15_01_03_c11_0.png)

## 再算邻接矩阵

〔代码〕
```python
A = nx.adjacency_matrix(undirected_G).toarray()
```

〔代码〕
```python
A @ A
```

## 度矩阵

〔代码〕
```python
All_1s = np.ones((4,1))
All_1s
```

〔代码〕
```python
All_1s.T @ A
```

〔代码〕
```python
A @ All_1s
```

〔代码〕
```python
nodes = list(undirected_G.nodes())
degrees = [undirected_G.degree(n) for n in nodes]

# 构造度矩阵
D = np.diag(degrees)
D
```

〔代码〕
```python
D = np.diag(A.sum(axis = 0))
D
```

〔代码〕
```python
D = np.diag(A.sum(axis = 1))
D
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_15_01_04.ipynb

Chapter 15

# 有权无向图
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度展示了一个**有权无向图**的构建与可视化过程，目的是建立一个结构清晰的图 $G = (V, E, W)$，其中 $V$ 是节点集合，$E$ 是无向边集合，$W$ 是边权重函数。

---

首先，调用 `nx.Graph()` 创建一个无向图对象 $G$，这意味着对于任意一条边 $(u, v) \in E$，也隐含 $(v, u) \in E$，即边是双向的。接着，调用 `add_nodes_from()` 向图中添加了四个节点 $V = \{a, b, c, d\}$，分别代表图中的四个位置或实体。

随后通过 `add_edges_from()` 添加边，并为每条边定义一个权重 `weight`，这些权重构成一个函数 $w: E \rightarrow \mathbb{R}^+$，表示从一个节点到另一个节点的“代价”或“距离”。具体来说：

- $w(a, b) = 3$
- $w(a, c) = 8$
- $w(a, d) = 5$
- $w(b, c) = 6$
- $w(c, d) = 2$

这使得整张图可以用一个加权邻接矩阵 $A$ 表示，其中 $A_{ij} = w(v_i, v_j)$，否则为 $0$。这个矩阵是对称的，因为图是无向的。

接着，代码通过变量 `pos` 显式地指定每个节点在二维平面上的位置：
- $a = (0, 0)$
- $b = (1, 0)$
- $c = (1, 1)$
- $d = (0, 1)$

这使得图形布局固定，便于可视化。

最后，使用 `nx.draw_networkx()` 绘制节点与边结构，并用 `nx.draw_networkx_edge_labels()` 在边上标注每条边的权重，从而使图既包含拓扑结构，也体现了边的数值信息。

综上，这段代码完整构建了一个五边的加权无向图，并在平面上实现其可视化表达，表达了数学对象 $G = (V, E, w)$ 的一个具体几何模型。

## 初始化

〔代码〕
```python
import matplotlib.pyplot as plt
import networkx as nx
```

## 无向图

〔代码〕
```python
undirected_G = nx.Graph()
```

## 增加节点

〔代码〕
```python
undirected_G.add_nodes_from(['a','b','c','d'])
```

## 增加有权边

〔代码〕
```python
undirected_G.add_edges_from([('a','b', {'weight':3}),
                             ('a','c', {'weight':8}),
                             ('a','d', {'weight':5}),
                             ('b','c', {'weight':6}),
                             ('c','d', {'weight':2})])
```

## 定义节点坐标

〔代码〕
```python
pos = {'a':[0, 0], 
       'b':[1, 0],
       'c':[1, 1],
       'd':[0, 1]}
```

## 可视化

〔代码〕
```python
plt.figure(figsize = (6,6))
nx.draw_networkx(undirected_G, pos = pos, node_size = 188)

edge_labels = nx.get_edge_attributes(undirected_G, 'weight')

# 在图上绘制边的权重
nx.draw_networkx_edge_labels(undirected_G, pos, edge_labels=edge_labels)
```

![绘图输出：`LA_15_01_04` 第 13 单元](assets/notebooks/MadeEasy/LA_15_01_04_c13_1.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_15_02_01.ipynb

Chapter 15

# 用Networkx绘制有向图
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度构建并可视化了一个**有向图（Directed Graph）**。有向图可以用**有向邻接矩阵**或有向边集来表示，其本质是一个**带有方向的关系网络**。我们从头解释这段代码所做的数学含义：

---

首先，我们使用 `nx.DiGraph()` 创建了一个有向图对象 `directed_G`。数学上，这对应一个**有序对**：

$G = (V, E)$

其中：
- $V$ 是节点集合（Vertices），在这里是 $\{a, b, c, d\}$；
- $E$ 是有向边集合（Edges），每条边是一个有序对，例如 $(a, b)$ 表示一条从节点 $a$ 指向节点 $b$ 的边。

---

接下来，我们添加了7条有向边。我们可以用边集 $E$ 表示如下：

$$
E = \{(a, b), (b, a), (a, c), (d, a), (b, c), (c, d), (d, c)\}
$$

注意，这些边是**有向的**，例如 $(a, b) \ne (b, a)$，两者是不同的边，代表不同的方向。特别是 $(c, d)$ 与 $(d, c)$ 同时出现，表示在节点 $c$ 和 $d$ 之间存在**双向关系**。

---

若将此图转换为**有向邻接矩阵** $A$，其定义如下：

$A_{ij} = 1$ 表示存在一条从节点 $i$ 指向节点 $j$ 的边，否则 $A_{ij} = 0$。

例如，在本图中：

- $A_{ab} = 1$，表示 $a \to b$；
- $A_{ba} = 1$，表示 $b \to a$；
- $A_{ad} = 0$，因为 $a$ 没有指向 $d$。

因此邻接矩阵是一个**非对称矩阵**，矩阵的对称性反映图的对称性。

---

定义了节点的位置 `pos` 后，我们通过 `nx.draw_networkx` 将图形可视化。每个节点的位置是一个二维向量，例如：

- $pos(a) = (0, 0)$
- $pos(b) = (1, 0)$
- $pos(c) = (1, 1)$
- $pos(d) = (0, 1)$

这对应于将节点嵌入二维平面中的一种方式，可以看成一个函数 $f: V \rightarrow \mathbb{R}^2$，将每个节点映射到二维坐标空间。

---

可视化时，`connectionstyle='arc3, rad=0.1'` 的作用是将**双向边**画成**弯曲的曲线**，避免两条方向相反的边重叠，使图结构更清晰可读。也就是说，在 $(a, b)$ 和 $(b, a)$ 同时存在时，会分别画出从 $a \to b$ 的箭头和从 $b \to a$ 的反向箭头。

---

最终，整个图形代表的是一个**带方向的结构网络**，可以用于模拟现实世界中许多“单向”关系，例如航班网络、网页链接、任务依赖等。数学上这是研究**图遍历、连通性、强连通分量、拓扑排序、路径最短路**等问题的基础结构。

## 初始化

〔代码〕
```python
import matplotlib.pyplot as plt
import networkx as nx
```

## 有向图

〔代码〕
```python
directed_G = nx.DiGraph()
```

## 节点

〔代码〕
```python
directed_G.add_nodes_from(['a','b','c','d'])
```

## 有向边

〔代码〕
```python
directed_G.add_edges_from([('a','b'),
                           ('b','a'),
                           ('a','c'),
                           ('d','a'),
                           ('b','c'),
                           ('c','d'),
                           ('d','c')])
```

## 定义节点坐标

〔代码〕
```python
pos = {'a':[0, 0], 
       'b':[1, 0],
       'c':[1, 1],
       'd':[0, 1]}
```

## 可视化

〔代码〕
```python
plt.figure(figsize = (6,6))
nx.draw_networkx(directed_G, pos = pos, node_size = 188,
                connectionstyle = 'arc3, rad = 0.1')
```

![绘图输出：`LA_15_02_01` 第 13 单元](assets/notebooks/MadeEasy/LA_15_02_01_c13_0.png)

〔代码〕
```python
A = nx.adjacency_matrix(directed_G).toarray()
A
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_15_02_02.ipynb

Chapter 15

# 从邻接矩阵到有向图
《线性代数》 | 鸢尾花书：数学不难

这段代码从数学角度出发，完整展示了如何利用一个邻接矩阵构造一个有向图（Directed Graph），并进行可视化和矩阵抽取。在此过程中，它隐含了对图结构 $G = (V, E)$ 的建模，其中 $V$ 是节点集合，$E$ 是有向边的集合。下面详细从数学视角展开说明。

---

首先，代码中手动定义了一个 $4 \times 4$ 的邻接矩阵：

$$
A = \begin{bmatrix}
0 & 1 & 1 & 0 \\
1 & 0 & 1 & 0 \\
0 & 0 & 0 & 1 \\
1 & 0 & 1 & 0 \\
\end{bmatrix}
$$

这个矩阵是一个**非对称矩阵**，即 $A \ne A^\top$，说明所表示的是一个**有向图（Directed Graph）**。矩阵 $A_{ij} = 1$ 表示存在一条从节点 $i$ 指向节点 $j$ 的边。比如 $A_{0,1} = 1$ 意味着从节点 0 指向节点 1 有一条边；$A_{1,0} = 1$ 则表示它是互相连通的，但并不表示所有边都成对出现。

我们可以把这个邻接矩阵看作一个从集合 $\{0, 1, 2, 3\}$ 到自己映射的函数 $A: V \times V \to \{0,1\}$，定义每对节点是否存在有向边。

---

接下来，用 `nx.DiGraph(adjacency_matrix)` 创建了一个有向图对象。此时，图的边集合 $E$ 就由矩阵 $A$ 的非零元素定义：

$E = \{ (i, j) \mid A_{ij} = 1 \}$。

然后用映射字典将节点 $0, 1, 2, 3$ 分别重命名为 `'a', 'b', 'c', 'd'`，这相当于给图的每个顶点赋予更直观的标签。也就是说，原本的节点 $0$ 被标记为 `'a'`，以此类推。

---

节点的布局位置由一个字典 `pos` 定义，明确指定了每个节点在二维平面上的位置，这与数学上常见的图嵌入（Graph Embedding）思想类似：我们把离散结构嵌入到二维欧几里得空间中便于观察。

随后调用 `nx.draw_networkx()` 进行可视化。每个节点都被绘制在平面上，它们之间的有向边用箭头或连接线显示出方向，从而清晰表达出邻接关系。

---

最后，调用 `nx.adjacency_matrix(directed_G).toarray()` 将图的邻接结构重新转换为 NumPy 数组形式的矩阵 $A$，这一步本质上是把图从结构对象重新映射为代数对象，即从图 $G$ 恢复邻接矩阵 $A$：

$$
A_{ij} = \begin{cases}
1, & \text{如果存在一条从节点 } i \text{ 到节点 } j \text{ 的边} \\
0, & \text{否则}
\end{cases}
$$

这使我们可以对图进行代数分析，比如求特征值分解、计算图谱、拉普拉斯矩阵、传播路径等，建立从图论结构到线性代数操作的桥梁。

---

总结一句话：  
> 这段代码以邻接矩阵为出发点，构造了一个有向图，通过可视化展现其结构，并重新提取邻接矩阵以便后续代数处理，从而实现图论与矩阵代数之间的互通。

## 初始化

〔代码〕
```python
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
```

## 定义邻接矩阵

〔代码〕
```python
adjacency_matrix = np.array([[0, 1, 1, 0],
                             [1, 0, 1, 0],
                             [0, 0, 0, 1],
                             [1, 0, 1, 0]])
```

## 创建有向图

〔代码〕
```python
directed_G = nx.DiGraph(adjacency_matrix, nodetype=int)
# 用邻接矩阵创建无向图

# 构造节点映射
mapping = {0: 'a', 1: 'b', 2: 'c', 3: 'd'}

# 重命名节点
directed_G = nx.relabel_nodes(directed_G, mapping)
```

## 定义节点坐标

〔代码〕
```python
pos = {'a':[0, 0], 
       'b':[1, 0],
       'c':[1, 1],
       'd':[0, 1]}
```

## 可视化

〔代码〕
```python
plt.figure(figsize = (6,6))
nx.draw_networkx(directed_G, pos = pos, node_size = 188, with_labels=True)
```

![绘图输出：`LA_15_02_02` 第 11 单元](assets/notebooks/MadeEasy/LA_15_02_02_c11_0.png)

## 邻接矩阵

〔代码〕
```python
A = nx.adjacency_matrix(directed_G).toarray()
A
```

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)

## 文件：LA_15_04_01.ipynb

Chapter 15

# 空手道俱乐部成员聚类
《线性代数》 | 鸢尾花书：数学不难

首先，代码导入了常用的数学、绘图库，包括NumPy、Pandas、Matplotlib、NetworkX和Seaborn。随后，调用`nx.karate_club_graph()`导入了Zachary’s Karate Club图$G$，这是一个经典的无向图，用来模拟俱乐部成员间的社交关系。节点代表成员，边代表成员之间的友好关系。

接着，利用`spring_layout`布局（基于弹簧模型优化）生成节点的位置`pos`，并用`draw_networkx`函数绘制了整个图$G$。这一部分是直观展示图结构。

之后，代码通过`nx.adjacency_matrix(G).toarray()`提取了图$G$的邻接矩阵$A$，邻接矩阵是一个$34\times34$的矩阵，其中$A_{ij}=1$表示节点$i$与节点$j$有边相连，$A_{ij}=0$表示无连接。邻接矩阵$A$用Seaborn绘制了热力图，帮助我们视觉上感知节点之间的连接模式。

接着，计算度矩阵$D$，即每个节点的度数（连接的边数量）作为主对角线元素，非对角线为0的对角矩阵。数学上，若节点$i$的度数为$d_i$，那么度矩阵为：

$$
D = \text{diag}(d_1,d_2,\ldots,d_{34})
$$

这里，$d_i = \sum_{j} A_{ij}$。同样地，度矩阵也以热力图的方式展示。

在度分析部分，代码首先对节点的度数降序排列，得到度数序列。并画出每个节点对应的度数条形图，横轴是节点编号，纵轴是对应的度数。随后自定义了一个函数`filter_value`，用于筛选出具有特定度数的节点，便于后续以不同颜色渲染不同度数的节点。在这一部分，代码用`viridis`色带根据不同度数着色节点，强调节点度数的分布差异。

然后，计算无向图的标准拉普拉斯矩阵$L$。拉普拉斯矩阵的定义是：

$$
L = D - A
$$

其中$D$是度矩阵，$A$是邻接矩阵。矩阵$L$反映了图的连接结构，在图论中有非常重要的应用，例如图的切割、聚类等。这里同样绘制了$L$的热力图。

接下来，计算了归一化拉普拉斯矩阵$L_{\text{norm}}$。归一化是为了消除节点度数的影响，使得后续的谱分析更加稳定。归一化拉普拉斯的定义为：

$$
L_{\text{norm}} = D^{-\frac{1}{2}} L D^{-\frac{1}{2}}
$$

其中$D^{-\frac{1}{2}}$是度矩阵$D$主对角线上元素的平方根倒数。代码中首先用NumPy构建了$D^{-\frac{1}{2}}$，然后矩阵相乘得到$L_{\text{norm}}$，并再次绘制其热力图。

随后进行特征值分解，对归一化拉普拉斯矩阵$L_{\text{norm}}$执行$\text{eig}$分解，求得其特征值$\lambda_i$和对应的特征向量$v_i$。即：

$$
L_{\text{norm}} v_i = \lambda_i v_i
$$

这里得到的特征值$\lambda_i$按照从小到大的顺序排列，特征向量$v_i$也按对应顺序重排。对所有特征向量构成的矩阵$V_{\text{sorted}}$以及特征值对角矩阵进行可视化热力图展示。

接下来，代码将特征值按节点编号绘制条形图。每个条代表一个节点，条高表示特征值大小。可以观察到，最小的特征值为0，对应归一化拉普拉斯矩阵的常见特性（因为拉普拉斯矩阵总是半正定的）。

在低维空间投影部分，代码选取了特征向量矩阵$V_{\text{sorted}}$的第一列和第二列，绘制成二维散点图。根据第二个特征向量（通常称为Fiedler向量）$v_2$的符号，将节点分为两类：$v_2 > 0$的一类用红色表示，$v_2 < 0$的一类用蓝色表示。每个节点的位置由$(v_1,v_2)$确定，并在图中标上节点编号。这个过程相当于用前两个特征向量构造了一个低维空间，将原图的高维结构进行可视化降维，捕捉图的社区结构。

最后，代码依据$v_2$的符号，将原图节点上色：$v_2>0$的节点为红色，$v_2<0$的节点为蓝色，再次在原图$G$上绘制，从而清晰地看到俱乐部成员在社交网络中自然形成的两大社群。这实际上就是**谱聚类**（Spectral Clustering）最核心的直观步骤。

## 初始化

〔代码〕
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
import seaborn as sns
```

## 导入数据

〔代码〕
```python
G = nx.karate_club_graph() 
# 空手道俱乐部图
```

## 可视化

〔代码〕
```python
pos = nx.spring_layout(G,seed=2) 

plt.figure(figsize = (6,6))
nx.draw_networkx(G,
                 pos = pos)
```

![绘图输出：`LA_15_04_01` 第 7 单元](assets/notebooks/MadeEasy/LA_15_04_01_c7_0.png)

## 邻接矩阵

〔代码〕
```python
A = nx.adjacency_matrix(G).toarray()
```

〔代码〕
```python
plt.figure(figsize=(8, 8))
sns.heatmap(A, cmap="viridis", square=True, 
            cbar=True, linecolor = 'k', 
            linewidths = 0.1)
```

![绘图输出：`LA_15_04_01` 第 10 单元](assets/notebooks/MadeEasy/LA_15_04_01_c10_1.png)

## 度矩阵

〔代码〕
```python
degrees = np.sum(A, axis=1)
```

〔代码〕
```python
D = np.diag(degrees)
```

〔代码〕
```python
plt.figure(figsize=(8, 8))
sns.heatmap(D, cmap="viridis", 
            square=True, cbar=True, 
            linecolor = 'k', linewidths = 0.1)
```

![绘图输出：`LA_15_04_01` 第 14 单元](assets/notebooks/MadeEasy/LA_15_04_01_c14_1.png)

## 度分析

〔代码〕
```python
degree_sequence = sorted((d for n, d in G.degree()), 
                         reverse=True)
# 度数大小排序
dmax = max(degree_sequence)
dict_degree = dict(G.degree())
```

〔代码〕
```python
# 每个节点的具体度数
plt.bar(dict_degree.keys(),dict_degree.values())
plt.xlabel('Node label')
plt.ylabel('Degree')
plt.xlim(0, 33)
plt.grid(True)
```

![绘图输出：`LA_15_04_01` 第 17 单元](assets/notebooks/MadeEasy/LA_15_04_01_c17_0.png)

〔代码〕
```python
# 自定义函数，过滤dict
def filter_value(dict_, unique):
    
    newDict = {}
    for (key, value) in dict_.items():
        if value == unique:
            newDict[key] = value
            
    return newDict
```

〔代码〕
```python
# 根据度数大小渲染节点
unique_deg = set(degree_sequence)
# 取出节点度数独特值

colors = plt.cm.viridis(np.linspace(0, 1, len(unique_deg)))
# 独特值的颜色映射

plt.figure(figsize = (6,6))
nx.draw_networkx_edges(G, pos)
# 绘制图的边

# 分别绘制不同度数节点
for deg_i, color_i in zip(unique_deg,colors):
    
    dict_i = filter_value(dict_degree,deg_i)
    nx.draw_networkx_nodes(G, pos, 
                           nodelist = list(dict_i.keys()), 
                           node_color = color_i)
```

![绘图输出：`LA_15_04_01` 第 19 单元](assets/notebooks/MadeEasy/LA_15_04_01_c19_1.png)

## 计算拉普拉斯矩阵

〔代码〕
```python
L = D - A
```

〔代码〕
```python
plt.figure(figsize=(8, 8))
sns.heatmap(L, cmap="viridis", 
            square=True, cbar=True, 
            linecolor = 'k', linewidths = 0.1)
```

![绘图输出：`LA_15_04_01` 第 22 单元](assets/notebooks/MadeEasy/LA_15_04_01_c22_1.png)

## 计算归一化拉普拉斯

〔代码〕
```python
D_inv_sqrt = np.diag(1.0 / np.sqrt(degrees))
```

〔代码〕
```python
L_norm = D_inv_sqrt @ L @ D_inv_sqrt
```

〔代码〕
```python
plt.figure(figsize=(8, 8))
sns.heatmap(L_norm, cmap="viridis", 
            square=True, cbar=True, 
            linecolor = 'k', linewidths = 0.1)
```

![绘图输出：`LA_15_04_01` 第 26 单元](assets/notebooks/MadeEasy/LA_15_04_01_c26_1.png)

## 特征值分解

〔代码〕
```python
lambdas,V = np.linalg.eig(L_norm)
# 特征值分解
```

〔代码〕
```python
# 按特征值有小到大排列
lambdas_sorted = np.sort(lambdas)
V_sorted = V[:, lambdas.argsort()]
```

## 特征向量

〔代码〕
```python
plt.figure(figsize=(8, 8))
sns.heatmap(V_sorted,cmap = 'viridis',
            square = True,
            linecolor = 'k', linewidths = 0.1)
```

![绘图输出：`LA_15_04_01` 第 31 单元](assets/notebooks/MadeEasy/LA_15_04_01_c31_1.png)

## 特征值

〔代码〕
```python
plt.figure(figsize=(8, 8))
sns.heatmap(np.diag(lambdas_sorted),
            cmap = 'viridis',square = True,
            # xticklabels = [], yticklabels = [],
            linecolor = 'k', linewidths = 0.1)
```

![绘图输出：`LA_15_04_01` 第 33 单元](assets/notebooks/MadeEasy/LA_15_04_01_c33_1.png)

〔代码〕
```python
plt.bar(dict_degree.keys(),lambdas_sorted)
plt.ylabel('Ascending eigenvalue')
plt.xlabel('Rank')
plt.xlim(0,33)
plt.ylim(0,2)
plt.grid(True)
```

![绘图输出：`LA_15_04_01` 第 34 单元](assets/notebooks/MadeEasy/LA_15_04_01_c34_0.png)

## 低维度空间投影

〔代码〕
```python
plt.figure(figsize = (6,6))

# 根据纵轴 y 值，分别筛选两类点
positive_idx = V_sorted[:,1] > 0
negative_idx = V_sorted[:,1] < 0

# 画纵轴大于0的点，红色
plt.scatter(V_sorted[positive_idx, 0], V_sorted[positive_idx, 1], 
            color='red', label='y > 0')

# 画纵轴小于0的点，蓝色
plt.scatter(V_sorted[negative_idx, 0], V_sorted[negative_idx, 1], 
            color='blue', label='y < 0')

# 给每个散点添加节点编号
for i in range(V_sorted.shape[0]):
    plt.text(V_sorted[i,0]+0.003, V_sorted[i,1]+0.003,  # 文本位置稍微偏移一点
             str(i),  # 节点编号
             fontsize=10, 
             ha='center', va='center')

plt.grid(True)
plt.xlabel('First eigenvector')
plt.ylabel('Second eigenvector')
plt.legend()  # 添加图例
plt.savefig('特征向量散点图带标签和颜色区分.svg')
```

![绘图输出：`LA_15_04_01` 第 36 单元](assets/notebooks/MadeEasy/LA_15_04_01_c36_0.png)

## 聚类

〔代码〕
```python
colors = [ "r" for i in range(0,34)] 
for i in range(0,34):
    if (V_sorted[i,1] < 0):
        colors[i] = "b"
```

〔代码〕
```python
plt.figure(figsize = (6,6))
nx.draw_networkx(G,pos,
                 # with_labels = False,
                 node_color=colors)
```

![绘图输出：`LA_15_04_01` 第 39 单元](assets/notebooks/MadeEasy/LA_15_04_01_c39_0.png)

作者	**生姜DrGinger**  
脚本	**生姜DrGinger**  
视频	**崔崔CuiCui**  
开源资源	[**GitHub**](https://github.com/Visualize-ML)  
平台	[**油管**](https://www.youtube.com/@DrGinger_Jiang)		
		[**iris小课堂**](https://space.bilibili.com/3546865719052873)		
		[**生姜DrGinger**](https://space.bilibili.com/513194466)
