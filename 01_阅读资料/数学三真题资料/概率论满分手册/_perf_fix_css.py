# -*- coding: utf-8 -*-
# 同步 CSS 修改到三个生成文件 head 内联的 mobile-book.css
import io, os
base = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
files = ['概率论满分手册-手机版.html', '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

old_rp = """#readProgress{
  position:fixed;top:0;left:0;height:3px;width:0;z-index:60;
  background:linear-gradient(90deg,#b45309,#d97706);
  transition:width .08s linear;
  pointer-events:none;
}"""
new_rp = """#readProgress{
  position:fixed;top:0;left:0;height:3px;width:100%;z-index:60;
  background:linear-gradient(90deg,#b45309,#d97706);
  transform:scaleX(0);transform-origin:0 50%;
  pointer-events:none;
}"""
old_bf = "  background:rgba(247,248,244,.96);\n  backdrop-filter:blur(6px);\n  border-bottom:1px solid #d5ddd2;"
new_bf = "  background:rgba(247,248,244,.96);\n  border-bottom:1px solid #d5ddd2;"

for f in files:
    p = os.path.join(base, f)
    s = io.open(p, encoding='utf-8').read()
    for old, new in [(old_rp, new_rp), (old_bf, new_bf)]:
        c = s.count(old)
        assert c == 1, '%s 命中 %d 次' % (f, c)
        s = s.replace(old, new)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('OK', f)
