"""Compact small multiples for the print chapter openers. Units are 1/1200 sheet-width."""
import subprocess,sys,re,concurrent.futures
from html import escape as E
from pathlib import Path as P
from math import *
out=P('插图资源库/离散结构');out.mkdir(parents=True,exist_ok=True)
base=P('build/vol/map');base.mkdir(parents=True,exist_ok=True)
data=P('src/discrete/panels.tsv').read_text().splitlines()
topics=[a.split('|') for a in P('src/discrete/maps.txt').read_text().splitlines()]
ink='#162F45';dim='#355363';white='#FFFFFF';gray='#CFDCE1'
pale=['#CEE7F8','#FFE4A3','#C1E9DD','#E1DAFA']
bright=['#276393','#BB5725','#007465','#634FA1']
def xtext(x,y,t,col=ink,size=24,anchor='middle',maxw=0):
 t=str(t)
 units=sum(.575 if ord(k)<128 else 1 for k in t)
 if maxw:size=min(size,int(maxw/units))
 if size<19:print('tiny',n,size,t)
 s.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" font-family="SimHei,Noto Sans CJK SC,sans-serif" fill="{col}" text-anchor="{anchor}">{E(t)}</text>')
def box(x,y,w,h,color=white,stroke='none',r=5,th=1.65):
 s.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}" stroke="{stroke}" stroke-width="{th}" rx="{r}"/>')
def line(x,y,X,Y,col=dim,th=2):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{th}"/>')
def arrow(x,y,X,Y,col=dim,way=True):
 if not way:x,X=X,x;y,Y=Y,y
 th=atan2(Y-y,X-x);xp=X-11*cos(th);yp=Y-11*sin(th)
 line(x,y,xp,yp,col,2.2)
 s.append(f'<path d="M{X} {Y}L{xp-6*sin(th)} {yp+6*cos(th)}L{xp+6*sin(th)} {yp-6*cos(th)}Z" fill="{col}"/>')
def node(x,y,w,t,color,b=white,h=51):
 box(x-w/2,y-h/2,w,h,b,color,7,2)
 xtext(x,y+8,t,color if b==white else ink,24,'middle',w-12)
def draw(n,j,spec):
 t,a,f=spec.split('|');typ,t=t.split(' ',1)
 l=['(a)','(b)','(c)','(d)'][j];title=topics[n-1][j];c=bright[j];p=pale[j]
 x=5+j%2*602;y=5+334*(j//2)
 box(x,y,588,319,p,ink,10,2.4);box(x+1.5,y+52,585,265,white,'none',8)
 xtext(x+17,y+36,f'{l}  {n}.{j+1}  {title}',ink,28,'start')
 line(x,y+52,x+588,y+52,ink,1.8)
 xtext(x+294,y+93,a,dim,24,'middle',554)
 m=y+180
 if typ in ['chain','path','collider']:
  vals=t.split('/');k=len(vals)
  stride=562/k;w=stride-29
  for i,v in enumerate(vals):
   X=x+13+(i+.5)*stride
   node(X,m,w,v,c,p if i in [k-1] or typ=='collider' and i==1 else white,58)
   if i:arrow(X-stride+w/2+2,m,X-w/2-2,m,c,not (typ=='collider' and i==2))
 elif typ=='bars':
  vals=t.split(',');vs=list(map(float,vals))
  dx=515/len(vals);zero=y+245;line(x+36,zero,x+554,zero,dim,1.65)
  for i,v in enumerate(vs):
   h=97*v/max(vs);X=x+37+dx*(i+.5);ww=min(dx*.76,115)
   if h:box(X-ww/2,zero-h,ww,h,c if v==max(vs) else p,c,2,1.4)
   xtext(X,zero-h-9,vals[i],ink,21,'middle',dx-2)
 elif typ=='strip':
  dx=min(535/len(t),84);X0=x+294-(len(t)-1)*dx/2
  for i,v in enumerate(t):
   X=X0+dx*i
   box(X-dx*.44,m-30,dx*.88,63,c if int(v) else '#EDF3F6',c if int(v) else gray,5)
   xtext(X,m+12,v,white if int(v) else dim,33)
   xtext(X,m+63,i if n in (4,28,29) else i+1,dim,19)
 elif typ=='fork':
  vals=t.split('/');assert len(vals)==3,vals
  node(x+130,m,213,vals[0],c,p,68)
  for i,v in enumerate(vals[1:]):
   Y=m+(-1+2*i)*38
   arrow(x+237,m,x+319,Y,c);node(x+439,Y,231,v,c,white,55)
 elif typ=='set':
  for xx in [x+216,x+372]:
   s.append(f'<ellipse cx="{xx}" cy="{m+2}" rx="146" ry="69" stroke="{c}" fill="{p}" fill-opacity="0.55" stroke-width="2.5"/>')
  for u,r in zip([157,294,431],t.split('/')):xtext(x+u,m+13,r,ink,34)
 elif typ=='split':
  u,v=map(int,t.split('/'));w=500*u/(u+v)
  box(x+44,m-29,w,61,c);box(x+44+w,m-29,500-w,61,p,c)
  xtext(x+44+w/2,m+11,u,white,30);xtext(x+294+w/2,m+11,v,ink,30)
  xtext(x+294,m+64,str(u)+' + '+str(v)+' = '+str(u+v),dim,21)
 else:raise ValueError(typ)
 box(x+9,y+263,570,47,'#F1F5F8')
 xtext(x+294,y+295,f,c,23,'middle',551)
for i in range(0,len(data),5):
 n=int(data[i])
 s=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="665" viewBox="0 0 1200 665" role="img"><title>'+E('第 '+str(n)+' 章 · '+'、'.join(topics[n-1][:4]))+'</title>']
 for j in range(4):draw(n,j,data[i+1+j])
 (out/f'detail{n:02d}.svg').write_text('\n'.join(s+['</svg>']))
for n in [1,16,36]:subprocess.run([sys.executable,f'tools/panel{n:02d}.py'],check=True)
def vectorize(i):
 f=f'detail{i:02d}'
 subprocess.run(['rsvg-convert','-f','pdf','-o',str(base/(f+'.pdf')),str(out/(f+'.svg'))],check=True,stderr=subprocess.PIPE)
with concurrent.futures.ThreadPoolExecutor(6) as q:list(q.map(vectorize,range(1,37)))
print('36 detailed chapter overviews')
