# -*- coding: utf-8 -*-
import re, os
from collections import Counter

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
s = open(os.path.join(P, "mobile", "index.html"), encoding="utf-8").read()
lines = s.split("\n")

MATH = re.compile(r'\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]')
bych = Counter()
lt_gt = []
for m in MATH.finditer(s):
    body = m.group(1) if m.group(1) is not None else m.group(2)
    for mm in re.finditer(r'&(?!amp;|lt;|gt;|quot;|#\d|#x)|[<>]', body):
        ch = mm.group(0)
        bych[ch] += 1
        if ch in "<>":
            st = max(0, mm.start()-50); en = min(len(body), mm.end()+50)
            ln = s[:m.start()].count("\n") + 1
            lt_gt.append((ln, ch, body[st:en].replace("\n"," ")))
print(bych)
print("--- < > hits ---")
for ln, ch, ctx in lt_gt:
    print(f"L{ln} '{ch}' ...{ctx}...")

# check the specific line 406 context
print("\n--- line 400-412 ---")
for i in range(399, 412):
    print(i+1, lines[i][:200])
