# -*- coding: utf-8 -*-
"""修复行内公式定界符错配：
  \\(X)   -> \\(X\\)   （右定界符被写成普通括号）
  (X\\)   -> \\(X\\)   （左定界符被写成普通括号）
只处理文本节点；合法 \\(...\\) 与 \\[...\\] 不受影响。"""
import io, re, glob

# 用 u'' + 真实 CJK 字符，避免 Py2 字节串里 \uXXXX 失效
PUNCT = u'。，；：！？、（）【】《》'
BAD = u'&' + PUNCT
INNER = (u'(?:[^()\\' + BAD + u']|\\\\[^()\\' + BAD + u']|'
         u'\\([^()\\' + BAD + u']*\\))*?')
INNER = INNER.encode('utf-8')  # 与文件内容(unicode)不匹配? 见下

# 文件读出是 unicode，pattern 也用 unicode
INNER_U = (u'(?:[^()\\' + BAD + u']|\\\\[^()\\' + BAD + u']|'
           u'\\([^()\\' + BAD + u']*\\))*?')
RA = re.compile(ur'\\\(' + INNER_U + ur'(?<!\\)\)')
RB = re.compile(ur'(?<!\\)\(' + INNER_U + ur'\\\)')

MATHISH = re.compile(ur'^[A-Za-z0-9_^\\{}()\s,=+\-*/<>|\\.]{1,80}$')
LOWERWORD = re.compile(ur'^[a-z]{2,}$')

def has_math(s):
    s = s.strip()
    if re.search(ur'\\[a-zA-Z]|[\^_=<>]|\b(?:det|dim|tr|sum|prod|lambda|alpha|beta|gamma|sigma|omega|cdot|times|ne|le|ge|to|in|sin|cos|exp|log|max|min|lim|text|mathrm|operatorname|begin|end|quad)\b', s):
        return True
    if re.match(ur'^[A-Za-z]$', s):
        return True
    # 纯数学字符集（如 AB、AP、P^{-1}），但排除小写英文单词（prose）
    if MATHISH.match(s) and not LOWERWORD.match(s):
        return True
    return False

def fix_text(text):
    def repA(m):
        inner = m.group(0)[2:-1]
        if not has_math(inner):
            return m.group(0)
        return u'\\(' + inner + u'\\)'
    def repB(m):
        inner = m.group(0)[1:-2]
        if not has_math(inner):
            return m.group(0)
        return u'\\(' + inner + u'\\)'
    prev = None
    out = text
    for _ in range(4):
        if out == prev:
            break
        prev = out
        out = RA.sub(repA, out)
        out = RB.sub(repB, out)
    return out

files = []
for pat in ['desktop/*.html', 'source/site/pages/*.html', 'mobile/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md']:
    files += glob.glob(pat)
files = sorted(set(files))

for f in files:
    h = io.open(f, encoding='utf-8').read()
    blocks = []
    def keep(m):
        blocks.append(m.group(0))
        return u'\x01B%d\x01' % (len(blocks) - 1)
    work = re.sub(ur'<script[\s\S]*?</script>', keep, h)
    work = re.sub(ur'<style[\s\S]*?</style>', keep, work)
    parts = re.split(ur'(<[^>]+>)', work)
    for i, p in enumerate(parts):
        if p.startswith('<'):
            continue
        parts[i] = fix_text(p)
    out = u''.join(parts)
    for i, b in enumerate(blocks):
        out = out.replace(u'\x01B%d\x01' % i, b)
    if out != h:
        io.open(f, 'w', encoding='utf-8').write(out)
        print('CHANGED', f)
    else:
        print('same   ', f)
