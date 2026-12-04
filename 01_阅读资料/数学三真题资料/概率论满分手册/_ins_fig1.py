# -*- coding: utf-8 -*-
import io, re

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

# pull FIG1 definition out of _add_figs3.py and eval it safely
src = io.open(BASE + r'\_add_figs3.py', encoding='utf-8').read()
m = re.search(r"FIG1 = f'''(.*?)'''", src, re.S)
FONT = "system-ui,'Microsoft YaHei','PingFang SC',sans-serif"
FIG1 = '<figure class="figure"><svg' + m.group(1).split('<svg', 1)[1].replace('{FONT}', FONT)
# rebuild: original was f'<figure...><svg ...>...</svg><figcaption>...' — reconstruct properly
raw = m.group(1)
FIG1 = raw.replace('{FONT}', FONT)
assert '例 1 的图形版' in FIG1

ANCHOR = '<p><b>例子 2（换结构：三角域上不独立）：</b>'
for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    if '例 1 的图形版' in s:
        print('already', f); continue
    i = s.find(ANCHOR)
    if i < 0:
        print('MISS', f); continue
    s = s[:i] + FIG1 + '\n' + s[i:]
    io.open(p, 'w', encoding='utf-8').write(s)
    print('OK', f, 'figs', s.count('<figure'))
