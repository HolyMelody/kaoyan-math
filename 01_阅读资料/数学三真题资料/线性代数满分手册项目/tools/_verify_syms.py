# -*- coding: utf-8 -*-
import re, os
P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
s = open(os.path.join(P,"mobile","index.html"), encoding="utf-8").read()
MATH = re.compile(r"\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]")
bad_gt = bad_lt = bad_ent = 0
ctx = []
for m in MATH.finditer(s):
    t = m.group(0)
    for ch in (">","<"):
        if ch in t:
            bad_gt += t.count(">") if ch==">" else 0
            bad_lt += t.count("<") if ch=="<" else 0
            ctx.append((ch, t[:80]))
    if "&lt;" in t or "&gt;" in t or "&amp;" in t:
        bad_ent += 1
        ctx.append(("ent", t[:80]))
print("math spans:", len(MATH.findall(s)))
print("bare > in math:", bad_gt, " bare < in math:", bad_lt, " entities in math:", bad_ent)
for c in ctx[:15]: print(c)
# 数学环境外的裸 & 抽查（排除 &amp; &lt; &gt; &# 实体）
out = MATH.sub(" ", s)
import re as r2
bare_amp = [m.start() for m in r2.finditer(r"&(?!amp;|lt;|gt;|#\d+;|quot;)", out)]
print("bare & outside math:", len(bare_amp))
for pos in bare_amp[:10]:
    print("  ...", out[max(0,pos-40):pos+20].replace("\n"," "))
