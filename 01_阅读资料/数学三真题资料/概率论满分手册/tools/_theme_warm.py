# -*- coding: utf-8 -*-
# 概率论满分手册：将从线代项目复制的 CSS 从蓝绿色系改为暖色琥珀系。
import io, os

CSS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'css')

# (old, new) 顺序敏感：先长后短
REPL = [
    ('linear-gradient(90deg,#0b7d78,#43b3a4)', 'linear-gradient(90deg,#b45309,#d97706)'),
    ('linear-gradient(160deg,#0b7d78,#17a392)', 'linear-gradient(160deg,#b45309,#d97706)'),
    ('--teal:#0b7d78', '--teal:#b45309'),
    ('#0b7d7840', '#b4530940'),
    ('#0b655f', '#92400e'),
    ('#0b7d78', '#b45309'),
    ('#0a5f5b', '#92400e'),
    ('#204a4a', '#7c4a12'),
    ('#f3faf8', '#fdf6ec'),
    ('#e8f5f3', '#fbeed3'),
    ('#085f5a', '#92600a'),
    ('#08645e', '#92600a'),
    ('#e7efec', '#f7ead7'),
    ('#e3f0ee', '#f7ead7'),
    ('#e4f3f1', '#fbeed3'),
    ('#eef5f4', '#fbf1e2'),
    ('#eaf7f5', '#fdeeda'),
]

for fn in ['book.css', 'mobile-book.css', 'desktop.css', 'labs.css']:
    p = os.path.join(CSS, fn)
    t = io.open(p, encoding='utf-8').read()
    for old, new in REPL:
        t = t.replace(old, new)
    io.open(p, 'w', encoding='utf-8').write(t)
    print(fn, 'done')
