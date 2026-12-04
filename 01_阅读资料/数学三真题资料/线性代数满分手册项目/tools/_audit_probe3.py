# -*- coding: utf-8 -*-
import re, os, difflib

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"

def load(name):
    return open(os.path.join(P, name), encoding="utf-8").read()

def body_lines(s):
    i = s.find('<div id="readProgress"')
    j = s.find("</main>")
    if i < 0: i = s.find("<main")
    b = s[i:j]
    b = re.sub(r'src="data:image/[^"]+"', 'src="IMG"', b)
    b = re.sub(r'src="(?:\.\./)?assets/[^"]+"', 'src="IMG"', b)
    # strip heading anchors entirely
    b = re.sub(r'<a class="heading-anchor" id="[^"]+"></a>', '', b)
    # strip data-th attributes
    b = re.sub(r'\s+data-th="[^"]*"', '', b)
    # strip nav/toc (generated files differ)
    b = re.sub(r'<nav class="book-nav">.*?</nav>', '', b, flags=re.S)
    b = re.sub(r'<aside id="bookToc"[^>]*>.*?</aside>', '', b, flags=re.S)
    return [l for l in b.split("\n") if l.strip()]

files = [("index", r"mobile\index.html"), ("手机版", r"线性代数满分手册-手机版.html"),
         ("V2", r"线性代数满分手册-V2.html"), ("印刷版", r"线性代数满分手册-印刷版.html")]
data = {k: body_lines(load(p)) for k, p in files}
base = data["index"]
print("index content lines:", len(base))
for k in ["手机版", "V2", "印刷版"]:
    other = data[k]
    print("=====", k, "lines:", len(other))
    sm = difflib.SequenceMatcher(None, base, other, autojunk=True)
    ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
    print("  diff ops:", len(ops))
    for tag, i1, i2, j1, j2 in ops[:15]:
        print("   ", tag, f"idx[{i1}:{i2}] other[{j1}:{j2}]")
        for l in base[i1:i2][:2]: print("      I:", l[:200])
        for l in other[j1:j2][:2]: print("      O:", l[:200])
