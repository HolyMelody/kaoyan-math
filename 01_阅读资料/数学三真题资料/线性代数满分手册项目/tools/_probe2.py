# -*- coding: utf-8 -*-
import io, os, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
out = io.open(os.path.join(BASE, 'tools', '_probe2_out.txt'), 'w', encoding='utf-8')
for rel in ['desktop/quadratic.html', 'mobile/index.html', u'source/four-theme-draft/线性代数满分手册_四主题版.html', u'source/four-theme-draft/04_主题四_二次型正交与正定.md']:
    p = os.path.join(BASE, rel)
    s = io.open(p, encoding='utf-8').read()
    for kw in [u'白占位置', u'反对称部分满足', u'反对称部分贡献']:
        for m in re.finditer(re.escape(kw), s):
            i = m.start()
            out.write(u'=== %s %s @ %d ===\n' % (rel, kw, i))
            out.write(s[max(0, i-400):i+200].replace(u'\n', u' | ') + u'\n\n')
            break
out.close()
print('done')
