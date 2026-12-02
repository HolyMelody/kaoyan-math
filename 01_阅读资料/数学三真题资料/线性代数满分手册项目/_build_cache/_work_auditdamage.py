# -*- coding: utf-8 -*-
import io, re

LP = re.compile(r'\\\(')   # literal backslash + (
files = ['desktop/index.html','desktop/space.html','desktop/matrix.html','desktop/structure.html',
         'desktop/quadratic.html','desktop/labs.html','source/site/pages/guide.html','source/site/pages/space.html',
         'source/site/pages/matrix.html','source/site/pages/structure.html','source/site/pages/quadratic.html',
         'source/site/pages/labs.html','mobile/index.html',
         'source/four-theme-draft/\u7ebf\u6027\u4ee3\u6570\u6ee1\u5206\u624b\u518c_\u56db\u4e3b\u9898\u7248.html']
# fix unicode filename via glob instead
import glob, os
files = [f for f in files if os.path.exists(f)] + glob.glob('source/four-theme-draft/*.html')
files = sorted(set(files))
for f in files:
    h = io.open(f, encoding='utf-8').read()
    counts = {}
    for tag in ['svg', 'button', 'pre', 'code', 'textarea', 'option', 'select', 'title', 'desc']:
        n = 0
        for m in re.finditer(r'<' + tag + r'[\s>][\s\S]*?</' + tag + r'>', h):
            n += len(LP.findall(m.group(0)))
        if n:
            counts[tag] = n
    nattr = len(re.findall(r'=(?:"|\x27)[^"\x27]*' + LP.pattern, h))
    if nattr:
        counts['attr'] = nattr
    if counts:
        print(f, counts)
