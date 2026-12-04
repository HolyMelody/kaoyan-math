# -*- coding: utf-8 -*-
# 把 _wb_rest.html 四章片段合并进 习题册.html，并加目录导航
import re, io

base = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册"
frag_path = base + r"\_wb_rest.html"
wb_path = base + r"\概率论满分手册-习题册.html"

frag = io.open(frag_path, encoding="utf-8").read()

# 1) <section id="ex-x"><h2>标题</h2> ... </section>  ->  <h2 id="ex-x">标题</h2> ...
frag = re.sub(r'<section id="(ex-[a-z]+)">\s*<h2>([^<]+)</h2>', r'<h2 id="\1">\2</h2>', frag)
frag = frag.replace('</section>', '')

# 2) 每章卡片 tag 追加"手册·主题X"后缀
suffix = {
    'ex-moment': '手册·主题二·数字特征',
    'ex-limit': '手册·主题三·极限定理',
    'ex-stats': '手册·主题四·数理统计',
    'ex-events': '手册·主题五·概率计算',
}
# 按 h2 id 切段，段内替换
parts = re.split(r'(<h2 id="ex-[a-z]+">[^<]+</h2>)', frag)
out = []
cur = None
for p in parts:
    m = re.match(r'<h2 id="(ex-[a-z]+)">', p)
    if m:
        cur = m.group(1)
    if cur in suffix:
        p = p.replace('完整真题</span>', '完整真题 · %s</span>' % suffix[cur])
    out.append(p)
frag = ''.join(out)

wb = io.open(wb_path, encoding='utf-8').read()
assert '</main>' in wb
assert 'id="ex-moment"' not in wb  # 防重复合并

# 3) 在 </main> 前插入片段（前面补两个换行）
wb = wb.replace('</main>', '\n' + frag.strip() + '\n</main>')

# 4) 目录导航：插在返回手册链接段之后
toc_css = '.wb-toc{margin:8px 0 30px;font-size:14px;line-height:2}\n.wb-toc a{margin:0 6px}\n'
wb = wb.replace('.back-link{display:inline-block;margin:6px 0 10px;font-weight:700}',
                '.back-link{display:inline-block;margin:6px 0 10px;font-weight:700}\n' + toc_css)
toc_html = ('<nav class="wb-toc"><b>目录：</b>'
            '<a href="#ex-rv">一维随机变量（7）</a>·'
            '<a href="#ex-joint">多维随机变量（7）</a>·'
            '<a href="#ex-moment">数字特征（4）</a>·'
            '<a href="#ex-limit">极限定理（3）</a>·'
            '<a href="#ex-stats">数理统计（3）</a>·'
            '<a href="#ex-events">条件概率与事件（3）</a></nav>')
anchor = '<p><a class="back-link" href="概率论满分手册-手机版.html">← 返回《概率论满分手册》手机版</a></p>'
assert anchor in wb
wb = wb.replace(anchor, anchor + '\n' + toc_html)

io.open(wb_path, 'w', encoding='utf-8', newline='').write(wb)

# 5) 校验
cards = len(re.findall(r'class="exam-card"', wb))
h2s = re.findall(r'<h2 id="ex-[a-z]+">[^<]+</h2>', wb)
print('exam-card 总数:', cards)
print('章节 h2:', h2s)
print('div 开/闭:', wb.count('<div'), wb.count('</div>'))
print('q- 锚点数:', len(set(re.findall(r'id="q-\d{4}-\d+"', wb))))
