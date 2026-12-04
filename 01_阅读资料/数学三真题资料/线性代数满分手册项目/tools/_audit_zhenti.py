# -*- coding: utf-8 -*-
import re, os, json

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
J = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl"

s = open(os.path.join(P, "mobile", "index.html"), encoding="utf-8").read()

# all year mentions like 2025 年 / 2022年 / 2016-13 style
print("=== year-number references in index.html ===")
for m in re.finditer(r'(20\d\d)\s*年[^<]{0,40}', s):
    line = s[:m.start()].count("\n") + 1
    print(f"{line:5d} {m.group(0)[:80]}")
print()
print("=== compact refs like 2016-13 / 2020-13 ===")
for m in re.finditer(r'20\d\d[-—]\d{1,2}', s):
    line = s[:m.start()].count("\n") + 1
    print(f"{line:5d} {m.group(0)}")

# load jsonl linalg questions
qs = {}
with open(J, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line: continue
        q = json.loads(line)
        if q.get("subject") == "线性代数":
            qs[(q["year"], q["number"])] = q
print("\n=== jsonl 线性代数 questions:", len(qs))
for k in sorted(qs):
    q = qs[k]
    print(k, q["section"], q["answer"], "|", q["stem"][:60].replace("\n"," "))
