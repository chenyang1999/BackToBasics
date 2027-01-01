from common import *
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.barcode import qrencoder as qe
from reportlab.lib.colors import HexColor
import os
W,H=1860,3720
pdfmetrics.registerFont(TTFont('zh',os.path.join(os.path.expanduser(os.getenv('CJK_FONT_DIR','~/Library/Fonts')),'simhei.ttf')))
c=canvas.Canvas('dist/BackToBasics-Map.pdf',pagesize=(W,H))
c.setTitle('回归基本功 · 48 门基础课与 56 个学科方向');c.setAuthor('Back to Basics')
ink='#0A2133';paper='#F6F5EF';dim='#304C59';mild='#90AEB4';teal='#006D66';rust='#AD401B';orange='#FFCA80';white='#ffffff';blue='#225989'
def box(x,y,w,h,b=white,r=0):
 c.setFillColor(HexColor(b));c.roundRect(x,H-y-h,w,h,r,stroke=0,fill=1)
def txt(x,y,t,size,k=ink,font='zh',bold=False,mw=0):
 w=pdfmetrics.stringWidth(t,font,size)
 if mw and w>mw:size*=mw/w;w=mw
 if size<17:print('small',round(size,1),t)
 if x+w>W-8 or x<0:print('over',x,w,t)
 c.setFillColor(HexColor(k));c.setFont(font,size);c.drawString(x,H-y,t)
 if bold:c.drawString(x+size*.019,H-y,t)
def qr(x,y,size):
 q=qe.QRCode(None,qe.QRErrorCorrectLevel.M);q.addData(gh);q.make();n=len(q.modules)
 u=size/(n+8);box(x,y,size,size,white,6)
 for i,row in enumerate(q.modules):
  for j,v in enumerate(row):
   if v:box(x+(j+4)*u,y+(i+4)*u,u+.16,u+.16,'#00121B')
 c.linkURL(gh,(x,H-y-size,x+size,H-y),relative=0)
 P('build/qrmap.txt').write_text(str((x,y,size,n))+'\n'+'\n'.join(''.join('1' if v else '0' for v in l) for l in q.modules))
def line(x,y,a,b,k=teal,sz=2):
 c.setStrokeColor(HexColor(k));c.setLineWidth(sz);c.line(x,H-y,a,H-b)
box(0,0,W,H,paper)
box(0,0,W,248,ink)
txt(54,54,'BACK  TO  BASICS     /     FIELD  GUIDE     +     01',23,orange,'Helvetica-Bold')
txt(49,160,'回归基本功',88,white,bold=True)
line(555,65,555,173,'#68848D')
txt(613,102,'48 门共同基础课   /   56 个学科方向   /   5 条 AI 主线',39,white,bold=True,mw=936)
txt(614,161,'打火机按一下就着。那我们还学什么？',37,orange,bold=True)
txt(55,218,'从一只旋钮追到反馈控制，从一个词元追到芯片。沿着同一个问题，换几门课看看。',27,'#C5DCDE')
qr(1612,24,199)
def section(y,number,t,note):
 txt(51,y,number,31,rust,'Helvetica-Bold')
 txt(128,y,t,34,ink,bold=True)
 txt(590,y,note,23,dim)
section(304,'01','共同基础','每组前三门打基础，橙色箭头指向进阶课。可以从任何一组开始。')
w=427
for j,g in enumerate(base):
 x=51+j%4*443;y=330+j//4*131
 box(x,y,w,120,'#E0EDE8',10)
 txt(x+15,y+32,str(j+1).zfill(2),23,teal,'Helvetica-Bold')
 txt(x+59,y+32,g[0][0],24,ink,bold=True,mw=353)
 txt(x+15,y+71,' · '.join(z[0] for z in g[1:3]),22,dim,mw=w-25)
 a=g[3][0]+'  →  '+g[4][0];txt(x+15,y+102,a,22,rust,mw=w-25)
section(776,'02','分科学习地图','每个方向分三行，从基本概念读到工程问题。这里列出拓展范围，书中用具体算例入门。')
pal=[teal,blue,'#6C4466','#9F4724','#1C666F','#536936','#594D88']
for b,t in enumerate(block):
 y=802+315*b;co=pal[b]
 box(51,y,1756,42,co,6)
 txt(70,y+29,'0'+str(b+1),21,white,'Helvetica-Bold')
 txt(121,y+30,t,25,white,bold=True)
 txt(1642,y+29,'%02d    /    %02d'%(1+8*b,8+8*b),21,white,'Helvetica-Bold')
 for k in range(8):
  j=b*8+k;x=51+(k%4)*443;v=y+49+(k//4)*128
  box(x,v,427,122,white,5)
  txt(x+13,v+28,'%02d'%(j+1),22,co,'Helvetica-Bold')
  txt(x+53,v+28,names[j],24,ink,bold=True,mw=362)
  for a,l in enumerate(topics[j]):txt(x+13,v+59+a*26,l,21.6,dim,mw=402)
  c.linkURL(web+'#u%02d'%(j+1),(x,H-v-122,x+427,H-v),relative=0)
section(3050,'03','大模型研究的五条主线','原讲义的 46 个问题。先选一个机制，再验算它的前提与代价。')
rowsAI=[
('推理与加速','投机解码   /   KV Cache   /   FlashAttention   /   PagedAttention   /   MLA','Multi-Token Prediction   /   Tree Attention   /   Diffusion LLM   /   Roofline Model'),
('架构与表示','RoPE   /   RMSNorm   /   SwiGLU   /   MoE','Linear Attention   /   Mamba 与状态空间模型   /   DeltaNet   /   Fast Weight'),
('循环推理与控制','不动点   /   雅可比矩阵与谱半径   /   Lyapunov 稳定性   /   深度平衡模型   /   Neural ODE','自适应计算时间   /   模型预测控制   /   Koopman 算子   /   可观测性与可控制性   /   最优停止'),
('记忆与世界模型','JEPA   /   预测编码   /   测试时训练   /   Titans   /   现代 Hopfield 网络','能量模型   /   信息瓶颈   /   持续学习   /   卡尔曼滤波   /   主动推断'),
('智能与可解释性','Grokking   /   Superposition   /   稀疏自编码器   /   归纳头   /   上下文学习','神经切线核   /   彩票假说   /   机制可解释性   /   表征工程')]
for i,(lab,p,q) in enumerate(rowsAI):
 y=3077+i*89
 box(51,y,1756,80,'#E4EBEC' if i%2==0 else white,7)
 txt(74,y+49,'0'+str(i+1),23,rust,'Helvetica-Bold');txt(133,y+49,lab,27,ink,bold=True)
 txt(432,y+33,p,24,dim,mw=1350);txt(432,y+65,q,24,dim,mw=1350)
box(0,3550,W,170,ink)
txt(54,3611,'试走一条路线',30,orange,bold=True)
txt(359,3612,'09  电路与 PCB    →    03  状态空间    →    04  Mamba    →    07  记忆更新    →    16  全局工作空间',27,white)
txt(54,3676,gh.removeprefix('https://'),31,white,'Helvetica-Bold')
txt(1134,3674,'扫码进入项目   /   含图解、算例、实验和自测',26,orange)
c.linkURL(gh,(40,12,990,80),relative=0)
c.showPage();c.save()
