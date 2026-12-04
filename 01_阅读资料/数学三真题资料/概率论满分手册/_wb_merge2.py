# -*- coding: utf-8 -*-
# 习题册终合：合并 _wb_add1/_wb_add2 片段 + 审计修复 + 裸</>转义 + 目录计数更新
import io, re, os

base = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
wb = base + r'\概率论满分手册-习题册.html'
s = io.open(wb, encoding='utf-8').read()

# ---------- 1) 合并 _wb_add1.html ----------
a1 = io.open(base + r'\_wb_add1.html', encoding='utf-8').read()
c1 = '<!-- 插入到 id="ex-moment"'
c2 = '<!-- 插入到 id="ex-limit"'
i1, i2 = a1.index(c1), a1.index(c2)
moment_cards = a1[a1.index('-->', i1) + 3:a1.index(c2)].strip()
limit_cards = a1[a1.index('-->', i2) + 3:].strip()
assert 'id="ex-' not in moment_cards and 'id="ex-' not in limit_cards
assert s.count('<h2 id="ex-limit"') == 1 and s.count('<h2 id="ex-stats"') == 1
s = s.replace('<h2 id="ex-limit"', moment_cards + '\n\n<h2 id="ex-limit"', 1)
s = s.replace('<h2 id="ex-stats"', limit_cards + '\n\n<h2 id="ex-stats"', 1)

# ---------- 2) 合并 _wb_add2.html ----------
a2 = io.open(base + r'\_wb_add2.html', encoding='utf-8').read()
b1 = '<!-- ==================== A. ex-stats'
b2 = '<!-- ==================== B. ex-events'
j1, j2 = a2.index(b1), a2.index(b2)
stats_cards = a2[a2.index('-->', j1) + 3:a2.index(b2)].strip()
events_cards = a2[a2.index('-->', j2) + 3:].strip()
assert 'id="ex-' not in stats_cards and 'id="ex-' not in events_cards
assert s.count('<h2 id="ex-events"') == 1 and s.count('</main>') == 1
s = s.replace('<h2 id="ex-events"', stats_cards + '\n\n<h2 id="ex-events"', 1)
s = s.replace('</main>', events_cards + '\n</main>', 1)

# ---------- 3) 目录计数 ----------
s = s.replace('数字特征（4）', '数字特征（7）')
s = s.replace('极限定理（3）', '极限定理（6）')
s = s.replace('数理统计（3）', '数理统计（6）')
s = s.replace('条件概率与事件（3）', '条件概率与事件（6）')

# ---------- 4) 审计修复 ----------
# 4a. q-2018-7：补回选择题选项
old = '<p><b>题目：</b>\\(X\\) 的密度满足 \\(f(1+x)=f(1-x)\\)，且 \\(\\int_0^2f(x)dx=0.6\\)，求 \\(P\\{X\\lt0\\}\\)。</p>'
new = ('<p><b>题目：</b>设随机变量 \\(X\\) 的概率密度 \\(f(x)\\) 满足 \\(f(1+x)=f(1-x)\\)，且 \\(\\int_0^2f(x)\\,dx=0.6\\)，则 \\(P\\{X\\lt0\\}=\\)（　）</p>\n'
       '<p>A. \\(0.2\\)　B. \\(0.3\\)　C. \\(0.4\\)　D. \\(0.5\\)</p>')
assert s.count(old) == 1
s = s.replace(old, new)
old = '<p><b>答案：</b>\\(P\\{X\\lt0\\}=0.2\\)。</p>'
assert s.count(old) == 1
s = s.replace(old, '<p><b>答案：</b>选 A，\\(P\\{X\\lt0\\}=0.2\\)。</p>')

# 4b. q-2025-9：补回选择题选项
old = '用泊松分布近似求 \\(P\\{T\\le1\\}\\)。</p>'
assert s.count(old) == 1
s = s.replace(old, '用泊松分布近似求 \\(P\\{T\\le1\\}\\)（　）</p>\n<p>A. \\(\\frac{1}{e^2}\\)　B. \\(\\frac{2}{e^2}\\)　C. \\(\\frac{3}{e^2}\\)　D. \\(\\frac{4}{e^2}\\)</p>')
old = '<p><b>答案：</b>\\(\\dfrac{3}{e^2}\\)。</p>'
assert s.count(old) == 1
s = s.replace(old, '<p><b>答案：</b>选 C，\\(\\dfrac{3}{e^2}\\)。</p>')

# 4c. q-2022-9：选项 A 由 0 改为 1/8
old = '<p>A. \\(0\\)　B. \\(\\frac16\\)　C. \\(\\frac13\\)　D. \\(\\frac12\\)</p>'
assert s.count(old) == 1
s = s.replace(old, '<p>A. \\(\\frac18\\)　B. \\(\\frac16\\)　C. \\(\\frac13\\)　D. \\(\\frac12\\)</p>')

# 4d. q-2021-16 变式：修正错误结论（甲盒1红3白 → E(X)=1/4,E(Y)=9/20,E(XY)=3/20,Cov=3/80,ρ=1/√33≈0.174 正相关）
old = ('<p><b>变式训练：</b>若甲盒改为 1 红 3 白、乙盒仍为 2 红 2 白，先从甲取一球放入乙再从乙取一球，求 \\(\\rho\\)。</p>\n'
       '<p>提示：\\(P(Y=1\\mid X=1)=3/5\\)、\\(P(Y=1\\mid X=0)=2/5\\) 中只有第一式改变，\\(E(XY)=\\frac14\\cdot\\frac35=\\frac{3}{20}\\)，可得 \\(\\rho=\\frac{3/20-1/4}{1/4}=-\\frac15\\)（负相关：甲盒红球少，放入白球的概率更大，乙盒红球被稀释）。</p>')
new = ('<p><b>变式训练：</b>若甲盒改为 1 红 3 白、乙盒仍为 2 红 2 白，先从甲取一球放入乙再从乙取一球，求 \\(\\rho\\)。</p>\n'
       '<p>提示：\\(P(X=1)=\\frac14\\)，条件概率变为 \\(P(Y=1\\mid X=1)=\\frac35\\)（乙盒变 3 红 2 白）、\\(P(Y=1\\mid X=0)=\\frac25\\)（乙盒变 2 红 3 白）。于是 \\(E(X)=\\frac14\\)、\\(E(Y)=\\frac14\\cdot\\frac35+\\frac34\\cdot\\frac25=\\frac{9}{20}\\)、\\(E(XY)=\\frac14\\cdot\\frac35=\\frac{3}{20}\\)，\\(\\operatorname{Cov}=\\frac{3}{20}-\\frac14\\cdot\\frac{9}{20}=\\frac{3}{80}>0\\)。方差：\\(D(X)=\\frac{3}{16}\\)、\\(D(Y)=\\frac{9}{20}-\\left(\\frac{9}{20}\\right)^2=\\frac{99}{400}\\)，故 \\(\\rho=\\frac{3/80}{\\sqrt{\\frac{3}{16}\\cdot\\frac{99}{400}}}=\\frac{1}{\\sqrt{33}}\\approx0.174\\)——<b>正相关</b>：甲盒红球少反而稀释得更狠，放入红球那一支对 \\(E(XY)\\) 的贡献权重变大。</p>')
assert s.count(old) == 1, '变式原文未命中'
s = s.replace(old, new)

# ---------- 5) 数学环境内裸 < > 转义 ----------
def fix_math(m):
    inner = m.group(0)
    inner = inner.replace('<', '\\lt').replace('>', '\\gt')
    return inner
pat = re.compile(r'\\\(.*?\\\)|\\\[.*?\\\]', re.S)
s, n = pat.subn(fix_math, s)
print('数学环境转义替换段数:', n)

io.open(wb, 'w', encoding='utf-8', newline='').write(s)

# ---------- 6) 校验 ----------
cards = len(re.findall(r'class="exam-card"', s))
anchors = re.findall(r'id="q-\d{4}-\d+"', s)
print('exam-card:', cards, '唯一锚点:', len(set(anchors)))
print('div:', s.count('<div'), s.count('</div>'))
import collections
dup = [k for k, v in collections.Counter(anchors).items() if v > 1]
print('重复锚点:', dup)
