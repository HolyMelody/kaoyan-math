# -*- coding: utf-8 -*-
import io, re, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
s = io.open(os.path.join(BASE, 'desktop', 'quadratic.html'), encoding='utf-8').read()
out = io.open(os.path.join(BASE, 'tools', '_quad_ctx.txt'), 'w', encoding='utf-8')
for kw in [u'现在换一个问题', u'方向测量器', u'任意矩阵', u'合同和相似', u'正定性', u'矩阵描述', u'对称部分', u'数三统一', u'惯性指数', u'配方法', u'标准形']:
    for m in re.finditer(re.escape(kw), s):
        i = m.start()
        out.write(u'=== %s @ %d ===\n' % (kw, i))
        out.write(s[max(0, i-250):i+350].replace(u'\n', u' ') + u'\n\n')
        break
out.close()
print('done')
