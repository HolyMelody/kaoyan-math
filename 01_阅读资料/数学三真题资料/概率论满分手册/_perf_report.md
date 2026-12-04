# 《概率论满分手册》手机版卡顿诊断报告

诊断日期：2026-12-04。只读诊断，未改动任何文件。

## 0. 先说结论

用户感知的"滑上滑下很卡、HTML卡"**不是单一原因，而是三层叠加**：

1. **运行时 DOM 高达 ~13 万节点**（KaTeX 每个公式同时输出 MathML + HTML 两套标记，且 MathML 被 CSS 隐藏但仍在 DOM 里占节点）。这是滑动卡顿的最大来源。
2. **`fitMath`（规则91执行器）在 ~3000 个 `.katex` 元素上做强制同步布局**：每个元素最多 5 轮 `getComputedStyle` + `getBoundingClientRect` + `scrollWidth` 读写交替，打开后和每次 resize 都会触发，移动端上是秒级主线程阻塞。
3. **2MB 单文件把 KaTeX 库 + 全部字体 base64 + CSS 内联进 `<head>`**（body 起始偏移 ~1.76M 字符），首屏要先解析 ~1.7MB 文本再 `window.load` 后同步渲染 2443 个公式——打开即卡。

## 1. DOM 规模量化（实测）

| 文件 | 大小 | body 起始偏移 | body 内标签数 | 说明 |
|---|---|---|---|---|
| `mobile/概率论满分手册｜移动阅读版.html` | 4.94 MB | 815 字符 | **130,689** | KaTeX 已预渲染：`class="katex"` ×2955，`<span>` ×87,845，`<math>` ×2955（MathML 全套 mo/mi/mn/mrow/msub/msup/mfrac…） |
| `概率论满分手册-手机版.html` / `-V2.html` / `-印刷版.html` | 各 ~2.1 MB | ~1.76M 字符 | ~4,300 | **并未预渲染**：body 里仍是 TeX 源码（`\(` ×2357、`\[` ×86），head 内联了 KaTeX JS+CSS+字体 base64 |
| `mobile/index.html`（源文件） | 333 KB | 459 字符 | ~4,300 | 同上 TeX 源码，KaTeX 走 `../vendor/` 外链 |

关键修正：根目录的"手机版.html"**不是**预渲染版，它和源文件一样是客户端渲染；真正的"海量 span"在 `mobile/概率论满分手册｜移动阅读版.html`（4.9MB，浏览器另存/导出版）。

运行时 DOM 估算：

- 预渲染版：静态 130,689 标签 → **DOM ~13 万节点**。
- 2.1MB 单文件版：静态 4,300 标签，但 `window.load` 时 `renderMathInElement(document.body)` 同步渲染 2443 个公式 → 渲染后 DOM 同样膨胀到 **~10–13 万节点**（KaTeX 每个公式平均 ~30 个 HTML span + 一整棵 MathML）。
- 两条路径殊途同归：**最终都是十万级节点的 DOM**。

## 2. 渲染路径对比：哪种更卡

| | `mobile/…移动阅读版.html`（4.9MB 预渲染） | `概率论满分手册-手机版.html`（2.1MB 客户端渲染） |
|---|---|---|
| 首屏瓶颈 | 解析 4.9MB HTML（13 万标签一次性构建 DOM），移动端明显 | 解析 1.76MB head（KaTeX JS 275KB + CSS + ~1MB 字体 base64），然后 load 后同步渲染 2443 公式 |
| 打开后 | KaTeX 渲染已完成，但 fitMath 仍要对 2955 个 `.katex` 全量测量 | KaTeX 渲染（秒级卡顿）→ fitMath 再卡一次 |
| 滚动 | DOM 已巨大，样式/布局成本高 | 同上（渲染完成后 DOM 一样大） |
| 结论 | **打开稍慢、滚动一样卡** | **打开明显卡（渲染+测量双重阻塞），滚动一样卡** |

DOM 节点数才是滑动卡顿的决定因素；2MB 文件额外多付"打开时卡"的代价。**预渲染版只是不把卡顿放在打开瞬间，并没有解决滑动卡顿。**

## 3. CSS 嫌疑（按危害排序）

文件：`assets/css/mobile-book.css`、`assets/css/book.css`（两个版本引用同一套）。

1. **`fitMath` 配套的强制布局（JS 问题，见 §4）是最大元凶**，CSS 只是放大器。
2. `backdrop-filter:blur(6px)` — `.book-nav`（mobile-book.css:203）。固定在视口顶部的模糊层，移动端滚动时**每帧都要重新采样背景**，是已知的滚动掉帧来源。
3. `#readProgress`：`position:fixed` + `transition:width .08s linear`（mobile-book.css:22-27）。scroll 监听每次事件改 `width`，且带 80ms 过渡 → 滚动期间该条**持续动画、持续重绘**。虽是 3px 高的窄条，移动端仍是每帧一次 paint。
4. `.exam-stick .exam-q{position:sticky}` + `.exam-a{max-height:62vh;overflow-y:auto}`（mobile-book.css:342-343）— 题目吸顶嵌套在内层滚动容器里，sticky 在 overflow 祖先内每次滚动都要重新计算层叠，且产生嵌套滚动链（滚轮/触摸手势易"抢滚动"，用户会感觉"卡"）。
5. 大量 `overflow-x:auto` 滚动容器：`.display-math`（book.css:32-33，嵌套两层）、`.table-scroll` ×~40。每个都是独立滚动/裁剪上下文，移动端合成层开销叠加。
6. `@media(max-width:640px)` 下 `.table-scroll` 全部 `display:block` 卡片化（mobile-book.css:312-320）：289 个 `tr`、839 个 `td` 全部改盒模型 + 每个 `td::before` 生成内容 —— 一次性大重排，但之后每次内容/字体变化都会重算。
7. `box-shadow`/`border-radius` 多处（.book 大阴影、.proof-card、.exam-card、.toc-tab 大阴影）—— 单个不贵，13 万节点下 paint 面积大时会放大。
8. `html{scroll-behavior:smooth}`（book.css:8）— 锚点跳转平滑滚动，轻微。
9. `body.mobile` 大面积 `radial-gradient` 背景（mobile-book.css:9）— 静态，不重绘，基本无害。

**没有发现** `will-change` 滥用、`filter`/`mix-blend-mode`、CSS `animation` 无限循环等更严重的问题；主要是 backdrop-filter + sticky/嵌套滚动 + 巨型 DOM 三件套。

## 4. JS 嫌疑

页面尾部脚本（index.html 与各生成版完全相同）：

1. **`fitMath`（规则91执行器v2）— 头号元凶**
   - `document.querySelectorAll('.katex')` 全量遍历（预渲染版 2955 个 / 渲染版 2443 个）。
   - 每个元素：先 `getComputedStyle` 读 fontSize，再循环最多 **5 轮** `getBoundingClientRect()` + `scrollWidth` + 写 `style.fontSize`。读-写-读交替 = **每轮强制同步 layout**；最坏 ~1.5 万次强制重排，全部在主线程同步执行。
   - 触发时机：`DOMContentLoaded` 后 50/300/900/2000ms 各跑一次 `all()` + `document.fonts.ready` + `window.load` + **每次 resize（150ms 防抖）**。即打开后 2 秒内主线程被反复打满，用户前几秒内滚动必卡。
   - `limitFor()` 里 `closest()` 链 + `getBoundingClientRect()` 再叠一层。
2. **`renderMathInElement(document.body)` 挂在 `window.load`**（生成版/源文件相同）：2443 个公式一次同步渲染，移动端秒级阻塞；`window.load` 还要等 1.76MB 内联资源"加载"完，雪上加霜。
3. **IntersectionObserver 回调低效**：`es.forEach(en => links.forEach(a => a.classList.toggle('active', ...)))` —— 每个进入视口的标题都把 ~200 个 TOC 链接全部 toggle 一遍 classList，O(标题数 × 链接数)，滚动跨章节时密集触发。
4. **readProgress scroll 监听**：已是 `{passive:true}`（好），但每个 scroll 事件都写 `style.width` 并触发 CSS transition（见 §3.3）。
5. TOC 构建：`querySelectorAll('h1,h2,h3')` 建 ~200 个 `<a>` —— 一次性，无害。
6. 未发现 `setInterval`、`requestAnimationFrame` 循环、非 passive 滚动监听。

## 5. 优化建议（按性价比排序，只建议不动手）

| # | 建议 | 改哪个文件 | 预期收益 | 风险 |
|---|---|---|---|---|
| 1 | **砍掉或大幅收窄 `fitMath`**：只对 `.display-math` 内的 `.katex`（~117 个 display + 少量超宽行内）测量，行内公式改用 CSS `max-width`/`overflow` 兜底；或改为仅在 resize 且宽度变化 >8px 时跑一次，去掉 50/300/900/2000ms 四连发 | 各 HTML 尾部 `<script>`（生成脚本源头，需找到生成器同步改） | ★★★★★ 打开卡顿和 resize 卡顿的最大头，预计省掉绝大部分强制布局 | 低：个别超宽行内公式可能溢出，可保留一版只对溢出元素二次处理 |
| 2 | **隐藏 MathML 不渲染**：KaTeX 输出含 `<math>` MathML 树（占 DOM 近一半节点）。生成/导出时用 `output:'html'` 或渲染后删除 `.katex-mathml` 节点（CSS 已 `display:none`，删掉零视觉影响） | 生成脚本 / 或一行 JS：`document.querySelectorAll('.katex-mathml').forEach(e=>e.remove())` 放在 fitMath 之前 | ★★★★ DOM 减半（13万→~7万），布局/绘制全面受益 | 低：失去无障碍语义和复制 LaTeX 源码能力；可只在移动版删 |
| 3 | **去掉 `.book-nav` 的 `backdrop-filter`**，改不透明或半透明纯色背景 | `assets/css/mobile-book.css:203` | ★★★ 滚动每帧少一次全屏采样模糊 | 极低：视觉略实 |
| 4 | **readProgress 改用 `transform: scaleX()`**（需配合 `transform-origin:left`），去掉 `transition:width`；或直接 `width` 但删 transition | `mobile-book.css:22-27` + 尾部 readProgress 脚本 | ★★ 滚动期间不再持续动画重绘 | 极低 |
| 5 | **IntersectionObserver 回调优化**：先算出当前应激活的 heading id，再一次性只切换变化的链接（记录 prevActive），不要每个 entry 全量 toggle | 各 HTML 尾部 TOC `<script>` | ★★ 滚动跨章时减少 ~4 万次 classList 操作/批 | 低 |
| 6 | **`.exam-stick` 嵌套滚动改造**：`.exam-a` 的 `overflow-y:auto` 与页面滚动抢手势是"卡"感来源之一；可改为不内滚（让卡片自然撑开）或 `overscroll-behavior` 已有，可考虑仅在真题多的章节启用 | `mobile-book.css:342-346` + 对应 JS | ★★ 触摸滚动手感改善 | 中：改动阅读交互，需真机验证 |
| 7 | **拆分 KaTeX 字体**：2.1MB 单文件把全部 ~30 个字体 base64 内联，首屏解析重。保留 woff2 但只内联 Main/AMS/Common 3-4 个高频字体，其余走外链；或干脆放弃单文件、用 `mobile/index.html` + `vendor/` 目录（浏览器缓存后回访极快） | 生成脚本（字体内联逻辑） | ★★ 首屏加载/解析时间 | 低：离线单文件场景会多几个请求 |
| 8 | **长文档分章/虚拟化（治本）**：13 万节点单页滚动，任何重排都贵。中期可按 `book-section` 分块懒渲染（IntersectionObserver 进入视口才渲染该块公式），或拆成多页 | 架构级，改动大 | ★★★★★ 理论上根治 | 高：改动面大，建议作为二期 |

**不建议动的**：`scroll` 监听已 passive；TOC/抽屉本身用 transform 动画（合成器线程），没问题；表格 `display:block` 卡片化是一次性成本。

## 6. 验证方法建议（未执行）

- Chrome DevTools → Performance 录屏滚动 3 秒，看主线程是否被 Layout/UpdateLayoutTree 占满（预期：fitMath 期间 100% 主线程）。
- `document.getElementsByTagName('*').length` 在手机上跑一下确认 ~13 万。
- 逐条回滚验证：先只删 fitMath 的 4 次定时触发，体感应立刻改善。
