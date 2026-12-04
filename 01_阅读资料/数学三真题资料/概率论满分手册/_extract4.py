# -*- coding: utf-8 -*-
import io, re
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
mv = io.open(BASE + '/mobile/概率论满分手册｜移动阅读版.html', encoding='utf-8').read()
idx = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()

i = mv.find('逐个读这串记号')
# paragraph end
pe = mv.find('</p>', i)
seg = mv[i:pe]
# extract annotation texs in order
texs = re.findall(r'<annotation encoding="application/x-tex">(.*?)</annotation>', seg, re.S)
# strip all tags for skeleton
sk = re.sub(r'<[^>]+>', '∯', seg)
sk = sk.replace('&nbsp;', ' ').replace('&lt;', '<').replace('&gt;', '>')
sk = re.sub(r'∯+', '∯', sk)
print('TEXS:', texs)
print('SKELETON:', sk[:1500])
print()
# current index: find §6 intro area
i2 = idx.find('两条路')
print('IDX ctx:', idx[i2-400:i2+500])
