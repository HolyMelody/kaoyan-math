# -*- coding: utf-8 -*-
import io, re, glob

files = []
for pat in ['mobile/*.html', 'desktop/*.html',
            'source/four-theme-draft/*.html', 'source/four-theme-draft/*.md']:
    files += glob.glob(pat)

out = io.open('_work_chains.txt', 'w', encoding='utf-8')
for f in sorted(set(files)):
    try:
        h = io.open(f, encoding='utf-8').read()
    except Exception:
        continue
    # display math blocks: \[ ... \]  (also \\[ ... \\] escaped variant)
    for m in re.finditer(r'\\+\[(.*?)\\+\]', h, re.S):
        body = m.group(1)
        if u'rightarrow' in body and body.count(u'text{') >= 2:
            out.write(u'%s @%d texts=%d\n' % (f.decode('utf-8', 'replace'), m.start(), body.count(u'text{')))
            out.write(re.sub(r'\s+', ' ', body)[:360] + u'\n---\n')
out.close()
print('done')
