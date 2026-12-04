# -*- coding: utf-8 -*-
# 从 移动阅读版.html 提取 KaTeX 预渲染片段，逆向还原成 \( \) 记号，输出纯文本供人工核对
import io, re, sys

BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
mv = io.open(BASE + '/mobile/概率论满分手册｜移动阅读版.html', encoding='utf-8').read()

def katex_to_tex(frag):
    """把 <span ...><span class="katex">...</span></span> 还原成 \\(tex\\)。
    用深度计数找每个外层 span 的闭合。"""
    out = []
    i = 0
    n = len(frag)
    while i < n:
        # 找 '<span' 开头，其后紧跟 '<span class="katex"'
        j = frag.find('<span class="katex"', i)
        if j < 0:
            out.append(frag[i:]); break
        # 外层 <span> 起点：向前找最近的 '<span' （允许属性）
        k = frag.rfind('<span', i, j)
        # 校验 k..j 之间只有 '>\n?' 之类：实际结构是 <span><span class="katex">
        # 找 annotation tex
        a = frag.find('<annotation encoding="application/x-tex">', j)
        if a < 0 or a > j + 4000:
            out.append(frag[i:j+20]); i = j+20; continue
        tex_start = a + len('<annotation encoding="application/x-tex">')
        tex_end = frag.find('</annotation>', tex_start)
        tex = frag[tex_start:tex_end]
        # 从 k（外层span起点）做深度扫描找其闭合 </span>
        pos = frag.find('>', k) + 1
        depth = 1
        end = -1
        while pos < n:
            nx = frag.find('<span', pos)
            cx = frag.find('</span>', pos)
            if cx < 0: break
            if nx >= 0 and nx < cx:
                depth += 1; pos = nx + 5
            else:
                depth -= 1; pos = cx + 7
                if depth == 0:
                    end = pos; break
        if end < 0:
            out.append(frag[i:j+20]); i = j+20; continue
        out.append(frag[i:k])
        out.append('\\(' + tex + '\\)')
        i = end
    return ''.join(out)

def strip_tags(frag):
    frag = re.sub(r'<br\s*/?>', '\n', frag)
    frag = re.sub(r'</p>', '\n\n', frag)
    frag = re.sub(r'<[^>]+>', '', frag)
    frag = frag.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')
    frag = re.sub(r'\n{3,}', '\n\n', frag)
    return frag.strip()

markers = ['underbrace', '逐个读这串记号', '每次试验最多贡献']
for mk in markers:
    idxs = [m.start() for m in re.finditer(re.escape(mk), mv)]
    print('=' * 30, mk, 'count', len(idxs))
    for ix in idxs[:3]:
        # 取前后各 3000 字符，找最近的 <p 或 <div 边界
        seg = mv[max(0, ix-3500):ix+3500]
        conv = katex_to_tex(seg)
        txt = strip_tags(conv)
        print('----- @', ix, '-----')
        print(txt[:2600])
        print()
