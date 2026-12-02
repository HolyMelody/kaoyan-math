# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io
p = u'C:\\Users\\xyh\\Desktop\\考研\\数学\\_work\\fav_server.py'
s = io.open(p, encoding='utf-8').read()

old_grp = u'<span class="grp-count">4 项</span></div><div class="glist"><a class="f" href="/线代手册/desktop/index.html"'
new_grp = u'<span class="grp-count">5 项</span></div><div class="glist"><a class="f" href="/线代手册/desktop/index.html"'
assert old_grp in s, 'grp anchor missing'
s = s.replace(old_grp, new_grp, 1)

old_link = u'<span class="f-name">项目入口</span></a></div></section>\\n<section class="grp" style="--accent:#2563eb"><div class="grp-head"><span class="grp-dot"></span><div class="grp-txt"><h3>真题全卷</h3>'
new_link = (u'<span class="f-name">项目入口</span></a>\\n'
 u'<a class="f" href="/线代手册/精华版/index.html" target="_blank" rel="noopener"><span class="f-ext ext-html">HTML</span><span class="f-name">公式精华版</span><span class="f-note">背公式 · 可打印PDF</span></a></div></section>\\n<section class="grp" style="--accent:#2563eb"><div class="grp-head"><span class="grp-dot"></span><div class="grp-txt"><h3>真题全卷</h3>')
assert old_link in s, 'link anchor missing'
s = s.replace(old_link, new_link, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('OK')
