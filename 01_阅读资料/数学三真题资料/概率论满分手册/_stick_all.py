# -*- coding: utf-8 -*-
import io, re
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'

def card_end(s, start):
    """从 <div class="exam-card..." 起点，深度计数找匹配的 </div>。"""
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

def process(s):
    out = []
    i = 0
    wrapped = 0
    while True:
        m = re.search(r'<div class="exam-card', s[i:])
        if not m: break
        cs = i + m.start()
        ce = card_end(s, cs)
        if ce < 0: break
        card = s[cs:ce]
        # 跳过：已 stick / 无题目 / 无完整解答
        if 'exam-stick' in card[:60] or '<p><b>题目：</b>' not in card or '完整解答' not in card:
            i = ce; continue
        # 找解答起点
        sm = re.search(r'<p><b>完整解答：</b>', card)
        if not sm:
            sm = re.search(r'<div class="ans-open">', card)
        if not sm:
            i = ce; continue
        ss = cs + sm.start()
        # head: card开头到解答前；tail: 解答到card尾(去掉结尾</div>)
        head = s[cs:ss]
        tail = s[ss:ce-6]  # 去掉结尾 </div>
        # head 内含 <div class="exam-card"><span...>tag</span>\n<p>题目...</p>...
        # 在 tag </span> 后切开：sticky部分=题目+考点/方法标签
        tm = re.search(r'</span>', head)
        assert tm
        tagpart = head[:tm.end()]
        qpart = head[tm.end():]
        # 去掉 card 开头的 <div class="exam-card"> 换成 exam-stick 版
        tagpart = tagpart.replace('<div class="exam-card">', '<div class="exam-card exam-stick">', 1)
        new = (tagpart + '\n<div class="exam-q">\n' + qpart.strip() +
               '\n</div>\n<div class="exam-a">\n' + tail.strip() + '\n</div>\n</div>')
        out.append(s[i:cs]); out.append(new)
        i = ce
        wrapped += 1
    out.append(s[i:])
    return ''.join(out), wrapped

s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()

# (a) 改善 2016 思路两段
s = s.replace(
 '（注意 \\(0\\lt x\\lt1\\) 时 \\(x^2\\lt x\\lt\\sqrt{x}\\)）',
 '（注意 \\(0\\lt x\\lt1\\) 时 \\(x^2\\lt x\\lt\\sqrt{x}\\)：0 到 1 之间的数，<b>平方变小、开方变大</b>——比如 \\(x=0.25\\) 时 \\(x^2=0.0625\\)、\\(\\sqrt{x}=0.5\\)）', 1)
s = s.replace(
 '\\(U\\le0\\) 意思是 \\(X&gt;Y\\) 即 \\(y\\lt x\\)——它把 \\(D\\) 的上边界 \\(\\sqrt{x}\\) 砍低到 \\(x\\)（因为 \\(x\\lt\\sqrt{x}\\)）',
 '\\(U\\) 只取 0 和 1 两个值，所以 \\(U\\le0\\) 等价于 \\(U=0\\)；而 \\(U=0\\) 按定义就是 \\(X&gt;Y\\) 即 \\(y\\lt x\\)。条件 \\(y\\lt x\\) 比上边界 \\(y=\\sqrt{x}\\) 更靠下（因为 \\(x\\lt\\sqrt{x}\\)），所以它把 \\(D\\) 的上边界"砍低"成直线 \\(y=x\\)', 1)

s2, n = process(s)
print('wrapped', n)
io.open(BASE + '/mobile/index.html', 'w', encoding='utf-8').write(s2)
print('len', len(s2), 'exam-stick', s2.count('exam-stick'), 'exam-q', s2.count('exam-q'), 'exam-a', s2.count('exam-a'))
