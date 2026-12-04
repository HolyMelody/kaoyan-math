# -*- coding: utf-8 -*-
import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SRC = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\mobile\index.html"
html = open(SRC, encoding='utf-8').read()

def section(anchor_id):
    """从 <h2>...anchor_id...</h2> 到下一个 <h2> 之间的内容"""
    # 找到包含 anchor 的 h2 起始位置
    m = re.search(r'<h2><a class="heading-anchor" id="' + re.escape(anchor_id) + r'"></a>.*?</h2>', html)
    assert m, anchor_id + ' h2 not found'
    start = m.start()
    nxt = html.find('<h2>', m.end())
    return html[m.end():nxt]

def cards(seg):
    # 每张 exam-card 是一个 div，按 <div class="exam-card... 计数平衡切分
    out = []
    pos = 0
    while True:
        i = seg.find('<div class="exam-card', pos)
        if i < 0:
            break
        # 平衡 div
        depth = 0
        j = i
        while j < len(seg):
            if seg.startswith('<div', j):
                depth += 1
                j += 4
            elif seg.startswith('</div>', j):
                depth -= 1
                j += 6
                if depth == 0:
                    break
            else:
                j += 1
        out.append(seg[i:j])
        pos = j
    return out

for name, aid in [('rv', 'rv-s9'), ('joint', 'joint-s9')]:
    seg = section(aid)
    cs = cards(seg)
    print('===', name, aid, 'cards:', len(cs))
    for k, c in enumerate(cs):
        # 打印卡头一行信息
        head = c[:300].replace('\n', ' ')
        print('--- card', k, 'len', len(c))
        print(head[:280])
    open(rf'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\_exam_{name}.txt', 'w', encoding='utf-8').write('\n\n@@@@@CARD@@@@@\n\n'.join(cs))
print('done')
