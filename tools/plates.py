"""Vector teaching illustrations, hand specified independently of the page layout."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path as P
from math import *
from statistics import mean
import os,sys,json
pm.registerFont(TTFont('zh',os.path.join(os.path.expanduser(os.getenv('CJK_FONT_DIR','~/Library/Fonts')),'simhei.ttf')))
ink='#0B2F46';teal='#00776C';amber='#C44A22';gold='#F8CD8B';dim='#436070';gray='#B8CDD0';lt='#E8F4ED';paper='#F3F7F7';white='#FFFFFF';warm='#FCE7D7';purple='#694C8F'
dst=P('build/vol/fig');dst.mkdir(parents=True,exist_ok=True)
caps={}
def start(n,cap):
 global c
 assert str(n) not in caps
 caps[str(n)]=cap
 c=canvas.Canvas(str(dst/(str(n)+'.pdf')),pagesize=(460,150))
 c.setTitle(cap);c.setAuthor('Back to Basics')
 rect(0,0,460,150,paper,7)
def end():c.showPage();c.save()
def rect(x,y,w,h,b=white,r=3):
 c.setFillColor(HexColor(b));c.roundRect(x,150-y-h,w,h,min(r,w/2,h/2),fill=1,stroke=0)
def dot(x,y,r,b=teal):
 c.setFillColor(HexColor(b));c.circle(x,150-y,r,stroke=0,fill=1)
def txt(x,y,t,s=11,col=ink,w=0,anchor='c'):
 t=str(t).replace('−','-').replace('²','^2')
 width=pm.stringWidth(t,'zh',s)
 if w and width>w:s*=w/width;width=w
 x=x-width/2 if anchor=='c' else x if anchor=='l' else x-width
 if s<8.25 or x<-1 or x+width>461 or y>149 or y<8:print('check',list(caps)[-1],round(s,1),round(x,1),t)
 c.setFillColor(HexColor(col));c.setFont('zh',s);c.drawString(x,150-y,t)
def ln(x,y,X,Y,col=dim,th=1.3,dashed=False,arrow=False):
 c.setStrokeColor(HexColor(col));c.setLineWidth(th)
 if dashed:c.setDash(4,3)
 c.line(x,150-y,X,150-Y);c.setDash()
 if arrow:
  a=atan2(Y-y,X-x);p=c.beginPath();p.moveTo(X,150-Y)
  for t in [a-.5,a+.5]:p.lineTo(X-7*cos(t),150-Y+7*sin(t))
  p.close();c.setFillColor(HexColor(col));c.drawPath(p,fill=1,stroke=0)
def table(n,cap,head,body,hi=[],ws=None):
 start(n,cap)
 a=[head]+body
 a=[r.split('/') if type(r)==str else r for r in a];k=len(a[0]);assert all(len(r)==k for r in a),(n,a)
 ws=ws or [1]*k; r=130/len(a)
 for i,q in enumerate(a):
  x=10
  for j,t in enumerate(q):
   w=440*ws[j]/sum(ws)
   on=i in hi
   rect(x+1,10+r*i,w-2,r-1.5,ink if not i else warm if on else white if i%2 else '#E1EBEB',2)
   txt(x+w/2,10+r*(i+.5)+3,t,min(12,r*.58),white if not i else amber if on else teal if j==0 else ink,w-10);x+=w
 end()
def groups(n,cap,*items):
 start(n,cap)
 w=440/len(items)
 for j,(lab,good,total,note) in enumerate(items):
  x=10+w*j;rect(x+2,10,w-4,130,white,4)
  txt(x+w/2,30,lab,12,ink,w-12)
  k=min(total,10,max(4,round(sqrt(2*total))))
  nr=ceil(total/k);dx=min((w-20)/k,68/nr,23)
  for i in range(total):
   p=x+w/2+(i%k-(k-1)/2)*dx;y=73+(i//k-(nr-1)/2)*dx
   dot(p,y,.36*dx,teal if i<good else '#CBD9D9')
  txt(x+w/2,128,note,12,teal,w-10)
 end()
def bars(n,cap,labs,vs,unit='',high=None,mx=None,show=None):
 start(n,cap); h=107/len(vs);mx=mx or max(vs)
 assert all(v>=0 for v in vs) and len(labs)==len(vs)
 txt(122,19,unit,10.5,dim,320,'l')
 for i,(l,v) in enumerate(zip(labs,vs)):
  y=30+(i+.5)*h;color=amber if high==i else teal
  txt(109,y+4,l,11.5,ink,100,'r')
  rect(122,y-h*.28,255,.56*h,'#DCE7E8',2)
  if v:rect(122,y-h*.28,255*v/mx,.56*h,color,2)
  txt(389,y+4,show[i] if show else ('%.5g'%v),11.5,color,65,'l')
 end()
def graph(n,cap,nodes,edges,direct=False,colored=(),leg='',r=13):
 start(n,cap)
 for j,e in enumerate(edges):
  h,l=e[:2];x,y=nodes[h];a,b=nodes[l];d=hypot(a-x,b-y);dx=(a-x)*r/d;dy=(b-y)*r/d
  co=amber if j in colored else '#75969A'
  ln(x+dx,y+dy,a-dx,b-dy,co,2.25 if j in colored else 1.5,False,direct)
  if len(e)>2:
   u=(x+a)/2;v=(y+b)/2
   w=pm.stringWidth(str(e[2]),'zh',10)+6
   rect(u-w/2,v-7,w,14,paper,1)
   txt(u,v+3.6,e[2],10,ink)
 for s,(x,y) in nodes.items():
  dot(x,y,r,teal if s!='0' else ink)
  txt(x,y+4,s.split('_')[0],11,white,r*1.85)
 if leg:txt(230,141,leg,11,dim,434)
 end()
def tree(n,cap,h,b,c1,c2,c3,c4):
 start(n,cap);txt(12,79,h,11.5,ink,80,'l')
 for idx,t in enumerate(b):
  y=40+idx*70
  ln(87,75,167,y,teal,1.5,False,True);rect(169,y-12,84,24,lt,3)
  txt(211,y+4,t,11,teal,80)
  for j,m in enumerate([c1,c2] if idx==0 else [c3,c4]):
   yn=y-15+30*j
   ln(253,y,305,yn,dim,1.1,False,True);rect(309,yn-12,140,24,warm if j else white,2)
   txt(379,yn+4,m,11,amber if j else ink,132)
 end()
def dots(n,cap,rows,labels,lo=None,hi=None,markers=None,unit=''):
 start(n,cap)
 v=sum(rows,[]);lo=min(v) if lo==None else lo;hi=max(v) if hi==None else hi
 px=lambda z:95+331*(z-lo)/(hi-lo)
 for j,a in enumerate(rows):
  y=12+100/len(rows)*(j+1)-5
  txt(80,y+3,labels[j],11,dim,72,'r');ln(89,y,434,y,gray,1)
  if markers:ln(px(markers[j]),y+4,px(markers[j]),y-33,amber,2,True)
  seen={}
  for z in a:
   k=seen.get(z,0);seen[z]=k+1
   dot(px(z),y-6-10*k,4.65,teal)
 for i in range(6):
  z=lo+(hi-lo)*i/5
  txt(px(z),121,'%g'%z,10,ink,53)
 txt(255,141,unit,10.5,dim,390)
 end()
def plane(n,cap,xl,yl,points=None,lines=None,limits=None,fill=None,stepped=False,stem=False):
 start(n,cap)
 points=points or [];lines=lines or [];values=points+sum([l[0] for l in lines],[])
 if limits:xlm,xhm,ylm,yhm=limits
 else:xlm,xhm,ylm,yhm=min(x for x,y in values),max(x for x,y in values),min(0,min(y for x,y in values)),max(y for x,y in values)*1.07
 px=lambda x:52+381*(x-xlm)/(xhm-xlm);py=lambda y:111-85*(y-ylm)/(yhm-ylm)
 txt(11,15,yl,10.5,dim,420,'l')
 txt(250,143,xl,10.5,dim,410)
 for i in range(3):
  v=ylm+i*(yhm-ylm)/2
  ln(51,py(v),434,py(v),gray,.65)
  txt(45,py(v)+3,'%.3g'%v,10,dim,39,'r')
 for i in range(6):
  x=xlm+(xhm-xlm)*i/5;txt(px(x),126,'%.3g'%x,10,dim,50)
 if fill:
  for x,y in fill:ln(px(x),py(0),px(x),py(y),gold,3)
 for vs,color in lines:
  for ((a,b),(x,y)) in zip(vs,vs[1:]):
   if stepped:ln(px(a),py(b),px(x),py(b),color,1.65);ln(px(x),py(b),px(x),py(y),color,.9,True)
   else:ln(px(a),py(b),px(x),py(y),color,1.8)
 for x,y in points:
  if stem:ln(px(x),py(0),px(x),py(y),teal,3)
  dot(px(x),py(y),3.2,amber)
 end()
def matrix(n,cap,labels,rows,legend,yes=teal):
 start(n,cap);m=len(rows)
 for j,(s,values) in enumerate(rows):
  txt(86,40+j*80/max(m-1,1),s,11.5,dim,75,'r')
  for k,v in enumerate(values):
   dx=345/len(values);x=96+(k+.5)*dx;y=36+j*80/max(m-1,1)
   if j==0:txt(x,14,labels[k],10.2,ink,dx-3)
   rect(x-dx*.45,y-11,dx*.9,22,yes if v else '#E1E8EA',3)
   txt(x,y+4,str(v),11,white if v else dim)
 txt(230,144,legend,10.3,dim,440)
 end()
def save():
 (dst/'captions.json').write_text(json.dumps(caps,ensure_ascii=False,indent=1))
for source in sorted(P('src/discrete/fig').glob('*.py')):
 exec(compile(source.read_text(),str(source),'exec'))
save()
print('plates',len(caps))
