# -*- coding: utf-8 -*-
import io, re
s = io.open(r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\mobile\index.html', encoding='utf-8').read()
LIT_BS = re.escape(chr(92))          # matches one literal backslash
INT = LIT_BS + 'int'                 # matches \int

pat = re.compile(r'(?:E|D|Cov)\([^)]{0,25}\)\s*=\s*' + INT)
hits = [m.start() for m in pat.finditer(s)]
print('E/D/Cov(...) = \\int  jumps:', len(hits))
for h in hits[:25]:
    a = s.rfind('<p', 0, h); b = s.find('</p>', h)
    ctx = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s[a:b+4]))
    print(' @', h, ctx[:170])

print('--- suspicious short display blocks ---')
cnt = 0
for m in re.finditer(LIT_BS + r'\[(.*?)' + LIT_BS + r'\]', s, re.S):
    blk = m.group(1)
    if INT in blk and '=' in blk and len(blk) < 220:
        cnt += 1
        if cnt <= 15:
            print('@', m.start(), re.sub(r'\s+', ' ', blk)[:160])
print('total:', cnt)
