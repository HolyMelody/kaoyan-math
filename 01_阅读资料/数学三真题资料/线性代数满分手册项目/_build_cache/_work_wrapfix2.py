# -*- coding: utf-8 -*-
# 正则版：允许 token 之间任意空白（文件里公式常按行拆开），单/双反斜杠两种转义都覆盖
import io, re, glob

PAIRS = [
(r'\boxed{ \text{方程组与空间} \quad \text{矩阵与线性变换} \quad \text{不变量、特征方向与结构分解} \quad \text{二次型、正交与正定} }',
 r'\boxed{\begin{gathered}\text{方程组与空间}\qquad\text{矩阵与线性变换}\\\text{不变量、特征方向与结构分解}\qquad\text{二次型、正交与正定}\end{gathered}}'),
(r'Ax=b \rightarrow \text{线性表示} \rightarrow \text{列空间} \rightarrow \text{秩} \rightarrow \text{零空间} \rightarrow \text{通解}',
 r'\begin{gathered}Ax=b\rightarrow\text{线性表示}\rightarrow\text{列空间}\\\rightarrow\text{秩}\rightarrow\text{零空间}\rightarrow\text{通解}\end{gathered}'),
(r'\text{矩阵} \rightarrow \text{乘法} \rightarrow \text{单位矩阵} \rightarrow \text{逆矩阵} \rightarrow \text{初等矩阵} \rightarrow \text{消元}',
 r'\begin{gathered}\text{矩阵}\rightarrow\text{乘法}\rightarrow\text{单位矩阵}\\\rightarrow\text{逆矩阵}\rightarrow\text{初等矩阵}\rightarrow\text{消元}\end{gathered}'),
(r'\text{行列式} \rightarrow \text{可逆性} \rightarrow \text{伴随矩阵} \rightarrow \text{特征值} \rightarrow \text{相似} \rightarrow \text{对角化}',
 r'\begin{gathered}\text{行列式}\rightarrow\text{可逆性}\rightarrow\text{伴随矩阵}\\\rightarrow\text{特征值}\rightarrow\text{相似}\rightarrow\text{对角化}\end{gathered}'),
(r'\text{内积} \rightarrow \text{正交} \rightarrow \text{实对称矩阵} \rightarrow \text{二次型} \rightarrow \text{合同} \rightarrow \text{正定}',
 r'\begin{gathered}\text{内积}\rightarrow\text{正交}\rightarrow\text{实对称矩阵}\\\rightarrow\text{二次型}\rightarrow\text{合同}\rightarrow\text{正定}\end{gathered}'),
(r'\text{内积} \rightarrow \text{正交} \rightarrow \text{实对称矩阵} \rightarrow \text{二次型} \rightarrow \text{合同} \rightarrow \text{正定性}',
 r'\begin{gathered}\text{内积}\rightarrow\text{正交}\rightarrow\text{实对称矩阵}\\\rightarrow\text{二次型}\rightarrow\text{合同}\rightarrow\text{正定性}\end{gathered}'),
(r'\text{秩} \rightarrow \text{子式} \rightarrow \text{线性无关} \rightarrow \text{极大无关组} \rightarrow \text{线性表示} \rightarrow \text{矩阵分解}',
 r'\begin{gathered}\text{秩}\rightarrow\text{子式}\rightarrow\text{线性无关}\\\rightarrow\text{极大无关组}\rightarrow\text{线性表示}\rightarrow\text{矩阵分解}\end{gathered}'),
(r'\boxed{ Ax=b \rightarrow \text{线性表示} \rightarrow \text{列空间} \rightarrow \text{秩} \rightarrow \text{零空间} \rightarrow \text{基础解系} \rightarrow \text{通解} }',
 r'\boxed{\begin{gathered}Ax=b\rightarrow\text{线性表示}\rightarrow\text{列空间}\rightarrow\text{秩}\\\rightarrow\text{零空间}\rightarrow\text{基础解系}\rightarrow\text{通解}\end{gathered}}'),
(r'\text{初等矩阵} \rightarrow \text{左乘行变换} \rightarrow \text{右乘列变换} \rightarrow \text{逆操作} \rightarrow \text{矩阵方程}',
 r'\begin{gathered}\text{初等矩阵}\rightarrow\text{左乘行变换}\rightarrow\text{右乘列变换}\\\rightarrow\text{逆操作}\rightarrow\text{矩阵方程}\end{gathered}'),
(r'\text{初等矩阵} \rightarrow \text{左行右列} \rightarrow \text{撤回顺序} \rightarrow \text{逆矩阵} \rightarrow \text{迹}',
 r'\begin{gathered}\text{初等矩阵}\rightarrow\text{左行右列}\rightarrow\text{撤回顺序}\\\rightarrow\text{逆矩阵}\rightarrow\text{迹}\end{gathered}'),
(r'\text{二次型} \rightarrow \text{对称矩阵} \rightarrow \text{特征值} \rightarrow \text{正交对角化} \rightarrow \text{正交不变性} \rightarrow \text{最小特征值}',
 r'\begin{gathered}\text{二次型}\rightarrow\text{对称矩阵}\rightarrow\text{特征值}\\\rightarrow\text{正交对角化}\rightarrow\text{正交不变性}\rightarrow\text{最小特征值}\end{gathered}'),
(r'\boxed{ \text{行列式判断是否压扁} \rightarrow \text{伴随连接逆矩阵} \rightarrow \text{特征值揭示特殊方向} \rightarrow \text{相似换坐标} \rightarrow \text{对角化拆解复杂操作} }',
 r'\boxed{\begin{gathered}\text{行列式判断是否压扁}\rightarrow\text{伴随连接逆矩阵}\rightarrow\text{特征值揭示特殊方向}\\\rightarrow\text{相似换坐标}\rightarrow\text{对角化拆解复杂操作}\end{gathered}}'),
(r'\boxed{ \text{二次型描述方向上的平方量} \rightarrow \text{正交变换找到主方向} \rightarrow \text{合同变换化为标准形} \rightarrow \text{惯性指数记录符号结构} \rightarrow \text{正定性判断是否全程为正} }',
 r'\boxed{\begin{gathered}\text{二次型描述方向上的平方量}\rightarrow\text{正交变换找到主方向}\rightarrow\text{合同变换化为标准形}\\\rightarrow\text{惯性指数记录符号结构}\rightarrow\text{正定性判断是否全程为正}\end{gathered}}'),
(r'\boxed{ A\text{ 可逆} \Longleftrightarrow r(A)=n \Longleftrightarrow |A|\ne0 \Longleftrightarrow Ax=0\text{ 只有零解} }',
 r'\boxed{\begin{gathered}A\text{ 可逆}\Longleftrightarrow r(A)=n\Longleftrightarrow |A|\ne0\\\Longleftrightarrow Ax=0\text{ 只有零解}\end{gathered}}'),
(r'\text{可逆} \Longleftrightarrow \det A\ne0 \Longleftrightarrow r(A)=n \Longleftrightarrow Ax=0\text{ 只有零解}.',
 r'\begin{gathered}\text{可逆}\Longleftrightarrow\det A\ne0\Longleftrightarrow r(A)=n\\\Longleftrightarrow Ax=0\text{ 只有零解}.\end{gathered}'),
(r'\det A\ne0 \Longleftrightarrow A^{-1}\text{ 存在} \Longleftrightarrow r(A)=n \Longleftrightarrow Ax=0\text{ 只有零解}.',
 r'\begin{gathered}\det A\ne0\Longleftrightarrow A^{-1}\text{ 存在}\Longleftrightarrow r(A)=n\\\Longleftrightarrow Ax=0\text{ 只有零解}.\end{gathered}'),
(r'det(A)=0\Longleftrightarrow A\text{ 不可逆}\Longleftrightarrow Ax=0\text{ 有非零解}.',
 r'\begin{gathered}\det(A)=0\Longleftrightarrow A\text{ 不可逆}\\\Longleftrightarrow Ax=0\text{ 有非零解}.\end{gathered}'),
(r'\alpha_1,\ldots,\alpha_m\text{ 线性无关}\Longleftrightarrow Ac=0\text{ 只有零解}\Longleftrightarrow r(A)=m.',
 r'\begin{aligned}\alpha_1,\ldots,\alpha_m\text{ 线性无关}&\Longleftrightarrow Ac=0\text{ 只有零解}\\&\Longleftrightarrow r(A)=m.\end{aligned}'),
(r'\alpha_1,\ldots,\alpha_m\text{ 线性相关} \Longleftrightarrow Ac=0\text{ 有非零解} \Longleftrightarrow r(A)&lt;m.',
 r'\begin{aligned}\alpha_1,\ldots,\alpha_m\text{ 线性相关}&\Longleftrightarrow Ac=0\text{ 有非零解}\\&\Longleftrightarrow r(A)&lt;m.\end{aligned}'),
(r'\alpha_1,\ldots,\alpha_m\text{ 线性相关} \Longleftrightarrow Ac=0\text{ 有非零解} \Longleftrightarrow r(A)<m.',
 r'\begin{aligned}\alpha_1,\ldots,\alpha_m\text{ 线性相关}&\Longleftrightarrow Ac=0\text{ 有非零解}\\&\Longleftrightarrow r(A)<m.\end{aligned}'),
]

def to_regex(s):
    # 空格 -> \s*（允许换行/多空白），其余字符 re.escape
    toks = s.split(u' ')
    return u'\\s*'.join(re.escape(t) for t in toks if t != u'')

# 编译两套正则：单反斜杠 & 双反斜杠
RULES = []
for old, new in PAIRS:
    old = old.decode('utf-8') if isinstance(old, str) else old
    new = new.decode('utf-8') if isinstance(new, str) else new
    for dbl in (False, True):
        o = old.replace(u'\\', u'\\\\') if dbl else old
        n = new.replace(u'\\', u'\\\\') if dbl else new
        RULES.append((re.compile(to_regex(o)), n))

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md']:
    files += glob.glob(pat)

LOG = io.open('_work_wrapfix2.log', 'w', encoding='utf-8')
total = 0
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    n = 0
    for rx, rep in RULES:
        h, c = rx.subn(rep, h)
        n += c
    if n:
        io.open(f, 'w', encoding='utf-8').write(h)
        total += n
    LOG.write(u'%d %s\n' % (n, f.decode('utf-8', 'replace')))
LOG.close()
print('total:', total)
