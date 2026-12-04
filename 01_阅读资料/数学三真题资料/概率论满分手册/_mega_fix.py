# -*- coding: utf-8 -*-
import io, re
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'

def card_end(s, start):
    pos = s.find('>', start) + 1
    d = 1
    while pos < len(s):
        nx = s.find('<div', pos); cx = s.find('</div>', pos)
        if cx < 0: return -1
        if 0 <= nx < cx:
            d += 1; pos = nx + 4
        else:
            d -= 1; pos = cx + 6
            if d == 0: return pos
    return -1

def repair_2016(s):
    """修复 2016 卡嵌套 + 删除 2020 stub/孤儿 exam-a。返回新串。"""
    c16 = s.find('<div class="exam-card exam-stick"><span class="tag">2016')
    if c16 < 0: return s, False
    tag20 = '<div class="exam-card"><span class="tag">2020 数三 · 解答第 22 题 · 完整真题</span>'
    c20a = s.find(tag20, c16); c20b = s.find(tag20, c20a + 10)
    if c20b < 0: c20b = c20a
    inner_q = s.find('<div class="exam-q">', s.find('exam-meta', c16))
    q_oe = s.find('>', inner_q) + 1
    q_close = s.find('</div>', q_oe)
    q_content = s[q_oe:q_close]
    a_open = s.find('<div class="exam-a">', q_close)
    a_oe = s.find('>', a_open) + 1
    tail_marker = s.rfind('</p>\n\n</div>\n</div>\n', c16, c20a)
    if tail_marker < 0:
        tail_marker = s.rfind('</p>\n\n</div>\n', c16, c20a)
    a_content = s[a_oe:tail_marker + len('</p>\n\n')]
    new_card = ('<div class="exam-card exam-stick"><span class="tag">2016 数三 · 解答第 22 题 · 完整真题</span>\n'
                '<div class="exam-q">\n' + q_content + '</div>\n'
                '<div class="exam-a">\n' + a_content + '</div>\n</div>\n')
    return s[:c16] + new_card + s[c20b:], True

def improve_siku(s):
    s = s.replace(
     '（注意 \\(0\\lt x\\lt1\\) 时 \\(x^2\\lt x\\lt\\sqrt{x}\\)）',
     '（注意 \\(0\\lt x\\lt1\\) 时 \\(x^2\\lt x\\lt\\sqrt{x}\\)：0 到 1 之间的数，<b>平方变小、开方变大</b>——比如 \\(x=0.25\\) 时 \\(x^2=0.0625\\)、\\(\\sqrt{x}=0.5\\)）', 1)
    s = s.replace(
     '\\(U\\le0\\) 意思是 \\(X&gt;Y\\) 即 \\(y\\lt x\\)——它把 \\(D\\) 的上边界 \\(\\sqrt{x}\\) 砍低到 \\(x\\)（因为 \\(x\\lt\\sqrt{x}\\)）',
     '\\(U\\) 只取 0 和 1 两个值，所以 \\(U\\le0\\) 等价于 \\(U=0\\)；而 \\(U=0\\) 按定义就是 \\(X&gt;Y\\) 即 \\(y\\lt x\\)。条件 \\(y\\lt x\\) 比上边界 \\(y=\\sqrt{x}\\) 更靠下（因为 \\(x\\lt\\sqrt{x}\\)），所以它把 \\(D\\) 的上边界"砍低"成直线 \\(y=x\\)', 1)
    return s

def wrap_cards(s):
    out = []; i = 0; wrapped = []
    while True:
        m = re.search(r'<div class="exam-card', s[i:])
        if not m: break
        cs = i + m.start(); ce = card_end(s, cs)
        if ce < 0: break
        card = s[cs:ce]
        if 'exam-stick' in card[:60] or '<p><b>题目：</b>' not in card or '完整解答' not in card:
            out.append(s[i:ce]); i = ce; continue
        sm = re.search(r'<p><b>完整解答：</b>', card) or re.search(r'<div class="ans-open">', card)
        if not sm:
            out.append(s[i:ce]); i = ce; continue
        ss = cs + sm.start()
        head = s[cs:ss]; tail = s[ss:ce-6]
        tm = re.search(r'</span>', head)
        tagpart = head[:tm.end()].replace('<div class="exam-card">', '<div class="exam-card exam-stick">', 1)
        qpart = head[tm.end():]
        new = (tagpart + '\n<div class="exam-q">\n' + qpart.strip() +
               '\n</div>\n<div class="exam-a">\n' + tail.strip() + '\n</div>\n</div>')
        out.append(s[i:cs]); out.append(new)
        tag = re.search(r'<span class="tag">([^<]+)</span>', card)
        wrapped.append(tag.group(1) if tag else '?')
        i = ce
    out.append(s[i:])
    return ''.join(out), wrapped

# 1) 取 手机版 body 作为基底（含全部内容+port_missing，2016卡为嵌套坏版）
mp = io.open(BASE + '/概率论满分手册-手机版.html', encoding='utf-8').read()
bi = mp.find('<div id="readProgress"')
body = mp[bi:]

# 2) 修复
body, ok = repair_2016(body)
print('repair2016', ok)
body = improve_siku(body)
body, tags = wrap_cards(body)
print('wrapped', len(tags), tags)
print('div balance', len(re.findall(r'<div\b', body)), body.count('</div>'))

# 3) 写回四个文件
idx = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()
head_idx = idx[:idx.find('<div id="readProgress"')]
io.open(BASE + '/mobile/index.html', 'w', encoding='utf-8').write(head_idx + body)
for name in ['手机版', 'V2', '印刷版']:
    f = BASE + '/概率论满分手册-%s.html' % name
    g = io.open(f, encoding='utf-8').read()
    gj = g.find('<div id="readProgress"')
    io.open(f, 'w', encoding='utf-8').write(g[:gj] + body)
print('all written')
