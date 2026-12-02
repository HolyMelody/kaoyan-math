# -*- coding: utf-8 -*-
# 修复 aligned 公式块中被转义破坏的字符（\b->退格, \t->制表符, \\->单反斜杠）
import io, glob

BS = chr(92)  # 反斜杠
NL = chr(10)

correct = (
    '<div class="display-math">' + BS + '[' + NL +
    BS + 'begin{aligned}' + NL +
    BS + 'text{新横坐标}&=1' + BS + 'cdot x+0' + BS + 'cdot y,' + BS + BS + NL +
    BS + 'text{新纵坐标}&=3' + BS + 'cdot x+1' + BS + 'cdot y.' + NL +
    BS + 'end{aligned}' + NL +
    BS + ']' + NL +
    '</div>'
)

correct_md = (
    BS + '[' + NL +
    BS + 'begin{aligned}' + NL +
    BS + 'text{新横坐标}&=1' + BS + 'cdot x+0' + BS + 'cdot y,' + BS + BS + NL +
    BS + 'text{新纵坐标}&=3' + BS + 'cdot x+1' + BS + 'cdot y.' + NL +
    BS + 'end{aligned}' + NL +
    BS + ']'
)

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)

LOG = io.open('_work_fixaligned.log', 'w', encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    if chr(8) + 'egin{aligned}' not in h:
        continue
    n = 0
    while True:
        i = h.find(chr(8) + 'egin{aligned}')
        if i < 0:
            break
        # 向前找 <div class="display-math">
        s = h.rfind('<div class="display-math">', 0, i)
        # 向后找 </div>
        e = h.find('</div>', i)
        if s < 0 or e < 0:
            break
        e += len('</div>')
        rep = (correct_md if f.lower().endswith('.md') else correct).decode('utf-8')
        h = h[:s] + rep + h[e:]
        n += 1
    # md 文件没有 <div>，单独处理 \[ ... \] 形式
    if u'\\[' in h and 'egin{aligned}' in h:
        pass
    if n:
        io.open(f, 'w', encoding='utf-8').write(h)
    LOG.write(u'%d %s\n' % (n, f.decode('utf-8', 'replace')))
LOG.close()
print('done')
