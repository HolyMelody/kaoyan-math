import re, io
def rd(p):
    return io.open(p, encoding='utf-8').read()
f1 = rd('f1.html')
parts = []
for p in ['f2.html','f3.html','f4.html','f5.html','f6a.html','f6b.html','f7.html','f8.html']:
    t = rd(p)
    t = re.sub(r'<!--\s*@@NEXT\w*@@\s*-->\s*$', '', t).strip()
    parts.append(t)
f9 = rd('f9.html')
idx = f9.index('<script>')
f9body = f9[:idx].strip()
appjs = f9[idx:]
appjs_inner = appjs[len('<script>'):appjs.rindex('</script>')]
body = '\n\n'.join(parts) + '\n\n' + f9body
out = f1.replace('<!-- @@NEXT@@ -->', body)
katex_js = rd('katex.js')
auto = rd('auto-render.min.js')
auto_block = '<script>' + auto + '</script>'
app_block = '<script>' + appjs_inner + '</script>'
out = out.replace('<!-- @@SCRIPTS@@ -->', katex_js + '\n' + auto_block + '\n' + app_block)
css = rd('katex.css') + '\n' + rd('base.css') + '\n' + rd('extra.css')
out = out.replace('</head>', css + '\n</head>', 1)
dst = '../考研数学三扫盲手册.html'
io.open(dst,'w',encoding='utf-8').write(out)
print('written', dst, len(out), 'bytes')
