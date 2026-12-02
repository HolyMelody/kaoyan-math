# -*- coding: utf-8 -*-
# 生成三张 SVG：quad-sanli2（等高线三连）、space-lin-sanli（向量组三连）、space-zero-sanli（零空间三连）
from __future__ import unicode_literals
import io, os, math
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
OUT = os.path.join(BASE, 'assets', 'svg')

INK = '#33475c'; TEAL = '#0b7d78'; BLUE = '#2f5f9e'; RUST = '#b3543f'; PURPLE = '#7a4a9e'; GRAY = '#9aa5b1'

def arrow(x1, y1, x2, y2, color, w=2.2, dash=''):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" marker-end="url(#ah)"%s/>'
            % (x1, y1, x2, y2, color, w, d))

def txt(x, y, s, size=12, color=INK, anchor='middle', weight=''):
    w = ' font-weight="%s"' % weight if weight else ''
    return '<text x="%.1f" y="%.1f" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>' % (x, y, size, color, anchor, w, s)

def axes(cx, cy, hx, hy, color=GRAY):
    return (arrow(cx-hx, cy, cx+hx, cy, color, 1.2) + arrow(cx, cy+hy, cx, cy-hy, color, 1.2))

def panel_frame(x0, title):
    return txt(x0+150, 24, title, 13, INK, 'middle', 'bold')

# ---------- quad-sanli2.svg ----------
# 三联：正定(椭圆) / 不定(双曲线) / 半正定(退化直线)
W, H = 920, 320
defs = ('<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
        '<path d="M0,0 L7,3 L0,6 Z" fill="%s"/></marker></defs>' % INK)
parts = [defs]
# Panel A: circles x1^2+x2^2=c  (center global 160,170)
parts.append(panel_frame(10, '正定：等高线是椭圆（封闭）'))
cx, cy = 160, 175
parts.append(axes(cx, cy, 105, 105))
for r, op in [(32, .9), (60, .65), (88, .4)]:
    parts.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="%s" stroke-width="2" opacity="%.2f"/>' % (cx, cy, r, r*0.82, TEAL, op))
parts.append(txt(cx, cy-100, 'f = x\u2081\u00b2+x\u2082\u00b2 \u2265 0', 11, TEAL))
# Panel B: hyperbola x1*x2=c
parts.append(panel_frame(320, '不定：等高线是双曲线（两支）'))
cx2, cy2 = 470, 175
parts.append(axes(cx2, cy2, 110, 110))
# y = c/x in data coords: map data [-5,5] -> px [-100,100], scale 20px/unit
def hyp_path(c, col):
    pts = []
    for i in range(1, 200):
        x = -5 + 10*i/200.0
        if abs(x) < 0.12: continue
        y = c/x
        if abs(y) > 5.2: continue
        px = cx2 + x*20; py = cy2 - y*20
        pts.append('%.1f,%.1f' % (px, py))
    # split into branches by sign of x
    branches = [[], []]
    for i in range(1, 400):
        x = -5 + 10*i/400.0
        if abs(x) < 0.12: continue
        y = c/x
        if abs(y) > 5.2: continue
        px = cx2 + x*20; py = cy2 - y*20
        branches[0 if x < 0 else 1].append('%.1f,%.1f' % (px, py))
    out = ''
    for b in branches:
        if len(b) > 2:
            out += '<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>' % (' '.join(b), col)
    return out
parts.append(hyp_path(1.0, TEAL))
parts.append(hyp_path(-1.0, RUST))
parts.append(txt(cx2-78, cy2-92, 'c=1', 11, TEAL, 'start'))
parts.append(txt(cx2+78, cy2+92, 'c=-1', 11, RUST, 'end'))
parts.append(txt(cx2, cy2+100, 'f = x\u2081x\u2082（沿 y=x 正、沿 y=-x 负）', 11, INK))
# Panel C: (x1+x2)^2=c -> x1+x2=const parallel lines
parts.append(panel_frame(640, '半正定：退化成平行直线'))
cx3, cy3 = 780, 175
parts.append(axes(cx3, cy3, 105, 105))
# lines x+y = k  -> in px: data x,y in [-5,5], px=cx+x*20, py=cy-y*20; y=k-x
def line(k, col, w=2.2, dash=''):
    pts = []
    for xv in range(-50, 51, 2):
        x = xv/10.0; y = k - x
        if abs(y) > 5.5: continue
        pts.append('%.1f,%.1f' % (cx3 + x*20, cy3 - y*20))
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%.1f"%s/>' % (' '.join(pts), col, w, d)
parts.append(line(2.0, TEAL)); parts.append(line(-2.0, TEAL)); parts.append(line(0.0, RUST, 3.0))
parts.append(txt(cx3-88, cy3+18, 'x\u2081+x\u2082=0（f=0 的方向）', 10.5, RUST, 'start'))
parts.append(txt(cx3, cy3+100, 'f = (x\u2081+x\u2082)\u00b2 \u2265 0，有一整个方向取 0', 11, INK))
svg1 = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:100%%;max-width:920px">%s</svg>' % (W, H, ''.join(parts))
io.open(os.path.join(OUT, 'quad-sanli2.svg'), 'w', encoding='utf-8').write(svg1)

# ---------- space-lin-sanli.svg ----------
W2, H2 = 920, 300
defs2 = defs
parts = [defs2]
# panel helper: map data [-1.2,3.6] -> px [20,280] within panel at offset ox
def mp(ox, vx, vy):
    return (ox + 30 + (vx+1.2)/4.8*250, 260 - (vy+1.2)/4.8*230)
# Panel1 例1
parts.append(panel_frame(0, '例1 能拼出：b=2\u03b11+\u03b12'))
ox = 0
parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (ox+30, 145, ox+280, 145, GRAY))
parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (ox+155, 260, ox+155, 30, GRAY))
a1 = mp(ox,1,1); a2 = mp(ox,1,-1); b = mp(ox,3,1); t1 = mp(ox,2,2)
parts.append(arrow(a1[0],a1[1],t1[0],t1[1],TEAL,1.6,'4 3'))
parts.append(txt(t1[0]+8,t1[1]-6,'2\u03b11',10,TEAL,'start'))
parts.append(arrow(a2[0],a2[1],b[0],b[1],BLUE,1.6,'4 3'))
parts.append(txt(b[0]-6,b[1]-8,'\u03b12',10,BLUE,'end'))
parts.append(arrow(ox+155,145,b[0],b[1],RUST,2.6))
parts.append(txt(b[0]-4,b[1]+16,'b=(3,1)',11,RUST,'end','bold'))
# Panel2 例2
ox = 310
parts.append(panel_frame(ox, '例2 拼不出：两列共线，够不到 b'))
parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (ox+30,145,ox+280,145,GRAY))
parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (ox+155,260,ox+155,30,GRAY))
# line y=x through data(0,0)->(3,3): px map
def l2(ox,v): return mp(ox,v,v)
p1=l2(ox,0.2); p2=l2(ox,3.3)
parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3" opacity=".5"/>'%(p1[0],p1[1],p2[0],p2[1],GRAY))
a1=mp(ox,1,1); a2=mp(ox,2,2); bb=mp(ox,1,0)
parts.append(arrow(ox+155,145,a1[0],a1[1],TEAL,2.2)); parts.append(txt(a1[0]-8,a1[1]+14,'\u03b11',10,TEAL,'end'))
parts.append(arrow(ox+155,145,a2[0],a2[1],BLUE,2.2)); parts.append(txt(a2[0]+8,a2[1]-8,'\u03b12=2\u03b11',10,BLUE,'start'))
parts.append(arrow(ox+155,145,bb[0],bb[1],RUST,2.6)); parts.append(txt(bb[0]-4,bb[1]+16,'b=(1,0)',11,RUST,'end','bold'))
parts.append(txt(ox+155,30,'只能拼出斜率=1 的直线',10.5,RUST))
# Panel3 例3
ox = 620
parts.append(panel_frame(ox, '例3 拼出很多种：系数不唯一'))
parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (ox+30,145,ox+280,145,GRAY))
parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (ox+155,260,ox+155,30,GRAY))
e1=mp(ox,1,0); e2=mp(ox,0,1); a3=mp(ox,1,1); bb=mp(ox,2,3)
for p,c,l in [(e1,TEAL,'e\u2081'),(e2,BLUE,'e\u2082'),(a3,PURPLE,'\u03b13=(1,1)')]:
    parts.append(arrow(ox+155,145,p[0],p[1],c,2.0))
    parts.append(txt(p[0]+(8 if p[0]>ox+155 else -8),p[1]-6,l,10,c,'start' if p[0]>ox+155 else 'end'))
parts.append(arrow(ox+155,145,bb[0],bb[1],RUST,2.6))
parts.append(txt(bb[0]-4,bb[1]+16,'b=(2,3)',11,RUST,'end','bold'))
parts.append(txt(ox+155,30,'c\u2083=t 任意 \u2192 无穷多种表示',10.5,PURPLE))
svg2 = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:100%%;max-width:920px">%s</svg>' % (W2, H2, ''.join(parts))
io.open(os.path.join(OUT, 'space-lin-sanli.svg'), 'w', encoding='utf-8').write(svg2)

# ---------- space-zero-sanli.svg ----------
W3, H3 = 920, 300
parts = [defs]
def zp(ox, title, draw_fn):
    parts.append(panel_frame(ox, title))
    parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (ox+30,145,ox+280,145,GRAY))
    parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (ox+155,260,ox+155,30,GRAY))
    draw_fn(ox)
zp(0, '例1 N(A)={0}：只有原点', lambda ox: (parts.append('<circle cx="%d" cy="145" r="7" fill="%s"/>' % (ox+155, RUST)), parts.append(txt(ox+155,180,'没有能"白加"的方向',10.5,INK))))
zp(310, '例2 N(A)=一条直线', lambda ox: (parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (mp(ox,0,0)[0],mp(ox,0,0)[1],mp(ox,3.4,3.4)[0],mp(ox,3.4,3.4)[1],TEAL)), parts.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (mp(ox,-3.4,-3.4)[0],mp(ox,-3.4,-3.4)[1],mp(ox,0,0)[0],mp(ox,0,0)[1],TEAL)), parts.append(txt(ox+155,30,'x\u2081=x\u2082 方向可任意滑动',10.5,TEAL))))
def plane(ox):
    # 画整个平面浅色 + 标注 yz 平面（三维示意）
    parts.append('<rect x="%d" y="30" width="250" height="230" fill="%s" opacity="0.15"/>' % (ox+30, BLUE))
    parts.append(txt(ox+155,52,'x\u2081=0 的 yz 平面（三维）',11,BLUE,'middle','bold'))
    parts.append(txt(ox+155,250,'两个自由方向 \u2192 两个参数',10.5,INK))
zp(620, '例3 N(A)=一个平面', plane)
svg3 = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:100%%;max-width:920px">%s</svg>' % (W3, H3, ''.join(parts))
io.open(os.path.join(OUT, 'space-zero-sanli.svg'), 'w', encoding='utf-8').write(svg3)

print('SVGs written')
for f in ['quad-sanli2.svg','space-lin-sanli.svg','space-zero-sanli.svg']:
    print(f, os.path.getsize(os.path.join(OUT,f)))
