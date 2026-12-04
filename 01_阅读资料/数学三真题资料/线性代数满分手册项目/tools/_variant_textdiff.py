# -*- coding: utf-8 -*-
# 提取三个内联版的纯文本正文（去标签、去base64），两两比较内容是否同源
import re, os, hashlib

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
FILES = ["线性代数满分手册-手机版.html","线性代数满分手册-V2.html","线性代数满分手册-印刷版.html","mobile/index.html"]
paths = [os.path.join(P,f) for f in FILES]

def body_text(fp):
    s = open(fp,encoding="utf-8").read()
    m = re.search(r'<main class="book">(.*?)</main>', s, re.S)
    b = m.group(1) if m else s
    b = re.sub(r'data:[^"]*?base64,[A-Za-z0-9+/=]+','',b)
    b = re.sub(r'<script[\s\S]*?</script>','',b)
    b = re.sub(r'<style[\s\S]*?</style>','',b)
    b = re.sub(r'<[^>]+>','',b)
    b = re.sub(r'\\[\s\S]*?\\\)|\$[^$]+\$','M',b)  # 公式占位
    b = re.sub(r'\s+','',b)
    return b

texts = {f: body_text(p) for f,p in zip(FILES,paths)}
for f,t in texts.items(): print(f, len(t), hashlib.md5(t.encode()).hexdigest()[:10])

base = texts["线性代数满分手册-手机版.html"]
for f in FILES[1:]:
    t = texts[f]
    if t==base: print(f,"== 手机版"); continue
    # 首个差异位置
    i=0
    while i<min(len(base),len(t)) and base[i]==t[i]: i+=1
    print(f, "first diff at", i, "/", len(base), len(t))
    print("  手机版:", base[max(0,i-40):i+60])
    print("  该版  :", t[max(0,i-40):i+60])
