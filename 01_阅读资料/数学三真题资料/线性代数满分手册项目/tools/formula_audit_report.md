> 汇总：30 个文件，7123 条公式，26 项问题。

# 公式链路审计报告

生成时间：2026/11/30 23:29:12

审计方法：HTML 产物按浏览器视角解析（剥离 script/style/pre/code，去标签，还原实体），Markdown 源稿按纯文本解析；
逐条提取 `\(...\)` 与 `\[...\]` 公式，调用项目内置 KaTeX `renderToString({throwOnError:true})` 实际渲染。

乱码根因复现：公式中未转义的 `<`（如 `r(A)<n`）会被浏览器当作标签起始，吞掉 `\[` 结束符与后续正文，
因此本审计对 HTML 产物保留"标签剥离"步骤，任何残留的截断公式都会被 KaTeX 判为失败。

## source\four-theme-draft\00_全局导读.md

- 字节 6626；公式 17；定界符 \[ 6/6、\( 11/11、\begin 6/6
- 无公式错误

## source\four-theme-draft\01_主题一_方程组与空间.md

- 字节 29678；公式 261；定界符 \[ 38/38、\( 223/223、\begin 21/21
- 无公式错误

## source\four-theme-draft\02_矩阵及其运算_逆矩阵_伴随矩阵_秩.md

- 字节 35234；公式 419；定界符 \[ 89/89、\( 330/330、\begin 79/79
- 无公式错误

## source\four-theme-draft\03_主题三_不变量特征方向与结构分解.md

- 字节 26276；公式 270；定界符 \[ 49/49、\( 221/221、\begin 22/22
- **错误 1 项**
  - 第 597 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 5: x^*x&̲gt;0 | x^*x&gt;0

## source\four-theme-draft\04_主题四_二次型正交与正定.md

- 字节 56001；公式 706；定界符 \[ 86/86、\( 620/620、\begin 73/73
- 无公式错误

## source\site\pages\guide.html

- 字节 9504；公式 0；定界符 \[ 0/0、\( 0/0、\begin 0/0
- 无公式错误

## source\site\pages\labs.html

- 字节 8655；公式 45；定界符 \[ 0/0、\( 45/45、\begin 0/0
- 无公式错误

## source\site\pages\matrix.html

- 字节 16136；公式 170；定界符 \[ 8/8、\( 162/162、\begin 2/2
- **错误 2 项**
  - 第 78 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 5: r(A)&̲lt;n | r(A)&lt;n
  - 第 113 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 7: r(A)=2&̲lt;3-1 | r(A)=2&lt;3-1

## source\site\pages\quadratic.html

- 字节 13916；公式 100；定界符 \[ 12/12、\( 88/88、\begin 1/1
- **错误 5 项**
  - 第 82 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 16: x^{\mathrm T}Ax&̲gt;0 | x^{\mathrm T}Ax&gt;0
  - 第 83 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 13: \text{全部特征值}&̲gt;0 \ \Longle… | \text{全部特征值}&gt;0
\ \Longleftrightarrow\ \text{全部顺序主子式}&gt;0
\ \Longleftrightarrow\ \text{正惯性指数}=n
  - 第 97 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 9: a^2-4a+1&̲lt;0 | a^2-4a+1&lt;0
  - 第 127 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 10: \lambda_i&̲gt;0 | \lambda_i&gt;0
  - 第 127 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 8: Delta_1&̲gt;0,Delta_2&gt… | Delta_1&gt;0,Delta_2&gt;0

## source\site\pages\space.html

- 字节 14488；公式 118；定界符 \[ 10/10、\( 108/108、\begin 6/6
- **错误 5 项**
  - 第 93 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 10: \dim N(A)&̲gt;0 | \dim N(A)&gt;0
  - 第 113 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 13: (r(A)=r(A,b)&̲lt;n | (r(A)=r(A,b)&lt;n
  - 第 123 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 5: r(A)&̲lt;n | r(A)&lt;n
  - 第 130 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 13: (r(A)=r(A,b)&̲lt;3 | (r(A)=r(A,b)&lt;3
  - 第 131 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 5: r(A)&̲lt;r(A,b) | r(A)&lt;r(A,b)

## source\site\pages\structure.html

- 字节 16750；公式 161；定界符 \[ 15/15、\( 146/146、\begin 3/3
- **错误 3 项**
  - 第 49 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 67: …rightarrow r(A)&̲lt;n \Longleft… | |A|=0
\Longleftrightarrow A\ \text{不可逆}
\Longleftrightarrow r(A)&lt;n
\Longleftrightarrow Ax=0\ \
  - 第 66 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 8: \lambda&̲lt;0 | \lambda&lt;0
  - 第 142 行 KaTeX 失败：KaTeX parse error: Expected 'EOF', got '&' at position 5: x^*x&̲gt;0 | x^*x&gt;0

## index.html

- 字节 3034；公式 0；定界符 \[ 0/0、\( 0/0、\begin 0/0
- 无公式错误

## mobile\index.html

- 字节 206776；公式 1798；定界符 \[ 264/263、\( 1544/1541、\begin 210/210
- **错误 5 项**
  - \[ 与 \] 不配对：264 / 263
  - \( 与 \) 不配对：1544 / 1541
  - 第 1966 行 KaTeX 失败：KaTeX parse error: Can't use function '\(' in math mode at position 45: …um_{j 最后一步用到 \̲(̲e_i^Te_j\) 在 \(… | e_i^T\beta_k=e_i^T\alpha_k-\sum_{j 
 最后一步用到 \(e_i^Te_j\) 在 \(i\ne j\) 时为 0、\(i=j\) 时为 1。减完就直，不靠运气。 

  - 第 2099 行 KaTeX 失败：KaTeX parse error: Can't use function '\(' in math mode at position 51: …正定了？ 不一定。例 3 的 \̲(̲A | \Delta_2=1-4=-3 
  先猜一猜：对角元全为正，是不是就正定了？ 不一定。例 3 的 \(A
  - 第 2105 行 KaTeX 失败：KaTeX parse error: Can't use function '\(' in math mode at position 25: … 双曲线 负定 全 \̲(̲ \(\Delta_k | \Delta_n  双曲线  
  负定  全 \(  \(\Delta_k

## desktop\index.html

- 字节 99319；公式 17；定界符 \[ 6/6、\( 11/11、\begin 6/6
- 无公式错误

## desktop\labs.html

- 字节 105261；公式 0；定界符 \[ 0/0、\( 0/0、\begin 0/0
- 无公式错误

## desktop\matrix.html

- 字节 138465；公式 452；定界符 \[ 89/89、\( 363/363、\begin 88/88
- 无公式错误

## desktop\quadratic.html

- 字节 166469；公式 789；定界符 \[ 87/86、\( 712/709、\begin 74/74
- **错误 5 项**
  - \[ 与 \] 不配对：87 / 86
  - \( 与 \) 不配对：712 / 709
  - 第 291 行 KaTeX 失败：KaTeX parse error: Can't use function '\(' in math mode at position 45: …um_{j 最后一步用到 \̲(̲e_i^Te_j\) 在 \(… | e_i^T\beta_k=e_i^T\alpha_k-\sum_{j 
 最后一步用到 \(e_i^Te_j\) 在 \(i\ne j\) 时为 0、\(i=j\) 时为 1。减完就直，不靠运气。 

  - 第 424 行 KaTeX 失败：KaTeX parse error: Can't use function '\(' in math mode at position 51: …正定了？ 不一定。例 3 的 \̲(̲A | \Delta_2=1-4=-3 
  先猜一猜：对角元全为正，是不是就正定了？ 不一定。例 3 的 \(A
  - 第 430 行 KaTeX 失败：KaTeX parse error: Can't use function '\(' in math mode at position 25: … 双曲线 负定 全 \̲(̲ \(\Delta_k | \Delta_n  双曲线  
  负定  全 \(  \(\Delta_k

## desktop\space.html

- 字节 134779；公式 325；定界符 \[ 38/38、\( 287/287、\begin 22/22
- 无公式错误

## desktop\structure.html

- 字节 126934；公式 278；定界符 \[ 49/49、\( 229/229、\begin 23/23
- 无公式错误

## desktop\__diag.html

- 字节 669；公式 0；定界符 \[ 0/0、\( 0/0、\begin 0/0
- 无公式错误

## desktop\__diag_inline.html

- 字节 14129；公式 0；定界符 \[ 0/0、\( 0/0、\begin 0/0
- 无公式错误

## chapters\det.html

- 字节 9613；公式 40；定界符 \[ 10/10、\( 30/30、\begin 5/5
- 无公式错误

## chapters\eigen.html

- 字节 8212；公式 36；定界符 \[ 13/13、\( 23/23、\begin 2/2
- 无公式错误

## chapters\elementary-system.html

- 字节 10295；公式 41；定界符 \[ 0/0、\( 41/41、\begin 4/4
- 无公式错误

## chapters\matrix.html

- 字节 8981；公式 48；定界符 \[ 15/15、\( 33/33、\begin 6/6
- 无公式错误

## chapters\quad.html

- 字节 7721；公式 29；定界符 \[ 9/9、\( 20/20、\begin 2/2
- 无公式错误

## chapters\rank.html

- 字节 7434；公式 22；定界符 \[ 5/5、\( 17/17、\begin 2/2
- 无公式错误

## chapters\vectors.html

- 字节 10460；公式 32；定界符 \[ 11/11、\( 21/21、\begin 0/0
- 无公式错误

## source\desktop-index.template.html

- 字节 55793；公式 63；定界符 \[ 0/0、\( 63/63、\begin 2/2
- 无公式错误

## source\four-theme-draft\线性代数满分手册_四主题版.html

- 字节 116215；公式 886；定界符 \[ 230/230、\( 656/656、\begin 144/144
- 无公式错误
