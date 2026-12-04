# -*- coding: utf-8 -*-
# 对比三个内联版与 mobile/index.html：把 base64 数据剥掉后做结构 diff
import re, os, difflib

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
FILES = {
    "mobile": os.path.join(P,"mobile","index.html"),
    "手机版": os.path.join(P,"线性代数满分手册-手机版.html"),
    "V2":     os.path.join(P,"线性代数满分手册-V2.html"),
    "印刷版":  os.path.join(P,"线性代数满分手册-印刷版.html"),
}

def norm(s):
    # 剥掉 base64 数据（超长串）便于比对
    s = re.sub(r'data:[^"]{200,}?base64,[A-Za-z0-9+/=]+', 'DATA_URI', s)
    return s

texts = {k: norm(open(v,encoding="utf-8").read()) for k,v in FILES.items()}
for k,t in texts.items(): print(k, len(t))

# 两两 diff 概览：只报告差异块数量与首个差异上下文
pairs = [("手机版","V2"),("手机版","印刷版"),("V2","印刷版")]
for a,b in pairs:
    A,B = texts[a].split("\n"), texts[b].split("\n")
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    ops = [op for op in sm.get_opcodes() if op[0]!="equal"]
    print(f"\n=== {a} vs {b}: {len(ops)} diff blocks ===")
    for tag,i1,i2,j1,j2 in ops[:10]:
        print(f"  {tag} A[{i1}:{i2}] B[{j1}:{j2}]")
        for l in A[i1:i2][:2]: print("   A:", l[:160])
        for l in B[j1:j2][:2]: print("   B:", l[:160])
