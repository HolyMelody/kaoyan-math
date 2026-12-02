# 考研数学三线性代数满分体系

本目录是完整的本地网页项目。入口为 index.html，可直接离线打开。项目提供移动书籍版和桌面互动版，两者使用同一套本地 KaTeX 和章节数据。

## 目录
- index.html：版本选择入口
- mobile/index.html：移动书籍版，连续正文、紧凑公式、浮层目录
- desktop/index.html：桌面互动版，章节导航、Canvas 图示、真题筛选和交互演示
- `data/real_questions.json`：按知识点需用时载入的 2016—2026 线性代数定位记录；1987—2015 通过题号索引按专题检索，不逐题复制
- `data/mapping.json`：章节—前置—考点—图示映射第一批
- `全局导读.html`：全书本质、章节依赖、零基础路线与老手复习模式
- `chapters/`：七章主线章节：向量组、矩阵、初等变换与方程组、行列式、秩与空间、特征值与相似、二次型
- `制作说明.md`：本批变更、核验和未完成项
- `制作提示词.md`、`资料阅读整理记录.md`：项目约束与资料交接
- assets/css/：移动书籍版样式
- tools/build_two_versions.js：重新生成两个入口
- archive/：每次改版前的项目备份和旧版资料

## 使用
直接双击 index.html。公式使用项目内置 KaTeX，两个版本都支持离线打开。

重新生成版本，运行 node tools/build_two_versions.js。


