# -*- coding: utf-8 -*-
import re, os
from html.entities import name2codepoint

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
s = open(os.path.join(P, "mobile", "index.html"), encoding="utf-8").read()

MATH = re.compile(r'\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]')
# find & followed by letters that could form a legacy entity (no semicolon needed for some)
hits = []
for m in MATH.finditer(s):
    body = m.group(1) if m.group(1) is not None else m.group(2)
    for mm in re.finditer(r'&([a-zA-Z][a-zA-Z0-9]*)', body):
        word = mm.group(1)
        # entity if word or a prefix is a known entity name
        risky = []
        for L in range(min(len(word),8), 1, -1):
            if word[:L] in name2codepoint:
                risky.append(word[:L]); break
        if risky:
            st=max(0,mm.start()-30); en=min(len(body),mm.end()+30)
            ln = s[:m.start()].count("\n")+1
            hits.append((ln, "&"+mm.group(1), "&"+risky[0], body[st:en].replace("\n"," ")))
print("risky &entity-like:", len(hits))
for h in hits[:50]: print(h)

# also & followed by digits/# (always safe? &#123 is char ref - dangerous!)
hits2=[]
for m in MATH.finditer(s):
    body = m.group(1) if m.group(1) is not None else m.group(2)
    for mm in re.finditer(r'&#x?[0-9a-fA-F]+;?', body):
        ln = s[:m.start()].count("\n")+1
        hits2.append((ln, mm.group(0)))
print("&# numeric refs inside math:", len(hits2), hits2[:20])

# check > inside \text{...}
for m in MATH.finditer(s):
    body = m.group(1) if m.group(1) is not None else m.group(2)
    for tm in re.finditer(r'\\text\{([^{}]*)\}', body):
        if '>' in tm.group(1) or '<' in tm.group(1):
            ln = s[:m.start()].count("\n")+1
            print("text-mode >/< at L", ln, tm.group(0)[:80])
