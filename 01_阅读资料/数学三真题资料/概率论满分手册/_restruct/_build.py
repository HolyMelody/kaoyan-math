# -*- coding: utf-8 -*-
import io,re

def rd(f): return io.open(f,encoding='utf-8').read()
def wr(f,s): io.open(f,'w',encoding='utf-8').write(s)

# ---------- helpers ----------
def strip_section(tag):
    # remove outer <section ...> and trailing </section>
    s=tag
    s=re.sub(r'^<section[^>]*>','',s)
    s=re.sub(r'</section>\s*$','',s)
    return s

def renum(text):
    # placeholder renumber of 主题X references, old->new
    # old: 一=events->五, 二=rv->一, 三=joint->一, 四=moment->二, 五=limit->三, 六=stats->四
    # to keep Part distinction for rv/joint refs use 主题一（一维）/主题一（多维）only where needed;
    # generic refs just become 主题一
    m={u'主题一':u'§A',u'主题二':u'§B',u'主题三':u'§C',u'主题四':u'§D',u'主题五':u'§E',u'主题六':u'§F'}
    for k,v in m.items(): text=text.replace(k,v)
    rev={u'§A':u'主题五',u'§B':u'主题一',u'§C':u'主题一',u'§D':u'主题二',u'§E':u'主题三',u'§F':u'主题四'}
    for k,v in rev.items(): text=text.replace(k,v)
    return text

# ---------- load ----------
guide=rd('guide.html'); rv=rd('rv.html'); joint=rd('joint.html')
events=rd('events.html'); moment=rd('moment.html'); limit=rd('limit.html'); stats=rd('stats.html')

# ---------- DIST: merge rv + joint ----------
rv_body=strip_section(rv)
joint_body=strip_section(joint)
# remove h1 lines from bodies
rv_body=re.sub(r'<h1>.*?</h1>\s*','',rv_body,count=1,flags=re.S)
joint_body=re.sub(r'<h1>.*?</h1>\s*','',joint_body,count=1,flags=re.S)

# fix refs inside bodies
def fix_body(t):
    t=renum(t)
    # anchor links to old section ids
    t=t.replace('href="#events"','href="#calc"').replace('href="#rv"','href="#dist"').replace('href="#joint"','href="#dist"')
    t=t.replace('../desktop/events.html','../desktop/calc.html').replace('../desktop/rv.html','../desktop/dist.html').replace('../desktop/joint.html','../desktop/dist.html')
    return t

rv_body=fix_body(rv_body); joint_body=fix_body(joint_body)

# refine specific refs that lost precision: "主题一" refs that meant rv or joint
# rv body had "留到主题四" -> now 主题二 (correct, moment)
# joint body had "主题四：数字特征" -> 主题二 (correct); "留待主题四细辨" -> 主题二 (correct)
# moment body: "主题一已辨析" -> 主题五 (correct: events->calc is 主题五) 
# but wait: moment's "主题一已辨析" referred to EVENTS independence辨析 -> now 主题五. Good.

dist_intro = u'''<section class="book-section" id="dist"><h1><a class="heading-anchor" id="dist-s1"></a>主题一：随机变量与分布</h1>
<blockquote>配套操作：<a href="../desktop/labs.html#dist">分布密度对比</a>｜<a href="../desktop/labs.html#joint">联合分布散点</a></blockquote>
<h2><a class="heading-anchor" id="dist-s2"></a>这一主题要解决什么问题</h2>
<p>概率论的全部大厦都建在一个朴素问题上：一个事件发生的可能性有多大？导读的语言层已经给了答案的骨架——现在把它装进数值里。现实中的观测几乎总是数值：骰子的点数、顾客的到店时间、零件的使用寿命、考试的总分。事件说"点数大于 4"，随机变量直接说"点数是 5"。把样本点映射成实数之后，概率问题就从"某个事件的概率"统一变成"随机变量落在哪个区间"的问题。</p>
<p>更关键的是：<strong>一个随机变量的全部概率规律，可以浓缩到一个函数里</strong>——分布函数 \(F(x)\)。无论离散还是连续，先求出 \(F(x)\)，再谈分布律或密度，思路就顺了。</p>
<p>身高和体重、两台机器的寿命、数学和英语两门成绩——随机结果几乎从不单独出现，而是成对、成组地一起被观测。一个变量的分布只回答"它自己取什么值"，回答不了"两个变量一起取什么值"。两个边缘分布只给出"各自的范围"，<strong>联合分布才给出"搭配关系"</strong>——这是 Part B 的全部理由。</p>
<p>本主题分两部分推进，先一维后多维：</p>
<div class="display-math">\[
\begin{gathered}\textbf{Part A · 一维：}\\text{随机变量 }X\rightarrow\text{分布函数 }F(x)=P(X\le x)\\rightarrow\text{离散看分布律 }p_k\text{，连续看密度 }f(x)\\rightarrow\text{六大常见分布}\rightarrow\text{函数的分布}\[4pt]\textbf{Part B · 多维：}\\text{联合分布 }F(x,y)\rightarrow\text{边缘分布}\rightarrow\text{条件分布}\\rightarrow\text{独立性}\rightarrow\text{二维均匀/正态}\rightarrow\text{函数分布}\end{gathered}
\]</div>
<h2><a class="heading-anchor" id="dist-s3"></a>Part A · 一维随机变量：分布函数是主角</h2>
'''

part_b = u'''<h2><a class="heading-anchor" id="dist-sB"></a>Part B · 多维随机变量：联合才给出"搭配关系"</h2>
<p>从这里开始，变量成对出现。联合分布决定边缘分布，边缘加独立才能还原联合——先记住这个不对称方向，后面所有二维题都靠它。</p>
'''

dist = dist_intro + rv_body + part_b + joint_body + u'</section>\n'
wr('dist.html',dist)

# ---------- CALC: events retitled ----------
ev_body=strip_section(events)
ev_body=re.sub(r'<h1>.*?</h1>\s*','',ev_body,count=1,flags=re.S)
ev_body=fix_body(ev_body)
# self-refs "本主题" fine; "主题一" refs inside events body -> renum already maps 主题一->主题五 BUT self-references should stay meaningful.
# Check: events body "主题一已辨析"? scan later.

calc_intro = u'''<section class="book-section" id="calc"><h1><a class="heading-anchor" id="calc-s1"></a>主题五：概率计算专题</h1>
<blockquote>配套操作：<a href="../desktop/labs.html#cond">条件概率更新</a>｜<a href="../desktop/labs.html#bayes">贝叶斯后验演示</a>｜<a href="../desktop/labs.html#count">古典概型计数</a>｜<a href="../desktop/labs.html#inclusion">容斥文氏图</a>｜<a href="../desktop/labs.html#geom">几何概型蒙特卡洛</a></blockquote>
<h2><a class="heading-anchor" id="calc-s2"></a>为什么把它放在最后</h2>
<p>前面四个主题（分布→特征→极限→统计）已经构成概率论的主干系统。这个主题是一袋相对独立的<strong>计算技巧</strong>：古典概型数格子、几何概型算面积、条件概率缩圈、全概率分层、贝叶斯更新、独立性判定。它们不在主干依赖链上——分布、期望、估计都不需要先学古典概型才能开始。</p>
<p>所以它被放在最后：<strong>系统成型之后再回来拿工具箱</strong>。而且学到这里会有一个回收时刻——你会发现二项分布、泊松分布这些"分布章的人物卡"，骨子里就是伯努利试验概型的加权和；独立性在事件层和随机变量层是同一条公理的两种写法。</p>
<p>导读的语言层已经给了最小弹药（样本空间、概率公理、条件概率、独立性各一句话）。本主题把它们展开成完整可做题的版本：</p>
<div class="display-math">\[
\begin{gathered}\text{样本空间 }\Omega\rightarrow\text{事件 }A,B,C\rightarrow\text{概率公理化}\\rightarrow\text{条件概率 }P(A\mid B)\rightarrow\text{全概率/贝叶斯}\\rightarrow\text{古典/几何概型}\rightarrow\text{独立性}\end{gathered}
\]</div>
<h2><a class="heading-anchor" id="calc-s3"></a>这一主题要解决什么问题</h2>
'''

calc = calc_intro + ev_body + u'</section>\n'
wr('calc.html',calc)

# ---------- moment/limit/stats retitle + fix ----------
for sid,newtitle in [('moment',u'主题二：数字特征'),('limit',u'主题三：大数定律与中心极限定理'),('stats',u'主题四：数理统计')]:
    body=strip_section(rd(sid+'.html'))
    body=re.sub(r'<h1>.*?</h1>',u'<h1><a class="heading-anchor" id="%s-s1"></a>%s</h1>'%(sid,newtitle),body,count=1,flags=re.S)
    body=fix_body(body)
    body=body.rstrip()+u'</section>\n'
    wr(sid+'.html',body)

# ---------- guide already done; renumber its leftover 主题X refs? guide rewritten already ----------

# ---------- assemble ----------
head=rd('_head.html'); tail=rd('_tail.html')
order=['guide','dist','moment','limit','stats','calc']
out=head+''.join(rd(s+'.html') for s in order)+tail
wr('../mobile/index.html',out)
print('assembled',len(out))
