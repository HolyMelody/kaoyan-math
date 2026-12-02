const fs = require("fs");
const path = require("path");

const root = __dirname;
const project = path.resolve(root, "../..");
const requested = process.argv[2] || "all";
const sources = [
  {file:"00_全局导读", id:"guide", title:"全局导读"},
  {file:"01_主题一_方程组与空间", id:"space", title:"主题一：方程组与空间"},
  {file:"02_矩阵及其运算_逆矩阵_伴随矩阵_秩", id:"matrix", title:"主题二：矩阵及其运算、逆矩阵、伴随矩阵与秩"},
  {file:"03_主题三_不变量特征方向与结构分解", id:"structure", title:"主题三：不变量、特征方向与结构分解"},
  {file:"04_主题四_二次型正交与正定", id:"quadratic", title:"主题四：二次型、正交与正定"}
];
const escapeHtml = value => value.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
function inline(value) {
  const formulas=[];
  // Protect math before HTML escaping. Only single-backslash delimiters are accepted.
  let text=value.replace(/\\\([\s\S]*?\\\)|(?<!\$)\$[^$\n]+\$(?!\$)/g,m=>{formulas.push(m);return `FORMULA_PLACEHOLDER_${formulas.length-1}`;});
  const links=[];text=text.replace(/\[([^\]]+)\]\(([^)]+)\)/g,(_,label,href)=>{links.push(`<a href="${href}">${label}</a>`);return `LINK_PLACEHOLDER_${links.length-1}`;});
  text=escapeHtml(text).replace(/\*\*([^*]+)\*\*/g,"<strong>$1</strong>");
  formulas.forEach((f,i)=>{text=text.replace(`FORMULA_PLACEHOLDER_${i}`,f);});
  links.forEach((l,i)=>{text=text.replace(`LINK_PLACEHOLDER_${i}`,l);});
  return text;
}
function table(lines) {
  const rows=lines.filter(l=>l.trim().startsWith("|")).map(l=>l.trim().slice(1,-1).split("|").map(c=>c.trim()));
  if(rows.length<2) return "";
  return `<div class="table-scroll"><table><thead><tr>${rows[0].map(c=>`<th>${inline(c)}</th>`).join("")}</tr></thead><tbody>${rows.slice(2).map(r=>`<tr>${r.map(c=>`<td>${inline(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
}
function render(markdown) {
  const lines=markdown.replace(/\r\n/g,"\n").split("\n"), html=[];
  let paragraph=[],list=[],code=[],math=[],inCode=false,inMath=false;
  const flushParagraph=()=>{if(paragraph.length){html.push(`<p>${inline(paragraph.join(" "))}</p>`);paragraph=[];}};
  const flushList=()=>{if(list.length){html.push(`<ul>${list.map(x=>`<li>${inline(x)}</li>`).join("")}</ul>`);list=[];}};
  const flushCode=()=>{if(code.length){html.push(`<pre><code>${escapeHtml(code.join("\n"))}</code></pre>`);code=[];}};
  const flushMath=()=>{if(math.length){html.push(`<div class="display-math">${math.join("\n")}</div>`);math=[];}};
  for(let index=0;index<lines.length;index++) {
    const line=lines[index];
    if(inCode){if(line.trim()==="~~~"){inCode=false;flushCode();}else code.push(line);continue;}
    if(inMath){math.push(line);if(line.trim()==="\\]"){inMath=false;flushMath();}continue;}
    if(line.trim()==="~~~"||line.trim()==="```"){flushParagraph();flushList();inCode=true;continue;}
    if(line.trim()==="\\["){flushParagraph();flushList();inMath=true;math.push("\\[");continue;}
    if(/^\|/.test(line.trim())){flushParagraph();flushList();const rows=[line];while(index+1<lines.length&&/^\|/.test(lines[index+1].trim()))rows.push(lines[++index]);html.push(table(rows));continue;}
    const heading=line.match(/^(#{1,6})\s+(.+)$/);
    if(heading){flushParagraph();flushList();html.push(`<h${heading[1].length}>${inline(heading[2])}</h${heading[1].length}>`);continue;}
    const quote=line.match(/^>\s?(.*)$/);
    if(quote){flushParagraph();flushList();html.push(`<blockquote>${inline(quote[1])}</blockquote>`);continue;}
    const item=line.match(/^\s*-\s+(.+)$/);
    if(item){flushParagraph();list.push(item[1]);continue;}
    if(!line.trim()){flushParagraph();flushList();continue;}
    paragraph.push(line.trim());
  }
  flushParagraph();flushList();flushCode();flushMath();
  if(inMath) throw new Error("Unclosed display math");
  return html.join("\n");
}
function parseHeadings(content,id){
  return content.split("\n").filter(l=>/^(?:<h[1-4]>|#{1,4}\s)/.test(l)).map((l,i)=>{
    const html=l.match(/^<h([1-4])>([\s\S]*)<\/h[1-4]>$/);
    const level=html?Number(html[1]):l.match(/^(#{1,4})/)[1].length;
    const title=html?html[2].replace(/<[^>]+>/g,''):l.replace(/^#{1,3}\s+/,'');
    return {line:html?null:l,level,title,id:`${id}-s${i+1}`};
  });
}
function addIds(content,heads){
  let i=0;
  return content.split("\n").map(l=>/^<h[1-4]>/.test(l)?`<a class="heading-anchor" id="${heads[i++].id}"></a>${l}`.replace(/(<a[^>]+><\/a>)(<h[1-4]>)/,"$2$1"):l).join("\n");
}
function labNav(active){return sources.map(s=>`<a href="${s.id==='guide'?'index.html':s.id+'.html'}" ${s.id===active?'class="active"':''}><span>${s.id==='guide'?'00':s.id==='space'?'01':s.id==='matrix'?'02':s.id==='structure'?'03':'04'}</span>${s.title.replace(/^主题[一二三四]：/,'')}</a>`).join("");}
function pageTemplate({title,body,desktop=false,active='guide'}){
  const vendor=desktop?'../vendor':'../../vendor';
  const mobileMath=desktop?'':'<script>window.addEventListener(\'load\',()=>{if(window.renderMathInElement)renderMathInElement(document.body,{delimiters:[{left:\'\\\\(\',right:\'\\\\)\',display:false},{left:\'\\\\[\',right:\'\\\\]\',display:true}],throwOnError:false,ignoredTags:[\'script\',\'noscript\',\'style\',\'textarea\',\'pre\',\'code\',\'option\',\'button\'],strict:false});});</script>';
  return `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><link rel="stylesheet" href="${vendor}/katex/katex.min.css"><script defer src="${vendor}/katex/katex.min.js"></script><script defer src="${vendor}/katex/auto-render.min.js"></script><link rel="stylesheet" href="${desktop?'../assets/css':'../../assets/css'}/book.css">${desktop?'<link rel="stylesheet" href="../assets/css/desktop.css">':''}</head><body class="${desktop?'desktop':'mobile'}">${desktop?desktopShell(body,active):`<main class="book"><nav class="book-nav"><a href="../index.html">项目入口</a><a href="../desktop/index.html">电脑互动版</a><button id="tocToggle" type="button">目录</button></nav><aside id="bookToc" class="book-toc" hidden></aside>${body}</main>`}${mobileMath}${desktop?`<script>window.SEARCH_INDEX=${JSON.stringify(searchData)};</script>`:''}${desktop?'<script src="../assets/js/desktop.js"></script>':''}<script>document.querySelectorAll('.display-math').forEach(el=>el.setAttribute('tabindex','0'));</script><script>const t=document.getElementById('tocToggle'),m=document.getElementById('bookToc');if(t){document.querySelectorAll('main.book h1,main.book h2,main.book h3').forEach((h,i)=>{if(!h.id)h.id='section-'+i;const a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;a.className=h.tagName.toLowerCase();m.appendChild(a);});t.onclick=()=>m.hidden=!m.hidden;}</script></body></html>`;
}
function desktopShell(body,active){return `<header class="desktop-header"><a class="brand" href="../index.html">线性代数<span>满分手册</span></a><nav>${sources.map(s=>`<a ${s.id===active?'class="active"':''} href="${s.id==='guide'?'index.html':s.id+'.html'}">${({guide:'全局导读',space:'方程组与空间',matrix:'矩阵与线性变换',structure:'不变量与结构分解',quadratic:'二次型与正定'})[s.id]}</a>`).join('')}</nav><button id="openSearch" title="全局搜索（Ctrl+K）">⌕ 搜索 <kbd>Ctrl K</kbd></button></header><div class="desktop-layout"><aside class="chapter-rail"><div class="rail-label">FOUR THEMES · 学习路线</div><nav>${labNav(active)}</nav><div class="rail-foot"><a href="labs.html">交互实验室 →</a><a href="review.html">真题与自测 →</a><a href="../mobile/index.html">手机阅读版 ↗</a><span id="localProgress">进度保存在本机</span></div></aside><main class="desktop-book book">${body}<footer class="page-footer">考研数学三 · 四主题系统版　|　图示辅助理解，定义与代数推导为准</footer></main><aside class="section-toc"><div id="tocTitle">本页目录</div><nav id="sectionLinks"></nav><div class="qa-indicator" id="formulaStatus">公式校验中…</div></aside></div><dialog id="searchDialog"><form method="dialog"><input id="globalSearch" autocomplete="off" placeholder="搜索概念、公式、考点……"><button>关闭</button></form><div id="searchResults"></div></dialog>`;}

const all= sources.map(s=>({...s,markdown:fs.readFileSync(path.join(root,s.file+'.md'),'utf8')}));
// Search index contains only original, unmodified UTF-8 source text.
fs.mkdirSync(path.join(project,'data'),{recursive:true});
const searchData=all.flatMap(s=>{const sections=s.markdown.split(/(?=^#{1,3}\s)/m).filter(x=>x.trim());return sections.map((text,i)=>{const m=text.match(/^#{1,3}\s+(.+)$/m);return{theme:s.id,title:m?m[1]:s.title,id:`${s.id}-s${i+1}`,text:text.replace(/[#*$\\{}]/g,' ').slice(0,1200)};});});
fs.writeFileSync(path.join(project,'data','search-index.json'),JSON.stringify(searchData,null,2),'utf8');
const bookBody=all.map(s=>`<section class="book-section" id="${s.id}">${addIds(render(s.markdown),parseHeadings(render(s.markdown),s.id))}</section>`).join('\n');
fs.writeFileSync(path.join(root,'线性代数满分手册_四主题版.html'),pageTemplate({title:'考研数学三·线性代数满分手册｜四主题系统版',body:bookBody}),'utf8');
if(requested==='all'){
  const mobile=pageTemplate({title:'线性代数满分手册｜移动阅读版',body:bookBody}).replace(/href="\.\.\/\.\.\/vendor/g,'href="../vendor').replace(/src="\.\.\/\.\.\/vendor/g,'src="../vendor').replace(/href="\.\.\/\.\.\/assets/g,'href="../assets');
  fs.mkdirSync(path.join(project,'mobile'),{recursive:true});
  fs.writeFileSync(path.join(project,'mobile','index.html'),mobile,'utf8');
  for(const s of all){
    const body=addIds(render(s.markdown),parseHeadings(render(s.markdown),s.id));
    fs.writeFileSync(path.join(project,'desktop',s.id==='guide'?'index.html':s.id+'.html'),pageTemplate({title:s.title+'｜电脑互动版',body,desktop:true,active:s.id}),'utf8');
  }
  for(const [name,script,title] of [['labs','labs','交互实验室'],['review','review','真题与自测']]){
    const body=fs.readFileSync(path.join(root,name+'-content.html'),'utf8');
    fs.writeFileSync(path.join(project,'desktop',name+'.html'),pageTemplate({title:title+'｜电脑互动版',body,desktop:true,active:name}).replace('</head>','<link rel="stylesheet" href="../assets/css/labs.css"></head>').replace('</body>',`<script src="../assets/js/${script}.js"></script></body>`),'utf8');
  }
}
console.log(`Built ${all.length} shared UTF-8 sections; math delimiters preserved.`);
