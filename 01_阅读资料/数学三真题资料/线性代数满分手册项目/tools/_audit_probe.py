# -*- coding: utf-8 -*-
import re, os, hashlib

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
files = {
    "index": os.path.join(P, "mobile", "index.html"),
    "v2": os.path.join(P, "mobile", "index-v2.html"),
    "v3": os.path.join(P, "mobile", "index-v3.html"),
    "v3_4": os.path.join(P, "mobile", "index-v3_4.html"),
    "v3_5": os.path.join(P, "mobile", "index-v3_5.html"),
    "手机版": os.path.join(P, "线性代数满分手册-手机版.html"),
    "V2": os.path.join(P, "线性代数满分手册-V2.html"),
    "印刷版": os.path.join(P, "线性代数满分手册-印刷版.html"),
}

def body_of(path):
    s = open(path, encoding="utf-8").read()
    # body segment starts at readProgress div (per handoff) or <main
    i = s.find('<div id="readProgress"')
    j = s.rfind("</body>")
    return s[i:j] if i >= 0 else s[s.find("<main"):j]

def md5(x): return hashlib.md5(x.encode("utf-8")).hexdigest()[:10]

bodies = {}
for k, p in files.items():
    try:
        b = body_of(p)
        bodies[k] = b
        print(f"{k:6s} len={len(b):7d} md5={md5(b)}  file={os.path.getsize(p)}")
    except Exception as e:
        print(k, "ERR", e)

# compare index body vs generated files
base = bodies.get("index", "")
for k in ["v2", "v3", "v3_4", "v3_5", "手机版", "V2", "印刷版"]:
    if k in bodies:
        b = bodies[k]
        same = b == base
        # find first diff position
        fd = next((i for i,(x,y) in enumerate(zip(base,b)) if x!=y), min(len(base),len(b)))
        print(f"index vs {k}: same={same} firstdiff@{fd}")
        if not same:
            print("   index:", repr(base[max(0,fd-60):fd+80]))
            print("   other:", repr(b[max(0,fd-60):fd+80]))
