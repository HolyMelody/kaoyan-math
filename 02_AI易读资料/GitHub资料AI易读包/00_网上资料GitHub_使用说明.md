# 网上资料-GitHub｜AI 易读包

把 `资料大杂烩/网上资料-GitHub/` 下 9 个仓库的资料整理为纯 Markdown：UTF-8 编码、无 HTML、无脚本，可整份或按分节投喂给 AI。原始资料未改动。

> 同目录已有的 `00_使用说明.md` 是更早一批 `GitHub资料/` 的说明，与本包无关，未覆盖。

## 一、示意图的处理方式

线性代数的示意图不是配图，很多命题本身就是图形陈述——"矩阵移动整张网格""最小二乘是正交投影""单位圆经 SVD 变成椭圆"，脱离图去读文字，理解会塌陷。因此本包没有沿用"图转一句话描述"的做法，而是分四层处理：

| 层 | 做法 | 解决的问题 |
|---|---|---|
| 原图引用 | 图片复制或渲染到 `assets/`，在原文位置以 `![图注](相对路径)` 引用 | 图不丢；AI 读到引用即知此处有图，人可随时对照 |
| 读图笔记 | 图下附 `**读图**：`，记录图中可见的矩阵元素、向量坐标、坐标轴范围、区域与映射关系 | 让 AI 拿到可复算的参数，而不只是"这是一张示意图" |
| 源码保留 | LaTeX 的 TikZ 绘图以 ```tikz 代码块原样保留 | 坐标、节点文字、箭头方向都在源码里，可据此精确重建图形 |
| 页图渲染 | 纯矢量绘图的 PDF 按整页渲染，不裁切图区 | 避免裁切把坐标标签一并切掉；保留图与上下文的相对位置 |

几点取舍需要说明：

- **读图笔记会标注"图中未标数值"**。笔记里的数值取自图上标注，视觉识别在细小上下标处并不可靠；若笔记与同页正文的公式冲突，以正文为准。本包曾有一例把矩阵读成 `[[1,3],[0,1]]` 而正文为 `[[2,1],[0,1]]`，已改为只描述结构、不强行反推矩阵。
- **颜色必须保留**。线代图里红色常表示变换后的像、不同色表示不同向量，灰阶渲染会抹掉这层语义（例如 RGB 颜色模型那页，红绿蓝三通道全变灰点）。本包全部使用彩色渲染，代价是 566 页图约 94 MB。
- **GIF 动图不逐帧转述**，保留原文件引用；动图对应的是连续过渡，静态帧无法表达。
- **TikZ 保留的是源码而非渲染图**，对 AI 更直接：`node {行空间}`、`dim r`、箭头 `->` 都是可读文本。

## 二、四档产物

### 01 现成 Markdown（直接清洗）

| 文件 | 来源 | 图 |
|---|---|---|
| `线性代数笔记_AI易读.md` | `linear-algebra-main`，115 个 md | 27 张原图（含 3 个 GIF），24 条读图笔记 |
| `MIT18.06线性代数笔记_AI易读.md` | `mit-18.06-linalg-notes-master`，37 个 md | 10 张原图 + 10 条读图笔记 |
| `考研数学教练Skill说明_AI易读.md` | `kaoyan-math-coach-main`，5 个 md | 无（Skill 配置说明，非数学正文） |

`linear-algebra-main` 的 `附件/几何直觉/` 是一套连续编号的几何直觉图，文件名本身即语义标签——从"向量的两种基本动作""张成与冗余方向"，到"最小二乘是正交投影""二次型的主轴与能量"，覆盖了线代最需要图的环节。清洗时保留原图并原位引用，未降级为文字占位。

### 02 LaTeX 源码（源码转 Markdown）

| 文件 | 来源 | 图 |
|---|---|---|
| `线性代数未竟之美_AI易读.md` | `LALU.tex` 按 include 展开，约 193 万字 | 19 张插图 + 19 条读图笔记 |
| `数学笔记Notes_AI易读.md` | `Notes for Mathematics.tex` | 19 段 TikZ 源码 |
| `图释线性代数_AI易读.md` | `The-Art-of-Linear-Algebra-zh-CN-main` | 20 条图注；EPS 图未随包提供 |
| `考研数学一·高等数学_AI易读.md` | `Math-master/advanced-math`，19 个 tex | 62 段 TikZ 源码 |
| `考研数学一·线性代数_AI易读.md` | `Math-master/linear-algebra`，12 个 tex | 1 段 TikZ 源码 |
| `考研数学一·概率统计_AI易读.md` | `Math-master/probability-theory-and-mathematical-statistics`，10 个 tex | 15 段 TikZ 源码 |

`Linear-Algebra-Left-Undone-new/讲义/figs/` 下有 20 个独立插图 PDF，每张都配有 TikZ 源码，内容正是线代的核心几何图：四个基本子空间、奇异值分解的几何意义、线性变换的体积变化、混合积的几何意义、若当基 Young 图。这些图已渲染为 PNG 并在正文对应位置引用。

### 03 PDF 正文（按页抽取）

`线性代数不难_中文正文_AI易读.md`：来自 `Linear-Algebra-Made-Easy...` 的中文正文，69 个 PDF / 879 页。已剔除英文版与 PPT 版（各约 2200 页，内容重复）。

这本书是"用可视化讲线代"，图即正文。879 页中 566 页含图，全部整页渲染为彩色 PNG，存于 `assets/made_easy/<PDF 名>/pNNN.png`，并在页首以 `![第N页图示]` 引用。页眉页码与页脚免责声明已裁掉，只留正文与图。

### 04 Notebook（抽取单元）

| 文件 | 来源 | 图 |
|---|---|---|
| `线性代数及其应用笔记_notebook_AI易读.md` | 20 个 ipynb | 无（图在仓库 `_image/`，见 05） |
| `MadeEasy_notebook_AI易读.md` | 88 个 ipynb | 109 张代码输出图 |

代码以 ```python 保留；取回了 code cell 的内嵌输出图并紧跟在对应代码之后——**代码给参数、图给结果**，两者相邻时图的解释力最强。这是读图笔记的另一种形式：不必描述图，读代码里的矩阵与坐标即可。

### 05 图片索引

`图片索引与描述_AI易读.md`：195 个图片文件。135 个 PNG/JPG 与 10 张关键 PNG 已逐张生成中文描述；50 个 EPS 矢量图保留路径与说明（其内容已包含在同仓库 PDF/tex 的图注中）。

## 三、规模

| 项目 | 数量 |
|---|---|
| Markdown 文件 | 14 个 |
| 正文总量 | 约 440 万字 |
| 图片引用 | 731 处 |
| 图片文件 | 约 740 个（含 03 的 566 页图） |
| TikZ 源码块 | 99 段 |
| 读图笔记 | 53 条 |
| 图片体积 | 约 105 MB（03 占 94 MB） |

## 四、使用建议

- **查概念与公式**：读 `01_现成Markdown` 与 `02_LaTeX源码`，这两档公式最可靠。
- **看行图与列图**：MIT 18.06 的 10 张插图已配读图笔记，讲的是「按行看是直线相交、按列看是向量组合」这套双重读法。
- **找几何直觉**：先读 `01_现成Markdown/线性代数笔记_AI易读.md` 的 24 条读图笔记，它们按"向量的动作 → 矩阵移动空间 → 子空间 → 特征方向 → 二次型"排列，是一条完整的可视化主线。
- **看可视化讲解**：读 `03_MadeEasy中文正文`，每页图都能点开原图；配合 `04_Notebooks` 的代码复现。
- **复现实验**：读 `04_Notebooks`，代码与输出图配套。
- `线性代数笔记_AI易读.md` 原仓库自述"由 AI 根据手写板书转写，尚未人工逐项核对"，公式与题面请对照其它资料复核。

## 五、重建方式

所有产物由 `_work/github_ai/` 下的脚本生成，原始资料未改动：

```bash
# 01 现成 Markdown（带图）
python _work/github_ai/build_md_repos_v2.py

# 02 LaTeX 源码（保留 TikZ）
python _work/github_ai/render_figs.py                  # 需 Python313：渲染 18 张独立插图
python _work/github_ai/tex_to_md.py

# 03 PDF 正文（带页图）
/c/Users/xyh/AppData/Local/Programs/Python/Python313/python.exe _work/github_ai/extract_made_easy_v2.py

# 04 Notebook（带输出图）
python _work/github_ai/extract_notebooks_v2.py

# 读图笔记回填
python _work/github_ai/insert_img_notes.py

# 05 图片索引
python _work/github_ai/build_image_index.py
python _work/github_ai/build_image_index_final.py
```

读图笔记原文存放在 `_work/github_ai/img_notes/`，按"文件名 TAB 笔记"一行一图，可直接增改后重跑回填脚本。
