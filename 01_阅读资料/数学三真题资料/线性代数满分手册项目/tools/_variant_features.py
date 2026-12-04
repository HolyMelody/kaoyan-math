# -*- coding: utf-8 -*-
# 归纳三个内联版各自的版式特征：head 结构、正文标记、尾部脚本
import re, os

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
FILES = ["线性代数满分手册-手机版.html","线性代数满分手册-V2.html","线性代数满分手册-印刷版.html"]
MARKERS = ["heading-anchor","data-th","lab-card","inline-lab","exam-card","proof-ladder","ans-open","qa-open","expert","pitfall","small-note","lead","figure","table-scroll","tocFab","tocMask","readProgress","copy-math","@page","font-size:10.5pt","font-size:11pt","font-size:12pt","print","screen"]

for f in FILES:
    s = open(os.path.join(P,f),encoding="utf-8").read()
    print("="*20, f, "len", len(s))
    # head 与 body 分界
    bi = s.find("<body")
    head = s[:bi]
    print(" head len:", len(head), " style blocks:", head.count("<style"), " link tags:", head.count("<link"), " script src:", len(re.findall(r'<script[^>]*src=', head)))
    # body 尾部 script
    tail = s[-8000:]
    print(" tail scripts:", tail.count("<script"), "renderMathInElement:", s.count("renderMathInElement"), "katex.min.js inline:", "katex.min.js" in s and "base64" in s[:200000])
    for mk in MARKERS:
        c = s.count(mk)
        if c: print(f"   {mk}: {c}")
    # nav 部分
    nav = re.search(r'<nav class="book-nav">(.*?)</nav>', s, re.S)
    if nav: print(" nav:", nav.group(1)[:300])
