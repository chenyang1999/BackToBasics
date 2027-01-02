"""Render the reader from the Markdown edition. Run python tools/memory_web.py
with markdown-it-py and Pillow installed. No runtime CDN dependencies.
"""
import re
from html import escape
from pathlib import Path
from markdown_it import MarkdownIt
from PIL import Image

root = Path(__file__).resolve().parents[1]
if not (root / 'Parametric-Memory.md').exists():
    root = root / 'release'
base = 'https://chenyang1999.github.io/BackToBasics/'
repo = 'https://github.com/chenyang1999/BackToBasics/blob/main/'
md = (root/'Parametric-Memory.md').read_text(encoding='utf-8')
pages = re.split(r'(?m)^<a id="p\d{3}"></a>\s*\n## \d{3} · ', md)[1:]
assert len(pages) == 202
chapters = [(int(p), t) for t,p in re.findall(r'\| \[([^]]+)\]\(#p(\d+)\) \|', pages[1])]
assert len(chapters) == 22
parser = MarkdownIt('commonmark', {'html': True}).enable('table')
titles = [''] + [escape(page.split('\n')[0]) for page in pages]
nav = []
content = []

def image(m):
    path, alt = m.groups()
    with Image.open(root / path) as im:
        w, h = im.size
    return (f'<figure><a href="{path}" title="放大插图"><img loading="lazy" '
            f'src="{path}" width="{w}" height="{h}" alt="{alt}"></a></figure>')

for (start, label), (end, _) in zip(chapters, chapters[1:]+[(203,'')]):
    nav.append(f'<details><summary><small>{start:03}</small>{escape(label)}</summary>')
    for i in range(start, end):
        nav.append(f'<a href="#p{i:03}"><small>{i:03}</small>{titles[i]}</a>')
        raw = pages[i-1].split('\n',1)[1].rsplit('[返回目录]',1)[0]
        body = parser.render(raw.replace(base+'labs/', 'labs/'))
        body = re.sub(r'<p><img src="(assets/memory/[^"]+)" alt="([^"]*)" /></p>', image, body)
        body = body.replace('<table>', '<div class="scroll" tabindex="0"><table>').replace('</table>', '</table></div>')
        labs = {6: ('write','训练一步，再卸下增量'), 8: ('bind','改变输入重叠度'), 15: ('order','交换两段对话'), 16: ('order','调节写入门'), 17: ('order','比较校准前后'), 49: ('control','重放一次误报'), 53: ('evidence','复算改对与改错'), 57: ('evidence','检查旧题保留率'), 60: ('evidence','比较分组损失'), 63: ('bind','定位两跳读出错误'), 73: ('control','核对重复来源')}
        if i in labs:
            key, task = labs[i]
            body += f'<blockquote><a href="labs/memory.html#{key}">动手实验 · {task} →</a></blockquote>'
        previous = f'<a href="#p{i-1:03}">← 上一页</a>' if i>1 else ''
        following = f'<a href="#p{i+1:03}">下一页 →</a>' if i<202 else '<a href="#p001">回到封面 ↑</a>'
        content.append(f'''<article id="p{i:03}">
<div class="folio"><span>{escape(label) if i>1 else "参数化记忆原理与应用研究"}</span>
<a href="Parametric-Memory.pdf#page={i}">PDF · {i:03} ↗</a></div>
<h1>{titles[i]}</h1>{body}
<footer>{previous}<a href="#p002">全书地图</a>{following}</footer></article>''')
    nav.append('</details>')

template = r'''<!doctype html>
<html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>把经验写进模型 · 回归基本功</title>
<style>
:root{--ink:#142f39;--jade:#006962;--rule:#d6e1df;--rust:#a4451f;--paper:#fffefa;--fog:#f1f6f4;--rail:304px}
*{box-sizing:border-box}
body{margin:0;font:16px/1.7 system-ui,"PingFang SC","Microsoft YaHei",sans-serif;color:var(--ink);background:var(--paper)}
a{color:var(--jade);text-underline-offset:4px;text-decoration-thickness:1px}
a:hover,summary:hover{color:var(--rust)}
header,.folio,footer,.links,.bar{display:flex;align-items:center;justify-content:space-between;gap:14px}
header{background:#102e39;color:white;height:62px;padding:0 3vw;position:sticky;top:0;z-index:3}
header a{color:#fff;text-decoration:none}header a:hover{color:#8de1cc}header strong{font-size:18px;letter-spacing:.05em}
.links{font-size:14px;gap:22px}.brand{display:flex;gap:12px;align-items:center}
.brand:before{content:"";width:18px;height:18px;background:conic-gradient(#60bfae 25%,#f19958 25% 50%,#fff 50% 75%,#44837e 75%)}
aside{position:fixed;top:62px;bottom:0;width:var(--rail);border-right:1px solid var(--rule);background:var(--fog);z-index:2;display:flex;flex-direction:column}
.search{padding:20px 16px 8px}input,button{font:inherit;color:inherit}
input{background:white;padding:8px 12px;border:1px solid #adc6c2;width:100%;border-radius:6px;font-size:16px}
button,summary{cursor:pointer}button{border:0;background:none;padding:6px}
#status{font-size:12px;letter-spacing:.08em;color:#4b686b;display:block;margin:13px 3px 0}
nav,#hits{overflow:auto;overscroll-behavior:contain;padding:0 10px 32px}
summary,nav a,#hits a{display:flex;align-items:baseline;padding:10px 9px;gap:10px;font-size:14px;text-decoration:none;border-radius:5px}
summary{font-weight:600;list-style:none}summary::-webkit-details-marker{display:none}
summary:after{content:"+";margin-left:auto;color:var(--jade)}details[open] summary:after{content:"−"}
details{border-bottom:1px solid var(--rule)}details[open]{padding-bottom:8px}
small{font:12px ui-monospace,monospace;color:#587277}
nav a{margin-left:9px;color:#3d5659;padding:7px 9px}nav a:hover,#hits a:hover{background:#fff}
nav a[aria-current]{background:#d2e9e2;color:#00594e;font-weight:650}
#hits a{display:block;border-bottom:1px solid var(--rule)}#hits span{display:block;color:#4e6065;font-size:13px}
main{margin-left:var(--rail);padding:0 5vw 64px}
article{max-width:750px;margin:auto;padding-top:40px;font-size:17px;line-height:1.95;overflow-wrap:anywhere}
article,[id^=ref]{scroll-margin-top:84px}
.folio,footer{font-size:14px;letter-spacing:.04em}.folio{color:var(--rust);font-weight:600}
.folio a{white-space:nowrap;text-decoration:none}h1,h3{line-height:1.45;text-wrap:pretty}
h1{font-size:clamp(25px,3vw,36px);margin:14px 0 22px;letter-spacing:.02em}
#p001 h1{font-size:clamp(32px,4.4vw,54px);margin-bottom:8px}
#p001 p:first-of-type{font-size:1.15em;margin-top:0}
#p001 p:last-of-type a,footer a{display:inline-block;text-decoration:none;font-weight:600}
footer{margin-top:42px;border-top:1px solid var(--rule);padding-top:20px}
footer a:last-child{background:var(--jade);color:white;padding:7px 16px;border-radius:5px}
h3{color:var(--jade);margin:1.6em 0 .5em;font-size:1.2em}
p{margin:1em 0}strong{font-weight:650}article strong{color:var(--jade)}
blockquote{margin:24px 0;padding:12px 20px;background:var(--fog);border-left:4px solid var(--jade)}
blockquote p{margin:4px 0}
figure{margin:24px 0}figure a{cursor:zoom-in}img{display:block;width:100%;height:auto;border-radius:7px}
img[src*="p198-1"]{max-width:345px}
code{display:block;padding:14px 20px;background:var(--ink);color:#b9f5e8;white-space:pre-wrap;border-radius:6px;font-size:1em}
.scroll{overflow:auto;margin:20px 0}table{border-collapse:collapse;width:100%;font-size:15px;font-variant-numeric:tabular-nums;line-height:1.65}
th,td{min-width:5.3em;text-align:left;border-bottom:1px solid var(--rule);padding:10px 12px;overflow-wrap:normal}
th{background:var(--ink);color:#fff}tr:nth-child(even){background:var(--fog)}
#p002 td:first-child{white-space:nowrap;width:25%}
dialog{max-width:97vw;max-height:96vh;border:none;border-radius:8px;padding:10px}
dialog::backdrop{background:#06191fe0}dialog img{max-height:80vh;object-fit:contain;width:auto;max-width:92vw;cursor:zoom-in}
dialog img.zoom{max-width:none;max-height:none;cursor:zoom-out}dialog .bar{position:sticky;left:0;top:0;background:white}
#menu,#shade{display:none}
@media(max-width:850px){
header{height:54px;padding:0 14px}header strong{font-size:16px}.brand:before{display:none}
.links{font-size:13px;gap:13px}.links a:first-child{display:none}
main{margin:0;padding:0 5vw 44px}article{padding-top:25px;font-size:16px}figure{margin:18px 0}
aside{top:54px;width:min(88vw,340px);display:none}
#menu{display:block;font-size:14px;white-space:nowrap}
.open aside,.open #shade{display:flex}.open #shade{position:fixed;inset:0;background:#102e3980;z-index:1}
.open{overflow:hidden}ul{padding-left:1.3em}li{margin:6px 0}
}
@media(max-width:420px){.brand strong{font-size:14px}.links{gap:8px}header{gap:4px}}
@media print{header,aside,footer{display:none}main{margin:0;padding:0}article[hidden]{display:block}article{break-before:page;font-size:11pt}.scroll{overflow:visible}table{font-size:9pt}figure,blockquote,tr{break-inside:avoid}}
</style>
<body>
<header><button id="menu" aria-controls="rail" aria-expanded="false">☰ 目录</button>
<a class="brand" href="#p001"><strong>把经验写进模型</strong></a>
<div class="links"><a href="./">回归基本功</a><a href="labs/memory.html">实验</a><a href="@repo@Parametric-Memory.md">Markdown</a><a href="Parametric-Memory.pdf">PDF</a></div></header>
<div id="shade"></div>
<aside id="rail"><div class="search"><input type="search" id="query" placeholder="搜索全文或输入页码" aria-label="搜索全文或输入页码">
<span id="status" role="status">全书目录 · 202 页</span></div>
<nav>@nav@</nav><div id="hits" hidden></div></aside>
<main>@content@</main>
<dialog><div class="bar"><a target="_blank" rel="noopener">查看原图 ↗</a><button autofocus>关闭 ×</button></div><img alt="插图放大"></dialog>
<script>
const $=s=>document.querySelector(s),all=s=>Array.from(document.querySelectorAll(s));
const pages=all('article'),nav=$('nav'),q=$('#query'),hits=$('#hits'),dlg=$('dialog');
const index=pages.map(el=>[el, (el.textContent+' '+Array.from(el.querySelectorAll('img'),x=>x.alt).join(' ')).replace(/\s+/g,' ')]);
let current=null;
function menu(open){
 document.body.classList.toggle('open',open);
 $('#menu').setAttribute('aria-expanded',String(open));
}
function show(){
 const target=document.getElementById(location.hash.slice(1)), page=target?.closest('article')||pages[0];
 if(!current) pages.forEach(el=>el.hidden=true);
 else current.hidden=true;
 current=page; page.hidden=false; menu(false);
 document.title=page.querySelector('h1').textContent+' · 参数化记忆 · 回归基本功';
 nav.querySelector('[aria-current]')?.removeAttribute('aria-current');
 const active=nav.querySelector('a[href="#'+page.id+'"]');
 active.setAttribute('aria-current','page');active.parentElement.open=true;
 nav.scrollTop+=active.getBoundingClientRect().top-nav.getBoundingClientRect().top-nav.clientHeight*.35;
 if(target&&target!==page&&target.closest('article'))target.scrollIntoView();
 else window.scrollTo(0,0);
}
function search(){
 const key=q.value.trim().toLowerCase();
 hits.replaceChildren();nav.hidden=!!key;hits.hidden=!key;
 if(key)for(const [el,text] of index){
  const offset=text.toLowerCase().indexOf(key), exact=/^\d{1,3}$/.test(key)&&Number(el.id.slice(1))===Number(key);
  if(!exact&&offset<0)continue;
  const a=document.createElement('a'),s=document.createElement('span');
  a.href='#'+el.id;a.textContent=el.id.slice(1)+' · '+el.querySelector('h1').textContent;
  s.textContent=(offset>15?'…':'')+text.slice(Math.max(0,offset-15),offset+key.length+29)+'…';
  a.append(s);if(exact)hits.prepend(a);else hits.append(a);
 }
 $('#status').textContent=key?('找到 '+hits.children.length+' 页'):'全书目录 · 202 页';
 hits.scrollTop=0;
}
q.oninput=search;
q.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing)hits.firstElementChild?.click()};
$('#menu').onclick=()=>menu(!document.body.classList.contains('open'));
$('#shade').onclick=()=>menu(false);
window.addEventListener('hashchange',show);
document.addEventListener('click',e=>{
 const a=e.target.closest('a');
 if(!a)return;
 if(a.closest('figure')&&dlg.showModal){
  e.preventDefault();dlg.querySelector('a').href=dlg.querySelector('img').src=a.href;
  dlg.querySelector('img').alt=a.firstChild.alt;dlg.querySelector('img').classList.remove('zoom');dlg.showModal();return;
 }
 if(a.getAttribute('href').startsWith('#')){
  menu(false);if(location.hash===a.hash)show();
 }
});
dlg.onclick=e=>{if(e.target.tagName==='IMG')e.target.classList.toggle('zoom');else if(e.target.tagName!=='A')dlg.close()};
document.addEventListener('keydown',e=>{
 if(dlg.open||e.altKey||e.metaKey||e.ctrlKey)return;
 if(e.key==='Escape'){menu(false);q.blur()}
 if(e.target===q)return;
 if(e.key==='/'){e.preventDefault();if(getComputedStyle($('#menu')).display!=='none')menu(true);q.focus();return}
 if(e.target.closest('aside,.scroll,button'))return;
 const i=pages.indexOf(current)+(e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0);
 if(pages[i]&&pages[i]!==current)location.hash=pages[i].id;
});
show();
</script></body></html>'''
html = template.replace('@repo@',repo).replace('@nav@','\n'.join(nav)).replace('@content@','\n'.join(content))
(root/'Parametric-Memory.html').write_text(html+'\n',encoding='utf-8')
