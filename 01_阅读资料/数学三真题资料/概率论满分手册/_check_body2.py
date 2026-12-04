# -*- coding: utf-8 -*-
import io, hashlib
d = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
m = '<div id="readProgress">'
for f in ['mobile/index.html', '概率论满分手册-手机版.html',
          '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']:
    b = io.open(d + '\\' + f, encoding='utf-8').read().split(m, 1)[1]
    print(hashlib.md5(b.encode('utf-8')).hexdigest()[:12], f)
