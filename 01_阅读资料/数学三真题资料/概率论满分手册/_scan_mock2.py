# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三新结构模拟卷.html"
html = open(F, encoding='utf-8').read()
# 前 3000 字符看结构
print(html[:3000])
