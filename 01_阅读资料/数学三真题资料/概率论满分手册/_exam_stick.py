# -*- coding: utf-8 -*-
import io

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

META = ('<p class="exam-meta"><b>考点：</b>二维均匀密度 · 独立性检验 · 离散×连续混合分布'
        '　<b>方法：</b>几何化 + 定义验证 + 分段讨论</p>\n')

SIKOU = '''<p><b>思路：</b>三问共用一张图：在 \\(D\\) 里固定 \\(x\\)，\\(y\\) 从 \\(x^2\\) 跑到 \\(\\sqrt{x}\\)（注意 \\(0\\lt x\\lt1\\) 时 \\(x^2\\lt x\\lt\\sqrt{x}\\)）。密度是常数 \\(1/S_D\\)，所以一切概率都是"子区域面积 ÷ 总面积"。</p>
<p>（Ⅱ）的 \\(t\\) 是我们自己引入的探针，不是题目给的：独立要对"任意阈值"成立，所以拿一个一般的 \\(t\\in(0,1)\\)，分别算 \\(P(U\\le0,X\\le t)\\) 和 \\(P(U\\le0)\\,P(X\\le t)\\)，两个关于 \\(t\\) 的函数不相等就证完。关键在区域翻译：\\(U\\le0\\) 意思是 \\(X&gt;Y\\) 即 \\(y\\lt x\\)——它把 \\(D\\) 的上边界 \\(\\sqrt{x}\\) 砍低到 \\(x\\)（因为 \\(x\\lt\\sqrt{x}\\)），所以 \\(y\\) 的积分区间是 \\((x^2,x)\\)，不是 \\((x^2,\\sqrt{x})\\)；而算 \\(P(X\\le t)\\) 时没有 \\(U\\le0\\) 这个条件，上限仍是 \\(\\sqrt{x}\\)。两条路上限不同，乘积自然对不上。</p>
<p>（Ⅲ）里 \\(Z=U+X\\)：\\(U\\) 只取 0 和 1，把 \\(\\{U+X\\le z\\}\\) 按 \\(U\\) 的取值拆成两块讨论，分段点在 \\(z=1\\)；\\(z\\ge2\\) 时两块合起来几乎是全概率。</p>
'''

CSS = '''/* 真题卡·题目吸顶+解答内滚（仅屏幕；打印/PDF走线性排版不受影响） */
.exam-stick .exam-q{position:sticky;top:10px;z-index:8;background:#f8f9f5;border:1px solid #d5ddd2;border-left:5px solid #2f5f9e;border-radius:0 8px 8px 0;padding:10px 14px;margin:0 0 10px;box-shadow:0 6px 14px rgba(50,60,55,.14)}
.exam-stick .exam-a{max-height:62vh;overflow-y:auto;overscroll-behavior:contain;padding:2px 10px 2px 2px;scrollbar-width:thin;scrollbar-color:#b9c4cf transparent}
.exam-stick .exam-a::-webkit-scrollbar{width:8px}
.exam-stick .exam-a::-webkit-scrollbar-thumb{background:#c6cfc4;border-radius:4px}
.exam-stick .exam-a::-webkit-scrollbar-track{background:transparent}
.exam-meta{font-size:13px;color:#5b6d7e}
'''

def fix_html(s):
    # 1) add exam-stick class
    old_head = '<div class="exam-card"><span class="tag">2016 数三'
    if old_head not in s:
        return None, 'head miss'
    s = s.replace(old_head, '<div class="exam-card exam-stick"><span class="tag">2016 数三', 1)
    a = s.find('2016 数三 · 解答第 22 题')
    a = s.rfind('<div class="exam-card', 0, a)
    q1 = s.find('<p><b>题目：</b>', a)
    lab = s.find('<p><b>考点标签：</b>', a)
    sol = s.find('<p><b>完整解答：</b>', a)
    endmark = s.find('F_W(+\\infty)=1\\)。</p>', sol)
    if min(q1, lab, sol, endmark) < 0:
        return None, 'anchor miss'
    # head keeps tag; rebuild
    head = s[a:q1]
    question = s[q1:lab]          # 题目两段（含尾部空行）
    tail_start = endmark
    close_div = s.find('</div>', tail_start)  # card close
    body = s[sol:close_div]       # 完整解答...变式训练
    new = (head
           + '<div class="exam-q">\n' + META + question
           + '</div>\n<div class="exam-a">\n' + SIKOU
           + body
           + '</div>\n</div>' + s[close_div + len('</div>'):])
    return new, 'ok'

for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    s2, msg = fix_html(s)
    if s2 is None:
        print('HTML FAIL', f, msg); continue
    # 2) CSS: append rules inside trailing @media screen block
    anchor = 'html{overflow-x:clip}\n}'
    if anchor in s2:
        s2 = s2.replace(anchor, 'html{overflow-x:clip}\n' + CSS + '}', 1)
    else:
        # fallback: before </style> nearest after overflow-x:clip
        i = s2.find('html{overflow-x:clip}')
        j = s2.find('}', i)
        s2 = s2[:j+1] + '\n' + CSS + s2[j+1:]
    io.open(p, 'w', encoding='utf-8').write(s2)
    print('OK', f, len(s), '->', len(s2))

# 3) source CSS file
cp = BASE + r'\assets\css\mobile-book.css'
c = io.open(cp, encoding='utf-8').read()
if '.exam-stick' not in c:
    c = c.replace('html{overflow-x:clip}\n}', 'html{overflow-x:clip}\n' + CSS + '}', 1)
    io.open(cp, 'w', encoding='utf-8').write(c)
    print('CSS OK')
else:
    print('CSS already')
