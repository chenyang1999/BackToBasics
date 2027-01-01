from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.barcode import qrencoder as qe
from reportlab.lib.colors import HexColor
from pathlib import Path
from math import atan2,cos,sin
import os
W,H=900,1200
url='https://github.com/chenyang1999/BackToBasics'
pdfmetrics.registerFont(TTFont('zh',os.path.join(os.path.expanduser(os.getenv('CJK_FONT_DIR','~/Library/Fonts')),'simhei.ttf')))
ink='#071e32'; bg='#F8F7F1'; muted='#49616C';teal='#006D67'; sand='#FFCE8F'; white='#ffffff';o='#AD471C'
c=canvas.Canvas('dist/BackToBasics-Poster.pdf',pagesize=(W,H))
c.setTitle('回归基本功 · 一个实验串起不同学科');c.setAuthor('Back to Basics')
def fill(k):c.setFillColor(HexColor(k))
def box(x,y,w,h,b=white,r=0):
 fill(b);c.roundRect(x,H-y-h,w,h,r,stroke=0,fill=1)
def label(x,y,t,size,k=ink,font='zh',center=False,bold=False):
 fill(k);c.setFont(font,size)
 w=pdfmetrics.stringWidth(t,font,size)
 if center:x-=w/2
 if x+w>W-4 or x<0:print('OVERFLOW',x,w,t)
 c.drawString(x,H-y,t)
 if bold:c.drawString(x+size*.017,H-y,t)
def line(pts,k=teal,lw=2,arrow=False):
 c.setStrokeColor(HexColor(k));c.setLineWidth(lw)
 for (x,y),(a,b) in zip(pts,pts[1:]):c.line(x,H-y,a,H-b)
 if arrow:
  t=atan2(b-y,a-x)
  p=c.beginPath();p.moveTo(a,H-b)
  for z in [t+.48,t-.48]:p.lineTo(a-12*cos(z),H-b+12*sin(z))
  p.close();fill(k);c.drawPath(p,stroke=0,fill=1)
def point(x,y,co=teal):
 fill(co);c.circle(x,H-y,3.7,stroke=0,fill=1)
def qr(x,y,size):
 q=qe.QRCode(None,qe.QRErrorCorrectLevel.M);q.addData(url);q.make();n=len(q.modules)
 u=size/(n+8)
 box(x,y,size,size,white,5)
 for i,row in enumerate(q.modules):
  for j,v in enumerate(row):
   if v:box(x+(j+4)*u,y+(i+4)*u,u+.12,u+.12,'#00121B')
 Path('build/qr.txt').write_text(str((x,y,size,n))+'\n'+'\n'.join(''.join('1' if v else '0' for v in l) for l in q.modules))
box(0,0,W,H,bg);box(0,0,W,354,'#021326')
c.saveState();p=c.beginPath();p.rect(0,H-354,W,354);c.clipPath(p,0,0)
from reportlab.lib.utils import ImageReader
c.drawImage(ImageReader('assets/graduation.webp'),583,H-343,258,332)
c.restoreState()
label(49,56,'BACK  TO  BASICS     /     01',18,sand,'Helvetica-Bold')
label(45,150,'回归基本功',85,white,bold=True)
label(49,220,'“按一下就着。”',38,sand,bold=True)
label(49,270,'有了 AI，为什么还要重学工科？',24,white)
label(49,313,'336 节短课   /   104 个图表实验   /   56 道跨科案例',19,sand)
label(48,410,'01',22,o,'Helvetica-Bold');label(93,410,'共同基础',29,ink,bold=True)
label(293,409,'12 组课程地图    /    36 门本科基础  +  12 门进阶',21,muted)
box(48,434,804,76,'#DFECE7',9)
for i,s in enumerate(['数学与信号','物理与电路','计算与系统','设计与实验']):
 label(148+i*201,480,s,24,teal,center=True,bold=True)
 if i:line([(48+i*201,454),(48+i*201,490)],'#96BDB3',1)
for x in [148,349,550,751]:line([(x,510),(x,533)],teal,1.8);point(x,533)
line([(148,533),(751,533)]);line([(450,533),(450,558)],teal,2,True)
box(48,560,804,76,ink,9)
label(72,606,'02',22,sand,'Helvetica-Bold');label(115,606,'跨学科自学',27,white,bold=True);label(330,606,'56 个方向，从能动手验证的问题切入',23,white)
for i,group in enumerate([['模型与智能','推理加速 · 世界模型','视频生成 · 三维重建'],['芯片与工程','PCB · 芯片设计','控制 · 机器人'],['人和系统','认知科学 · 量化金融','游戏引擎 · 工业设计']]):
 x=48+i*274;cx=x+128
 line([(cx,636),(cx,662)],teal,2,True)
 box(x,664,256,130,'#E5EBEC',9)
 label(cx,704,group[0],26,ink,center=True,bold=True)
 label(cx,743,group[1],21,muted,center=True)
 label(cx,775,group[2],21,muted,center=True)
 line([(cx,794),(cx,814)],teal,1.8);point(cx,814)
line([(176,814),(724,814)]);line([(450,814),(450,839)],teal,2,True)
label(48,875,'03',22,o,'Helvetica-Bold');label(93,875,'亲手验证',29,ink,bold=True)
label(285,874,'例   /   旋钮松手后，指针为什么还在动？',23,muted)
for i,t in enumerate(['提出问题','写出方程','改变参数','检验预测','跨域迁移']):
 x=48+i*166
 box(x,901,140,53,teal if i!=3 else o,6);label(x+70,936,t,23,white,center=True)
 if i<4:line([(x+140,928),(x+165,928)],ink,2,True)
line([(616,954),(616,974),(284,974),(284,956)],o,2,True)
label(450,1009,'一条响应曲线，读懂电容充电、游戏镜头跟随与机箱散热。',23,ink,center=True)
box(0,1041,W,159,'#03192C');qr(719,1054,133)
label(48,1096,'扫码读《回归基本功》',29,white,bold=True)
label(49,1133,'在线阅读  /  图解讲义  /  交互实验  /  自测与解答',21,sand)
label(49,1171,'github.com/chenyang1999/BackToBasics',24,white,'Helvetica-Bold')
c.showPage();c.save()
