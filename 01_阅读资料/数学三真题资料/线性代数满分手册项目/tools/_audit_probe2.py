# -*- coding: utf-8 -*-
import re, os

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
OUT = os.path.join(P, "tools")

def load(name):
    return open(os.path.join(P, name), encoding="utf-8").read()

def body_lines(s):
    i = s.find('<div id="readProgress"')
    j = s.find("</main>")
    if i < 0: i = s.find("<main")
    b = s[i:j]
    # normalize: data URIs -> placeholder, asset paths -> placeholder
    b = re.sub(r'src="data:image/[^"]+"', 'src="DATAIMG"', b)
    b = re.sub(r'src="(?:\.\./)?assets/[^"]+"', 'src="ASSET"', b)
    b = re.sub(r'href="(?:\.\./)?assets/[^"]+"', 'href="ASSET"', b)
    return b.split("\n")

files = [("index", r"mobile\index.html"), ("手机版", r"线性代数满分手册-手机版.html"),
         ("V2", r"线性代数满分手册-V2.html"), ("印刷版", r"线性代数满分手册-印刷版.html")]
data = {k: body_lines(load(p)) for k, p in files}
base = data["index"]
print("index lines:", len(base))
for k in ["手机版", "V2", "印刷版"]:
    other = data[k]
    print(k, "lines:", len(other))
    # walk both, report mismatch windows
    import difflib
    sm = difflib.SequenceMatcher(None, base, other, autojunk=True)
    ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
    print("  diff ops:", len(ops))
    for tag, i1, i2, j1, j2 in ops[:10]:
        print("   ", tag, "idx lines", i1, i2, "| other", j1, j2)
        for l in base[i1:i2][:3]: print("      I:", l[:160])
        for l in other[j1:j2][:3]: print("      O:", l[:160])
