# -*- coding: utf-8 -*-
import io, hashlib
BASE = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册"
FILES = [
    BASE + r"\mobile\index.html",
    BASE + r"\概率论满分手册-手机版.html",
    BASE + r"\概率论满分手册-V2.html",
    BASE + r"\概率论满分手册-印刷版.html",
]
ref = None
for p in FILES:
    s = io.open(p, encoding="utf-8").read()
    i = s.find('<div id="readProgress"')
    body = s[i:] if i >= 0 else s
    h = hashlib.md5(body.encode("utf-8")).hexdigest()
    print(h, len(body), p)
    if ref is None:
        ref = h
    else:
        print("  match index:", h == ref)
