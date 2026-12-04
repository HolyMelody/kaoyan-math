# -*- coding: utf-8 -*-
import io, re, importlib.util
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
spec = importlib.util.spec_from_file_location('mf', BASE + '/_mega_fix.py')
# 不执行模块（它会写文件）；直接复制函数
src = io.open(BASE + '/_mega_fix.py', encoding='utf-8').read()
ns = {}
exec(src.split('# 1)')[0], ns)   # 只取函数定义部分
repair_2016, improve_siku, wrap_cards, card_end = ns['repair_2016'], ns['improve_siku'], ns['wrap_cards'], ns['card_end']

idx = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()
bi = idx.find('<div id="readProgress"')
head, body = idx[:bi], idx[bi:]
print('base len', len(body), 'figs', body.count('<figure'), 'exam-stick', body.count('exam-stick'))

body, ok = repair_2016(body); print('repair', ok)
body = improve_siku(body)
body, tags = wrap_cards(body)
print('wrapped', len(tags))
print('div', len(re.findall(r'<div\b', body)), body.count('</div>'), 'exam-q', body.count('exam-q'), 'exam-a', body.count('exam-a'), 'figs', body.count('<figure'), 'len', len(body))

io.open(BASE + '/mobile/index.html', 'w', encoding='utf-8').write(head + body)
for name in ['手机版', 'V2', '印刷版']:
    f = BASE + '/概率论满分手册-%s.html' % name
    g = io.open(f, encoding='utf-8').read()
    gj = g.find('<div id="readProgress"')
    io.open(f, 'w', encoding='utf-8').write(g[:gj] + body)
print('done')
