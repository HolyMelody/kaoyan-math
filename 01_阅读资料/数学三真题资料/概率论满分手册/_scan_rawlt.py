# -*- coding: utf-8 -*-
# 扫描习题册.html：数学环境 \( \) \[ \] 内的裸 < 字符
import io, re
p = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\概率论满分手册-习题册.html'
s = io.open(p, encoding='utf-8').read()
# 找所有行内/独立公式段
segs = []
for m in re.finditer(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', s, re.S):
    segs.append((m.start(), m.group(0)))
hits = []
for pos, seg in segs:
    for i, ch in enumerate(seg):
        if ch == '<':
            # 排除 \lt 已是 \l t 两字符不含 <；这里 < 就是裸的
            ctx = seg[max(0,i-15):i+15].replace('\n',' ')
            hits.append((pos+i, ctx))
print('裸<总数:', len(hits))
for pos, ctx in hits:
    line = s.count('\n', 0, pos) + 1
    print('pos', pos, 'line', line, '|', ctx)
