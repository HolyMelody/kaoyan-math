# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\_wb_add1.html"
html = open(F, encoding='utf-8').read()

print('len', len(html))
print('cards', html.count('class="exam-card"'))
print('ids', re.findall(r'id="(q-\d{4}-\d+)"', html))
print('leftover SVG1/2:', 'SVG1' in html, 'SVG2' in html)
print('comments:', re.findall(r'<!--[^>]*-->', html)[:2])
# 行内/展示定界符配对
print('inline \\( count', html.count('\\('), ' \\) count', html.count('\\)'))
print('display \\[ count', html.count('\\['), ' \\] count', html.count('\\]'))
# 裸 & 和 < 检查（排除标签）
for m in re.finditer(r'&(?!amp;|lt;|gt;|quot;|#)', html):
    print('bare & at', m.start(), html[m.start()-40:m.start()+40])
# svg 解析
import xml.etree.ElementTree as ET
for m in re.finditer(r'<svg.*?</svg>', html, re.S):
    try:
        ET.fromstring(m.group(0))
        print('svg ok, len', len(m.group(0)))
    except Exception as e:
        print('svg ERR', e)
# figure/figcaption
print('figure', html.count('<figure'), 'figcaption', html.count('<figcaption'))
# 检查是否有未闭合 div：粗略统计
print('div open', len(re.findall(r'<div\b', html)), 'div close', len(re.findall(r'</div>', html)))
