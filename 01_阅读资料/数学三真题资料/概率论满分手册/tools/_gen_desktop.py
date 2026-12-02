# -*- coding: utf-8 -*-
# 从 mobile/index.html 抽取各 book-section，生成 desktop/*.html 骨架页。
# 用法: python tools/_gen_desktop.py
import io, os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOBILE = os.path.join(ROOT, 'mobile', 'index.html')
DESK = os.path.join(ROOT, 'desktop')

TOPICS = [
    ('index', u'全局导读', 'guide', ''),
    ('dist', u'随机变量与分布', 'dist', 'active'),
    ('moment', u'数字特征', 'moment', ''),
    ('limit', u'大数定律与中心极限定理', 'limit', ''),
    ('stats', u'数理统计', 'stats', ''),
    ('calc', u'概率计算专题', 'calc', ''),
]

HEAD = u'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}｜电脑互动版</title><link rel="stylesheet" href="../vendor/katex/katex.min.css"><script defer src="../vendor/katex/katex.min.js"></script><script defer src="../vendor/katex/auto-render.min.js"></script><link rel="stylesheet" href="../assets/css/book.css"><link rel="stylesheet" href="../assets/css/desktop.css"></head><body class="desktop"><button id="tocFab" class="toc-tab" type="button">目录</button><div id="tocMask" class="toc-mask"></div><aside id="bookToc" class="book-toc"></aside><header class="desktop-header"><a class="brand" href="../index.html">概率论<span>满分手册</span></a><nav>{nav}</nav><button id="openSearch" title="全局搜索（Ctrl+K）">⌕ 搜索 <kbd>Ctrl K</kbd></button></header><div class="desktop-layout"><aside class="chapter-rail"><div class="rail-label">FIVE THEMES · 学习路线</div><nav>{rail}</nav><div class="rail-foot"><a href="labs.html">交互实验室 →</a><a href="../mobile/index.html">手机阅读版 ↗</a><a href="../精华版/index.html">公式精华版 ↗</a><span id="localProgress">进度保存在本机</span></div></aside><main class="desktop-book book">'''

FOOT = u'''<footer class="page-footer">考研数学三 · 概率论与数理统计｜数三范围：不含假设检验与区间估计</footer></main><aside class="section-toc"><div id="tocTitle">本页目录</div><nav id="sectionLinks"></nav><div class="qa-indicator" id="formulaStatus">公式校验中…</div></aside></div><dialog id="searchDialog"><form method="dialog"><input id="globalSearch" autocomplete="off" placeholder="搜索概念、公式、考点……"><button>关闭</button></form><div id="searchResults"></div></dialog><script>window.SEARCH_INDEX=[];</script><script src="../assets/js/desktop.js"></script><script>document.querySelectorAll('.display-math').forEach(el=>el.setAttribute('tabindex','0'));</script><script>const m=document.getElementById('bookToc'),f=document.getElementById('tocFab'),k=document.getElementById('tocMask');function tog(o){var open=o===undefined?!m.classList.contains('open'):o;m.classList.toggle('open',open);if(k)k.classList.toggle('on',open);}document.querySelectorAll('main.book h1,main.book h2,main.book h3').forEach((h,i)=>{if(!h.id)h.id='toc-sec-'+i;const a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;a.className=h.tagName.toLowerCase();m.appendChild(a);});if(f)f.onclick=()=>tog();if(k)k.onclick=()=>tog(false);m.addEventListener('click',e=>{if(e.target.tagName==='A')tog(false)});addEventListener('keydown',e=>{if(e.key==='Escape')tog(false)});const links=[...m.querySelectorAll('a')],heads=[...document.querySelectorAll('main.book h1,main.book h2,main.book h3')];if('IntersectionObserver'in window){const io=new IntersectionObserver(es=>{es.forEach(en=>{if(en.isIntersecting)links.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+en.target.id));});},{rootMargin:'-12% 0px -72% 0px'});heads.forEach(h=>io.observe(h));}</script></body></html>'''

def fix_links(html):
    for tid, _, _, _ in TOPICS:
        if tid == 'index':
            continue
        html = html.replace('../desktop/%s.html' % tid, '%s.html' % tid)
    html = html.replace('../desktop/labs.html', 'labs.html')
    return html

def main():
    src = io.open(MOBILE, encoding='utf-8').read()
    secs = {}
    for m in re.finditer(r'<section class="book-section" id="(\w+)">(.*?)</section>', src, re.S):
        secs[m.group(1)] = m.group(2)
    print('sections:', sorted(secs.keys()))

    nav_items = []
    rail_items = []
    for i, (fid, name, sid, act) in enumerate(TOPICS):
        cls = ' class="active"' if act else ''
        nav_items.append('<a%s href="%s.html">%s</a>' % (cls, fid, name))
        rail_items.append('<a href="%s.html"%s><span>%02d</span>%s</a>' % (fid, cls, i, name if fid != 'index' else u'全局导读'))
    nav = ''.join(nav_items)
    rail = ''.join(rail_items)

    for fid, name, sid, act in TOPICS:
        body = secs.get(sid, u'<h1>%s</h1>' % name)
        body = fix_links(body)
        title = (u'全局导读' if fid == 'index' else name)
        nav_p = ''.join(
            '<a%s href="%s.html">%s</a>' % (' class="active"' if t[0] == fid else '', t[0], t[1])
            for t in TOPICS)
        rail_p = ''.join(
            '<a href="%s.html"%s><span>%02d</span>%s</a>' % (t[0], ' class="active"' if t[0] == fid else '', i, t[1])
            for i, t in enumerate(TOPICS))
        html = HEAD.format(title=title, nav=nav_p, rail=rail_p) + body + FOOT
        out = os.path.join(DESK, fid + '.html')
        io.open(out, 'w', encoding='utf-8').write(html)
        print('wrote', out, len(html))

if __name__ == '__main__':
    main()
