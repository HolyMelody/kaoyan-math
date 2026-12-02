# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
FILES = [os.path.join(BASE, 'mobile', 'index.html'),
         os.path.join(BASE, 'source', 'four-theme-draft', u'线性代数满分手册_四主题版.html'),
         os.path.join(BASE, 'desktop', 'quadratic.html')]
M4 = os.path.join(BASE, 'source', 'four-theme-draft', u'04_主题四_二次型正交与正定.md')
cache = {}
def get(p):
    if p not in cache: cache[p] = io.open(p, encoding='utf-8').read()
    return cache[p]
def rep(p, old, new, tag):
    s = get(p)
    if old in s:
        cache[p] = s.replace(old, new, 1); print(('OK ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))
    else:
        print(('MISS ' + tag + ' ' + os.path.basename(p)).encode('utf-8'))

# 1. 修残留非法 HTML：多余 </div> + 悬空 <p>
rep(FILES[0], u'</div></div>\n<p>\n——反对称部分', u'</div>\n<p>——反对称部分', 'htmlfix-m')
rep(FILES[1], u'</div></div>\n<p>\n——反对称部分', u'</div>\n<p>——反对称部分', 'htmlfix-s')
rep(FILES[2], u'</div></div>\n<p>\n——反对称部分', u'</div>\n<p>——反对称部分', 'htmlfix-d')

# 2. §4 三条性质补理由（性质1、性质2 给证明思路）
old_p = u'<p>1. 特征值都是实数； 2. 不同特征值的特征向量相互正交； 3. 可以正交对角化。</p>'
new_p = (old_p + u'\n'
 u'<p><b>这三条为什么成立？</b><b>性质 1（特征值是实数）：</b>设 \\(Av=\\lambda v\\)，两边左乘 \\(v^*\\)（共轭转置）：'
 u'\\(v^*Av=\\lambda\\, v^*v\\)。左边 \\(v^*Av\\) 是实数——它等于自己的共轭，因为 \\(A^*=A\\)；'
 u'右边 \\(v^*v=\\|v\\|^2>0\\)，所以 \\(\\lambda\\) 只能是实数。'
 u'<b>性质 2（不同特征值的特征向量自动正交）：</b>设 \\(Av_1=\\lambda_1v_1,\\ Av_2=\\lambda_2v_2\\) 且 \\(\\lambda_1\\ne\\lambda_2\\)。'
 u'一方面 \\(v_1^TAv_2=\\lambda_2\\,v_1^Tv_2\\)；另一方面由对称性 \\(v_1^TAv_2=(Av_1)^Tv_2=\\lambda_1\\,v_1^Tv_2\\)。'
 u'两式相减得 \\((\\lambda_1-\\lambda_2)v_1^Tv_2=0\\)，因子 \\(\\lambda_1-\\lambda_2\\ne0\\)，故 \\(v_1^Tv_2=0\\)——不用计算就垂直。'
 u'<b>性质 3</b>就是下面 Gram–Schmidt 那段的结论：不同特征值的特征向量已经两两正交，相同特征值的在特征空间内部再正交化补齐。</p>')
for p in FILES: rep(p, old_p, new_p, 'prop-why')

# 3. §6 四判据补"为什么"
old_c = u'<p>四种判法看着不同，其实都在问同一件事：有没有方向让二次型变成零或负。</p>'
new_c = (u'<p>四种判法看着不同，其实都在问同一件事：有没有方向让二次型变成零或负。各自的来历：'
 u'特征值判据来自正交对角化后 \\(f=\\sum\\lambda_iy_i^2\\)；'
 u'顺序主子式判据来自配方法——每配一次方，新平方项系数就是相邻顺序主子式之比，全正则配方永远出正系数；'
 u'"配方后是正平方项之和"和"合同于单位矩阵"是同一件事的两种说法。</p>')
for p in FILES: rep(p, old_c, new_c, 'criteria-why')

# 4. §6 末尾加"做题流程"框（在 §7 标题前）
anchor7 = u'<h2><a class="heading-anchor" id="quadratic-s13"></a>7. 完整真题案例'
box7 = (u'<div class="box"><b>正定判定三步走：</b>① 写出实对称矩阵 \\(A\\)（不对称先换 \\((A+A^T)/2\\)）；'
        u'② 算特征值或顺序主子式——低维具体题用配方法/主子式，含参讨论用特征值；'
        u'③ 全正 → 正定；出现零或负 → 不是（全非负 → 半正定）。</div>\n')
for p in FILES:
    s = get(p)
    if anchor7 in s and u'正定判定三步走' not in s:
        cache[p] = s.replace(anchor7, box7 + anchor7, 1); print(('OK flowbox ' + os.path.basename(p)).encode('utf-8'))
    else:
        print(('MISS flowbox ' + os.path.basename(p)).encode('utf-8'))

# 5. Q 引导句润色
rep(FILES[0], u'<p>取相应的标准正交特征向量组成</p>', u'<p>拼出来就是</p>', 'qpolish-m')
rep(FILES[1], u'<p>取相应的标准正交特征向量组成</p>', u'<p>拼出来就是</p>', 'qpolish-s')
rep(FILES[2], u'<p>取相应的标准正交特征向量组成</p>', u'<p>拼出来就是</p>', 'qpolish-d')

# 6. md04 尽力同步（锚文本可能不同）
s = get(M4)
if u'1. 特征值都是实数' in s and u'性质 1（特征值是实数）' not in s:
    s = s.replace(u'1. 特征值都是实数', u'1. 特征值都是实数', 1)
    # md 中找该列表段后插入解释
    idx = s.find(u'可以正交对角化')
    if idx > 0:
        end = s.find(u'\n', idx)
        ins = (u'\n\n**这三条为什么成立？** **性质 1（特征值是实数）：**设 \\(Av=\\lambda v\\)，两边左乘 \\(v^*\\)：'
               u'\\(v^*Av=\\lambda\\, v^*v\\)，左边是实数、右边 \\(v^*v=\\|v\\|^2>0\\)，故 \\(\\lambda\\) 为实数。'
               u'**性质 2（不同特征值的特征向量自动正交）：**设 \\(Av_1=\\lambda_1v_1,\\ Av_2=\\lambda_2v_2\\)，'
               u'\\(v_1^TAv_2\\) 两种算法得 \\(\\lambda_2v_1^Tv_2=\\lambda_1v_1^Tv_2\\)，相减 \\((\\lambda_1-\\lambda_2)v_1^Tv_2=0\\)，故 \\(v_1^Tv_2=0\\)。'
               u'**性质 3** 靠 Gram–Schmidt 补齐。')
        s = s[:end] + ins + s[end:]
        print('md prop-why inserted')
if u'正定判定三步走' not in s and u'7. 完整真题案例' in s:
    s = s.replace(u'7. 完整真题案例', u'> **正定判定三步走：**① 写出实对称矩阵 \\(A\\)（不对称先换 \\((A+A^T)/2\\)）；② 算特征值或顺序主子式；③ 全正→正定，有零或负→不是。\n\n7. 完整真题案例', 1)
    print('md flowbox inserted')
cache[M4] = s

for p, s in cache.items():
    io.open(p, 'w', encoding='utf-8').write(s)
print('written', len(cache))
