'use strict';
const $=id=>document.getElementById(id), data=JSON.parse($('raw').textContent)
const titles=new Map(data.map(c=>[c.id,c.title])), expand=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;'), two=v=>String(v).padStart(2,'0')
const names=['全部',...new Set(data.map(c=>c.group))], load=(k,d='')=>{try{return localStorage.getItem('basics-v1.'+k)||d}catch{return d}},save=(k,v)=>{try{localStorage.setItem('basics-v1.'+k,v)}catch{}}
const prompts=['一只旋钮，真的要学十二组课？','猜得更准，为什么还是慢？','芯片会思考吗？','只让它写封信，怎么就寄出去了？','一万张图，先数数来自几个人。','每秒一百二十帧，球怎么穿墙了？','开机更凉快，要不要等到稳态？','两种解释都说得通，下一次该量什么？']
const alias={u03:'现代控制 Kalman LQR 可控性 lyapunov 状态估计',u05:'Loop Transformer Looped Transformers self-speculative decoding LoopSpec LoopMax KV cache Infra 推理加速 自投机',u07:'world model JEPA 4B 参数化记忆',u08:'3D 视频生成 扩散模型 Gaussian Splatting',u09:'印制电路板 电阻 PCB',u14:'量化金融 回测 股票',u16:'全局工作空间 Global Workspace Theory GNW',u17:'网络安全 agent',u18:'密码学 cryptography',u38:'隐形 光学 伪装'}
let filter='全部'
function chapters(c){
 let cs=c.ls.map((l,i)=>({type:'lesson',name:l[0],d:l})),es=c.ex.map(l=>({type:'ex',name:l.head,d:l}))
 return c.case?cs.concat(es):cs.flatMap((l,i)=>[l,es[i]])
}
const index=data.map(c=>({...c,seq:chapters(c),search:[c.title,c.q,c.id,c.group,...c.topics,...c.ls.flat().filter((a,i)=>i%8!=3),...c.ex.map(e=>[e.head,e.intro,...e.text].join(' ')),c.project,...(c.case||[]),...c.links.flat(),...c.extra].join(' ').toLowerCase()}))
$('filters').innerHTML=names.map(n=>'<button>'+expand(n)+'</button>').join('')
$('filters').onclick=e=>{if(e.target.tagName==='BUTTON'){filter=e.target.textContent;catalog()}}
$('search').oninput=()=>catalog()
function done(c){return c.seq.filter((_,i)=>load(c.id+'-'+(i+1))).length}
function catalog(){
 let q=$('search').value.toLowerCase().trim().split(/\s+/), list=index.filter(c=>(filter==='全部'||filter===c.group)&&q.every(p=>(c.search+' '+(alias[c.id]||'').toLowerCase()).includes(p)))
 Array.from($('filters').children).forEach(b=>b.setAttribute('aria-pressed',filter===b.textContent))
 $('info').textContent='匹配 '+list.length+' 章　·　'+list.reduce((n,c)=>n+c.ls.length,0)+' 节课　·　'+list.reduce((n,c)=>n+c.ex.length,0)+' 个图表实验'
 let html='',last=''
 for(let c of list){
 if(c.group!==last){let idx=names.indexOf(c.group)-1;html+='<h3 class="group"><span aria-hidden="true" class="partmark" style="background-position:'+(idx%3)*50+'% '+Math.floor(idx/3)*50+'%"></span><span>'+expand(c.group)+'<small>'+expand(prompts[idx])+'</small></span></h3><div class="grid">';last=c.group}
 let match=c.seq.findIndex(z=>q.every(p=>z.name.toLowerCase().includes(p)))
 let subtitle=q[0]&&match>=0?'找到「'+c.seq[match].name+'」':c.case?c.case[0]:c.q
 html+='<a class="item" href="#'+c.id+'"><span class="no">'+c.id.toUpperCase()+'</span><span><strong>'+expand(c.title)+'</strong><small>'+expand(subtitle)+'</small><em>'+c.ls.length+' 课　/　'+c.ex.length+' 图'+(done(c)?'　已读 '+done(c)+' / '+c.seq.length:'')+'</em></span></a>'
 if(list[list.indexOf(c)+1]?.group!==c.group)html+='</div>'
 }
 $('list').innerHTML=html||'<p>换个关键词或选“全部”。中文、英文缩写都可以试试。</p>'
 let [sid,num]=load('last').split('-'), ch=index.find(c=>c.id===sid)
 $('resume').hidden=!ch
 if(ch){$('resume').href='#'+load('last');$('resume').textContent='继续阅读　'+ch.title+'　/　'+(ch.seq[+num-1]?.name||'导读')+' →'}
}
function intro(c){
 let s='<p class="lede">'+expand(c.q)+'</p>'
 if(c.case)s+='<details><summary>先自己试，再核对「'+expand(c.case[0])+'」</summary>'+expand(c.case[2])+'</details>'
 s+='<h2>按顺序读，或选一课开始</h2>'+c.seq.map((x,i)=>'<a class="chapter" href="#'+c.id+'-'+(i+1)+'"><b>'+two(i+1)+'</b>'+(x.type==='ex'?'图表实验 · ':'')+expand(x.name)+(load(c.id+'-'+(i+1))?'　✓':'')+'</a>').join('')
 s+='<h2>知识地图</h2>'+(c.case?'<p>'+c.topics.map(expand).join('<br>')+'</p>':c.topics.map((t,i)=>'<p><b>'+expand(t)+'</b>　'+expand(c.extra[i])+'</p>').join(''))
 if(c.project)s+='<h2>动手项目</h2><p>'+expand(c.project)+'</p>'
 if(c.links.length)s+='<h2>沿着原文读</h2>'+c.links.map(([a,b,d])=>'<p><a href="'+expand(b)+'" rel="noopener" target="_blank">'+expand(a)+' ↗</a><br>'+expand(d)+'</p>').join('')
 s+='<h2>把这个问题带到别处</h2>'+c.cross.map(q=>'<a class="chapter" href="#u'+q+'">U'+q+'　'+expand(titles.get('u'+q))+' →</a>').join('')
 return s
}
function lesson(l){
 let [t,q,why,m,calc,test,quiz,a]=l
 return '<p class="lede">'+expand(q)+'</p><h2>先想一想</h2><p>'+expand(why)+'</p><div class="eq" tabindex="0">'+m+'</div><h2>代入数字</h2><p>'+expand(calc)+'</p><h2>换个条件试试</h2><p>'+expand(test)+'</p><details><summary>自测　'+expand(quiz)+'　<small>展开看解答</small></summary><p>'+expand(a)+'</p></details>'
}
function chart(l){
 let markup='<p class="lede">'+expand(l.intro)+'</p><div class="figure"><svg viewBox="0 0 650 339" id="chart" role="img" aria-label="'+expand(l.head)+'"></svg><div id="key" class="result"></div><input type="range" id="point" aria-label="选择图中的数据点" min="0" step="1" max="'+(l.x.length-1)+'" value="'+Math.floor(l.x.length/2)+'"><div class="result" aria-live="polite" id="result"></div></div>'
 markup+='<details><summary>查看全部数据点</summary><table><thead><tr><th>'+[l.xname,...l.lines.map(a=>a[0])].map(expand).join('</th><th>')+'</th></tr></thead><tbody>'+l.x.map((x,i)=>'<tr><td>'+[x,...l.lines.map(a=>a[1][i])].join('</td><td>')+'</td></tr>').join('')+'</tbody></table></details>'
 return markup+['复算一个点','读图时当心','再改一个量','换个领域'].map((a,i)=>'<h2>'+a+'</h2><p>'+expand(l.text[i])+'</p>').join('')
}
function draw(l){
 let c=['#007467','#b44c20'], x=l.x,V=l.lines.flatMap(v=>v[1]),floor=Math.min(...V),ceil=Math.max(...V)
 let h=ceil-floor||1,lo=floor-.08*h,hi=ceil+.08*h, X=v=>90+514*(v-x[0])/(x.at(-1)-x[0]),Y=v=>260-200*(v-lo)/(hi-lo),fmt=v=>+v.toPrecision(4)
 $('key').innerHTML=l.lines.map(([t,v],i)=>'<b style="color:'+c[i]+'">'+(i?'■ 虚线　':'● 实线　')+expand(t)+'</b>').join('　　 ')
 function update(){
 let id=+$('point').value,svg='<g fill="#435b68" font-size="19"><text x="12" y="26">'+expand(l.yname)+'</text>'
 for(let n=0;n<=4;n++){
 let v=floor+h*n/4;svg+='<path d="M90 '+Y(v)+'h514" stroke="#d4dddd"/><text text-anchor="end" x="80" y="'+(Y(v)+7)+'">'+fmt(v)+'</text>'
 }
 let prev=-999
 for(let j=0;j<x.length;j++){
 let p=X(x[j]);if(j===x.length-1||(p-prev>59&&X(x.at(-1))-p>59)){prev=p;svg+='<text text-anchor="middle" x="'+p+'" y="290">'+x[j]+'</text>'}
 }
 svg+='<text text-anchor="middle" x="347" y="327">'+expand(l.xname)+'</text></g><path d="M'+X(x[id])+' 52v210" stroke="#94a5ab" stroke-width="2"/>'
 l.lines.forEach(([t,ys],i)=>{
 svg+='<polyline fill="none" stroke="'+c[i]+'" stroke-width="3" stroke-dasharray="'+(i?'8,5':'none')+'" points="'+ys.map((y,j)=>[X(x[j]),Y(y)]).join(' ')+'"/>'
 ys.forEach((v,k)=>{let r=k===id?8:4, a=X(x[k]),b=Y(v);svg+=(i?'<rect x="'+(a-r)+'" y="'+(b-r)+'" width="'+2*r+'" height="'+2*r+'"':'<circle cx="'+a+'" cy="'+b+'" r="'+r+'"')+' stroke="white" fill="'+c[i]+'"/>'})})
 $('chart').innerHTML=svg;$('result').textContent=l.xname+' = '+x[id]+'　｜　'+l.lines.map(([t,v])=>t+' '+v[id]).join('　/　')
 }
 $('point').oninput=update;update()
}
function display(){
 let token=location.hash.slice(1)||'home', [id,n]=token.split('-'), c=index.find(a=>a.id===id),num=+n||0
 if(c&&!c.seq[num-1])num=0
 $('home').hidden=$('hero').hidden=!!c;$('read').hidden=!c
 document.body.classList.toggle('large',load('large')==='1')
 if(!c){document.title='回归基本功 · Back to Basics';catalog();if(['books','catalog','memory'].includes(token))$(token).scrollIntoView();else window.scrollTo(0,0);return}
 let p=c.seq[num-1],next=index[index.indexOf(c)+1],label=num?p.name:c.title
 document.title=label+' · 回归基本功'
 if(num)save('last',c.id+'-'+num)
 let a='<div class="row"><a href="#catalog">← 总目录</a>'+(num?'<a href="#'+id+'">'+expand(c.title)+'</a>':'')+'<button id="font">字号 '+(load('large')==='1'?'−':'+')+'</button></div>'
 a+='<div class="gauge"><i style="display:block;width:'+100*num/c.seq.length+'%"></i></div><div class="eyebrow">'+id.toUpperCase()+'　/　'+(num?(p.type==='ex'?'图表实验':'讲义')+'　'+num+' / '+c.seq.length:c.group)+'</div><h1>'+expand(label)+'</h1>'
 a+=num?p.type==='ex'?chart(p.d):lesson(p.d):intro(c)
 let prior=num>1?'#'+id+'-'+(num-1):num?'#'+id:'#catalog',after=num<c.seq.length?'#'+id+'-'+(num+1):next?'#'+next.id:'#catalog'
 a+='<div class="steps"><a href="'+prior+'">← '+(num>1?'上一节':num?'本章导读':'总目录')+'</a>'+(num?'<button id="tick">'+(load(token)?'已读 ✓':'标为已读')+'</button>':'')+'<a href="'+after+'">'+(num===c.seq.length?next?'下一章':'总目录':num?'下一节':'开始第一课')+' →</a></div>'
 $('read').innerHTML=a
 if(p?.type==='ex')draw(p.d)
 $('font').onclick=()=>{let lg=document.body.classList.toggle('large');save('large',lg?'1':'0');$('font').textContent='字号 '+(lg?'−':'+')}
 if(num)$('tick').onclick=()=>{save(token,load(token)?'':'1');$('tick').textContent=load(token)?'已读 ✓':'标为已读'}
 window.scrollTo(0,0)
}
window.addEventListener('hashchange',display);display()
