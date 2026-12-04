# -*- coding: utf-8 -*-
# 从 mobile/index.html 生成三个自包含内联版（手机版 / V2 / 印刷版）。
# 逆向自 2026-12-04 旧产物：head 内联 katex css(字体转data URI)+katex.js+auto-render+book.css+mobile-book.css，
# </head> 后统一跟一段"规则91补充"style；正文内联全部 ../assets 图片为 base64。
# 变体规则（从旧产物归纳）：
#   手机版：正文原样
#   V2    ：去掉全部 <a> 标签（留文字）、删除 lab-card 实验卡、追加衬线打印样式
#   印刷版 ：删除 data-th 属性、删除 lab-card 实验卡、追加 @page 打印样式
import re, os, base64, sys

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
SRC = os.path.join(P, "mobile", "index.html")
VENDOR = os.path.join(P, "vendor", "katex")
ASSETS = os.path.join(P, "assets")
CSSDIR = os.path.join(P, "assets", "css")
EXTRA_CSS = os.path.join(P, "tools", "_variant_css", "线性代数满分手册-手机版.html_0.css.html")

MIME = {".png":"image/png",".svg":"image/svg+xml",".jpg":"image/jpeg",".jpeg":"image/jpeg",".gif":"image/gif",".webp":"image/webp"}
FONT_MIME = {".woff2":"font/woff2",".woff":"font/woff",".ttf":"font/ttf",".otf":"font/otf"}

def data_uri(path, mime_map):
    ext = os.path.splitext(path)[1].lower()
    mime = mime_map.get(ext)
    if not mime: raise ValueError("unknown ext: " + path)
    return "data:%s;base64,%s" % (mime, base64.b64encode(open(path,"rb").read()).decode("ascii"))

def inline_css_fonts(css, base):
    def rep(m):
        rel = m.group(1)
        fp = os.path.normpath(os.path.join(base, rel))
        return 'url("%s")' % data_uri(fp, FONT_MIME)
    return re.sub(r'url\(([^)]+)\)', rep, css)

def strip_lab_cards(html):
    # 删除 <div class="lab-card"> ... </div>（按 div 深度配对）
    out = []
    i = 0
    while True:
        j = html.find('<div class="lab-card">', i)
        if j < 0:
            out.append(html[i:]); break
        out.append(html[i:j])
        # 从 j 起数 div 深度
        k = j
        depth = 0
        while True:
            m = re.search(r'<div\b|</div>', html[k:])
            if not m: raise ValueError("unbalanced div in lab-card")
            tag = m.group(0)
            k += m.end()
            if tag == '</div>':
                depth -= 1
                if depth == 0: break
            else:
                depth += 1
        i = k
    return "".join(out)

def transform_body(body, variant):
    # 图片内联
    def img_rep(m):
        rel = m.group(1)
        fp = os.path.normpath(os.path.join(P, "mobile", rel))
        return 'src="%s"' % data_uri(fp, MIME)
    body = re.sub(r'src="(\.\./assets/[^"]+)"', img_rep, body)
    if variant == "V2":
        # 去全部 <a ...>...</a>，保留内部文字
        body = re.sub(r'<a\s[^>]*>([\s\S]*?)</a>', r'\1', body)
        body = strip_lab_cards(body)
    elif variant == "print":
        body = re.sub(r'\s+data-th="[^"]*"', '', body)
        body = strip_lab_cards(body)
    return body

def build(variant):
    src = open(SRC, encoding="utf-8").read()
    # 取 body 段（<body ...> 到 </html>）
    bi = src.find("<body")
    body = src[bi:]
    body = transform_body(body, variant)

    head = ['<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>线性代数满分手册｜移动阅读版</title>']
    head.append('<style>' + inline_css_fonts(open(os.path.join(VENDOR,"katex.min.css"),encoding="utf-8").read(), VENDOR) + '</style>')
    head.append('<script>' + open(os.path.join(VENDOR,"katex.min.js"),encoding="utf-8").read() + '</script>')
    head.append('<script>' + open(os.path.join(VENDOR,"auto-render.min.js"),encoding="utf-8").read() + '</script>')
    head.append('<style>' + open(os.path.join(CSSDIR,"book.css"),encoding="utf-8").read() + '</style>')
    mob = open(os.path.join(CSSDIR,"mobile-book.css"),encoding="utf-8").read()
    # 旧产物把 toc 开关也并入打印隐藏
    mob = mob.replace('#readProgress,.book-nav,.book-toc,.copy-math{display:none!important}',
                      '#readProgress,.book-nav,.book-toc,.copy-math,#tocMask,#tocFab,.toc-mask,.toc-tab{display:none!important}')
    head.append('<style>' + mob + '</style>')
    if variant == "V2":
        head.append('<style>@page{size:A4;margin:17mm 15mm 18mm}@media print{body{font-size:10.5pt}}</style>')
    elif variant == "print":
        head.append('<style>@page{size:A4;margin:16mm 12mm 18mm}@media print{body{font-size:11pt;line-height:1.8}}</style>')
    head.append('</head>')
    extra = open(EXTRA_CSS, encoding="utf-8").read().strip()
    html = "\n".join(head) + "\n" + extra + "\n" + body
    return html

VARIANTS = {
    "mobile": ("线性代数满分手册-手机版.html", "mobile"),
    "V2":     ("线性代数满分手册-V2.html",     "V2"),
    "print":  ("线性代数满分手册-印刷版.html",  "print"),
}
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for key,(fname,var) in VARIANTS.items():
        if which not in ("all", key): continue
        html = build(var)
        out = os.path.join(P, fname)
        open(out, "w", encoding="utf-8", newline="\n").write(html)
        print(f"{fname}: {len(html)} chars written")
