# -*- coding: utf-8 -*-
import re, io, sys

SIG = re.compile(r'\\|\^|_|=|\\lambda|\\alpha|\\text|\\overline|Longleftrightarrow|Rightarrow|\\ne|\\le|\\ge|\\sum|\\prod|\\dim|\\ker|\\det|operatorname|begin\{|end\{|quad')

def scan(path):
    h = io.open(path, encoding='utf-8').read()
    h = re.sub(r'<script[\s\S]*?</script>', '', h)
    h = re.sub(r'<style[\s\S]*?</style>', '', h)
    # remove existing proper math spans so we don't recount
    h = re.sub(r'\\\([\s\S]*?\\\)', '', h)
    h = re.sub(r'\\\[[\s\S]*?\\\]', '', h)
    cnt = 0
    ex = []
    for m in re.finditer(r'\(([^()\n]{1,300})\)', h):
        inner = m.group(1)
        if SIG.search(inner):
            cnt += 1
            if len(ex) < 6:
                ex.append(inner[:70])
    return cnt, ex

files = [
 'desktop/index.html','desktop/space.html','desktop/matrix.html','desktop/structure.html',
 'desktop/quadratic.html','desktop/labs.html',
 'source/site/pages/guide.html','source/site/pages/space.html','source/site/pages/matrix.html',
 'source/site/pages/structure.html','source/site/pages/quadratic.html','source/site/pages/labs.html',
 'mobile/index.html','source/four-theme-draft/\u7ebf\u6027\u4ee3\u6570\u6ee1\u5206\u624b\u518c_\u56db\u4e3b\u9898\u7248.html',
 'source/four-theme-draft/00_\u5168\u5c40\u5bfc\u8bfb.md',
 'source/four-theme-draft/01_\u4e3b\u9898\u4e00_\u65b9\u7a0b\u7ec4\u4e0e\u7a7a\u95f4.md',
 'source/four-theme-draft/02_\u77e9\u9635\u53ca\u5176\u8fd0\u7b97_\u9006\u77e9\u9635_\u4f34\u968f\u77e9\u9635_\u79e9.md',
 'source/four-theme-draft/03_\u4e3b\u9898\u4e09_\u4e0d\u53d8\u91cf\u7279\u5f81\u65b9\u5411\u4e0e\u7ed3\u6784\u5206\u89e3.md',
 'source/four-theme-draft/04_\u4e3b\u9898\u56db_\u4e8c\u6b21\u578b\u6b63\u4ea4\u4e0e\u6b63\u5b9a.md',
]
for f in files:
    try:
        c, ex = scan(f)
        print(f, c)
        for e in ex:
            print('   |', e)
    except Exception as e:
        print(f, 'ERR', e)
