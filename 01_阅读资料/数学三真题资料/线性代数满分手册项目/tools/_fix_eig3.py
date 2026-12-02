# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import io, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
D = os.path.join(BASE, 'source', 'four-theme-draft')
files = [os.path.join(BASE,'mobile','index.html'),
         os.path.join(D,'线性代数满分手册_四主题版.html'),
         os.path.join(BASE,'desktop','structure.html')]
eig3 = (
 '<h3><a class="heading-anchor" id="structure-eig3"></a>完整计算示范：3 阶矩阵求特征值与特征向量</h3>\n'
 '<p>取 \\(A=\\begin{pmatrix}1&2&1\\\\0&3&1\\\\0&0&2\\end{pmatrix}\\)。第一步求特征值：它是上三角矩阵，特征值直接在对角线上——1、3、2（验证：特征方程 \\((\\lambda-1)(\\lambda-3)(\\lambda-2)=0\\)）。第二步逐个解特征向量，流程都是解 \\((\\lambda I-A)x=0\\)：</p>\n'
 '<p><b>\\(\\lambda=1\\)：</b>\\((A-I)x=0\\) 化简后只剩 \\(x_3=0,\\ 2x_2+x_3=0\\)，取 \\(v_1=(1,0,0)^T\\)。<b>\\(\\lambda=2\\)：</b>\\((A-2I)x=0\\) 给出 \\(x_2+x_3=0,\\ -x_1+2x_2+x_3=0\\)，令 \\(x_3=1\\) 得 \\(v_2=(-1,-1,1)^T\\)。<b>\\(\\lambda=3\\)：</b>\\((A-3I)x=0\\) 给出 \\(x_3=0,\\ x_1=x_2\\)，取 \\(v_3=(1,1,0)^T\\)。三步流程不变：先特征值，再逐个回代解齐次方程组。</p>\n'
)
anchor = u'5. 相似是同一个操作换坐标</h2>'
for p in files:
    s = io.open(p, encoding='utf-8').read()
    if anchor in s:
        io.open(p,'w',encoding='utf-8').write(s.replace(anchor, eig3 + anchor, 1))
        print(('OK ' + os.path.basename(p)).encode('utf-8'))
    else:
        print(('MISS ' + os.path.basename(p)).encode('utf-8'))
