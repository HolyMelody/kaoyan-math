# -*- coding: utf-8 -*-
# 比对 mobile/index.html 与根目录三个自包含版的 <main class="book"> 正文是否一致，
# 评估能否用"替换正文区"方式同步。
import re, os, hashlib

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"

def book_body(fp):
    s = open(fp, encoding="utf-8").read()
    m = re.search(r'<main class="book">(.*?)</main>', s, flags=re.S)
    return m.group(1) if m else None

files = {
    "mobile": os.path.join(P,"mobile","index.html"),
    "手机版": os.path.join(P,"线性代数满分手册-手机版.html"),
    "V2":     os.path.join(P,"线性代数满分手册-V2.html"),
    "印刷版":  os.path.join(P,"线性代数满分手册-印刷版.html"),
}
bodies = {}
for k,fp in files.items():
    b = book_body(fp)
    bodies[k] = b
    print(k, "len:", len(b) if b else None, "md5:", hashlib.md5(b.encode()).hexdigest()[:10] if b else None)

# mobile vs each: 统计差异位置（首个不同点）
mb = bodies["mobile"]
for k in ("手机版","V2","印刷版"):
    b = bodies[k]
    if b == mb:
        print(k, "== mobile 完全一致")
        continue
    # 找首尾公共前缀/后缀
    i = 0
    while i < min(len(mb),len(b)) and mb[i]==b[i]: i+=1
    j = 0
    while j < min(len(mb)-i,len(b)-i) and mb[-1-j]==b[-1-j]: j+=1
    print(k, f"prefix={i} suffix={j} mobile_mid={len(mb)-i-j} other_mid={len(b)-i-j}")
    print("  mobile@diff:", mb[i:i+120].replace("\n"," "))
    print("  other @diff:", b[i:i+120].replace("\n"," "))
