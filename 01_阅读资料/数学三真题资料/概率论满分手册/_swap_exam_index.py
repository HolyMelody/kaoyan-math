# -*- coding: utf-8 -*-
# 把六个"本节真题精讲"节的 exam-card 整段替换成"题号+超链接"索引
import io, sys, re

BASE = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册"
FILES = [
    BASE + r"\mobile\index.html",
    BASE + r"\概率论满分手册-手机版.html",
    BASE + r"\概率论满分手册-V2.html",
    BASE + r"\概率论满分手册-印刷版.html",
]

# 每节: (anchor_id, [(年,题型,题号,考点), ...])
SECTIONS = [
    ("rv-s9", [
        (2023, "解答", 22, "分布函数·函数的分布——密度积分求 F，再做 e^X 变换并判期望是否存在"),
        (2019, "填空", 14, "F(X) 当随机变量用：分布函数单调性翻译成 X 的区间"),
        (2018, "选择", 7,  "密度关于 x=1 对称，先把区间镜像搬过去再求概率"),
        (2025, "选择", 9,  "20 个独立 0-1 变量之和是二项分布，用泊松近似"),
        (2020, "填空", 14, "X 被 3 取余：按同余分类，每堆都是等比级数"),
        (2023, "选择", 8,  "泊松分布的 E|X−EX|：绝对值拆成指示函数"),
        (2024, "选择", 8,  "密度关于 1/2 对称，三阶中心矩直接为 0"),
    ]),
    ("joint-s9", [
        (2016, "解答", 22, "均匀分布区域几何化：密度常数化、事件翻成面积、用定义验独立"),
        (2020, "解答", 22, "半圆均匀分布被两条直线切成扇形，读 0-1 联合分布律和相关系数"),
    ]),
    ("moment-s9", [
        (2021, "填空", 16, "两次摸球的相关系数：0-1 变量 + 条件概率求 E(XY)"),
        (2023, "填空", 16, "X+Y 与 X−Y 的相关系数，协方差双线性"),
        (2022, "选择", 8,  "不相关就能把方差拆开相加（方差可加）"),
        (2016, "选择", 8,  "XY 的方差没有可乘性，回定义拆矩"),
    ]),
    ("limit-s9", [
        (2022, "选择", 9,  "X_i² 的样本均值依概率收敛到 E(X²)，大数定律"),
        (1989, "填空", 5,  "切比雪夫不等式：P(|X−μ|≥3σ)≤1/9"),
        (2001, "解答", 19, "中心极限定理：装箱问题标准化三步法"),
    ]),
    ("stats-s10", [
        (2024, "解答", 22, "最大次序统计量 X_(n)：无偏常数 c 与最小均方误差"),
        (2022, "解答", 22, "两组指数样本合并似然，求 θ 的最大似然估计"),
        (2023, "选择", 10, "σ 未知：用 |X1−X2| 构造 σ 的无偏估计"),
    ]),
    ("events-s10", [
        (2025, "填空", 16, "互斥+两两独立（不是相互独立）下的条件概率"),
        (2020, "选择", 7,  "「恰有一个」的容斥公式"),
        (2016, "选择", 7,  "P(A|B)=1 意味着 B 几乎被 A 盖住"),
    ]),
]

def build_block(items):
    out = ['<p class="lead">真题完整精讲已移入配套《习题册》，点题号直达：</p>', '<ul>']
    for (year, qtype, num, point) in items:
        label = f"{year} 年数三{qtype}第 {num} 题"
        href = f"概率论满分手册-习题册.html#q-{year}-{num}"
        out.append(f'<li><a href="{href}">{label}</a>（{point}）</li>')
    out.append('</ul>')
    return "\n".join(out)

def replace_in_file(path):
    with io.open(path, "r", encoding="utf-8") as f:
        s = f.read()
    orig_len = len(s)
    for anchor, items in SECTIONS:
        # 定位该节 h2
        idpos = s.find(f'id="{anchor}"')
        if idpos < 0:
            raise RuntimeError(f"{path}: anchor {anchor} not found")
        h2start = s.rfind("<h2", 0, idpos)
        h2end = s.find("</h2>", h2start) + len("</h2>")
        h2tag = s[h2start:h2end]
        # 节结束 = 下一个 <h2
        next_h2 = s.find("<h2", h2end)
        if next_h2 < 0:
            raise RuntimeError(f"{path}: no next h2 after {anchor}")
        body = s[h2end:next_h2]
        n_cards = body.count('class="exam-card')
        n_div_open = body.count("<div")
        n_div_close = body.count("</div>")
        print(f"  {anchor}: cards={n_cards} div {n_div_open}/{n_div_close} body_len={len(body)}")
        if n_div_open != n_div_close:
            raise RuntimeError(f"{path}: {anchor} div imbalance {n_div_open}/{n_div_close}")
        # h2 标题改为"本节真题入口"
        new_h2 = re.sub(r"本节真题精讲", "本节真题入口", h2tag)
        if new_h2 == h2tag:
            raise RuntimeError(f"{path}: {anchor} title not matched: {h2tag}")
        new_body = "\n" + build_block(items) + "\n"
        s = s[:h2start] + new_h2 + new_body + s[next_h2:]
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    new_len = len(s)
    print(f"  {path}: {orig_len} -> {new_len} (delta {new_len-orig_len})")

for p in FILES:
    print(p)
    replace_in_file(p)
print("DONE")
