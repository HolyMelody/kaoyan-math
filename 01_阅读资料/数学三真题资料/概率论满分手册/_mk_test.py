# -*- coding: utf-8 -*-
import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = r"E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册"
frag = io.open(BASE + r"\_wb_add1.html", encoding='utf-8').read()
body = frag[frag.find('<!-- 插入到'):]

wrapper = '''<!DOCTYPE html><html><head><meta charset="UTF-8">
<link rel="stylesheet" href="vendor/katex/katex.min.css">
<script defer src="vendor/katex/katex.min.js"></script>
<script defer src="vendor/katex/auto-render.min.js"></script>
<style>body{font-family:system-ui;max-width:1100px;margin:auto;padding:20px}.exam-card{border:1px solid #ccc;padding:12px;margin:12px 0}</style>
</head><body>''' + body + '''
<script>window.addEventListener('load',()=>{if(window.renderMathInElement)renderMathInElement(document.body,{delimiters:[{left:'\\\\(',right:'\\\\)',display:false},{left:'\\\\[',right:'\\\\]',display:true}],throwOnError:false,ignoredTags:['script','noscript','style','textarea','pre','code','option','button'],strict:false});});</script>
</body></html>'''
io.open(BASE + r"\_wb_test.html", 'w', encoding='utf-8').write(wrapper)
print('wrapper written')
