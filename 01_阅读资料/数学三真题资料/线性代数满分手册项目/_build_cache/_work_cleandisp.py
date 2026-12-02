# -*- coding: utf-8 -*-
"""清理 \\[...\\] 展示公式内部残留的 \\(...\\) 定界符与 \\0 行分隔。"""
import io, re, glob

files = []
for pat in ['desktop/*.html', 'mobile/*.html', 'source/site/pages/*.html',
            'source/four-theme-draft/*.html']:
    files += glob.glob(pat)
files = sorted(set(files))

DISP = re.compile(ur'\\\[[\s\S]*?\\\]')

def clean(m):
    s = m.group(0)
    inner = s[2:-2]
    inner = re.sub(ur'\\\(', u'(', inner)
    inner = re.sub(ur'\\\)', u')', inner)
    inner = re.sub(ur'(?<!\\)\\0', u'\\\\', inner)
    return u'\\[' + inner + u'\\]'

for f in files:
    h = io.open(f, encoding='utf-8').read()
    # 保护 script/style
    blocks = []
    def keep(m):
        blocks.append(m.group(0))
        return u'\x01B%d\x01' % (len(blocks) - 1)
    work = re.sub(ur'<script[\s\S]*?</script>', keep, h)
    work = re.sub(ur'<style[\s\S]*?</style>', keep, work)
    out = DISP.sub(clean, work)
    for i, b in enumerate(blocks):
        out = out.replace(u'\x01B%d\x01' % i, b)
    if out != h:
        io.open(f, 'w', encoding='utf-8').write(out)
        print('CHANGED', f)
    else:
        print('same   ', f)
