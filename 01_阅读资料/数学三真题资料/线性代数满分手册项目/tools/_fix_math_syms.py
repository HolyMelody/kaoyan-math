# -*- coding: utf-8 -*-
# v2：数学环境内裸符号 -> \gt / \lt，**后面强制跟一个空格**，
# 防止 \gt 与紧随的字母粘连成 \gtr / \ltn 之类的非法或歧义控制序列。
import re, os

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
FP = os.path.join(P, "mobile", "index.html")
s = open(FP, encoding="utf-8").read()
orig_len = len(s)

MATH = re.compile(r"\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]")
stats = {"gt":0,"lt":0,"ent_gt":0,"ent_lt":0}
review = []

def fix_math(m):
    t = m.group(0)
    # 复核项：-> >= =< 之类的组合
    for pat in ("->",">=","=<","<-","\u2192"):
        if pat in t: review.append((pat, t[:90]))
    t2 = t.replace("&gt;", "\\gt ").replace("&lt;", "\\lt ")
    stats["ent_gt"] += t.count("&gt;"); stats["ent_lt"] += t.count("&lt;")
    # 若 &gt; 后原本已是空格，会变成双空格，无害；统一再压缩 "\\gt  +" -> "\\gt "
    n_gt = t2.count(">"); n_lt = t2.count("<")
    t2 = t2.replace(">", "\\gt ").replace("<", "\\lt ")
    stats["gt"] += n_gt; stats["lt"] += n_lt
    # 压缩连续空格（只针对 \gt \lt 后可能的双空格，保守起见全局压缩行内多余空格不安全，跳过）
    return t2

out = MATH.sub(fix_math, s)
print("orig:", orig_len, "new:", len(out), "delta:", len(out)-orig_len)
print("stats:", stats)
for r in review[:20]: print("REVIEW:", r)
open(FP,"w",encoding="utf-8",newline="\n").write(out)
print("written")
