from common import *
import sys,os,datetime
D=elements()
assert len(D)==68
def tx(t):
 table={'&':r'\&','%':r'\%','#':r'\#','_':r'\_','$':r'\$','{':r'\{','}':r'\}','~':r'\textasciitilde{}','−':r'\ensuremath{-}','π':r'\ensuremath{\pi}','<':r'\textless{}','>':r'\textgreater{}'}
 return ''.join(table.get(i,i) for i in str(t))
def url(u,n):return r'\href{'+u.replace('%',r'\%').replace('#',r'\#')+'}{'+tx(n)+'}'
def ln(a,t):return r'\hyperlink{'+a+'}{'+tx(t)+'}'
def seq(d):
 l=[('讲义',v) for v in d['ls']];r=[('实验',v) for v in d['ex']]
 return l+r if d['case'] else [e for pair in zip(l,r) for e in pair]
def hd(e):return e[1][0] if e[0]=='讲义' else e[1]['head']
pn=4+8
for d in D:
 d['start']=pn;pn+=len(seq(d))+1
pre=P('src/previous/tracks/pre').read_text().split(r'\begin{document}')[0]
pre=pre.replace('从状态空间到生成模型 · 五条主线增订版','回归基本功 · 从一只旋钮到五十六个方向').replace('AI Control Notes','Back to Basics').replace('从状态空间到生成模型','回归基本功').replace(r'AI \quad / \quad CONTROL',r'BACK TO BASICS').replace('五条主线增订版',r'\hyperlink{\chapid}{本章导读} \quad / \quad \href{'+web+r'}{在线实验}').replace('12}{19.2','12.35}{19.7').replace('max totalheight=5.1cm','max totalheight=6.7cm')
pre=pre.replace('Path=@CJKFONT@/','Path='+os.path.join(os.path.expanduser(os.getenv('CJK_FONT_DIR','~/Library/Fonts')),''))
pre+=r'''\definecolor{bookbg}{HTML}{011323}
\def\chapid{home}
\newcommand\sectag[1]{\textcolor{rust}{\sffamily\bfseries #1}}
\newcommand\little[1]{{\sffamily\small\color{muted}#1\par}}
\newcommand\row[3]{\par\vspace{1.5pt}{\sffamily\hyperlink{#1}{#2}\hfill\textcolor{muted}{#3}}\par\vspace{1pt}}
\begin{document}
\thispagestyle{empty}\pdfbookmark[0]{回归基本功}{cover}
\begin{tikzpicture}[remember picture,overlay]
\fill[bookbg] (current page.south west) rectangle (current page.north east);
\node[anchor=south east,inner sep=0pt] at ([xshift=0cm,yshift=0cm]current page.south east) {\includegraphics[width=18.72cm]{../release/media/fire.jpg}};
\end{tikzpicture}
\color{white}\sffamily
{\Large BACK TO BASICS \hfill 跨学科读本 \quad 01}\par\vspace{14mm}
{\fontsize{46}{55}\selectfont\bfseries 回归基本功\par}\vspace{5mm}
{\fontsize{18}{25}\selectfont 从一只旋钮到五十六个方向\par}
\vspace{5mm}{\large\color{orange!55!white}336 节课 \quad / \quad 104 个图表实验 \quad / \quad 56 道跨科案例\par}
\clearpage\color{ink}\rmfamily
'''
out=[pre]
def leaf(a,head,title,body,lv=2,bookmark=None,chap=None):
 if chap:out.append(r'\def\chapid{'+chap[0]+r'}\def\unitname{'+tx(chap[1])+'}')
 out.append(r'\hypertarget{'+a+r'}{}\pdfbookmark['+str(lv)+']{'+tx(bookmark or title)+'}{mark'+a+'}\n'+r'\begin{leaf}\ttl{'+tx(head)+'}{'+tx(title)+'}\n'+body+'\n'+r'\end{leaf}\clearpage'+'\n')
def ask(t):return r'\ask{'+tx(t)+'}'
def sub(t):return r'\sub{'+tx(t)+'}'
def row(a,t,p):return r'\row{'+a+'}{'+tx(t)+'}{'+str(p)+'}'
leaf('intro','开篇  /  钻木取火一班','“按一下就着。”',r'''
毕业照上，大家穿着学士服，手里还捧着刚用熟的木钻。到了面试现场，对面掏出打火机。按一下，火就着了。

我第一次看到这个梗，觉得好笑。后来请 AI 帮忙画电路板，我想起了那张毕业照。如果一只电阻从一千欧换成十万欧，软件照样能画出一张漂亮的图。我能看出哪里可能出问题吗？
\sub{先让一只电阻说话}
把电容想成一个会慢慢充起来的小水箱。电阻限制流进来的速度。假设电容是 1 微法，理想电压源经过 1 千欧电阻给它充电。只改变电阻，其他条件全部保持不变。
\eqb{\tau=RC=10^3\times 10^{-6}\ \mathrm{s}=1\ \mathrm{ms}}
接通后等 1 毫秒，电容端电压走完了最终变化量的约 63\%。把电阻换成 100 千欧，时间常数就变成 100 毫秒。再等同样的 1 毫秒，它只走了约 1\%。你拿到的第一张图和第二张图，看起来可能只差两个零。
\sub{这一刻，你知道该问 AI 什么了}
“采样时刻是哪一刻？那时候信号离目标还差多远？把电容的误差也算进去，最后一次采样还来得及吗？”同样一只打火机，你已经知道在哪里检查它是不是真的点着了。
\ask{先给自己留一个问题。假如把这条曲线搬进游戏，为什么每帧追上剩余距离的十分之一，会让高刷新率玩家的镜头跟得更紧？第 3 页可以动手算。}
\little{书名借了游戏里的一个梗。页面和插画是独立创作，项目与游戏官方无关。书中的工程、医学与市场算例只用于学习模型及其边界。}
''',0,chap=('home','写在前面'))
leaf('home','读法  /  先试一道题','一个公式，三种眼光',r'''
每次只做一件事。先猜一个数，算一次，改掉一个条件，再想想原来的答案为什么会失效。
\sub{程序员看更新，控制工程师看误差}
每一帧，旧位置是 $x$，固定目标是 $u$。镜头向目标挪动剩余距离的十分之一。起点是 0，目标是 100，前两步的位置就是 10 和 19。最省事的算法是跟踪“还差多少”。
\eqb{x_{k+1}=x_k+0.1(u-x_k),\qquad u-x_n=100(0.9)^n}
一秒走 30 帧，差约 4.24。走 60 帧，差约 0.18。要让两种设备一秒后停在同一位置，就按时间算比例。让每次保留的误差为 $\exp(-\Delta t/\tau)$。两段时间的指数因子相乘，等价于时间相加。上一页的电容也遵守这条规律。
\sub{点击分卷名开始读}
''' + ''.join(row('part'+str(i),('共同基础 · 12 组，48 门课' if not i else f'{8*i-7:02d}–{8*i:02d}  '+block[i-1]),str(i+4)) for i in range(8)) +r'''
\little{页脚可返回总目或本章导读。绿色文字可点击。B 表示基础篇，U 表示分科篇。三项交互演示可以在网页上直接操作。}
\ask{'''+url(web+'labs/dial.html','先玩旋钮')+r'\qquad '+url(web+'labs/state.html','对照室温曲线')+r'\qquad '+url(web+'labs/draft.html','动手验证一首诗')+r'\qquad '+url(gh,'GitHub 项目')+'}',0,chap=('home','总目'))
J=[
('“我只动了一个旋钮。”','“那为什么牵出了十二组课？”','转过一个角度，传感器先把它变成电压，程序读成数字，屏幕把数字画回一根指针，最后还得由眼睛判断是否到位。每组四门课，各配一节计算实验。'),
('“模型猜对了，为什么还慢？”','“你把验证和搬运的时间也算了吗？”','从字节数开始估算速度，再看投机解码如何用一轮验证替代多次串行生成。把同样的时间预算交给循环模型，思考多算一轮能换来什么。'),
('“芯片会思考吗？”','“等等，先看看哪一拍的数据没到。”','一个信号从电路进入寄存器，再进入模型。继续往前走，我们会遇见另一个问题。信号被多个模块共享，和人感到自己看见了什么，中间还缺什么证据？'),
('“我只让助手写一封信。”','“那为什么发件箱里也有一封？”','接口上的承诺要落到权限、版本、时限和复核记录上。测量链也一样，每经过一层，都要知道什么被保留，什么可能失真。'),
('“一万张图，样本够多了吧？”','“先数一数这些图来自几个人。”','把图像、时间序列和历史抄本放在一起看。独立证据的数量常常远小于眼前的文件数。学会先画来源关系，再谈泛化和预测。'),
('“画面每秒一百二十帧。”','“那球怎么穿墙了？”','更新物理世界和把它画在屏幕上，是两套时钟。关卡、界面、镜头和空间的设计，都要考虑人最后看到、听到和感受到什么。'),
('“散热器换大了，开机凉快多了！”','“你等到稳态再量一次。”','在机械和热系统里，瞬时变化与长期平衡常由不同的量决定。给模型加上时间轴，也给自己的判断加上观察窗口。'),
('“两幅图长得一样。”','“换个角度量，还一样吗？”','仿真、光学、量子测量和科学论证会从不同角度追问同一件事。两套解释眼下都合用，下一次测量应该安排在哪里，才可能把它们分开？')]
def cameo(n,side):
 return r'\begin{tikzpicture}[baseline=(current bounding box.center)]\path[clip] (0,0) rectangle ('+str(side)+','+str(side)+r');\node[inner sep=0pt,anchor=north west] at (%.3f,%.3f) {\includegraphics[width=%.3fcm]{../release/media/series.jpg}};\end{tikzpicture}'%(-side*(n%3),side*(1+n//3),side*3)
for i,(q,a,detail) in enumerate(J):
 group=[d for d in D if d['group']==(['共同基础']+block)[i]]
 title=group[0]['group']
 txt=r'\noindent\begin{minipage}[c]{.232\linewidth}'+cameo(i,3.69)+r'\end{minipage}\hfill\begin{minipage}[c]{.744\linewidth}{\sffamily\bfseries\color{rust}'+q+r'\par '+a+r'\par}\vspace{2mm}\little{'+detail+r'}\end{minipage}\par\vspace{3mm}'+'\n'
 for d in group:
  txt+=row(d['id'],d['id'].upper()+'　'+d['title'],d['start'])+'\n'
  if i:txt+=r'\little{'+tx('　　'+d['case'][0]+'　 /  '+d['ex'][0]['head'])+'}\n'
 txt+=sub('练习建议')+tx(['第一次只玩一次旋钮。用一张纸写出输入、输出和中间状态。学完再画一次，看看第二张图比第一张多了什么。','给同一段文字做两张表，一张按位置列出草稿能否接受，另一张记录时间和字节。指出二者为什么不能互相替代。','在纸面电路上圈出一个测量点，列清单位、范围、采样时刻与容差。换成人的按键反应，也写一张这样的表。','画一条从传感器到服务输出的路径。人为延迟一段数据，再撤销一项委托，分别观察谁能先发现问题。','把原始记录与复印件剪成卡片，再按共同来源分堆。认真数一遍，这个做法如何改变你对样本规模的判断？','给一个按钮做三种版本，只改反馈延迟。记录完成速度和误操作，再看你的偏好与记录是否一致。','对同一个装置画两张图，一张看有限时间内的变化，一张看平衡。别让第一张图替代第二张。','给现有解释找一个竞争者，写下两者预测真正分叉的条件。这会成为下一次实验的起点。'][i])
 leaf('part'+str(i),f'目录  /  {i:02d}     '+('FOUNDATIONS' if not i else 'FIELD NOTES'),title,txt,0,chap=('home','分卷目录'))
def plot(z):
 X,Y=z['x'],z['lines'];v=sum([l for t,l in Y],[])
 lo,hi=min(v),max(v)
 if lo==hi:hi+=1
 H=hi-lo
 px=lambda x:1.45+(x-X[0])*12/(X[-1]-X[0])
 py=lambda v:.85+(v-lo)*3.32/H
 a=[r'\begin{center}\begin{adjustbox}{max width=.982\linewidth}\begin{tikzpicture}[font=\sffamily\small,text=ink]']
 a+=[r'\node[anchor=west] at (0,4.80) {'+tx(z['yname'])+'};',r'\node at (7.45,-.12) {'+tx(z['xname'])+'};']
 for j in range(5):
  val=lo+H*j/4;y=py(val)
  a+=[f'\\draw[muted!22] (1.45,{y})--(13.45,{y});\\node[anchor=east] at (1.42,{y}) {{'+tx('%0.4g'%val)+'};']
 prev=-10
 for j,x in enumerate(X):
  p=px(x)
  if j!=len(X)-1 and (p-prev<1.15 or px(X[-1])-p<1.1):continue
  prev=p;a.append(f'\\node at ({p:.4f},.35) {{'+tx('%g'%x)+'};')
 for j,(name,vals) in enumerate(Y):
  color=['teal','rust'][j];style=color+(',dashed' if j else '')
  x=5+j*4.65
  a.append(f'\\draw[very thick,{style}] ({x},4.8)--++(.69,0) node[right,text={color}] {{'+tx(name)+'};')
  a.append(r'\draw[very thick,'+style+'] '+'--'.join(f'({px(x):.4f},{py(y):.4f})' for x,y in zip(X,vals))+';')
  for x,y in zip(X,vals):
   a.append(f'\\fill[{color}] ({px(x):.4f},{py(y):.4f}) '+('++(-.06,-.06) rectangle ++(.12,.12);' if j else 'circle (2pt);'))
 a+=[r'\end{tikzpicture}\end{adjustbox}\end{center}']
 return '\n'.join(a)
for d in D:
 cid=d['id'];uc=cid.upper()
 title=d['title'];parts=seq(d);n=d['no']
 if cid in ('b01','u01','u09','u17','u25','u33','u41','u49'):
  out.append(r'\bookmarksetup{startatroot}\bookmark[dest='+cid+',level=0]{'+tx(d['group'])+'}\n')
 txt=ask(d['q'])
 if d['case']:
  txt+=sub('先试一道题　/　'+d['case'][0])+tx(d['case'][2])
  txt+=sub('本章课表')+'\n'
  for i,e in enumerate(parts,1):txt+=row(cid+'-'+str(i),str(i).zfill(2)+'　'+('图表实验 · ' if e[0]=='实验' else '')+hd(e),d['start']+i)+'\n'
  txt+=sub('继续探索')+r'\little{'+tx('　 / 　'.join(d['topics']))+'}'
  if d['project']:txt+=tx(d['project'])+'\n'
  txt+=sub('沿着原文读')
  for nm,link,descr in d['links']:txt+=r'\little{'+url(link,nm)+'　'+tx(descr)+'}\n'
  linkid='u'+d['case'][3]
  txt+=r'\par '+ln(linkid,'换个领域 → '+names[int(linkid[1:])-1])+r'\hfill '+url(web+'#'+cid,'在线阅读本章')
 else:
  for j,(t,e) in enumerate(zip(d['topics'],d['extra'])):
   txt+=sub(('基础' if j<3 else '进阶')+f' {j+1}　'+t)+tx(e)
   for k in [j*2+1,j*2+2]:
    p=parts[k-1]
    txt+=row(cid+'-'+str(k),p[0]+'　'+hd(p),str(d['start']+k))
  txt+=ask(d['project'])+r'\par '+r'\quad '.join(ln('u'+c,'U'+c+' '+names[int(c)-1]) for c in d['cross'][:2])
 leaf(cid,uc+'  /  章节导读',title,txt,1,uc+' '+title,(cid,uc+'　'+(names[n-1] if d['case'] else title)))
 for j,(typ,x) in enumerate(parts,1):
  ident=cid+'-'+str(j)
  if typ=='讲义':
   name,q,why,m,calc,trial,quiz,ans=x
   txt=ask(q)+sub('先从直觉开始')+tx(why)+r'\eqb{'+normal(m)+'}'+sub('把数字代进去')+tx(calc)+sub('换个条件试试')+tx(trial)+r'\par\vspace{5pt}'+ask('自测　'+quiz)+r'\par\vspace{3pt}\sectag{对答案}　'+tx(ans)
  else:
   name=x['head'];a,b,g,h=x['text']
   txt=tx(x['intro'])+plot(x)+sub('复算一个点')+tx(a)+sub('从图里能读出什么')+tx(b)+sub('改变一个条件')+tx(g)+r'\par\vspace{3pt}'+ask('换个领域　'+h)+r'\par\hfill '+url(web+'#'+ident,'在线拖动采样点 →')
  leaf(ident,uc+f'  /  {j:02d}    '+('一步一步算' if typ=='讲义' else '图表实验'),name,txt,2)
leaf('review','结课练习  /  第一次读完之后','合上书，给自己出一道题',r'''
\noindent\begin{minipage}[c]{.29\linewidth}'''+cameo(8,4.55)+r'''\end{minipage}\hfill\begin{minipage}[c]{.66\linewidth}\sffamily
\textbf{“书架快装不下了。”}\par
\textcolor{rust}{“那挑一页，试着讲给别人听。”}\par
你现在有一只旋钮、一块虚拟电路板和一段采样代码。请用一页纸向下一位读者解释一个看似简单的故障。
\end{minipage}
\sub{给你四个数}
屏幕希望每 10 毫秒读一次位置。滤波器只含一只 10 千欧的电阻与一只 1 微法的电容。先假定信号源理想，测量不会改变电路，转动等价于一次向上的阶跃。希望指针在 30 毫秒内走完距离的 95\%。
\sub{先猜，再验证}
AI 说，三个时间常数已经够了。你打算怎样核验？如果采样程序恰好先读数，随后旋钮才转动，你会不会刚好错过一次更新？如果换成 20 毫秒读一次，哪一部分的响应变了？
\sub{一份可复查的答案}
$\tau=RC=10$ 毫秒，理想连续响应走到 95\% 需要 $-\tau\ln 0.05\approx29.96$ 毫秒。从零时刻对齐、每 10 毫秒采样，第三个非零采样点刚好看见达标。每 20 毫秒采样，第一次确认要等到 40 毫秒。若阶跃与采样不同步，还会多等不足一个采样周期。电压轨迹没改，观测时间改了。
\ask{把这个例子讲清楚，要同时分开物理时间、数值步长与观察时刻。再给它增加一次显示刷新，画出最早和最晚可见的时刻。最后写一条能推翻你答案的实验记录。}
\little{版本 1.0　/　教学示例与图表采用题设数据、解析计算或仿真。AI 协助写作与制图，未经过教材同行评审。请按章号反馈可复算的错误。参考资料用于进一步阅读，章内自拟例题不代表原论文实验结果。}
'''+url(gh+'/issues','报告勘误')+r'\qquad '+url(web,'在线读本')+r'\qquad '+ln('home','返回总目'),0,chap=('home','结课练习'))
pn+=1
out.append(r'\end{document}')
print('expected pages',pn-1)
P('build/book.tex').write_text('\n'.join(out))
