# -*- coding: utf-8 -*-
import re, os

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
s = open(os.path.join(P, "mobile", "index.html"), encoding="utf-8").read()

# list all headings with ids
for m in re.finditer(r'<h([1-4])[^>]*>(.*?)</h\1>', s, flags=re.S):
    title = re.sub(r'<[^>]+>', '', m.group(2)).strip()
    idm = re.search(r'id="([^"]+)"', m.group(0))
    line = s[:m.start()].count("\n") + 1
    print(f"{line:5d} h{m.group(1)} {idm.group(1) if idm else '-':16s} {title[:80]}")
