"""One source graph, two renderings: editable Mermaid and print SVG."""
from pathlib import Path as P
from html import escape as E
import subprocess,concurrent.futures
out=P('插图资源库/离散结构');out.mkdir(exist_ok=True,parents=True)
root=P('build/vol/map');root.mkdir(exist_ok=True,parents=True)
a=[r.split('|') for r in P('src/discrete/maps.txt').read_text().splitlines()]
assert len(a)==36 and all(len(i)==9 for i in a)
ink='#102F45';teal='#087669';amber='#AF4825';w='#FFFFFF';platform='#F0F6F6'
def start(ww,h,t):
 global buf
 buf=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{ww}" height="{h}" viewBox="0 0 {ww} {h}" role="img"><title>{E(t)}</title><rect width="{ww}" height="{h}" fill="{platform}" rx="15"/>']
def text(x,y,t,col=ink,s=20):
 buf.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{s}" font-family="SimHei,Noto Sans CJK SC,Arial Unicode MS,sans-serif" fill="{col}">{E(t)}</text>')
def box(x,y,l,h,c,stroke='none'):
 buf.append(f'<rect x="{x-l/2}" y="{y-h/2}" width="{l}" height="{h}" fill="{c}" rx="11" stroke="{stroke}" stroke-width="1.8"/>')
def line(x,y,X,Y,col=teal):
 buf.append(f'<path d="M{x} {y} C{(X+x)/2} {y} {(X+x)/2} {Y} {X-6} {Y}" fill="none" stroke="{col}" stroke-width="3"/><path d="M{X-11} {Y-6}L{X} {Y}L{X-11} {Y+6}Z" fill="{col}"/>')
alln=[]
def done(f,m):
 (out/(f+'.svg')).write_text('\n'.join(buf+['</svg>'])+'\n')
 (out/(f+'.mmd')).write_text(m.strip()+'\n');alln.append(f)
def ch(n,z):
 f=f'c{n:02d}';t=z[:4];b=z[5:];h=z[4]
 start(960,207,h)
 pts=[(119,104),(480,54),(480,153),(841,104)]
 for j,(i,k) in enumerate([(0,1),(0,2),(1,3),(2,3)]):
  x,y=pts[i];X,Y=pts[k];co=teal if j%2==0 else amber
  line(x+99,y,X-99,Y,co)
  text((x+X)/2,47 if j%2==0 else 172,b[j],co,18)
 for i,(x,y) in enumerate(pts):
  co=[ink,teal,amber,ink][i];box(x,y,198,78,co)
  text(x,y-9,'0'+str(i+1), '#E5FBFC',17);text(x,y+21,t[i],w,21)
 m='flowchart LR\n'+'\n'.join(f'    {c}["{n}.{i+1}　{t[i]}"]' for i,c in enumerate('ABCD'))+'\n'+'\n'.join('    '+x+' -->|"'+l+'"| '+y for (x,y),l in zip(['AB','AC','BD','CD'],b))
 done(f,m)
for i,z in enumerate(a,1):ch(i,z)
part=[
 ['能验证的规则','有多少种可能','程序能走到哪'],
 ['给事件赋概率','描述随机结果','从数据到过程'],
 ['样本怎样波动','怎样安排比较','如何作出判断']]
for k in range(3):
 start(960,314,['离散结构','概率','统计实验'][k])
 m='flowchart TD\n'
 for j,h in enumerate(part[k]):
  x=164+j*316;box(x,38,294,51,[ink,teal,amber][j]);text(x,46,h,w,22)
  if j:m+=f'    A{j-1} --> A{j}\n'
  m+=f'    A{j}["{h}"]\n'
  for i in range(4):
   n=k*12+j*4+i;u=a[n];title=u[4]
   y=98+i*59;box(x,y,294,52,w);text(x-113,y+7,str(n+1).zfill(2),amber,20);text(x+15,y+7,title,ink,20)
   m+=f'    A{j} --> C{n+1}["{n+1}　{title}"]\n'
 done('part'+str(k+1),m)
start(960,634,'从规则到证据')
m='flowchart TB\n'
for i,(h,t,qs) in enumerate([
 ('写清规则','一次回放',['格号与按键','本来该不该发星','逐行核对结果']),
 ('指定抽法','一袋纸条',['从哪里等概率抽取','已知赢了换哪个分母','算出等待与波动']),
 ('安排对照','两组玩家',['固定首次与失败口径','比较两组通关率','区分差异与收益'])]):
 y=102+i*215;c=[ink,teal,amber][i]
 box(130,y,224,166,c);text(130,y-33,'0'+str(i+1)+'   /   '+t,w,18);text(130,y+9,h,w,28);text(130,y+51,f'第 {i*12+1} 至 {i*12+12} 章',w,18)
 m+=f'    R{i}["{h}"]\n'
 for j,q in enumerate(qs):
  Y=y+(j-1)*58;line(242,y,377,Y,c);box(525,Y,294,50,w);text(525,Y+7,q,ink,20)
  m+=f'    R{i} --> S{i}{j}["{q}"]\n    S{i}{j} --> T{i}\n'
  line(672,Y,741,y,c)
 box(843,y,204,105,w,c);text(843,y-10,'你能交出',c,18);v=['一组测试用例','一个概率模型','一份实验报告'][i];text(843,y+25,v,ink,21)
 m+=f'    T{i}["{v}"]\n'
 if i!=2:
  text(493,y+116,['把不同回放变成可抽取的样本点','把理论波动变成实验的误差尺度'][i],teal,18);m+=f'    T{i} --> R{i+1}\n'
done('route',m)
def conv(f):
 subprocess.run(['rsvg-convert','-f','pdf','-o',str(root/(f+'.pdf')),str(out/(f+'.svg'))],check=True,stderr=subprocess.PIPE)
with concurrent.futures.ThreadPoolExecutor(5) as e:list(e.map(conv,alln))
print('SVG and Mermaid:',len(alln))
