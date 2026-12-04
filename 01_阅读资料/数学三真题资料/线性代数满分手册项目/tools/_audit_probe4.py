# -*- coding: utf-8 -*-
import re, os

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
def load(name): return open(os.path.join(P, name), encoding="utf-8").read()

def lines_of(s):
    i = s.find('<div id="readProgress"'); j = s.find("</main>")
    return s[i:j].split("\n")

idx = lines_of(load(r"mobile\index.html"))
v2 = lines_of(load(r"线性代数满分手册-V2.html"))
pr = lines_of(load(r"线性代数满分手册-印刷版.html"))

print("=== index lab-card blocks context (lines 275-315) ===")
for n, l in enumerate(idx[275:315], start=276):
    print(n, l[:220])

print("\n=== print version same region (lines 275-300) ===")
for n, l in enumerate(pr[275:300], start=276):
    print(n, l[:220])
