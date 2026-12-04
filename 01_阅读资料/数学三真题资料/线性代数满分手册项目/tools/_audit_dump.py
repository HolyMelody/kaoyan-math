# -*- coding: utf-8 -*-
import os

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
s = open(os.path.join(P, "mobile", "index.html"), encoding="utf-8").read()
lines = s.split("\n")

def dump(a, b, name):
    out = "\n".join(f"{i+1}|{lines[i]}" for i in range(a-1, min(b, len(lines))))
    open(os.path.join(P, "tools", f"_audit_case_{name}.txt"), "w", encoding="utf-8").write(out)
    print(name, a, b, "written")

dump(427, 511, "space_s14")   # 真题案例1 + tail
dump(1208, 1286, "matrix_s49")
dump(1607, 1666, "structure_s19")
dump(2165, 2202, "quadratic_s32")
