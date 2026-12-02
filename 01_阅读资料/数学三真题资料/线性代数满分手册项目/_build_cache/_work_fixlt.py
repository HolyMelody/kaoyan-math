# -*- coding: utf-8 -*-
"""把公式 span（\\[...\\] 与 \\(...\\)）内部的裸 < > 转成 HTML 实体，
避免浏览器把 <n、<3 等误判为标签。先保护 script/style/svg。"""
import io, re, glob

files = []
for pat in ['desktop/*.html', 'mobile/*.html', 'source/site/pages/*.html',
            'source/four-theme-draft/*.html']:
    files += glob.glob(pat)
files = sorted(set(files))

def esc(s):
    return s.replace(u'<', u'&lt;').replace(u'>', u'&gt;')

def process(text):
    # 先处理展示公式 \\[...\\]
    text = re.sub(ur'\\\[[\s\S]*?\\\]', lambda m: esc(m.group(0)), text)
    # 行内公式：深度配对找边界
    out = []
    i = 0
    n = len(text)
    while True:
        j = text.find(u'\\(', i)
        if j < 0:
            out.append(text[i:])
            break
        # 跳过 \\( 双反斜杠形态? 这里 \\( 仍是开界，直接配对
        depth = 1
        p = j + 2
        end = -1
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
                        end = p
                        break
                    p += 2
                    continue
            p += 1
        if end < 0:
            out.append(text[i:j+2])
            i = j + 2
            continue
        # \\\\( 形态：吞掉多余反斜杠
        pre = j - 1 if (j > 0 and text[j-1] == u'\\') else j
        out.append(text[i:pre])
        out.append(esc(text[j:end+2]))
        i = end + 2
    return u''.join(out)

for f in files:
    h = io.open(f, encoding='utf-8').read()
    blocks = []
    def keep(m):
        blocks.append(m.group(0))
        return u'\x01B%d\x01' % (len(blocks) - 1)
    work = re.sub(ur'<script[\s\S]*?</script>', keep, h)
    work = re.sub(ur'<style[\s\S]*?</style>', keep, work)
    work = re.sub(ur'<svg[\s\S]*?</svg>', keep, work)
    out = process(work)
    for i, b in enumerate(blocks):
        out = out.replace(u'\x01B%d\x01' % i, b)
    if out != h:
        io.open(f, 'w', encoding='utf-8').write(out)
        print('CHANGED', f)
    else:
        print('same   ', f)
