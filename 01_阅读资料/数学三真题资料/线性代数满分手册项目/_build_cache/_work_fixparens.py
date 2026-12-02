# -*- coding: utf-8 -*-
"""把 HTML 正文里裸括号包裹的 LaTeX 片段 ( ... ) 转成 \\(...\\)。
只处理文本节点：跳过 <script>/<style>、已有 \\(...\\)/\\[...\\]、HTML 标签。"""
import re, io, sys

SIG = re.compile(r'\\[a-zA-Z]+|[\^_=<>]|\b(?:det|dim|ker|tr|lg|ln)\b|Rightarrow|Longleftrightarrow|times|cdot|lambda|alpha|beta|gamma|sigma|omega|varepsilon|infty|neq|leq|geq|approx|sim|to|in|sum|prod|lim|max|min|sin|cos|exp|log|mathrm|mathbf|mathbb|mathcal|overline|underline|frac|sqrt|begin|end|quad|qquad|text')
# 允许一层嵌套括号的候选（文本段内不含标签；内层不允许再含括号）
CAND = re.compile(r'\((?:[^()<\n]|\([^()<\n]*\))*\)')
# 单字母/短变量：(A)、(x)、(P^{-1}) 这类也应转为行内公式
SINGLEVAR = re.compile(r'^[A-Za-z\\][A-Za-z0-9_^*{}\\.\'+\-]*$')

def protect_spans(text):
    """把已有公式与标签换成占位符，返回 (masked, spans)。"""
    spans = []
    def keep(m):
        spans.append(m.group(0))
        return '\x00%d\x00' % (len(spans) - 1)
    # 先公式（含可能跨行的 \[...\]），再 katex 渲染块
    text = re.sub(r'\\\[[\s\S]*?\\\]', keep, text)
    text = re.sub(r'\\\([\s\S]*?\\\)', keep, text)
    text = re.sub(r'<span class="katex"[\s\S]*?</span>', keep, text)
    return text, spans

def restore(text, spans):
    for i, s in enumerate(spans):
        text = text.replace('\x00%d\x00' % i, s)
    return text

def fix_text(text):
    masked, spans = protect_spans(text)
    def rep(m):
        inner = m.group(0)[1:-1]
        if SIG.search(inner) or SINGLEVAR.match(inner.strip()):
            return '\\(' + inner + '\\)'
        return m.group(0)
    out = CAND.sub(rep, masked)
    return restore(out, spans)

def process(path):
    raw = io.open(path, encoding='utf-8').read()
    # 保护 script/style
    blocks = []
    def keep_block(m):
        blocks.append(m.group(0))
        return '\x01BLOCK%d\x01' % (len(blocks) - 1)
    work = re.sub(r'<script[\s\S]*?</script>', keep_block, raw)
    work = re.sub(r'<style[\s\S]*?</style>', keep_block, work)
    # 按标签切分，只处理文本段
    parts = re.split(r'(<[^>]+>)', work)
    n = 0
    for i, p in enumerate(parts):
        if p.startswith('<'):
            continue
        new = fix_text(p)
        if new != p:
            n += p.count('(')  # rough
            parts[i] = new
    out = ''.join(parts)
    for i, b in enumerate(blocks):
        out = out.replace('\x01BLOCK%d\x01' % i, b)
    io.open(path, 'w', encoding='utf-8').write(out)
    return out != raw

if __name__ == '__main__':
    for f in sys.argv[1:]:
        try:
            changed = process(f)
            print(('CHANGED ' if changed else 'same    ') + f)
        except Exception as e:
            print('ERR     ' + f + ' :: ' + str(e))
