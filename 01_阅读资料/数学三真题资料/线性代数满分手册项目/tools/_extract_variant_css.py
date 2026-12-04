# -*- coding: utf-8 -*-
# 把旧内联版里 </head> 之后、<body> 之前的额外 <style> 块原样导出，供构建脚本复用
import re, os

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
OUT = os.path.join(P, "tools", "_variant_css")
os.makedirs(OUT, exist_ok=True)

for name in ["线性代数满分手册-V2.html", "线性代数满分手册-印刷版.html", "线性代数满分手册-手机版.html"]:
    s = open(os.path.join(P, name), encoding="utf-8").read()
    he = s.find("</head>")
    bs = s.find("<body")
    between = s[he+7:bs]
    blocks = re.findall(r"<style[^>]*>[\s\S]*?</style>", between)
    print(name, "post-head style blocks:", len(blocks))
    for i, b in enumerate(blocks):
        fn = os.path.join(OUT, f"{name}_{i}.css.html")
        open(fn, "w", encoding="utf-8", newline="\n").write(b)
        print("  wrote", fn, len(b))
        print("   ", re.sub(r"\s+"," ",b)[:200])
    # 同时导出 head 内最后一个 @page style（在 </head> 前）
    head = s[:he]
    m = re.search(r"<style>@page[\s\S]*?</style>\s*$", head)
    if m:
        fn = os.path.join(OUT, f"{name}_inhead.css.html")
        open(fn,"w",encoding="utf-8",newline="\n").write(m.group(0))
        print("  inhead:", m.group(0)[:200])
