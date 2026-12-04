# -*- coding: utf-8 -*-
import io
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
FILES = [BASE + '/mobile/index.html', BASE + '/概率论满分手册-手机版.html',
         BASE + '/概率论满分手册-V2.html', BASE + '/概率论满分手册-印刷版.html']

EDITS = [
    # 1) x 范围交集：先写 min(1,t)，再用 t in (0,1) 特化
    ('<li>\\(x\\)：要 \\(0\\lt x\\lt1\\) 又要 \\(x\\lt t\\)，合起来 \\(0\\lt x\\lt t\\)；</li>',
     '<li>\\(x\\)：要 \\(0\\lt x\\lt1\\) 又要 \\(x\\lt t\\)，取交集是 \\(0\\lt x\\lt\\min(1,t)\\)；我们选的探针 \\(t\\in(0,1)\\)，所以 \\(\\min(1,t)=t\\)，合起来就是 \\(0\\lt x\\lt t\\)；</li>'),
    # 2) SVG 标签 y=√x 移出曲线：原 (300,72) 压在曲线末端上，移到曲线上方空白 (252,56)
    ('<text x="300" y="72" font-size="12" fill="#4a6fa5">y=√x</text>',
     '<text x="252" y="56" font-size="12" fill="#4a6fa5">y=√x</text>'),
]

for f in FILES:
    s = io.open(f, encoding='utf-8').read()
    n0 = len(s)
    for old, new in EDITS:
        if old not in s:
            print('MISS', f[-16:], old[:30]); break
        s = s.replace(old, new, 1)
    else:
        io.open(f, 'w', encoding='utf-8').write(s)
        print('OK', f[-16:], 'len', n0, '->', len(s),
              'div+', s.count('<div'), 'div-', s.count('</div'))
