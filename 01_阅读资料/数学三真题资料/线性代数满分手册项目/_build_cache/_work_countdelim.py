# -*- coding: utf-8 -*-
import io, re

files = ['desktop/index.html','desktop/space.html','desktop/matrix.html','desktop/structure.html',
         'desktop/quadratic.html','desktop/labs.html','mobile/index.html',
         'source/four-theme-draft/\u7ebf\u6027\u4ee3\u6570\u6ee1\u5206\u624b\u518c_\u56db\u4e3b\u9898\u7248.html',
         'source/site/pages/guide.html','source/site/pages/space.html','source/site/pages/matrix.html',
         'source/site/pages/structure.html','source/site/pages/quadratic.html','source/site/pages/labs.html']
import glob, os
files = [f for f in files if os.path.exists(f)] + [f for f in glob.glob('source/four-theme-draft/*.html') if f not in files]
for f in sorted(set(files)):
    h = io.open(f, encoding='utf-8').read()
    h = re.sub(r'<script[\s\S]*?</script>', '', h)
    o = len(re.findall(r'\\\(', h)); c = len(re.findall(r'\\\)', h))
    od = len(re.findall(r'\\\[', h)); cd = len(re.findall(r'\\\]', h))
    flag = ' <<<' if o != c or od != cd else ''
    print('%-70s inline %d/%d  display %d/%d%s' % (f, o, c, od, cd, flag))
