# -*- coding: utf-8 -*-
import io, re, sys
sys.path.insert(0, r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册')
from _extract_edits import katex_to_tex, strip_tags
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
mv = io.open(BASE + '/mobile/概率论满分手册｜移动阅读版.html', encoding='utf-8').read()

def show(marker, before=2500, after=3500, maxn=2):
    idxs = [m.start() for m in re.finditer(re.escape(marker), mv)]
    print('=' * 25, marker, len(idxs))
    for ix in idxs[:maxn]:
        seg = mv[max(0, ix - before):ix + after]
        txt = strip_tags(katex_to_tex(seg))
        # 只打印含 marker 的那一段附近
        k = txt.find(marker)
        print('----- @', ix)
        print(txt[max(0, k - 200):k + 2200])
        print()

show('逐个读这串记号', 800, 3000, 1)
show('做法永远是两步', 3000, 2500, 1)
