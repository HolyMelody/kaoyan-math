# -*- coding: utf-8 -*-
# 修复 4.1 撤回操作的主语/系数来源歧义
import io, glob

PAIRS = [
# HTML / md 版
(u'要撤回这个操作，只需要把第二个坐标减去 \\(3x\\)：',
 u'撤回的对象是操作之后的那个点 \\((x,\\,y+3x)\\)。让它的第二个坐标减去 3 倍它的第一个坐标——也就是 \\((y+3x)-3x=y\\)，点就回到 \\((x,y)\\)：'),

(u'撤回的操作同样抄成矩阵，只需把系数 3 换成 \\(-3\\)：',
 u'撤回规则也抄成矩阵。先把操作后的点的坐标改叫 \\((u,v)\\)，免得和原来的 \\(x,y\\) 混：新横坐标 \\(=u\\)，新纵坐标 \\(=v-3u\\)。第一行的系数是 \\(1,0\\)，第二行的系数是 \\(-3,1\\)：'),

# JSON 数据块版（\n 为字面两字符）
(u'要撤回这个操作，只需要把第二个坐标减去 3x：',
 u'撤回的对象是操作之后的点 (x, y+3x)：让它的第二个坐标减去 3 倍它的第一个坐标——(y+3x)-3x=y，点就回到 (x,y)：'),

(u'撤回的操作同样抄成矩阵，只需把系数 3 换成 -3：',
 u'撤回规则也抄成矩阵。先把操作后的点的坐标改叫 (u,v)：新横坐标 =u，新纵坐标 =v-3u。第一行系数 1,0，第二行系数 -3,1：'),
]

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md',
            'source/site/pages/*.html']:
    files += glob.glob(pat)
files = sorted(set(files))

LOG = io.open('_work_undo.log', 'w', encoding='utf-8')
for f in files:
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    for a, b in PAIRS:
        c = h.count(a)
        if c:
            h = h.replace(a, b)
            n += c
    if n:
        io.open(f, 'w', encoding='utf-8').write(h)
    LOG.write(u'%d %s\n' % (n, f.decode('utf-8', 'replace')))
LOG.close()
print('done')
