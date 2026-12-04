# -*- coding: utf-8 -*-
# 手册真题索引：index.html 去 ../ 前缀恢复四文件一致 + 六节索引补 12 条新题链接 + 加 mobile/ 路径链接修正脚本
import io, os, re

base = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
files = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

# ---------- 0) index.html: 去掉 ../ 前缀（生成文件本来就是无前缀，恢复 body 一致） ----------
p0 = os.path.join(base, 'mobile', 'index.html')
s0 = io.open(p0, encoding='utf-8').read()
n0 = s0.count('href="../概率论满分手册-习题册.html')
s0 = s0.replace('href="../概率论满分手册-习题册.html', 'href="概率论满分手册-习题册.html')
io.open(p0, 'w', encoding='utf-8', newline='').write(s0)
print('index.html 去 ../ 共', n0, '处')

H = '概率论满分手册-习题册.html'

# ---------- 1) 各节末尾追加新题链接 ----------
adds = {
    # 锚点: 该节 ul 中最后一条 li 的完整文本（去 ../ 后）
    'q-2016-8': [  # moment-s9 末尾
        '<li><a href="%s#q-2017-14">2017 年数三填空第 14 题</a>（离散分布求数字特征：归一化+期望列方程定 a,b，再算方差）</li>' % H,
        '<li><a href="%s#q-2019-8">2019 年数三选择第 8 题</a>（独立同分布正态：X−Y 仍正态，概率只依赖 σ²）</li>' % H,
        '<li><a href="%s#q-2025-8">2025 年数三选择第 8 题</a>（不相关条件反解协方差，再算新组合的相关系数）</li>' % H,
    ],
    'q-2001-19': [  # limit-s9 末尾
        '<li><a href="%s#q-2001-4">2001 年数三填空第 4 题</a>（切比雪夫不等式：协方差从相关系数反解，D(X+Y) 带协方差项）</li>' % H,
        '<li><a href="%s#q-1996-21">1996 年数三解答第 21 题</a>（样本均值结构识别：X² 的均值套中心极限定理）</li>' % H,
        '<li><a href="%s#q-1988-22">1988 年数三解答第 22 题</a>（棣莫佛-拉普拉斯定理：二项分布正态近似查 Φ 表）</li>' % H,
    ],
    'q-2023-10': [  # stats-s10 末尾
        '<li><a href="%s#q-2017-8">2017 年数三选择第 8 题</a>（χ² 抽样分布：数平方和的自由度，找不正确项）</li>' % H,
        '<li><a href="%s#q-2023-9">2023 年数三选择第 9 题</a>（两正态总体样本：构造 F 统计量的自由度与系数）</li>' % H,
        '<li><a href="%s#q-2021-9">2021 年数三选择第 9 题</a>（二维正态样本：均值差的无偏估计与方差）</li>' % H,
    ],
    'q-2016-7': [  # events-s10 末尾
        '<li><a href="%s#q-2017-7">2017 年数三选择第 7 题</a>（A∪B 与 C 独立的充要条件是 AB 与 C 独立）</li>' % H,
        '<li><a href="%s#q-2022-16">2022 年数三填空第 16 题</a>（互斥+独立混合：每个交事件先判它来自哪条规则）</li>' % H,
        '<li><a href="%s#q-2016-14">2016 年数三填空第 14 题</a>（收集者问题：恰 4 次集齐三色 = 2/9）</li>' % H,
    ],
}

# 每节最后一条 li 的特征串（去 ../ 后的现有链接行尾部分）
tails = {
    'q-2016-8': '（XY 的方差没有可乘性，回定义拆矩）</li>',
    'q-2001-19': '（中心极限定理：装箱问题标准化三步法）</li>',
    'q-2023-10': '（σ 未知：用 |X1−X2| 构造 σ 的无偏估计）</li>',
    'q-2016-7': '（P(A|B)=1 意味着 B 几乎被 A 盖住）</li>',
}

# ---------- 2) JS：mobile/ 子目录下把习题册链接补 ../ ----------
js = ('<script>if(location.pathname.indexOf(\'/mobile/\')>-1)'
      'document.querySelectorAll(\'a[href^="概率论满分手册-习题册.html"]\')'
      '.forEach(function(a){a.setAttribute(\'href\',\'../\'+a.getAttribute(\'href\'))});</script>')

for f in files:
    p = os.path.join(base, f.replace('/', os.sep))
    s = io.open(p, encoding='utf-8').read()
    for key, lis in adds.items():
        tail = tails[key]
        assert s.count(tail) == 1, '%s 中 %s 命中 %d 次' % (f, key, s.count(tail))
        s = s.replace(tail, tail + '\n' + '\n'.join(lis), 1)
    assert s.count('</body>') == 1
    assert '概率论满分手册-习题册.html"]' not in s
    s = s.replace('</body>', js + '</body>')
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('OK', f, len(s))
