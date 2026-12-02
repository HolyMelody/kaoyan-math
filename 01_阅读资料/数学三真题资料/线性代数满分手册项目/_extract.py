# -*- coding: utf-8 -*-
import io,re
t=io.open("desktop/quadratic.html",encoding="utf-8").read()
i=t.find(u"\u6B63\u5B9A\u6027\u8981\u89E3\u51B3\u4EC0\u4E48\u95EE\u9898")
seg=t[i:i+14000]
txt=re.sub(r"<[^>]+>"," ",seg)
txt=re.sub(r"\s+"," ",txt)
io.open("_posdef_extract.txt","w",encoding="utf-8").write(txt)
print(len(txt))
