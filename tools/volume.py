from common import P,json,gh,web,dlab,re
import os,sys
def tx(t):
 table={'&':r'\&','%':r'\%','#':r'\#','_':r'\_','$':r'\$','{':r'\{','}':r'\}','~':r'\textasciitilde{}','−':r'\ensuremath{-}','π':r'\ensuremath{\pi}','<':r'\textless{}','>':r'\textgreater{}'}
 table['₀']=r'\ensuremath{{}_0}'
 for i,v in zip('∃∅∈∧∨∩∪⊆∀⇒⇔¬','exists varnothing in land lor cap cup subseteq forall Rightarrow Leftrightarrow neg'.split()):table[i]=r'\ensuremath{'+chr(92)+v+'}'
 for i,macro in zip('ΩωλμσρΦαβχδθγΔετΣ','Omega omega lambda mu sigma rho Phi alpha beta chi delta theta gamma Delta varepsilon tau Sigma'.split()):table[i]='\\ensuremath{\\'+macro+'}'
 return ''.join(table.get(i,i) for i in str(t))
def url(u,n):return r'\href{'+u.replace('%',r'\%').replace('#',r'\#')+'}{'+tx(n)+'}'
def ln(a,t):return r'\hyperlink{'+a+'}{'+tx(t)+'}'
def leaf(a,head,title,body,lv=2,bookmark=None,chap=None):
 if chap:out.append(r'\def\chapid{'+chap[0]+r'}\def\unitname{'+tx(chap[1])+'}')
 out.append(r'\hypertarget{'+a+r'}{}\pdfbookmark['+str(lv)+']{'+tx(bookmark or title)+'}{mark'+a+'}\n'+r'\begin{leaf}\ttl{'+tx(head)+'}{'+tx(title)+'}\n'+body+'\n'+r'\end{leaf}\clearpage'+'\n')
def ask(t):return r'\ask{'+tx(t)+'}'
def sub(t):return r'\sub{'+tx(t)+'}'
def row(a,t,p):return r'\row{'+a+'}{'+tx(t)+'}{'+str(p)+'}'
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
  if j!=len(X)-1 and (p-prev<1.25 or px(X[-1])-p<1.2):continue
  prev=p;a.append(f'\\node at ({p:.4f},.35) {{'+tx('%g'%x)+'};')
 for j,(name,vals) in enumerate(Y):
  color=['teal','rust'][j];style=color+(',dashed' if j else '')
  x=2+j*6.6
  a.append(f'\\draw[very thick,{style}] ({x},5.55)--++(.69,0) node[right,text={color}] {{'+tx(name)+'};')
  a.append(r'\draw[very thick,'+style+'] '+'--'.join(f'({px(x):.4f},{py(y):.4f})' for x,y in zip(X,vals))+';')
  for x,y in zip(X,vals):
   a.append(f'\\fill[{color}] ({px(x):.4f},{py(y):.4f}) '+('++(-.06,-.06) rectangle ++(.12,.12);' if j else 'circle (2pt);'))
 a+=[r'\end{tikzpicture}\end{adjustbox}\end{center}']
 return '\n'.join(a)
root=P('src/discrete')
dst=P('build/vol')
sample='--sample' in sys.argv
preview='--proof' in sys.argv or sample
def arr(p):return [r.strip().split('|') for r in p.read_text().splitlines() if r.strip()]
ex={a[0]:a[1:] for p in root.glob('extra*.txt') for a in arr(p)}
steps={int(a[0]):a for p in root.glob('steps*.txt') for a in arr(p)}
assert len(steps)==18 and all(len(a)==12 for a in steps.values())
def qm(t):
 t=t.strip()
 return t if t.endswith('？') else t+'？'
chaps={}
for p in sorted(root.glob('[0-9][0-9].txt')):
 if sample and p.stem!="01":continue
 if not p.with_suffix('.q').exists():continue
 n=int(p.stem);book=arr(p);q=arr(p.with_suffix('.q'))
 assert ''.join(a[0] for a in book)=='H'+'ABC'*4+'GE',n
 assert [len(a) for a in book]==[4]+[8]*12+[10,8],(n,[len(a) for a in book])
 assert len(q)==4 and all(len(j)==3 for j in q),n
 for k,a in enumerate(book[1:13]):
  title=q[k//3][k%3]
  a[1]=qm(a[1] if title=='=' else title)
 chaps[n]=book
if not preview:assert len(chaps)==36,len(chaps)
captions=json.loads((dst/'fig/captions.json').read_text())
if not preview:assert len(captions)==288 and len(ex)==144
def cameo(n,side):
 b=(n-1)//12+1;i=(n-1)%12
 return r'\begin{tikzpicture}[baseline=(current bounding box.center)]\path[clip] (0,0) rectangle ('+str(side)+','+str(side)+r');\node[inner sep=0pt,anchor=north west] at (%.3f,%.3f) {\includegraphics[width=%.3fcm]{../../assets/discrete/%s.jpg}};\end{tikzpicture}'%(-side*(i%3),side*(1+i//3),side*3,b)
def paragraph(*s):return '\n\n'.join(tx(t) for t in s)+'\n'
def eq(e):return r'\eqb{'+e+'}\n'
def subline(t):return r'\little{'+tx(t)+'}\n'
def heading(n):return '第 %02d 章　'%n+chaps[n][0][1]
def page0(n):return (4 if sample else 8)+(n-1)*15+sum(k<n for k in steps)
def label(n):return 'ch%02d'%n
def section(n,i):return label(n)+'s'+str(i)
pre=P('src/previous/tracks/pre').read_text().split(r'\begin{document}')[0]
pre=pre.replace('从状态空间到生成模型 · 五条主线增订版','回归基本功 · 离散结构、概率与实验').replace('AI Control Notes','Back to Basics').replace('从状态空间到生成模型','离散结构、概率与实验').replace(r'AI \quad / \quad CONTROL',r'回归基本功').replace('五条主线增订版',r'\hyperlink{\chapid}{本章导读} \quad / \quad \hyperlink{labhome}{动手实验}').replace('12}{19.2','13.3}{22.5').replace('12.5}{16','14}{20').replace(r'\large$\displaystyle',r'\fontsize{15}{20}\selectfont$\displaystyle')
pre=pre.replace('Path=@CJKFONT@/','Path='+os.path.join(os.path.expanduser(os.getenv('CJK_FONT_DIR','~/Library/Fonts')),''))
pre+=r'''\definecolor{bookbg}{HTML}{021426}
\def\chapid{home}
\newcommand\little[1]{{\sffamily\fontsize{11.3}{16}\selectfont\color{muted}#1\par}}
\newcommand\row[3]{\par\vspace{2pt}{\sffamily\hyperlink{#1}{#2}\hfill\textcolor{muted}{#3}}\par\vspace{1pt}}
\newcommand\step[1]{\par\vspace{2mm}{\color{rust}\sffamily\bfseries #1}\par}
\begin{document}
\thispagestyle{empty}\pdfbookmark[0]{回归基本功 · 离散结构、概率与实验}{cover}
\begin{tikzpicture}[remember picture,overlay]
\fill[bookbg] (current page.south west) rectangle (current page.north east);
\node[anchor=south,inner sep=0pt] at ([yshift=-1.35cm]current page.south) {\includegraphics[width=21cm]{../../assets/discrete/cover.jpg}};
\end{tikzpicture}
\color{white}\sffamily
{\large BACK TO BASICS \hfill 数学基础　/　专题 01}\par\vspace{5mm}
{\fontsize{39}{48}\selectfont\bfseries 回归基本功\par}\vspace{4mm}
{\fontsize{27}{36}\selectfont\bfseries 离散结构、概率与实验\par}
\vspace{1.5mm}{\large\color{orange!55!white}从一局旋钮游戏，到一次可信的对照实验\par}
\clearpage\color{ink}\rmfamily
'''
if sample:
 pre=pre.replace('数学基础　/　专题 01','数学基础　/　第一章试读').replace('从一局旋钮游戏，到一次可信的对照实验','第一章　明明停在青区，怎么没得分？').replace(r'\hyperlink{home}{返回总目}',r'\hyperlink{game}{操作卡}')
out=[pre]
parts=['离散结构','概率模型','统计与实验']
prompts=['程序发出的星星，恰好是玩家应得的吗？','换一种抽法，为什么同一份记录给出不同答案？','新版多赢的几局，真能归功于那道光圈吗？']
leaf('home','写在前面　/　从一个游戏开始','一个按钮，怎么够写一本书？',r'''
你找来两位朋友试玩。小周第一次就过关，收起手柄走了。小林一连输了八回，第九回终于赢了。你把成绩单往群里一发，大家争了起来。
\sub{“两个人最后都赢了，通关率肯定是百分之百。”}
做游戏的人摇摇头。他看到后台总共十局只赢两局，通关率只有五分之一。两个人指着同一份成绩单，连一条数据也没抄错。
\eqb{\frac{2\ \text{位赢过的玩家}}{2\ \text{位玩家}}=100\%,\qquad
\frac{2\ \text{局胜利}}{10\ \text{局游戏}}=20\%}
今天你负责决定要不要给新手多加一道提示。两个数里哪一个有用？先想想，还可以从这份成绩单里读出第三个数吗？
\sub{翻开三篇，看同一个问题怎样一点点变清楚}
'''+''.join(row('part'+str(i),'第'+'一二三'[i]+'篇　'+parts[i],str(i+5))+subline(prompts[i]) for i in range(3))+r'''
\ask{\hyperlink{route}{全书路线}　 /　　\hyperlink{game}{看懂操作卡}　 /　 \hyperlink{ch01}{开始第一章}　 /　\hyperlink{labhome}{做一次小实验}}
\little{本书中的玩家、日志和实验数据均为教学构造。各章会重新设定人数、游戏版本和抽样条件，进入新例子时先看题面。}
''',0,chap=('home','总目'))
if sample:out=out[:1]
leaf('game','操作卡　/　在纸上玩一次','你会给下面哪两次操作发星？',r'''
从左到右写下 0 到 6，把 2、3、4 圈起来。旋钮能把游标挪到任意一格。一次操作留下两个信息，游标最后的位置，以及这一刻确认键有没有按下。
\sub{先定规则，再看程序发的星}
给这张操作卡定一条完整规则。游标落在圈里，同时按下确认，恰好在这时发星。只路过青区不算，卡在边界上算。下表最后一列留给你来填。
\begin{center}\sffamily\renewcommand{\arraystretch}{1.28}
\begin{tabular*}{.93\linewidth}{@{\extracolsep{\fill}}cccl}\toprule
操作 & 格号 & 是否按下 & 你会发星吗 \\ \midrule
甲 & 3 & 否 & \rule{2.2cm}{.4pt}\\
乙 & 2 & 是 & \rule{2.2cm}{.4pt}\\
丙 & 5 & 是 & \rule{2.2cm}{.4pt}\\
丁 & 4 & 是 & \rule{2.2cm}{.4pt}\\\bottomrule
\end{tabular*}\end{center}
\sub{对一下答案}
乙和丁都恰好踩在边上。甲有位置，缺一次按键。丙有按键，位置却差了一格。想试试程序有没有把边界写错，哪两行最值钱？
\ask{如果手上的说明只剩下“得分时一定在青区”，你还敢替乙和丁打包票吗？带着这件事翻到\hyperlink{ch01}{第一章}。}
\little{每节可连读三页。先看图猜答案，翻页把它算出来，再试一个不同的条件。绿色的目录条目和页脚都能点。}
''',0,chap=('ch01' if sample else 'home','操作卡'))
exec(P('tools/frontmap.py').read_text())
from scene import scene
for i in range(0 if sample else 3):
 s=scene(i+1)+r'\par\medskip\includegraphics[width=\linewidth]{map/part'+str(i+1)+r'.pdf}\par'
 s+=r'\begingroup\setlength\parskip{1.1pt}\fontsize{12.6}{20.7}\selectfont '
 for n in range(i*12+1,i*12+13):
  if n not in chaps:continue
  s+=row(label(n),heading(n),page0(n))
  if n%4==0:s+=r'\vspace{2.6mm}'
 s+=r'\endgroup'
 leaf('part'+str(i),'第'+'一二三'[i]+'篇　/　'+parts[i],prompts[i],s,0,parts[i]+' · 目录',('home',parts[i]))
vocab=arr(root/'maps.txt')
for n,book in chaps.items():
 h=book[0];g=book[13];e=book[14];cid=label(n);pn=page0(n);part=(n-1)//12
 if n%12==1:out.append(r'\bookmarksetup{startatroot}\bookmark[dest='+cid+',level=0]{第'+'一二三'[part]+'篇　'+parts[part]+'}\n')
 s=r'\noindent\begin{minipage}[c]{.205\linewidth}'+cameo(n,3.23)+r'\end{minipage}\hfill\begin{minipage}[c]{.773\linewidth}\fontsize{12}{19}\selectfont '+tx(h[2])+r'\end{minipage}\par\vspace{2mm}'
 s+=r'\par\includegraphics[width=\linewidth]{map/detail%02d.pdf}\par{}'%n+subline(h[3])
 s+=r'\par\smallskip\begingroup\setlength\parskip{2pt}\sffamily\fontsize{12.3}{17}\selectfont '
 def chrow(key,title,v):
  return r'\par\hyperlink{'+key+'}{'+tx(title)+r'}\hfill{\color{muted}'+str(v)+'}'
 for k,a in enumerate(book[1:13:3],1):s+=chrow(section(n,k),f'{n}.{k}　'+a[1],pn+3*k-2)
 off=int(n in steps)
 if off:s+=chrow(cid+'d','拆开算　'+steps[n][1],pn+13)
 s+=chrow(cid+'g','看图实验　'+qm(g[1]),pn+13+off)+chrow(cid+'e','合上书，你能答出这三题吗？',pn+14+off)+r'\par\endgroup'
 leaf(cid,parts[part]+'　/　第 %02d 章'%n,h[1],s,1,heading(n),(cid,heading(n)))
 for k,(a,b,d) in enumerate(zip(book[1:13:3],book[2:13:3],book[3:13:3]),1):
  sk=section(n,k);tag=f'{n}.{k}';topic=tag+'　'+vocab[n-1][k-1];fid=str(n*10+k)
  image=(r'\par\medskip\includegraphics[width=\linewidth]{fig/'+fid+r'.pdf}\par'+subline('图 '+tag+'　'+captions[fid])) if fid in captions else r'\vspace{6cm}'
  s=sub(a[2])+paragraph(*a[3:5])+image+sub(a[5])+paragraph(*a[6:])
  leaf(sk,topic+'　/　先看图',a[1],s,2,topic+'　'+a[1])
  bid=fid+'b'
  calc=(r'\par\medskip\includegraphics[width=\linewidth]{fig/'+bid+r'.pdf}\par'+subline('验算　'+captions[bid])) if bid in captions else ''
  s=paragraph(b[2])+eq(b[3])+paragraph(b[4])+eq(b[5])+paragraph(b[6])+calc+ask(b[7])
  leaf(sk+'b',topic+'　/　算一遍',b[1],s,3)
  transfer=(sub('换个场景试一试')+r'\step{'+tx(ex[fid][0])+'}'+paragraph(ex[fid][1])) if fid in ex else ''
  s=paragraph(*d[2:4])+sub(d[4])+paragraph(*d[5:7])+transfer+ask(d[7])+r'\par\medskip '+ln(sk,'回看图 '+tag)+r'\qquad '+ln(sk+'b','对照算例')
  leaf(sk+'c',topic+'　/　换个条件',d[1],s,3)
 if off:
  u=steps[n];s=paragraph(u[2])
  for i in range(4):
   s+=r'\par\begingroup\setlength\fboxsep{8pt}\colorbox{pale}{\makebox[\dimexpr\linewidth-16pt\relax]{\textcolor{teal}{\sffamily\bfseries 0'+str(i+1)+r'}\hfill\begin{adjustbox}{max width=.85\linewidth}\fontsize{15}{21}\selectfont$\displaystyle '+u[3+2*i]+r'$\end{adjustbox}\hfill\quad}}\par\endgroup{}'+paragraph(u[4+2*i])
  s+=ask('验算　'+u[11])
  leaf(cid+'d','第 %02d 章　/　把计算拆开'%n,u[1],s,2)
 z=dlab(g)
 s=paragraph(g[2])+plot(z)+sub('挑一个点，算给自己看')+paragraph(g[8])+ask(g[9])
 leaf(cid+'g','第 %02d 章　/　看图实验'%n,qm(g[1]),s,2)
 s=''.join(sub('0'+str(i+1)+'　'+e[2*i+1])+paragraph(e[2*i+2]) for i in range(3))+ask(e[7])
 if n!=36 and n+1 in chaps:s+=row(label(n+1),'下一章　'+chaps[n+1][0][1],pn+15+off)
 leaf(cid+'e','第 %02d 章　/　带答案的练习'%n,'合上书，你能答出这三题吗？',s,2,'练习与解答')
if sample:exec(P('tools/sampleend.py').read_text())
elif P('tools/endvol.py').exists():exec(P('tools/endvol.py').read_text())
(dst/'chapters.json').write_text(json.dumps([{'n':n,'p':page0(n),'title':a[0][1],'extra':n in steps} for n,a in chaps.items()],ensure_ascii=False))
out.append(r'\end{document}')
(dst/'volume.tex').write_text('\n'.join(out))
print(len(chaps),'chapters',len(captions),'diagrams')
