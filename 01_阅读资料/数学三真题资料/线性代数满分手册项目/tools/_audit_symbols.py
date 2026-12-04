# -*- coding: utf-8 -*-
import re, os

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
s = open(os.path.join(P, "mobile", "index.html"), encoding="utf-8").read()
lines = s.split("\n")

# scan math delimiters \( \) \[ \] for raw < > & (not entities, not \lt \gt \le \ge \neq etc.)
MATH = re.compile(r'\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]')
issues = []
for m in MATH.finditer(s):
    body = m.group(1) if m.group(1) is not None else m.group(2)
    # find raw < or > or & not part of entity and not escaped latex
    for mm in re.finditer(r'&(?!amp;|lt;|gt;|quot;|#)|[<>]', body):
        ch = mm.group(0)
        # context
        st = max(0, mm.start()-40); en = min(len(body), mm.end()+40)
        ctx = body[st:en].replace("\n", " ")
        ln = s[:m.start()].count("\n") + 1
        issues.append((ln, ch, ctx))

print("raw <>& inside math:", len(issues))
for ln, ch, ctx in issues[:80]:
    print(f"  L{ln} '{ch}' ...{ctx}...")

# also check &amp; inside math (should be & for matrix sep? actually & in pmatrix is column sep - must stay raw & in LaTeX but HTML needs &amp;)
# count &amp; inside math
amp = 0
for m in MATH.finditer(s):
    body = m.group(1) if m.group(1) is not None else m.group(2)
    amp += body.count("&amp;")
print("&amp; inside math (matrix col sep, OK):", amp)

# bare < > & OUTSIDE math but inside text? e.g. 'a<b' in prose -> would break HTML. Scan text nodes roughly: find '<' followed by space/letter that's not a tag - hard. Check for suspicious patterns like '=<', '>=' in prose outside math.
# simpler: find raw '>' '<' immediately adjacent to math or digits in plain text lines
sus = []
for i, l in enumerate(lines, 1):
    # remove math spans and tags
    t = MATH.sub("", l)
    t = re.sub(r'<[^>]+>', '', t)
    for mm in re.finditer(r'[<>]|&(?!amp;|lt;|gt;|quot;|#\d|#x)', t):
        st = max(0, mm.start()-30); en = min(len(t), mm.end()+30)
        sus.append((i, mm.group(0), t[st:en]))
print("suspicious raw symbols in text:", len(sus))
for i, ch, ctx in sus[:60]:
    print(f"  L{i} '{ch}' ...{ctx}...")
