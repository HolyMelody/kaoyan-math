# -*- coding: utf-8 -*-
import re, os, difflib

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
def load(name): return open(os.path.join(P, name), encoding="utf-8").read()

def get(s, key):
    i = s.find(key)
    return s[i:i+4000] if i >= 0 else ""

idx = load(r"mobile\index.html")
pr = load(r"线性代数满分手册-印刷版.html")
v2 = load(r"线性代数满分手册-V2.html")

# find the spaceInlineLab block in each, compare tails
for tag, s in [("index", idx), ("print", pr), ("v2", v2)]:
    i = s.find('id="spaceInlineLab"')
    seg = s[i:i+3000] if i >= 0 else "NOT FOUND"
    # show last 600 chars of the inline-lab div region
    print("=====", tag)
    print(seg[-900:])
    print()
