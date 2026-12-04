# -*- coding: utf-8 -*-
# 卡顿优化：fitMath 两阶段批量测量 + MathML 节点删除 + readProgress 改 scaleX + IO 回调去重
# 应用于 mobile/index.html 与三个生成文件（body 一致，同串替换）
import io, os

base = r'E:\考研\数学\01_阅读资料\数学三真题资料\概率论满分手册'
files = ['mobile/index.html', '概率论满分手册-手机版.html',
         '概率论满分手册-V2.html', '概率论满分手册-印刷版.html']

# ---------- 1) fitMath：读写分离，先批量复位→批量测量→只写溢出元素 ----------
old_fit = """function fitMath(){
 if(pr())return;
 document.querySelectorAll('.katex').forEach(function(k){
  k.style.fontSize='';
  var fs=parseFloat(getComputedStyle(k).fontSize)||16;
  for(var it=0;it<5;it++){
   var r=k.getBoundingClientRect();
   var avail=limitFor(k)-r.left-2;
   var need=k.scrollWidth;
   if(need<=avail||fs<=8)break;
   fs=Math.max(8,fs*avail/need*0.96);
   k.style.fontSize=fs.toFixed(2)+'px';
  }
 });
}"""
new_fit = """function fitMath(){
 if(pr())return;
 var ks=document.querySelectorAll('.katex'),n=ks.length,i;
 for(i=0;i<n;i++)ks[i].style.fontSize='';
 var jobs=[];
 for(i=0;i<n;i++){
  var k=ks[i],r=k.getBoundingClientRect();
  var avail=limitFor(k)-r.left-2,need=k.scrollWidth,v='';
  if(need>avail+1){
   var fs=parseFloat(getComputedStyle(k).fontSize)||16;
   if(fs>8)v=(Math.max(8,fs*avail/need*0.96)).toFixed(2)+'px';
  }
  if(v)jobs.push([k,v]);
 }
 for(i=0;i<jobs.length;i++)jobs[i][0].style.fontSize=jobs[i][1];
}"""

# ---------- 2) 渲染完成后删除 MathML（DOM 减半） ----------
old_mml_tail = "strict:false});});</script><script>document.querySelectorAll('.display-math')"
new_mml_tail = "strict:false});document.querySelectorAll('.katex-mathml').forEach(function(e){e.remove()});});</script><script>document.querySelectorAll('.display-math')"

# ---------- 3) readProgress：width 过渡 → transform scaleX ----------
old_rp_js = "p.style.width=(h.scrollTop||b.scrollTop)/(h.scrollHeight-b.clientHeight)*100+'%';"
new_rp_js = "var rr=(h.scrollTop||b.scrollTop)/(h.scrollHeight-b.clientHeight);p.style.transform='scaleX('+(rr<0?0:rr>1?1:rr)+')';"

# ---------- 4) IntersectionObserver：只在激活项变化时重算 ----------
old_io = "const io=new IntersectionObserver(es=>{es.forEach(en=>{if(en.isIntersecting)links.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+en.target.id));});},{rootMargin:'-12% 0px -72% 0px'});"
new_io = "let cur=null;const io=new IntersectionObserver(es=>{es.forEach(en=>{if(en.isIntersecting&&en.target.id!==cur){cur=en.target.id;links.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+cur));}});},{rootMargin:'-12% 0px -72% 0px'});"

reps = [(old_fit, new_fit), (old_mml_tail, new_mml_tail), (old_rp_js, new_rp_js), (old_io, new_io)]

for f in files:
    p = os.path.join(base, f)
    s = io.open(p, encoding='utf-8').read()
    for old, new in reps:
        c = s.count(old)
        assert c == 1, '%s 中目标串出现 %d 次: %r' % (f, c, old[:50])
        s = s.replace(old, new)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('OK', f, len(s))
