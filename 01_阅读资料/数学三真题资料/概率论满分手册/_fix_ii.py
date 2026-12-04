# -*- coding: utf-8 -*-
import io
BASE = r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册'
FILES = [BASE + '/mobile/index.html', BASE + '/概率论满分手册-手机版.html',
         BASE + '/概率论满分手册-V2.html', BASE + '/概率论满分手册-印刷版.html']

FIG = '''<figure class="figure"><svg viewBox="0 0 430 350" font-family="system-ui,'Microsoft YaHei','PingFang SC',sans-serif" role="img" aria-label="区域D中y小于x且x小于t的阴影部分">
<line x1="50" y1="310" x2="365" y2="310" stroke="#5b6d7e" stroke-width="1.5"/>
<line x1="70" y1="335" x2="70" y2="25" stroke="#5b6d7e" stroke-width="1.5"/>
<text x="368" y="314" font-size="13" fill="#33475c">x</text>
<text x="62" y="30" font-size="13" fill="#33475c">y</text>
<path d="M70,310 L96,228 L122,194 L148,168 L174,146 L200,126 L226,109 L252,92 L278,78 L304,63 L330,50" fill="none" stroke="#4a6fa5" stroke-width="2"/>
<path d="M70,310 L96,307 L122,300 L148,287 L174,268 L200,245 L226,216 L252,183 L278,144 L304,97 L330,50" fill="none" stroke="#0b7d78" stroke-width="2"/>
<line x1="70" y1="310" x2="330" y2="50" stroke="#92400e" stroke-width="1.6" stroke-dasharray="6 4"/>
<path d="M70,310 L96,307 L122,300 L148,287 L174,268 L200,245 L200,180 L70,310 Z" fill="#f6d9b8" fill-opacity="0.85"/>
<line x1="200" y1="310" x2="200" y2="180" stroke="#7a4a12" stroke-width="1" stroke-dasharray="3 3"/>
<text x="196" y="326" font-size="12" fill="#7a4a12" text-anchor="middle">t</text>
<text x="120" y="225" font-size="13" fill="#7a4a12" font-weight="bold">要算的区域</text>
<text x="300" y="72" font-size="12" fill="#4a6fa5">y=√x</text>
<text x="238" y="238" font-size="12" fill="#0b7d78">y=x²</text>
<text x="288" y="140" font-size="12" fill="#92400e">y=x</text>
<text x="80" y="322" font-size="11" fill="#5b6d7e">0</text>
<text x="322" y="322" font-size="11" fill="#5b6d7e">1</text>
<text x="52" y="48" font-size="11" fill="#5b6d7e">1</text>
</svg><figcaption>事件 \(\\{U\\le0,\\;X\\le t\\}\\) 对应的就是橙色这块：在 \(D\) 里、直线 \(y=x\) 下方、且 \(x\) 不超过 \(t\) 的部分。蓝色上边界是 \(y=\\sqrt{x}\)，绿色下边界是 \(y=x^2\)，橙色虚线是 \(y=x\)。</figcaption></figure>'''

OLD = '''（Ⅱ）当 \\(0\\lt t\\lt 1\\) 时，\\(\\{U\\le 0,X\\le t\\}=\\{X\\gt Y,\\ X\\le t\\}\\) 对应区域 \\(0\\lt x\\lt t,\\ x^2\\lt y\\lt x\\)，于是</p>
<div class="display-math">\\[P\\{U\\le 0,X\\le t\\}=\\int_0^t dx\\int_{x^2}^{x}3\\,dy=\\int_0^t 3(x-x^2)\\,dx=\\frac{3}{2}t^2-t^3.\\]</div>
<p>边缘概率：\\(P\\{U\\le 0\\}=P\\{X\\gt Y\\}\\) 是区域 \\(D\\) 中 \\(y\\lt x\\) 的部分，由对称性/直接积分得 \\(1/2\\)；</p>
<div class="display-math">\\[P\\{X\\le t\\}=\\int_0^t dx\\int_{x^2}^{\\sqrt{x}}3\\,dy=2t^{3/2}-t^3.\\]</div>
<p>检验乘积：\\(P\\{U\\le 0\\}P\\{X\\le t\\}=\\frac12\\bigl(2t^{3/2}-t^3\\bigr)=t^{3/2}-\\frac12t^3\\)，与上面 \\(\\frac32t^2-t^3\\) 在 \\(0\\lt t\\lt 1\\) 内不相等（如 \\(t\\to 0^+\\) 两者阶不同），故 <b>\\(U\\) 与 \\(X\\) 不独立</b>。</p>
<p>关键：不独立的证明只需找到一个 \\(t\\) 使等式失败，不必验证所有点。</p>'''

NEW = '''<b>（Ⅱ）分三步走。</b></p>
<p><b>第 1 步：选一个事件当"检验器"。</b>独立要求对一切事件都成立，证不独立只需找一个 \\(t\\) 让乘积公式破掉。\\(U\\le0\\) 和 \\(U=1\\) 地位对称——一个管 \\(y\\lt x\\)、一个管 \\(y\\gt x\\)，两块区域关于直线 \\(y=x\\) 对称，选哪个都行；这里取 \\(U\\le0\\)，因为它把上边界压得更低、积分区间更好写。</p>
<p><b>第 2 步：把条件逐条翻译成 \\(x\\)、\\(y\\) 的范围。</b>\\(U\\le0\\iff U=0\\iff X&gt;Y\\iff y\\lt x\\)；\\(X\\le t\\iff x\\lt t\\)。再和 \\(D\\) 自带的范围 \\(0\\lt x\\lt1,\\ x^2\\lt y\\lt\\sqrt{x}\\) 取交集：</p>
<ul>
<li>\\(x\\)：要 \\(0\\lt x\\lt1\\) 又要 \\(x\\lt t\\)，合起来 \\(0\\lt x\\lt t\\)；</li>
<li>\\(y\\)：下限仍是 \\(y=x^2\\)；上限要同时满足 \\(y\\lt\\sqrt{x}\\) 和 \\(y\\lt x\\)，由 \\(x\\lt\\sqrt{x}\\) 知被压到 \\(y\\lt x\\)。</li>
</ul>
<p>所以这个事件对应的就是 \\(D\\) 里"直线 \\(y=x\\) 下方、且 \\(x\\) 不超过 \\(t\\)"的那一块：</p>
''' + FIG + '''
<p><b>第 3 步：写积分、做对比。</b>密度是常数 3，先固定 \\(x\\)、让 \\(y\\) 从 \\(x^2\\) 跑到 \\(x\\)：</p>
<div class="display-math">\\[P\\{U\\le 0,X\\le t\\}=\\int_0^t dx\\int_{x^2}^{x}3\\,dy=\\int_0^t 3(x-x^2)\\,dx=\\frac{3}{2}t^2-t^3.\\]</div>
<p>另一边：\\(P\\{U\\le 0\\}=P\\{X&gt;Y\\}\\) 是 \\(D\\) 中 \\(y\\lt x\\) 的部分，由对称性得 \\(1/2\\)；而算 \\(P\\{X\\le t\\}\\) 时没有 \\(U\\le0\\) 这个条件，\\(y\\) 的上限仍是 \\(\\sqrt{x}\\)：</p>
<div class="display-math">\\[P\\{X\\le t\\}=\\int_0^t dx\\int_{x^2}^{\\sqrt{x}}3\\,dy=2t^{3/2}-t^3.\\]</div>
<p>两边一比就破功：乘积 \\(=\\frac12\\bigl(2t^{3/2}-t^3\\bigr)=t^{3/2}-\\frac12t^3\\)，与 \\(\\frac32t^2-t^3\\) 在 \\(0\\lt t\\lt 1\\) 内不相等（如 \\(t\\to 0^+\\) 两者阶不同），故 <b>\\(U\\) 与 \\(X\\) 不独立</b>。关键：证不独立只需找到一个 \\(t\\) 使等式失败，不必验证所有点。</p>'''

for f in FILES:
    s = io.open(f, encoding='utf-8').read()
    if OLD not in s:
        print('MISS', f[-16:]); continue
    s = s.replace(OLD, NEW, 1)
    io.open(f, 'w', encoding='utf-8').write(s)
    print('OK', f[-16:], 'figs', s.count('<figure'))
