# -*- coding: utf-8 -*-
import io, re, glob
for f in glob.glob('desktop/*.html')+glob.glob('mobile/*.html')+glob.glob('source/site/pages/*.html')+glob.glob('source/four-theme-draft/*.html'):
    h=io.open(f,encoding='utf-8').read()
    h=re.sub(ur'<script[\s\S]*?</script>',u'',h)
    h=re.sub(ur'<style[\s\S]*?</style>',u'',h)
    h=re.sub(ur'<svg[\s\S]*?</svg>',u'',h)
    lo=len(re.findall(ur'\\\(',h)); ro=len(re.findall(ur'\\\)',h))
    lo2=len(re.findall(ur'\\\[',h)); ro2=len(re.findall(ur'\\\]',h))
    if lo!=ro or lo2!=ro2:
        print(f,'inline',lo,ro,'display',lo2,ro2)
print('done')
