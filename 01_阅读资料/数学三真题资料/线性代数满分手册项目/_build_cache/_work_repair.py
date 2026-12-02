# -*- coding: utf-8 -*-
# 修复 wrapfix2 的转义损坏：
#  - 单反斜杠文件：插入的是 mangle(new)（含控制字符）-> 还原为 new
#  - 双反斜杠文件：插入的是 mangle(new_doubled)=new（单反斜杠文本）-> 还原为 new_doubled
import io, re, glob

# 与 wrapfix2 相同的 new 值（单反斜杠版）
NEWS = [
 r'\boxed{\begin{gathered}\text{方程组与空间}\qquad\text{矩阵与线性变换}\\\text{不变量、特征方向与结构分解}\qquad\text{二次型、正交与正定}\end{gathered}}',
 r'\begin{gathered}Ax=b\rightarrow\text{线性表示}\rightarrow\text{列空间}\\\rightarrow\text{秩}\rightarrow\text{零空间}\rightarrow\text{通解}\end{gathered}',
 r'\begin{gathered}\text{矩阵}\rightarrow\text{乘法}\rightarrow\text{单位矩阵}\\\rightarrow\text{逆矩阵}\rightarrow\text{初等矩阵}\rightarrow\text{消元}\end{gathered}',
 r'\begin{gathered}\text{行列式}\rightarrow\text{可逆性}\rightarrow\text{伴随矩阵}\\\rightarrow\text{特征值}\rightarrow\text{相似}\rightarrow\text{对角化}\end{gathered}',
 r'\begin{gathered}\text{内积}\rightarrow\text{正交}\rightarrow\text{实对称矩阵}\\\rightarrow\text{二次型}\rightarrow\text{合同}\rightarrow\text{正定}\end{gathered}',
 r'\begin{gathered}\text{内积}\rightarrow\text{正交}\rightarrow\text{实对称矩阵}\\\rightarrow\text{二次型}\rightarrow\text{合同}\rightarrow\text{正定性}\end{gathered}',
 r'\begin{gathered}\text{秩}\rightarrow\text{子式}\rightarrow\text{线性无关}\\\rightarrow\text{极大无关组}\rightarrow\text{线性表示}\rightarrow\text{矩阵分解}\end{gathered}',
 r'\boxed{\begin{gathered}Ax=b\rightarrow\text{线性表示}\rightarrow\text{列空间}\rightarrow\text{秩}\\\rightarrow\text{零空间}\rightarrow\text{基础解系}\rightarrow\text{通解}\end{gathered}}',
 r'\begin{gathered}\text{初等矩阵}\rightarrow\text{左乘行变换}\rightarrow\text{右乘列变换}\\\rightarrow\text{逆操作}\rightarrow\text{矩阵方程}\end{gathered}',
 r'\begin{gathered}\text{初等矩阵}\rightarrow\text{左行右列}\rightarrow\text{撤回顺序}\\\rightarrow\text{逆矩阵}\rightarrow\text{迹}\end{gathered}',
 r'\begin{gathered}\text{二次型}\rightarrow\text{对称矩阵}\rightarrow\text{特征值}\\\rightarrow\text{正交对角化}\rightarrow\text{正交不变性}\rightarrow\text{最小特征值}\end{gathered}',
 r'\boxed{\begin{gathered}\text{行列式判断是否压扁}\rightarrow\text{伴随连接逆矩阵}\rightarrow\text{特征值揭示特殊方向}\\\rightarrow\text{相似换坐标}\rightarrow\text{对角化拆解复杂操作}\end{gathered}}',
 r'\boxed{\begin{gathered}\text{二次型描述方向上的平方量}\rightarrow\text{正交变换找到主方向}\rightarrow\text{合同变换化为标准形}\\\rightarrow\text{惯性指数记录符号结构}\rightarrow\text{正定性判断是否全程为正}\end{gathered}}',
 r'\boxed{\begin{gathered}A\text{ 可逆}\Longleftrightarrow r(A)=n\Longleftrightarrow |A|\ne0\\\Longleftrightarrow Ax=0\text{ 只有零解}\end{gathered}}',
 r'\begin{gathered}\text{可逆}\Longleftrightarrow\det A\ne0\Longleftrightarrow r(A)=n\\\Longleftrightarrow Ax=0\text{ 只有零解}.\end{gathered}',
 r'\begin{gathered}\det A\ne0\Longleftrightarrow A^{-1}\text{ 存在}\Longleftrightarrow r(A)=n\\\Longleftrightarrow Ax=0\text{ 只有零解}.\end{gathered}',
 r'\begin{gathered}\det(A)=0\Longleftrightarrow A\text{ 不可逆}\\\Longleftrightarrow Ax=0\text{ 有非零解}.\end{gathered}',
 r'\begin{aligned}\alpha_1,\ldots,\alpha_m\text{ 线性无关}&\Longleftrightarrow Ac=0\text{ 只有零解}\\&\Longleftrightarrow r(A)=m.\end{aligned}',
 r'\begin{aligned}\alpha_1,\ldots,\alpha_m\text{ 线性相关}&\Longleftrightarrow Ac=0\text{ 有非零解}\\&\Longleftrightarrow r(A)&lt;m.\end{aligned}',
 r'\begin{aligned}\alpha_1,\ldots,\alpha_m\text{ 线性相关}&\Longleftrightarrow Ac=0\text{ 有非零解}\\&\Longleftrightarrow r(A)<m.\end{aligned}',
]
NEWS = [n.decode('utf-8') for n in NEWS]
DOUBLED = [n.replace(u'\\', u'\\\\') for n in NEWS]

# 文本模式读取会把 \r 归一化为 \n，所以 'r' 也映射到 \x0a
ESC = {u'b': u'\x08', u't': u'\x09', u'n': u'\x0a', u'r': u'\x0a',
       u'f': u'\x0c', u'v': u'\x0b', u'a': u'\x07'}

def mangle(s):
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == u'\\' and i + 1 < len(s):
            d = s[i + 1]
            if d == u'\\':
                out.append(u'\\'); i += 2; continue
            if d in ESC:
                out.append(ESC[d]); i += 2; continue
            out.append(c); i += 1; continue
        out.append(c); i += 1
    return u''.join(out)

MANGLED = [mangle(n) for n in NEWS]

files = []
for pat in ['*.html', 'mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md']:
    files += glob.glob(pat)

LOG = io.open('_work_repair.log', 'w', encoding='utf-8')
tot1 = tot2 = 0
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    orig = h
    # R2: 双反斜杠文件中误插的单反斜杠 new -> new_doubled
    # 仅当文件以双反斜杠为主（含 \\text 或 \\[）
    isdbl = (h.count(u'\\\\text{') + h.count(u'\\\\[')) > \
            (h.count(u'\\text{') - h.count(u'\\\\text{'))
    c2 = 0
    if isdbl:
        for n, nd in zip(NEWS, DOUBLED):
            c = h.count(n)
            if c:
                h = h.replace(n, nd); c2 += c
    # R1: 控制字符损坏块 -> new（单反斜杠正确文本）
    c1 = 0
    for mg, n in zip(MANGLED, NEWS):
        c = h.count(mg)
        if c:
            h = h.replace(mg, n); c1 += c
    if h != orig:
        io.open(f, 'w', encoding='utf-8').write(h)
    tot1 += c1; tot2 += c2
    LOG.write(u'%s r1=%d r2=%d dbl=%d\n' % (f.decode('utf-8', 'replace'), c1, c2, 1 if isdbl else 0))
LOG.close()
print('r1(corrupted->single):', tot1, ' r2(single->double):', tot2)
