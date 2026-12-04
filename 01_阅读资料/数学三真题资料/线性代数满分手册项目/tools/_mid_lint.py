# -*- coding: utf-8 -*-
# 中段结构 lint：每个 h2/h3 后 600 字符内是否有 lead/small-note/proof-note/pitfall/exam-card 等脚手架
import re, os
P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
s = open(os.path.join(P,"mobile","index.html"),encoding="utf-8").read()
lines = s.split("\n")
RANGES = {"matrix":(810,1311),"structure":(1397,1698),"quadratic":(1727,2238)}
for name,(a,b) in RANGES.items():
    seg_lines = lines[a-1:b]
    seg = "\n".join(seg_lines)
    heads = [(m.start(), re.sub(r'<[^>]+>','',m.group(2))[:40]) for m in re.finditer(r'<h([23])[^>]*>(.*?)</h\1>', seg)]
    print(f"\n===== {name} ({a}-{b}): {len(heads)} headings =====")
    for pos,t in heads:
        window = seg[pos:pos+900]
        tags = [k for k in ("lead","small-note","proof-note","pitfall","exam-card","figure","display-math","ans-open","expert","inline-lab","lab-card","table-scroll") if k in window]
        flag = "" if tags else "  <<< 无脚手架"
        print(f"  @{a+seg[:pos].count(chr(10))}: {t}  -> {','.join(tags[:6])}{flag}")
