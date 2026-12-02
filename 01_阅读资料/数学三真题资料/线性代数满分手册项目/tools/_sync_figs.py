# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    BASE = BASE.decode('utf-8')
except UnicodeDecodeError:
    BASE = BASE.decode('gbk')

DESKTOP = os.path.join(BASE, 'desktop')
MOBILE = os.path.join(BASE, 'mobile', 'index.html')
PAGES = ['index.html', 'space.html', 'matrix.html', 'structure.html', 'quadratic.html']

# 1) collect figure blocks per desktop page, keyed by the NEXT heading id after them
figs = {}  # anchor_id -> list of html blocks (in order)
for page in PAGES:
    path = os.path.join(DESKTOP, page)
    s = io.open(path, encoding='utf-8').read()
    for m in re.finditer(r'<div class="figure">.*?</div>', s, re.S):
        block = m.group(0)
        rest = s[m.end():]
        hm = re.search(r'<h[23]><a class="heading-anchor" id="([^"]+)"></a>', rest)
        if hm:
            anchor = hm.group(1)
        else:
            anchor = '__END__'
        figs.setdefault(anchor, []).append(block)
    print((page + ': ' + str(len(re.findall(r'class="figure"', s)))).encode('utf-8'))

total = sum(len(v) for v in figs.values())
print(('total figures: ' + str(total)).encode('utf-8'))

# 2) insert into mobile before the heading carrying that anchor id
s = io.open(MOBILE, encoding='utf-8').read()

# remove the no-figures note added earlier
note = '<p class="dim">本手机版为通读复习设计，省略了电脑版的图示——遇到几何直觉内容（特征方向、等高线等）建议配合电脑互动版，导航栏可直接切换。</p>'
if note in s:
    s = s.replace(note, '', 1)
    print('note removed')

inserted = 0
for anchor, blocks in figs.items():
    if anchor == '__END__':
        continue
    # find the heading tag containing this anchor id in mobile
    pat = re.compile(r'(<h[23]><a class="heading-anchor" id="' + re.escape(anchor) + r'"></a>)')
    mm = pat.search(s)
    if not mm:
        print(('MISS anchor ' + anchor).encode('utf-8'))
        continue
    payload = '\n'.join(blocks) + '\n'
    s = s[:mm.start()] + payload + s[mm.start():]
    inserted += len(blocks)
    print(('OK   ' + anchor + ' (' + str(len(blocks)) + ')').encode('utf-8'))

io.open(MOBILE, 'w', encoding='utf-8').write(s)
print(('inserted ' + str(inserted)).encode('utf-8'))
