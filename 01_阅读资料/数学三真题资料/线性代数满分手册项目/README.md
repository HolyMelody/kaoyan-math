# 考研数学三线性代数满分体系

本目录是完整的本地网页项目。入口为 index.html，可直接离线打开。项目提供移动书籍版和桌面互动版，两者使用同一套本地 KaTeX 和章节数据。

## 目录
- index.html：版本选择入口
- mobile/index.html：移动书籍版，连续正文、紧凑公式、浮层目录
- desktop/index.html：桌面互动版，章节导航、Canvas 图示、章节交互演示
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

## 内容源说明（2026-12-04 审计）
- `mobile/index.html` 是移动书籍版的**唯一内容源**（四主题版正文）。
- `source/four-theme-draft/*.md` 为 2026-11-30 旧稿，缺少后续全部交互组件（exam-card、proof-ladder、inline-lab、expert 等），**勿运行** `tools/build_site.js`、`source/four-theme-draft/build_book.js`、`tools/build_two_versions.js`——它们会用旧稿覆盖当前成品。
- 根目录 `线性代数满分手册-手机版/V2/印刷版.html` 为内联 KaTeX 字体的自包含版。修改 `mobile/index.html` 后运行 `py -X utf8 tools/build_standalone.py all` 重新生成三个 HTML；PDF 用无头浏览器 `--no-pdf-header-footer` 打印生成（参考 commit 记录）。




## 2026-11-28 内容边界调整

独立真题索引、真题筛选页和自测页已移除。真题只作为知识点讲解中的案例、推导和迁移说明出现。
