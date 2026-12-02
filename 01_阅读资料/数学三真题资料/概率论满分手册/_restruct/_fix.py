# -*- coding: utf-8 -*-
import io,re
def rd(f): return io.open(f,encoding='utf-8').read()
def wr(f,s): io.open(f,'w',encoding='utf-8').write(s)

# 1) fix h1 titles corrupted by renum
fixes={
 'moment.html':(u'主题一：数字特征',u'主题二：数字特征'),
 'limit.html':(u'主题一：大数定律与中心极限定理',u'主题三：大数定律与中心极限定理'),
 'stats.html':(u'主题二：数理统计',u'主题四：数理统计'),
}
for f,(a,b) in fixes.items():
    t=rd(f)
    assert a in t,(f,a)
    t=t.replace(a,b,1)
    wr(f,t)
    print('fixed h1',f)

# 2) stats 小结 title 六个主题->五个主题, 前五个主题->前面四个主题
t=rd('stats.html')
t=t.replace(u'前五个主题都在做同一件事',u'前面四个主题都在做同一件事')
t=t.replace(u'六个主题的全书收束',u'五个主题的全书收束')
wr('stats.html',t); print('stats text fixed')

# 3) dist: retitle duplicate 要解决什么问题 h2s
t=rd('dist.html')
# rv's one (first occurrence after Part A header)
t=t.replace(u'<h2><a class="heading-anchor" id="rv-s2"></a>这一主题要解决什么问题</h2>',
            u'<h2><a class="heading-anchor" id="rv-s2"></a>Part A 的切入问题：为什么要数值化</h2>',1)
t=t.replace(u'<h2><a class="heading-anchor" id="joint-s2"></a>这一主题要解决什么问题</h2>',
            u'<h2><a class="heading-anchor" id="joint-s2"></a>Part B 的切入问题：为什么边缘分布不够</h2>',1)
wr('dist.html',t); print('dist dup titles fixed')

# 4) calc: remove my redundant calc-s3 h2 + chain (events has own)
t=rd('calc.html')
i=t.find(u'id="calc-s3"')
j=t.find(u'</div>',i)
# remove from the h2 start to end of display-math div
start=t.rfind(u'<h2',0,i)
end=t.find(u'</div>',j)+6
removed=t[start:end]
assert u'要解决什么问题' in removed and u'display-math' in removed
t=t[:start]+t[end:]
wr('calc.html',t); print('calc dup removed',len(removed))
