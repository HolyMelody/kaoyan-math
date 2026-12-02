# -*- coding: utf-8 -*-
"""修复 \[...\] / \(...\] 公式内部被误植的 \\( \\) 定界符，以及 \\0 行分隔损坏。"""
import io, re, glob, os

MATH = re.compile(r'\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)')

def clean(m):
    s = m.group(0)
    if s.startswith('\\['):
        inner = s[2:-2]
        inner = re.sub(r'(?<!\\)\\\(', '(', inner)
        inner = re.sub(r'(?<!\\)\\\)', ')', inner)
        inner = re.sub(r'(?<!\\)\\0', '\\\\', inner)
        return '\\[' + inner + '\\]'
    inner = s[2:-2]
    inner = re.sub(r'(?<!\\)\\\(', '(', inner)
    return '\\(' + inner + '\\)'

files = []
for pat in ['desktop/*.html', 'source/site/pages/*.html', 'mobile/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md']:
    files += glob.glob(pat)
files = sorted(set(files))

for f in files:
    h = io.open(f, encoding='utf-8').read()
    # 保护 script/style
    blocks = []
    def keep(m):
        blocks.append(m.group(0))
        return '\x01B%d\x01' % (len(blocks) - 1)
    work = re.sub(r'<script[\s\S]*?</script>', keep, h)
    work = re.sub(r'<style[\s\S]*?</style>', keep, work)
    out, n = MATH.subn(clean, work)
    for i, b in enumerate(blocks):
        out = out.replace('\x01B%d\x01' % i, b)
    if out != h:
        io.open(f, 'w', encoding='utf-8').write(out)
        print('CHANGED', f)
    else:
        print('same   ', f)
