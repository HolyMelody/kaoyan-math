# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
D = os.path.join(BASE, 'source', 'four-theme-draft')
MOBILE = os.path.join(BASE, 'mobile', 'index.html')
SI = os.path.join(D, '线性代数满分手册_四主题版.html')
DS = os.path.join(BASE, 'desktop')
cache = {}
def get(p):
    if p not in cache: cache[p] = io.open(p, encoding='utf-8').read()
    return cache[p]
def put(p, s): cache[p] = s
def rep(p, old, new, tag):
    s = get(p)
    if old in s:
        put(p, s.replace(old, new, 1)); print(('OK ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))
    else:
        print(('MISS ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))

QUAD = [MOBILE, SI, os.path.join(DS, 'quadratic.html')]
SPACE = [MOBILE, SI, os.path.join(DS, 'space.html')]

# ============ 文字修复 ============
# F1 交叉项分摊 —— 展开 x^TAx 说明
old_f1 = u'交叉项 \\(2x_1x_2\\) 由对称的两个位置分摊，所以矩阵里对应元素是 1。'
new_f1 = (u'把 \\(x^TAx\\) 完全展开就能看出元素是怎么进来的：\\(x^TAx=a_{11}x_1^2+a_{12}x_1x_2+a_{21}x_2x_1+a_{22}x_2^2\\)。'
          u'交叉项一共出现<b>两次</b>——\\(a_{12}\\) 和 \\(a_{21}\\) 各贡献一份 \\(x_1x_2\\)，要凑出 \\(2x_1x_2\\)，每个位置只放 1 就够了，这就是"分摊"。')
for p in QUAD: rep(p, old_f1, new_f1, 'F1')

# F2 反对称部分 = 0 —— 给推导
old_f2a = u'<p>因为反对称部分满足：</p>'
old_f2b = u'<p>所以二次型只看对称部分。数三的二次型，统一用实对称矩阵处理就行。</p>'
new_f2 = (u'<p>为什么反对称部分贡献为 0？\\(x^TBx\\) 是一个数，它必然等于自己的转置：\\(x^TBx=(x^TBx)^T=x^TB^Tx\\)。'
          u'若 \\(B\\) 反对称（\\(B^T=-B\\)），就有 \\(x^TBx=-x^TBx\\)，左右同号只能等于 0。而 \\(A-A^T\\) 正好反对称（\\((A-A^T)^T=-(A-A^T)\\)），'
          u'所以 \\(x^T(A-A^T)x=0\\)——反对称部分在二次型里白占位置，丢掉不影响结果。'
          u'数三统一用实对称矩阵处理就行。</p>')
for p in QUAD:
    s = get(p)
    if old_f2a in s and old_f2b in s:
        # 保留中间的 display-math 公式，只替换前后两段
        mid_start = s.find(old_f2a)
        mid_end = s.find(old_f2b) + len(old_f2b)
        block = s[mid_start:mid_end]
        # block = p_a + display + p_b ; replace with p_a' + display + new_f2
        disp = block[block.find('<div class="display-math">'):block.find('</div>', block.find('<div class="display-math">'))+6]
        newblock = new_f2.replace(u'所以 \\(x^T(A-A^T)x=0\\)', u'所以')  # placeholder not used
        # simpler: new paragraph explains then keep formula then conclusion
        rep2 = (u'<p>为什么反对称部分贡献为 0？\\(x^TBx\\) 是一个数，它必然等于自己的转置：\\(x^TBx=(x^TBx)^T=x^TB^Tx\\)。'
                u'若 \\(B\\) 反对称（\\(B^T=-B\\)），就有 \\(x^TBx=-x^TBx\\)，左右同号只能等于 0。而 \\(A-A^T\\) 正好反对称——它满足'
                + disp.replace('</div>', u'') + u'</p>')
        # too hacky; do straightforward: replace p_a with explanation intro, keep disp, replace p_b
        s2 = s.replace(old_f2a, u'<p>为什么反对称部分贡献为 0？\\(x^TBx\\) 是一个数，它必然等于自己的转置：\\(x^TBx=(x^TBx)^T=x^TB^Tx\\)。若 \\(B\\) 反对称（\\(B^T=-B\\)），就有 \\(x^TBx=-x^TBx\\)，左右同号只能等于 0。而 \\(A-A^T\\) 正好反对称（\\((A-A^T)^T=-(A-A^T)\\)），所以', 1)
        s2 = s2.replace(old_f2b, u'——反对称部分在二次型里白占位置，丢掉不影响结果。数三统一用实对称矩阵处理就行。</p>', 1)
        put(p, s2); print(('OK F2 ' + os.path.basename(p)).encode('utf-8'))
    else:
        print(('MISS F2 ' + os.path.basename(p)).encode('utf-8'))

# F3 合同不保持特征值补理由
old_f3 = u'合同变换保的是惯性指数：正平方项、负平方项、零平方项各几个。 合同变换一般不保持特征值。'
new_f3 = u'合同变换保的是惯性指数：正平方项、负平方项、零平方项各几个。 合同变换一般不保持特征值——相似变换两边乘 \\(P^{-1}\\) 和 \\(P\\)，乘积是单位阵所以特征值被完整保留；合同变换两边乘 \\(P^T\\) 和 \\(P\\)，乘积不是单位阵，特征值会变。'
for p in QUAD: rep(p, old_f3, new_f3, 'F3')

# ============ 插图 ============
def fig(src_rel, alt, cap):
    return ('<div class="figure">\n<img src="%s" alt="%s" style="width:100%%;max-width:920px">\n<figcaption>%s</figcaption>\n</div>\n' % (src_rel, alt, cap))

FIGS = [
 ('quad-sanli2', 'quadratic-s5', '../assets/svg/quad-sanli2.svg',
  '三种二次型的等高线：左图正定型是封闭椭圆（这里是圆），中图不定型是两支双曲线（符号随方向变），右图半正定型退化成平行直线——垂直方向上 f≡0，说明有一个方向被"压扁"。', 'Q1'),
 ('space-lin-sanli', 'space-s6', '../assets/svg/space-lin-sanli.svg',
  '三个向量组的几何画面：例1 里 b=2α₁+α₂ 落在两列张成的平面内；例2 两列共线只能覆盖斜率为 1 的直线，b=(1,0) 够不到——这就是 b∉C(A) 无解；例3 系数 c₃=t 任意取，b 有无穷多种表示。', 'L1'),
 ('space-zero-sanli', 'space-s8', '../assets/svg/space-zero-sanli.svg',
  '零空间的三种形状：{0} 只有原点（解唯一）、一条直线（一个自由参数）、整个平面（两个自由参数）——零空间维数直接等于自由度。', 'Z1'),
]
for fid, anchor, src, cap, tag in FIGS:
    for p in (QUAD if fid.startswith('quad') else SPACE):
        s = get(p)
        old = '<h2><a class="heading-anchor" id="%s"></a>' % anchor
        if old in s and ('assets/svg/%s.svg' % fid) not in s:
            rel = '../../assets/svg/%s.svg' % fid if '四主题版' in p else src
            cap2 = cap
            put(p, s.replace(old, fig(rel, cap[:20], cap2) + old, 1))
            print(('OK fig ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))
        else:
            print(('MISS fig ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))

# ============ md 04 修复 ============
M4 = os.path.join(D, '04_主题四_二次型正交与正定.md')
s = get(M4)
# md 中交叉项句（找实际文本）
import re
if u'分摊' in s:
    s2 = re.sub(u'交叉项 \\\\(2x_1x_2\\\\) 由对称的两个位置分摊，所以矩阵里对应元素是 1。',
        u'把 \\\\(x^TAx\\\\) 完全展开就能看出元素是怎么进来的：\\\\(x^TAx=a_{11}x_1^2+a_{12}x_1x_2+a_{21}x_2x_1+a_{22}x_2^2\\\\)。交叉项一共出现**两次**——\\\\(a_{12}\\\\) 和 \\\\(a_{21}\\\\) 各贡献一份 \\\\(x_1x_2\\\\)，要凑出 \\\\(2x_1x_2\\\\)，每个位置只放 1 就够了，这就是"分摊"。', s)
    put(M4, s2); print('OK F1 md04')
else:
    print('MISS F1 md04 (no 分摊)')
for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
print('written', len(cache))
