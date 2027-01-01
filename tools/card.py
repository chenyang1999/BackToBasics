from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
pdfmetrics.registerFont(TTFont('hei',os.path.join(os.path.expanduser(os.getenv('CJK_FONT_DIR','~/Library/Fonts')),'simhei.ttf')))
c=Canvas('build/card.pdf',pagesize=(1280,640))
def t(x,y,s,sz,co='#ffffff',f='hei',bold=False):
 c.setFont(f,sz);c.setFillColor(HexColor(co));c.drawString(x,640-y,s)
 if bold:c.drawString(x+1.6,640-y,s)
c.setFillColor(HexColor('#071D2E'));c.rect(0,0,1280,640,stroke=0,fill=1)
c.drawImage(ImageReader('assets/graduation.webp'),788,40,436,560)
t(63,96,'BACK TO BASICS    /    01',27,'#ffd08e','Helvetica-Bold')
t(54,254,'回归基本功',120,bold=True)
t(51,363,'“按一下就着。”',54,'#ffd08e',bold=True)
t(61,452,'有了 AI，为什么还要重学工科？',40)
t(63,566,'56 个方向    /    336 节课    /    104 个图表实验',27,'#b6d5d8')
c.save()
