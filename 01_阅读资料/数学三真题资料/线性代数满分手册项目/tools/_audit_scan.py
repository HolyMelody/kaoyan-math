# -*- coding: utf-8 -*-
import re, os, statistics

P = r"E:\考研\数学\01_阅读资料\数学三真题资料\线性代数满分手册项目"
s = open(os.path.join(P, "mobile", "index.html"), encoding="utf-8").read()
lines = s.split("\n")

# chapter boundaries by h1
bounds = []
for i, l in enumerate(lines):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', l)
    if m:
        t = re.sub(r'<[^>]+>', '', m.group(1))
        bounds.append((i, t))
bounds.append((len(lines), "END"))
print("chapters:", [(b[0]+1, b[1][:30]) for b in bounds])

MATH = re.compile(r'\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]')
def strip_math(t):
    return MATH.sub(" ", t)

BAN = ["易知","显然","不难看出","可以验证","由定义可得","众所周知","意味着","表明","从而","进而","换言之","也就是说","值得注意"]
SELFREF = ["前面讲过","前面说过","前面已经","回到前面","如下所述","同上","前面提到","前文"]

for ci in range(len(bounds)-1):
    a, b = bounds[ci][0], bounds[ci+1][0]
    seg = "\n".join(lines[a:b])
    name = re.sub(r'<[^>]+>','',bounds[ci][1])[:24]
    # paragraphs
    paras = re.findall(r'<p[^>]*>(.*?)</p>', seg, flags=re.S)
    texts = []
    for p in paras:
        t = re.sub(r'<[^>]+>', '', p)
        t = strip_math(t)
        t = re.sub(r'\s+', '', t)
        if len(t) > 10:
            texts.append(t)
    # sentence metrics: split on 。；！？
        sents = []
    for t in texts:
        for sent in re.split(r'[。；！？]', t):
            sent = sent.strip()
            if sent: sents.append(sent)
    lens = [len(x) for x in sents]
    long65 = sum(1 for x in lens if x > 65) / max(1,len(lens))
    med = statistics.median(lens) if lens else 0
    p200 = sum(1 for x in texts if len(x) >= 200)
    short30 = sum(1 for x in texts if len(x) <= 30)
    # banned words in raw html text (exclude tags/math anyway approx)
    rawtext = re.sub(r'<[^>]+>', ' ', seg)
    rawtext = strip_math(rawtext)
    bans = {w: rawtext.count(w) for w in BAN if rawtext.count(w)}
    selfs = {w: rawtext.count(w) for w in SELFREF if rawtext.count(w)}
    # details/summary leftovers (folding)
    ndetails = seg.count("<details")
    nansopen = seg.count('class="ans-open"')
    nexam = len(re.findall(r'exam-card|完整真题|真题案例', seg))
    nsvg = seg.count("<svg") + len(re.findall(r'assets/svg/[^"]+\.(?:svg|png)', seg))
    print(f"\n### {name}  lines {a+1}-{b}  paras={len(texts)} sent_med={med:.0f} >65字={long65:.0%} ≥200字段={p200} ≤30字段={short30}")
    print(f"    禁忌词={bans} 自引用={selfs} details={ndetails} ans-open={nansopen} 真题标记={nexam} svg/fig={nsvg}")
