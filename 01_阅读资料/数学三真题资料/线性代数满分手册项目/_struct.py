# -*- coding: utf-8 -*-
import io,re
t=io.open("desktop/quadratic.html",encoding="utf-8").read()
marks=[(m.start(),m.group(1)) for m in re.finditer(r'id="(quadratic-s\d+|quadratic-sanli2?)"',t)]
for k,(pos,bid) in enumerate(marks):
    end=marks[k+1][0] if k+1<len(marks) else len(t)
    blk=t[pos:end]
    txt=re.sub(r"<[^>]+>"," ",blk); txt=re.sub(r"\s+"," ",txt).strip()
    print(bid,"|",txt[:130])
