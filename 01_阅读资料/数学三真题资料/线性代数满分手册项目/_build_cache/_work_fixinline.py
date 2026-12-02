# -*- coding: utf-8 -*-
"""行内公式 \\(...\\) 深度配对修复（v2）：
- 保护 \\[...\\] 与 <svg> 块；
- \\( 为深度+1，\\) 为深度-1，最外层配对为真正边界；
- 内层残留的 \\(...\\) 一律去反斜杠；双反斜杠 \\\\( 归一；
- SVG <text> 中的 \\(...\\) 还原为普通括号。"""
import io, re, glob

files = []
for pat in ['desktop/*.html', 'mobile/*.html', 'source/site/pages/*.html',
            'source/four-theme-draft/*.html']:
    files += glob.glob(pat)
files = sorted(set(files))

LP = re.compile(ur'\\+\(')
RP = re.compile(ur'\\+\)')

def fix_text(text):
    out = []
    i = 0
    n = len(text)
    while True:
        j = text.find(u'\\(', i)
        if j < 0:
            out.append(text[i:])
            break
        # \\\\( 形态：吞掉一个多余反斜杠，\\( 本身仍作开界参与配对
        pre_end = j - 1 if (j > 0 and text[j-1] == u'\\') else j
        out.append(text[i:pre_end])
        depth = 1
        p = j + 2
        inner_end = -1
        while p < n - 1:
            if text[p] == u'\\' and p + 1 < n:
                c = text[p+1]
                if c == u'(':
                    depth += 1
                    p += 2
                    continue
                if c == u')':
                    depth -= 1
                    if depth == 0:
                        inner_end = p
                        break
                    p += 2
                    continue
            p += 1
        if inner_end < 0:
            out.append(u'\\(')
            i = j + 2
            continue
        inner = text[j+2:inner_end]
        inner = LP.sub(u'(', inner)
        inner = RP.sub(u')', inner)
        out.append(u'\\(' + inner + u'\\)')
        i = inner_end + 2
    return u''.join(out)

def fix_svg(s):
    return LP.sub(u'(', RP.sub(u')', s))

for f in files:
    h = io.open(f, encoding='utf-8').read()
    blocks = []
    def keep(m):
        blocks.append(m.group(0))
        return u'\x01B%d\x01' % (len(blocks) - 1)
    work = re.sub(ur'<script[\s\S]*?</script>', keep, h)
    work = re.sub(ur'<style[\s\S]*?</style>', keep, work)
    # 保护展示公式
    disp = []
    def keepd(m):
        disp.append(m.group(0))
        return u'\x03D%d\x03' % (len(disp) - 1)
    work = re.sub(ur'\\\[[\s\S]*?\\\]', keepd, work)
    # SVG 单独处理
    svgs = []
    def keepsvg(m):
        svgs.append(fix_svg(m.group(0)))
        return u'\x02S%d\x02' % (len(svgs) - 1)
    work = re.sub(ur'<svg[\s\S]*?</svg>', keepsvg, work)
    parts = re.split(ur'(<[^>]+>)', work)
    for i, p in enumerate(parts):
        if p.startswith('<'):
            continue
        parts[i] = fix_text(p)
    out = u''.join(parts)
    for i, s in enumerate(svgs):
        out = out.replace(u'\x02S%d\x02' % i, s)
    for i, d in enumerate(disp):
        out = out.replace(u'\x03D%d\x03' % i, d)
    for i, b in enumerate(blocks):
        out = out.replace(u'\x01B%d\x01' % i, b)
    if out != h:
        io.open(f, 'w', encoding='utf-8').write(out)
        print('CHANGED', f)
    else:
        print('same   ', f)
