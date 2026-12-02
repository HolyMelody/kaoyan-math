# -*- coding: utf-8 -*-
import io
f = u"C:\\Users\\xyh\\Desktop\\考研\\数学\\数学三真题资料\\线性代数满分手册项目\\mobile\\index.html"
lines = io.open(f, encoding='utf-8').read().split(u'\n')

# sanity checks (1-based lines from earlier read)
assert u'向量组 \\(\\alpha_1' in lines[178], lines[178][:80]
assert u'线性无关，就是齐次方程组只有零解' in lines[192], lines[192][:80]
assert u'\\(m\\) 是向量的个数' in lines[193], lines[193][:80]
assert u'若有 \\(n-r(A)\\) 个自由变量，就分别让一个自由变量取 1' in lines[215], lines[215][:80]
assert u'基础解系</strong>' in lines[223], lines[223][:80]

new6 = [
u'<p>把 \\(m\\) 个向量 \\(\\alpha_1,\\ldots,\\alpha_m\\) 排成一队，就叫<strong>向量组</strong>。先弄清"相关"在说什么：如果组里有"重复贡献"——某个向量能被其余向量拼出来，或者存在一组不全为零的数让它们加起来正好抵消成零——就说它们<strong>线性相关</strong>。最简单的画面是两个共线向量：短的那个就是长的拉伸出来的，它没带来新方向，这就叫相关。反过来，<strong>线性无关</strong>就是没有这种冗余：除了一种方式外，怎么组合都拼不出零向量，每个向量都带着别人给不了的方向。</p>',
u'<p>形式上，向量组 \\(\\alpha_1,\\ldots,\\alpha_m\\) 线性相关，就是说：存在一组不全为零的数 \\(c_1,\\ldots,c_m\\)，让</p>',
u'<div class="display-math">\\[',
u'c_1\\alpha_1+\\cdots+c_m\\alpha_m=0.',
u'\\]</div>',
u'<p>这组数 \\(c\\) 就是"抵消配方"：哪一项系数非零，哪个向量就在被抵消。相关还有一个等价说法——组里某个向量能被其余向量线性表示出来（§2 讲过线性表示），它是多余的。</p>',
u'<p>为什么这个判据可以写成解方程组？把向量组按列组成矩阵</p>',
u'<div class="display-math">\\[',
u'A=(\\alpha_1,\\ldots,\\alpha_m),',
u'\\]</div>',
u'<p>注意 \\(A\\) 的第 \\(j\\) 列就是 \\(\\alpha_j\\)。把系数也排成一列 \\(c=(c_1,\\ldots,c_m)^T\\)，按列视角，左边正是 \\(A\\) 乘 \\(c\\)：</p>',
u'<div class="display-math">\\[',
u'Ac=c_1\\alpha_1+\\cdots+c_m\\alpha_m=0.',
u'\\]</div>',
u'<p>所以"存在不全为零的 \\(c\\) 让组合为零" ⟺ "\\(Ac=0\\) 有非零解"——判据只是换了个记号写。</p>',
u'<p>因此：</p>',
u'<div class="display-math">\\[',
u'\\begin{aligned}\\alpha_1,\\ldots,\\alpha_m\\text{ 线性相关}&\\Longleftrightarrow Ac=0\\text{ 有非零解}\\\\&\\Longleftrightarrow r(A)&lt;m.\\end{aligned}',
u'\\]</div>',
u'<p>最后一步等价的理由：\\(r(A)\\) 数的是这 \\(m\\) 列里最多能挑出多少个独立的；实际却不足 \\(m\\) 个，说明有列能被其余表示——这正是相关。</p>',
u'<p>线性无关就是上面每一句的反面，没有任何非零 \\(c\\) 能把他们拼成零：</p>',
u'<div class="display-math">\\[\\begin{aligned}\\alpha_1,\\ldots,\\alpha_m\\text{ 线性无关}&\\Longleftrightarrow Ac=0\\text{ 只有零解}\\\\&\\Longleftrightarrow r(A)=m.\\end{aligned}\\]</div>',
u'<p>\\(m\\) 是向量的个数，不是维数——这是最容易比错的地方。</p>',
]
# fix typo 他->它
new6[-3] = new6[-3].replace(u'他们', u'它们')

new8 = [
u'<p>把齐次方程组 \\(Ax=0\\) 化为行最简形。</p>',
u'<p>若有 \\(n-r(A)\\) 个自由变量，为什么可以让一个自由变量取 1、其余取 0？因为每个自由变量代表一个独立的"可调方向"：单独让它取 1、其余取 0，解出的向量就是"只动这一个自由度"的代表。逐个做下去，得到 \\(n-r(A)\\) 个解</p>',
u'<div class="display-math">\\[',
u'\\eta_1,\\eta_2,\\ldots,\\eta_{n-r}.',
u'\\]</div>',
u'<p>它们为什么线性无关？看自由变量的位置：\\(\\eta_i\\) 在自己的自由变量上取 1，其余自由变量位置全是 0。若 \\(\\sum_i k_i\\eta_i=0\\)，逐个自由变量位置读下来，每个 \\(k_i\\) 都被逼成 0。</p>',
u'<p>为什么任何齐次解都能写成它们的组合？任取一个齐次解，它每个自由变量都有确定的值；把这些值依次当作 \\(k_1,\\ldots,k_{n-r}\\)，主元部分被自由变量唯一决定——所以这个解必然等于对应的组合：</p>',
u'<div class="display-math">\\[',
u'x=k_1\\eta_1+\\cdots+k_{n-r}\\eta_{n-r}.',
u'\\]</div>',
u'<p>这组向量就叫<strong>基础解系</strong>——它是零空间的一组基。基就是能用线性组合表出空间里所有向量的那组向量：上面每个 \\(\\eta_i\\) 对应一个自由变量，系数 \\(k_i\\) 正是那个自由变量取的值。</p>',
]

# splice §8 first (later lines), then §6
lines[214:224] = new8
lines[178:194] = new6

io.open(f, 'w', encoding='utf-8').write(u'\n'.join(lines))
print("done")
