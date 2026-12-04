# -*- coding: utf-8 -*-
import io, re
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
mv = io.open(BASE + '/mobile/概率论满分手册｜移动阅读版.html', encoding='utf-8').read()
idx = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()

# 逐个读记号 full text
i = mv.find('逐个读这串记号')
seg = mv[i:i+2200]
# crude strip: remove katex spans entirely is lossy; instead extract annotation tex inline
# simple: replace each <span...katex...>...</span> block — use regex on annotation
# For readability just print raw segment stripped of tags but keep \(...\) via annotation
def conv(frag):
    # replace math spans: find <span class="katex-mathml"><math...<annotation...>TEX</annotation>...</math></span><span class="katex-html"...>...</span>
    # pattern: capture TEX then drop rest of that math span roughly
    out = []
    pos = 0
    while True:
        a = frag.find('<annotation encoding="application/x-tex">', pos)
        if a < 0:
            out.append(frag[pos:]); break
        # find start of enclosing <span (the outermost before katex-mathml)
        ks = frag.rfind('<span', 0, a)
        # walk back to the outer <span><span class="katex"> start: find '<span class="katex">' before a
        kk = frag.rfind('<span class="katex">', 0, a)
        start = frag.rfind('<span', 0, kk)  # outer span
        ts = a + len('<annotation encoding="application/x-tex">')
        te = frag.find('</annotation>', ts)
        tex = frag[ts:te]
        # find end: after </math></span> comes <span class="katex-html" ...> ... </span></span>
        # locate '</span></span>' following the katex-html close: search for '</annotation>' then mathml end
        mend = frag.find('</math></span>', te)
        # katex-html span starts after mend
        hs = frag.find('<span class="katex-html"', mend)
        # its content ends at the matching '</span>' — depth count from hs
        p = frag.find('>', hs) + 1
        d = 1; end = -1
        while p < len(frag):
            nx = frag.find('<span', p); cx = frag.find('</span>', p)
            if cx < 0: break
            if 0 <= nx < cx:
                d += 1; p = nx + 5
            else:
                d -= 1; p = cx + 7
                if d == 0: end = p; break
        out.append(frag[pos:start])
        out.append('\\(' + tex + '\\)')
        pos = end if end > 0 else mend
    s = ''.join(out)
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'</p>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    for a2, b2 in [('&lt;','<'),('&gt;','>'),('&amp;','&'),('&nbsp;',' ')]:
        s = s.replace(a2, b2)
    return s

print('===== 逐个读记号 =====')
print(conv(seg)[:1800])
print()
# check current index for 总纲 intro
for probe in ['两条路：分布函数法', '做法永远是两步', '先记住框架再往里填', '雅可比']:
    print(probe, '| idx:', idx.count(probe), '| mv:', mv.count(probe))
