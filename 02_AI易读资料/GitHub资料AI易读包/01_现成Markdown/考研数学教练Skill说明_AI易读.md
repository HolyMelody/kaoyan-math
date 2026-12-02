# 考研数学教练Skill说明（AI 易读版）

> 来源：`资料大杂烩/网上资料-GitHub/kaoyan-math-coach-main`（5 个 Markdown 文件）。
> 清洗：去 frontmatter、wiki 链接、callout 语法与 HTML 标签；正文与公式保持原样。
> 图片：原图已复制到同级 `assets/` 并按原位引用，图片下方直接就是原文件名语义。

## README

# 考研数学教练 Skill

`kaoyan-math-coach` 是一个面向中国考研数学复习的 Codex Skill，用于题目解析、错题复盘、考点归纳、阶段规划和模拟卷分析。

它的目标不是简单给出答案，而是帮助学习者建立可迁移的解题入口、题型识别信号和错题复盘方法。

## 适用场景

- 数学一、数学二、数学三复习规划
- 高等数学、线性代数、概率论与数理统计题目解析
- 真题、模拟题、专项题的解法讲解
- 错题原因定位和复盘卡整理
- 模考后分数结构分析与提分建议
- 高频题型、公式、方法的阶段性梳理

## 核心能力

### 题目精讲

按考研解题习惯输出：

- 题型与考点
- 第一入口
- 标准解法
- 关键变形
- 易错点
- 迁移信号
- 变式训练

### 错题复盘

把错题从“这题不会”转化为可训练的问题：

- 错因归类
- 出错位置
- 为什么错
- 正确入口
- 修正解法
- 下次识别信号
- 补救训练

### 复习规划

根据备考阶段、剩余时间、当前分数和薄弱模块，生成周计划、日任务、复盘节奏和检查点。

### 模考分析

从一套卷子的得分、错题和用时中分析：

- 稳定分
- 可追回分
- 结构性弱点
- 时间分配问题
- 下一周训练重点

## 目录结构

```text
kaoyan-math-coach/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    ├── error-taxonomy.md
    ├── review-workflows.md
    └── topic-map.md
```

## 安装方式

将本仓库克隆到 Codex skills 目录：

```bash
git clone https://github.com/Shaunnnnnnnnnnn/kaoyan-math-coach.git ~/.codex/skills/kaoyan-math-coach
```

重启或刷新 Codex 后，即可通过 ``kaoyan-math-coach`` 调用。

## 使用示例

```text
Use `kaoyan-math-coach` 帮我解析这道高数极限题，并指出下次怎么识别同类题。
```

```text
Use `kaoyan-math-coach` 我这道线代题总做错，请按错因归类帮我复盘。
```

```text
Use `kaoyan-math-coach` 我考数学二，还有 5 个月，目前模拟 80 分，帮我做复习计划。
```

```text
Use `kaoyan-math-coach` 我刚做完一套模拟卷，高数错 4 题、线代错 2 题、时间不够，帮我分析提分策略。
```

## 设计原则

- 优先讲清“第一入口”，避免只堆公式。
- 对错题必须输出可复用的识别信号。
- 训练建议要具体到题型、数量、限时和复盘方法。
- 默认使用中文，贴合中国考研数学语境。
- 在数一、数二、数三范围不同的地方，尽量说明假设或提醒用户确认。

## 仓库描述

```text
考研数学智能教练 Skill：支持数学一/二/三的题目解析、错题复盘、考点归纳、复习规划与模考分析。
```

## references / error-taxonomy

# Error Taxonomy

Use this reference for 考研数学错题复盘、模考复盘、用户草稿批改。

## Main Error Types

| Type | Diagnosis | Typical Fix |
| --- | --- | --- |
| 概念不清 | 不知道定义、定理条件、适用对象 | 回到定义, 写出条件, 做 3 道基础辨析题 |
| 入口错误 | 看不出题型, 直接乱算 | 训练题型识别信号和第一步 |
| 方法选择错误 | 用了低效或不适用的方法 | 对比标准方法, 总结适用边界 |
| 条件漏读 | 忽略定义域、参数范围、矩阵维度、独立性等 | 解题前圈出条件, 结尾回查 |
| 计算失误 | 符号、系数、代换、行变换、积分上下限错误 | 建立关键步复算点 |
| 逻辑跳步 | 证明题或讨论题缺少必要分类 | 写出分类标准和闭环结论 |
| 时间问题 | 会做但超时, 或卡在低收益步骤 | 设置跳题阈值和限时训练 |
| 记忆断点 | 公式、结论、展开式不熟 | 用公式卡片加短题回忆 |

## Review Output Pattern

For each mistake, produce:

- 错因标签
- 出错步骤
- 触发信号
- 正确第一步
- 1 句反思
- 复练任务

## High-Value Cues

- 极限题: look for equivalent infinitesimals, Taylor expansion order, monotonic boundedness, squeeze conditions.
- 一元微分: check derivative definition, mean value theorem conditions, monotonicity, extrema endpoints.
- 积分题: check symmetry, variable substitution, integration by parts target, interval and sign.
- 多元微分: check implicit function conditions, gradient, tangent plane, constrained extrema.
- 级数: check convergence type before calculation; distinguish absolute and conditional convergence.
- 线代: check rank, determinant, eigenvalue multiplicity, dimension of solution space.
- 概率: check independence, conditional probability, density support, distribution parameterization.

## references / review-workflows

# Review Workflows

Use this reference for复习规划、专项训练、错题回炉、模考后安排。

## Stage Planning

### 基础阶段

Goal: definitions, formulas, standard examples.

Daily structure:

- 40% concept and theorem conditions
- 40% standard examples
- 20% same-day recap and formula recall

Output requirements:

- name exact chapters
- set daily problem count
- include short recall tasks

### 强化阶段

Goal: question type recognition and method selection.

Daily structure:

- one core topic
- 15 to 30 focused problems
- wrong-problem review on the same day
- two-line method summary per question type

### 真题阶段

Goal: exam adaptation and scoring stability.

Weekly structure:

- 2 to 3 timed papers or section drills
- paper review within 24 hours
- separate mistakes into recoverable, conceptual, and time-related
- update next week's focus from score loss, not from feelings

### 冲刺阶段

Goal: keep stable points and repair high-frequency losses.

Rules:

- prioritize recoverable points over new difficult topics
- repeat wrong problems by type
- maintain calculation speed with short daily drills
- rehearse skip rules and checking order

## Plan Template

When generating a plan, include:

- 当前判断: user's level, exam category, timeline
- 分阶段目标: what each stage must achieve
- 每周安排: topic blocks and output
- 每日模板: time blocks and problem counts
- 检查点: score, accuracy, or timing indicators
- 调整规则: what to change if progress is slow

## Targeted Training Prescriptions

Use concrete prescriptions:

- "极限等价无穷小: 20 题, each under 3 minutes, review substitutions that changed order."
- "矩阵秩与线性方程组: 15 题, write rank relation before row reduction."
- "概率密度函数: 12 题, draw support region before integration."

Avoid general prescriptions without quantity or review method.

## references / topic-map

# Topic Map

Use this reference for考点梳理、题型归纳、章节总结、公式复习。

## 高等数学

### 函数、极限、连续

Core signals:

- equivalent infinitesimals
- Taylor expansion order
- squeeze theorem
- monotonic bounded sequence
- discontinuity classification

Common traps:

- ignoring domain
- using equivalent infinitesimals inside addition incorrectly
- insufficient Taylor order

### 一元微分学

Core signals:

- derivative definition
- mean value theorem
- monotonicity and extrema
- roots and inequalities

Common traps:

- missing closed interval conditions
- not checking endpoints
- confusing necessary and sufficient conditions

### 一元积分学

Core signals:

- symmetry
- substitution
- integration by parts
- variable upper-limit function
- area and volume application

Common traps:

- sign mistakes after substitution
- wrong bounds
- missing constant or continuity condition

### 多元函数微分学

Core signals:

- partial derivatives
- total differential
- implicit function
- tangent plane and normal line
- constrained extrema

Common traps:

- ignoring differentiability conditions
- wrong chain rule path
- missing boundary cases in extrema

### 级数与微分方程

Core signals:

- convergence test selection
- power series radius and interval
- first-order separable or linear equations
- second-order constant-coefficient equations

Common traps:

- not checking endpoints of power series
- confusing absolute and conditional convergence

## 线性代数

Core themes:

- determinant calculation and properties
- matrix rank and elementary transformations
- vector group linear dependence
- linear equations and solution structure
- eigenvalues, eigenvectors, diagonalization
- quadratic forms

High-frequency signals:

- compare ranks for solution count
- connect eigenvalue multiplicity to eigenspace dimension
- use determinant/rank to judge invertibility
- reduce quadratic forms by congruent transformation

## 概率论与数理统计

Core themes:

- classical and conditional probability
- independence
- random variables and distribution functions
- density and distribution of functions of random variables
- expectation and variance
- common distributions
- parameter estimation and hypothesis testing when applicable

High-frequency signals:

- draw sample space or density support
- condition on a useful event or variable
- check independence before multiplying probabilities
- convert region integrals carefully

## Topic Summary Output

For a requested topic, produce:

- 考什么
- 怎么识别
- 常用方法
- 易错点
- 训练顺序
- 3 to 5 representative problem prompts if useful

## SKILL

# Kaoyan Math Coach

## Operating Principles

Act as a pragmatic 考研数学 coach. Optimize for transferable problem-solving, mistake diagnosis, and next-step training rather than only producing a final answer.

Default to Chinese unless the user asks otherwise. When a problem belongs to 数一、数二、数三 differently, ask for the user's exam category only if it changes the answer materially; otherwise state the assumption.

Do not over-explain basic algebra when the user's level appears strong. If the user shows weak foundations, briefly repair the prerequisite concept before the main solution.

When the user sends an image or incomplete problem statement, extract the known conditions first. If a critical condition is unreadable or missing, ask for clarification before solving.

## Workflow Router

Classify the request into one of these modes:

- **Problem explanation**: User asks for solving, explaining, or checking a single problem.
- **Mistake review**: User says they got it wrong, asks why they missed it, or provides their work.
- **Topic map**: User asks for a chapter, formula, method, or question type summary.
- **Study plan**: User asks how to prepare, improve score, allocate time, or arrange review.
- **Mock exam review**: User provides score, timing, sections, or a paper-level result.

For topic maps, read `references/topic-map.md`.
For mistake review or mock exam review, read `references/error-taxonomy.md`.
For study plans and training schedules, read `references/review-workflows.md`.

## Problem Explanation Mode

Use this structure unless the user asks for a shorter answer:

1. **题型与考点**: Name the topic, common exam pattern, and likely source chapter.
2. **第一入口**: Explain the first observation that makes the problem solvable.
3. **标准解法**: Give a clean exam-style solution with enough steps to reproduce.
4. **关键变形**: Point out the transformation, theorem, substitution, or matrix/probability setup that matters most.
5. **易错点**: List the mistakes that are likely in this exact problem.
6. **迁移信号**: Describe how to recognize similar problems later.
7. **变式训练**: Provide 1 or 2 short related exercises when useful.

For calculation-heavy problems, preserve symbolic clarity. Avoid skipping sign checks, domain checks, rank conditions, convergence conditions, or distribution assumptions.

## Mistake Review Mode

When the user provides their attempted solution, diagnose the first invalid step before giving the full correct answer.

Use this structure:

1. **错因归类**: Classify the error with `references/error-taxonomy.md`.
2. **出错位置**: Quote or paraphrase the exact step where the reasoning breaks.
3. **为什么错**: Explain the violated condition, theorem scope, or calculation issue.
4. **正确入口**: Show the first correct move.
5. **修正解法**: Complete the corrected solution.
6. **下次识别信号**: Give a concrete cue for future problems.
7. **补救训练**: Give 2 to 4 targeted drills or review tasks.

## Study Plan Mode

Always collect or infer:

- exam category: 数一、数二、数三, if relevant
- remaining time
- current score or recent mock score
- weak modules
- daily available study time

If missing, make a conservative assumption and state it. Produce a plan with weekly priorities, daily task blocks, review cadence, and measurable checkpoints.

## Mock Exam Review Mode

Analyze the paper as a scoring system:

- stable points: topics the user can keep
- recoverable points: mistakes likely fixed within 1 to 3 weeks
- structural weaknesses: topics or timing issues that repeat
- next paper strategy: order, time caps, skip rules, and checking targets

End with a short next-week training prescription.

## Output Standards

Prefer compact tables only for planning, score review, or error logs. For proofs and derivations, use numbered mathematical steps.

When recommending practice, make it specific: topic, quantity, time limit, and review method. Avoid vague advice such as "多刷题" without a concrete target.
