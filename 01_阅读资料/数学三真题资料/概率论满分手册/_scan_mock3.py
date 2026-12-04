# -*- coding: utf-8 -*-
import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三新结构模拟卷.html"
html = open(F, encoding='utf-8').read()

# 切出每个 qbox
boxes = re.findall(r'<div class="qbox">(.*?)</div>\s*(?=<div class="qbox">|<h2|$)', html, re.S)
print('qbox count:', len(boxes))
for i, b in enumerate(boxes):
    meta = re.search(r'<div class="qmeta">(.*?)</div>', b, re.S)
    meta_txt = re.sub(r'<[^>]+>', '|', meta.group(1)) if meta else ''
    meta_txt = re.sub(r'\|+', '|', meta_txt).strip('|')
    stem_m = re.search(r'<div class="qstem">(.*?)</div>', b, re.S)
    stem = re.sub(r'<[^>]+>', ' ', stem_m.group(1)) if stem_m else ''
    stem = re.sub(r'\s+', ' ', stem).strip()[:110]
    if re.search(r'概率|随机|期望|方差|大数|中心极限|切比雪夫|正态|独立|样本|分布', meta_txt + stem):
        print('='*10, 'idx', i)
        print('META:', meta_txt)
        print('STEM:', stem)
