# -*- coding: utf-8 -*-
import io, re

s = io.open(r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册\mobile\index.html', encoding='utf-8').read()
LIT = re.escape(chr(92))
INT = LIT + 'int'
FR = LIT + 'frac'
DS = LIT + 'dfrac'

def ctx(p, back=400, fwd=200):
    a = s.rfind('<p', 0, p); b = s.find('</p>', p)
    if a < 0 or b < 0: return ''
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s[a:b+4]))[:260]

# A) probability asserted as bare number: P(...) = 0.xxx or =\frac{a}{b} with nothing else
print('=== A) P(...) = bare number ===')
patA = re.compile(r'P\([^)]{0,40}\)\s*=\s*(?:0\.\d+|' + FR + r'\{?\d+\}?\{?\d*\}?)')
hits = [m.start() for m in patA.finditer(s)]
print(len(hits))
for h in hits[:30]:
    print('@', h, ctx(h)[:200])

# B) area S_... = number or area ratio with unexplained numerator
print('=== B) S_ area = bare number ===')
patB = re.compile(r'S_?\{?[^}]{0,30}\}?\s*=\s*(?:0\.\d+|1/\d|' + FR + r'\{\d+\}\{\d+\})')
hitsB = [m.start() for m in patB.finditer(s)]
print(len(hitsB))
for h in hitsB[:20]:
    print('@', h, ctx(h)[:200])

# C) inline integral evaluated to number: \int ... \,dx = num  inside \(...\)
print('=== C) inline \\int ... = number ===')
patC = re.compile(r'\\int[^$]{0,80}?(?:dx|dy|dt)[^$]{0,10}?=\s*(?:0\.\d+|\\frac\{\d+\}\{\d+\}|\d+/\d+|\\tfrac\{\d+\}\{\d+\})')
hitsC = [m.start() for m in patC.finditer(s)]
print(len(hitsC))
for h in hitsC[:30]:
    print('@', h, ctx(h)[:200])
