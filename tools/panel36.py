"""Original 4-panel data story for the controlled experiment in Ch 36."""
from pathlib import Path as P
from html import escape
from math import exp
file=P('插图资源库/离散结构/detail36.svg')
file.parent.mkdir(exist_ok=True,parents=True)
s=['<svg xmlns="http://www.w3.org/2000/svg" role="img" viewBox="0 0 1200 665" width="1200" height="665"><title>光圈实验从随机分配到发布判断</title>']
ink='#152C3E';muted='#476477';blue='#23649E';teal='#06756A';orange='#B24523';violet='#644D9C';base='#FFFFFF'
def rect(x,y,w,h,b=base,stroke='none',r=5):
 s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{b}" stroke="{stroke}" stroke-width="2"/>')
def text(x,y,t,size=23,c=ink,anchor='middle',bold=0):
 s.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="SimHei,Noto Sans CJK SC,sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(str(t))}</text>')
def ln(x,y,a,b,col=muted,th=2,d=''):
 s.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{col}" stroke-width="{th}" stroke-dasharray="{d or "none"}"/>')
def panel(x,y,w,h,c,l):
 rect(x,y,w,h,c,ink,10);rect(x+1,y+44,w-2,h-45,base,'none',8);ln(x,y+44,x+w,y+44,ink,1.6);text(x+16,y+30,l,24,ink,'start',1)
panel(4,5,378,363,'#CBE2F6','(a)  随机分配与记录')
panel(400,5,795,363,'#F9D6C5','(b)  聚合同一批记录，再比较两个比例')
panel(4,383,550,276,'#C9EBD9','(c)  统计问题　无差异时有多极端？')
panel(571,383,624,276,'#E0D8F9','(d)  决策问题　有把握超过5 个百分点吗？')
text(193,87,'800 个新账号',27,ink,'middle',1)
ln(193,98,193,126);ln(96,125,285,125)
for x,n,v in [(100,'A   原版',blue),(286,'B   光圈',teal)]:
 ln(x,125,x,143)
 rect(x-80,144,160,42,v);text(x,173,n,23,base)
 text(x,219,'400 人',25,v)
 for i in range(7):
  rect(x-75+22*i,244,19,32,v if i in [2,3,4] else '#DCE5E9','none',2)
  text(x-65+22*i,267,i,19,base if i in [2,3,4] else ink)
 if n.startswith('B'):rect(x-35,237,76,46,'none',orange,12)
text(193,317,'首次确认在第 2 至 4 格',22)
text(193,346,'五秒内有效　每人只记一次',21,muted)
text(878,79,'后三项合计为失败',22,teal)
for x,t in [(476,'版本'),(642,'成功'),(765,'按错'),(885,'超时'),(994,'退出'),(1121,'通过率')]:text(x,124,t,22,muted)
for i,(t,ns,r) in enumerate([('A',[200,140,40,20],'50%'),('B',[240,110,30,20],'60%')]):
 y=137+i*50;v=[blue,teal][i]
 rect(422,y,753,45,'#F0F5F7')
 rect(430,y,90,45,v);text(475,y+31,t,25,base)
 for x,num in zip([642,765,885,994],ns):text(x,y+30,num,24,ink)
 text(1121,y+30,r,25,v,'middle',1)
rect(585,94,113,146,'none',teal,7)
ln(714,88,1041,88,teal,1.5)
for i,w in enumerate([.5,.6]):
 y=259+i*43;text(450,y+22,'AB'[i],22)
 rect(480,y,466,28,'#DBE4E8');rect(480,y,466*w,28,[blue,teal][i]);text(495,y+21,['200 / 400','240 / 400'][i],20,base,'start')
ln(713,249,713,340,orange,2,'4 4');ln(760,249,760,340,orange,2,'4 4')
text(1064,286,'B 减 A',21,muted);text(1064,322,'+10 个百分点',25,orange,'middle',1)
for i in range(-220,221):
 z=i/55;h=exp(-z*z/2)*85;ln(277+i,557,277+i,557-h,orange if abs(z)>2.84 else '#C7E3D9',1.6)
 if i>-220:ln(277+i-1,prev,277+i,557-h,teal if abs(z)<2.84 else orange,2)
 prev=557-h
ln(41,558,512,558)
for x,t in [(121,'-2.84'),(277,'0'),(433,'+2.84')]:
 if x!=277:
  ln(x,495,x,563,orange,2,'5 3');text(x,480,'0.00224',20,orange)
 text(x,584,t,19,muted)
text(276,626,'双侧 p ≈ 0.0045　发现了差异',24,teal,'middle',1)
text(884,468,'差值及 95% 区间（百分点）',22,muted)
cx=lambda p:616+26.5*p
ln(616,555,1146,555)
for j in (0,5,10,15,20):
 ln(cx(j),555,cx(j),565)
 text(cx(j),589,j,20,muted)
ln(cx(3.14),524,cx(16.86),524,violet,6)
for j in [3.14,16.86]:
 ln(cx(j),514,cx(j),534,violet,3);text(cx(j),504,str(j),20,violet)
ln(cx(5),485,cx(5),556,orange,3,'6 4')
rect(cx(10)-9,515,18,18,ink,'none',9);text(cx(10),504,'+10',20,ink)
text(884,630,'3.14 < 5　下限未越过发布门槛',24,orange,'middle',1)
file.write_text('\n'.join(s+['</svg>']))
