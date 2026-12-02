# -*- coding: utf-8 -*-
# 修复 desktop JSON 块里残留的旧撤回映射式
import io, glob

BS = chr(92)
LN = BS + 'n'  # 字面 \n 两字符

OLD = u'[\\n(x,y+3x) mapsto(x,y).\\n ]'
# 上面 u'\\n' 在 py2 中是反斜杠+n 两字符，正确
NEW = u'[\\n(x, y+3x) mapsto(x, (y+3x)-3x)=(x,y).\\n ]'

files = []
for pat in ['desktop/*.html', 'mobile/*.html', '*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md']:
    files += glob.glob(pat)

LOG = io.open('_work_jsonfix.log', 'w', encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    c = h.count(OLD)
    if c:
        h = h.replace(OLD, NEW)
        io.open(f, 'w', encoding='utf-8').write(h)
    if c:
        LOG.write(u'%d %s\n' % (c, f.decode('utf-8', 'replace')))
LOG.close()
print('done')
