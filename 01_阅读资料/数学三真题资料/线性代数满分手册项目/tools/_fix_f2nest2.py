# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
FILES = [os.path.join(BASE, 'mobile', 'index.html'),
         os.path.join(BASE, 'source', 'four-theme-draft', u'线性代数满分手册_四主题版.html'),
         os.path.join(BASE, 'desktop', 'quadratic.html')]
cache = {}
for p in FILES:
    s = io.open(p, encoding='utf-8').read()
    # 在 display-math(x^T(A-A^T)x=0) 前后补 </p><p>，修复 p 内嵌 div
    pat = re.compile(u'，所以(\\s*)<div class="display-math">(\\s*\\\\\\[\\s*x\\^T\\(A-A\\^T\\)x=0\\.\\s*\\\\\\]\\s*</div>)(\\s*)——反对称部分在二次型里白占位置，丢掉不影响结果。数三统一用实对称矩阵处理就行。</p>')
    s2, n = pat.subn(u'，所以\\1</p>\n<div class="display-math">\\2</div>\n<p>\\3——反对称部分在二次型里白占位置，丢掉不影响结果。数三统一用实对称矩阵处理就行。</p>', s)
    print(os.path.basename(p), 'subs=', n)
    cache[p] = s2
for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
print('done')
