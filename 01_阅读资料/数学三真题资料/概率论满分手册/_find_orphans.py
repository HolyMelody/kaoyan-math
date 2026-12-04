# -*- coding: utf-8 -*-
import io, re
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
s = io.open(BASE + '/mobile/index.html', encoding='utf-8').read()

# 1) 所有 exam-a / exam-q 出现位置及其是否在 exam-stick 卡内
for m in re.finditer(r'<div class="exam-[aq]', s):
    # 向前找最近的 exam-card 开头
    c = s.rfind('<div class="exam-card', 0, m.start())
    ctx = s[c:c+60] if c >= 0 else '?'
    stick = 'exam-stick' in ctx
    print(m.start(), m.group(0), '| stick' if stick else '| NOSTICK', '|', ctx[:50])

# 2) 孤儿 </div> 连续三段
print('--- triple closes ---')
for m in re.finditer(r'</div>\s*</div>\s*</div>', s):
    print(m.start(), repr(s[m.start()-80:m.start()+30]))
