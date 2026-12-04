# -*- coding: utf-8 -*-
import io

BAK = r'E:/考研/数学/self-study_SKILL备份.md'
LIVE = r'E:/考研/数学/.devin/skills/self-study/SKILL.md'

s = io.open(BAK, encoding='utf-8').read()
n0 = len(s)

# 1) 版本号与 changelog
assert 'version: "1.11"' in s
s = s.replace('version: "1.11"', 'version: "1.12"', 1)
old_log = 'changelog: "1.11 — '
assert old_log in s
s = s.replace(old_log,
    'changelog: "1.12 — 新增 117「补帧认知底座」：把中文教材防自学跳帧确立为写作头号假想敌（文字亲民+推导跳帧+不回溯=自学者丢因果链），并规定读者侧配套——补帧看懂不等于学会，必须留自测/复述位；109–116（读者基线、记号位置学、先用后定义、机制层、角色先行、公式三步、40%倒查、自包含）此前已入库未记版本。1.11 — ', 1)

# 2) 新规则 117，插在 116 之后、"## 九"之前
anchor = '## 九、教材质量判断框架（写作时的校准坐标）'
assert anchor in s
RULE117 = '''117. **补帧认知底座：防自学跳帧是写作的头号假想敌**。中文经典教材的通病不是讲错，是**跳帧**——文字讲得亲民，一到推导就省略中间动机、字母混用、不回溯引用前文、把现实意义丢给纯公式变换；听课者由老师补帧所以无感，自学者断的是"为什么这一步长这样"的**因果链**（不是公式本身）。本 skill 的机制先行（21/112）、先用后定义（111）、公式三步（114）、40%倒查（115）、自包含（116）都是对这个病的对症药。写作自检：每个推导断点问"读者会在哪一步想问'这步怎么想到的'？"——该位置必须补一行动机或机制，不许用"易知/由定义可得/不难看出"带过。**读者侧配套**（答疑、讲解、改稿回复时执行）：AI/讲解补帧看懂 ≠ 学会——解释完必须给一个当场可做的小题或"教回去"复述位，让读者自己重建因果链；被卡住再回来问，不许看完就翻页。

'''
s = s.replace(anchor, RULE117 + anchor, 1)

# 3) 自检清单补一条（插在清单最后一项之后、七、之前）
chk_anchor = '- [ ] 通读一章，有没有卡住要回读的句子？"也就是说/换言之"用了两次以上？→ 重写原句'
assert chk_anchor in s
s = s.replace(chk_anchor, chk_anchor + '\n- [ ] 每个推导断点有没有补回因果链（"这步怎么想到的"有答案）？补帧讲解后有没有留自测/复述位？→ 补', 1)

io.open(BAK, 'w', encoding='utf-8').write(s)
print('backup len', n0, '->', len(s))
assert s.count('117. **补帧认知底座') == 1

# 4) 同步到 live skill
live = io.open(LIVE, encoding='utf-8').read()
io.open(LIVE, 'w', encoding='utf-8').write(s)
print('live synced, len', len(live), '->', len(s))
