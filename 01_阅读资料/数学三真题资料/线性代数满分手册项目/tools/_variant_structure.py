# -*- coding: utf-8 -*-
# 提取各内联版 head 的 style/script 块边界与尾部脚本，确定组装顺序
import re, os

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
FILES = ["线性代数满分手册-手机版.html","线性代数满分手册-V2.html","线性代数满分手册-印刷版.html"]

for f in FILES:
    s = open(os.path.join(P,f),encoding="utf-8").read()
    print("="*25, f)
    # 列出 head 内所有 <style>/<script> 开闭位置与前200字符特征
    head_end = s.find("</head>")
    head = s[:head_end]
    # 找 <style> 块
    for m in re.finditer(r'<style[^>]*>', head):
        # 该 style 块的前80字符内容（跳过 @font-face 数据）
        st = m.end()
        en = head.find('</style>', st)
        content = head[st:en]
        # 找非 font-face 的第一行
        lines = [l for l in content.split('\n') if l.strip() and '@font-face' not in l and 'base64' not in l[:60]]
        first = lines[0][:120] if lines else '(纯font-face/data)'
        print(f"  STYLE @{m.start()} len={en-st} first: {first}")
    for m in re.finditer(r'<script[^>]*>', head):
        en = head.find('</script>', m.end())
        print(f"  SCRIPT @{m.start()} len={en-m.end()} head: {head[m.start():m.end()]}")
    # body 后 script
    body_scripts = re.findall(r'<script[^>]*>', s[head_end:])
    print("  body scripts:", len(body_scripts))
    for m in re.finditer(r'<script[^>]*>([\s\S]{0,80})', s[head_end:]):
        print("   -", m.group(1)[:80].replace("\n"," "))
    # @media print / @page 位置
    for m in re.finditer(r'@page|@media print|@media screen', s):
        seg = s[m.start():m.start()+120].replace("\n"," ")
        print(f"  CSS@{m.start()}: {seg[:110]}")
