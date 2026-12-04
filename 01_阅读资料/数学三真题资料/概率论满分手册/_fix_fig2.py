# -*- coding: utf-8 -*-
import io, re

BASE = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
FILES = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

OLD_SVG = None  # located by aria-label

NEW_SVG = '''<svg viewBox="0 0 700 300" font-family="system-ui,'Microsoft YaHei','PingFang SC',sans-serif" role="img" aria-label="单位正方形上X+Y分布函数的面积计算：z小于等于1与大于1两种情形">
<defs><marker id="mA1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#5b6d7e"/></marker></defs>
<text x="170" y="22" text-anchor="middle" font-size="13" fill="#103452">z ≤ 1：斜线切出左下小三角形</text>
<text x="470" y="22" text-anchor="middle" font-size="13" fill="#103452">z &gt; 1：被切掉的是右上小三角形</text>
<line x1="55" y1="225" x2="215" y2="225" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mA1)"/>
<line x1="60" y1="230" x2="60" y2="72" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mA1)"/>
<rect x="60" y="75" width="150" height="150" fill="#fff" stroke="#8a9aa8" stroke-width="1.6"/>
<polygon points="60,225 135,225 60,150" fill="#f6d9b8" fill-opacity="0.85" stroke="#b45309" stroke-width="1.5"/>
<line x1="135" y1="225" x2="60" y2="150" stroke="#92400e" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="90" y="208" font-size="12" fill="#92400e" font-weight="bold">z²/2</text>
<text x="118" y="188" font-size="11" fill="#92400e" transform="rotate(45 118 188)">x+y=z</text>
<text x="135" y="272" text-anchor="middle" font-size="12" fill="#5b6d7e">F_Z(z)=z²/2（D 面积=1）</text>
<text x="60" y="64" font-size="11" fill="#5b6d7e">y</text><text x="218" y="240" font-size="11" fill="#5b6d7e">x</text>
<text x="60" y="242" font-size="10" fill="#8a9aa8">0</text><text x="205" y="242" font-size="10" fill="#8a9aa8">1</text>
<line x1="355" y1="225" x2="515" y2="225" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mA1)"/>
<line x1="360" y1="230" x2="360" y2="72" stroke="#5b6d7e" stroke-width="1.4" marker-end="url(#mA1)"/>
<rect x="360" y="75" width="150" height="150" fill="#dbe9f2" fill-opacity="0.7" stroke="#8a9aa8" stroke-width="1.6"/>
<polygon points="435,75 510,75 510,150" fill="#fff" stroke="#b45309" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="435" y1="75" x2="510" y2="150" stroke="#92400e" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="470" y="64" font-size="11" fill="#92400e">x+y=z</text>
<text x="440" y="255" text-anchor="middle" font-size="11" fill="#92400e">虚线小三角形=被减去部分：面积 (2−z)²/2</text>
<text x="462" y="272" text-anchor="middle" font-size="12" fill="#5b6d7e">F_Z(z)=1−(2−z)²/2（取补）</text>
<text x="360" y="64" font-size="11" fill="#5b6d7e">y</text><text x="518" y="240" font-size="11" fill="#5b6d7e">x</text>
</svg>'''

ARIAL = 'aria-label="单位正方形上X+Y分布函数的面积计算'

for f in FILES:
    p = BASE + '\\' + f
    s = io.open(p, encoding='utf-8').read()
    a = s.find(ARIAL)
    if a < 0:
        print('MISS', f); continue
    svg_start = s.rfind('<svg', 0, a)
    svg_end = s.find('</svg>', a) + len('</svg>')
    s2 = s[:svg_start] + NEW_SVG + s[svg_end:]
    io.open(p, 'w', encoding='utf-8').write(s2)
    print('OK', f, len(s), '->', len(s2))
