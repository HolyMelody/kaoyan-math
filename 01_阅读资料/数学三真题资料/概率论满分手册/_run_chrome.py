# -*- coding: utf-8 -*-
import subprocess, io, sys, re, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
URL = "file:///E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册/_wb_test.html"
OUT = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\_wb_dom.html"

p = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox',
                    '--virtual-time-budget=8000', '--dump-dom', URL],
                   capture_output=True, timeout=60)
html = p.stdout.decode('utf-8', errors='replace')
io.open(OUT, 'w', encoding='utf-8').write(html)
print('dom bytes:', len(html.encode('utf-8')))
print('katex spans:', html.count('class="katex"'))
print('katex-error:', html.count('katex-error'))
# 检查未渲染的残留 \( \)
print('leftover inline:', len(re.findall(r'\\\(', html)))
print('leftover display:', len(re.findall(r'\\\[', html)))
