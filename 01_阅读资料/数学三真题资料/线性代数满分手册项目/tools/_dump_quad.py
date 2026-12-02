# -*- coding: utf-8 -*-
import io, os, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try: BASE = BASE.decode('utf-8')
except UnicodeDecodeError: BASE = BASE.decode('gbk')
s = io.open(os.path.join(BASE, 'desktop', 'quadratic.html'), encoding='utf-8').read()
body = s.split('<script')[0]
body = re.sub(r'<(h[1-4]|p|figcaption|summary|li|blockquote|div class="box"|div class="lab-link")', r'\n<\1', body)
body = re.sub(r'<[^>]+>', '', body)
body = re.sub(r'\n{2,}', '\n', body)
io.open(os.path.join(BASE, 'tools', '_quad_full.txt'), 'w', encoding='utf-8').write(body)
print('len', len(body))
