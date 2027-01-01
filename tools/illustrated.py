"""Four self-contained visual lessons. The art supplies the scene, TikZ specifies the math."""
from pathlib import Path as P
from stamp import stamp
from pypdf import PdfReader
import re,subprocess as sp,os
out=P('build/illustrated')
out.mkdir(parents=True,exist_ok=True)
P('build/editions').mkdir(parents=True,exist_ok=True)
pre=P('src/previous/tracks/pre').read_text().split(r'\begin{document}')[0]
pre=pre.replace('Path=@CJKFONT@/','Path='+os.path.join(os.path.expanduser(os.getenv('CJK_FONT_DIR','~/Library/Fonts')),''))
pre=pre.replace('从状态空间到生成模型 · 五条主线增订版','回归基本功 · 四幅图，四个问题').replace('AI Control Notes','Back to Basics')
pre=pre.replace('12}{19.2','13.1}{20.6').replace('left=21mm,right=21mm,top=22mm,bottom=22mm','left=19mm,right=19mm,top=18mm,bottom=19mm')
pre+=r'''
\definecolor{sun}{HTML}{F6BE41}\definecolor{gold}{HTML}{93610E}
\definecolor{plum}{HTML}{654483}\definecolor{tint}{HTML}{F3EFF8}
\definecolor{aqua}{HTML}{D5EDE9}\definecolor{sky}{HTML}{3074A2}
\def\home{https://chenyang1999.github.io/BackToBasics/}
\def\book{https://chenyang1999.github.io/BackToBasics/Discrete.pdf}
\fancyhf{}
\fancyhead[L]{\sffamily\small\color{teal}回归基本功\qquad\color{muted}四幅图，四个问题}
\fancyhead[R]{\sffamily\small\color{ink}数学基础　 /　 看图解题}
\fancyfoot[L]{\small\sffamily\href{\home}{系列读本}\quad\textcolor{muted}{/}\quad
\href{https://github.com/chenyang1999/BackToBasics}{源文件与许可}\quad\textcolor{muted}{/}\quad\textcolor{muted}{AI 情境插画 · 教学设定}}
\fancyfoot[R]{\small\sffamily\color{teal}\thepage\quad/\quad4}
\newcommand\beginpic[4]{\pdfbookmark[0]{#2}{p#1}
\begin{leaf}{\sffamily\small\bfseries\color{#3}0#1\qquad #4\par}\vspace{2pt}
{\sffamily\bfseries\fontsize{22}{27}\selectfont #2\par}\vspace{4pt}
\includegraphics[width=\linewidth]{../../assets/discrete/art#1.jpg}\par\vspace{4pt}}
\newcommand\boxpic[1]{\par\smallskip\begin{adjustbox}{width=\linewidth}\begin{tikzpicture}[font=\sffamily\fontsize{11.3}{15.5}\selectfont,text=ink,>=Stealth,line width=.85pt]#1\end{tikzpicture}\end{adjustbox}\par\smallskip}
\newcommand\closepic[3]{\par\smallskip{\sffamily\color{teal}#1\par}
\vspace{1pt}#2\par\vspace{4pt}{\sffamily\small #3\par}\end{leaf}\clearpage}
\newcommand\readbook[2]{\href{\book\#page=#1}{#2\quad$\longrightarrow$}}
\begin{document}
'''
pages=r'''
\beginpic{1}{一座石桥和两座吊桥，你走哪边？}{plum}{离散结构　 /　 一条路的两种长度}
小猩猩要拿到右边那颗星。第一次玩，过一座桥就交一枚金币。第二次玩，过桥免费，却要抢时间。桥外的路，两边都走得一样久。
\boxpic{
\fill[tint,rounded corners=4pt] (0,0) rectangle (10.2,4.1);
\fill[mist,rounded corners=4pt] (10.42,0) rectangle (16.8,4.1);
\node[plum,anchor=west] at (.22,3.68) {把岔口、落脚处和终点留下};
\draw[plum,line width=1.8pt] (1.2,2.1) .. controls (2.9,3.12) and (7.3,3.12) .. (9,2.1);
\draw[teal,line width=1.8pt,densely dashed] (1.2,2.1) -- (5.1,.97) -- (9,2.1);
\foreach \x/\y/\l in {1.2/2.1/起点,5.1/.97/小岛,9/2.1/终点}{
\node[draw=ink,fill=white,inner sep=5pt,rounded corners=3pt] at (\x,\y) {\l};}
\node[plum,fill=tint,inner sep=2pt] at (5.1,2.86) {石桥 9 秒};
\foreach \x in {2.7,7.5} \node[teal] at (\x,.81) {3 秒};
\foreach \x/\v in {11.6/路线,13.7/过桥费,15.7/用时}{\node[muted] at (\x,3.4) {\v};}
\draw[muted!38](10.75,2.92)--(16.52,2.92);
\node[plum] at (11.6,2.18){上路};\node[plum,font=\sffamily\bfseries] at (13.7,2.18){1 枚};\node at (15.7,2.18){9 秒};
\node[teal] at (11.6,1.15){下路};\node at (13.7,1.15){2 枚};\node[teal,font=\sffamily\bfseries] at (15.7,1.15){6 秒};
}
\sub{“最短”这个词，还少了一个单位}
按金币算，上路只花一枚，省了一枚。按秒算，下路是 $3+3=6$ 秒，比石桥快了 $9-6=3$ 秒。路没变，你给每段路记的数变了。图论里把这个数叫作边的\textbf{权重}。把沿途的权重加起来，才知道这条路到底有多长。
\closepic{如果小岛上的门要等四秒才开呢？}{把等待时间也记进账里。下路变成 $3+4+3=10$ 秒，上路反而快一秒。让程序找最短路之前，先告诉它等门的时间记在哪里。}{\readbook{132}{回到第 9 章，试着给旋钮加两条捷径}}
\beginpic{2}{十个熟手赢了八个，赢家里却多是新手？}{gold}{概率模型　 /　 换一个分母}
每个人只玩一局，赢了放一张黄签，输了放一张绿签。签背写着新手或熟手。十个熟手赢了八个，九十个新手赢了十八个。现在从所有黄签里随机抽一张。
\boxpic{
\fill[mist,rounded corners=4pt](0,0) rectangle (10.65,4.2);
\fill[sun!17,rounded corners=4pt](10.86,0) rectangle (16.8,4.2);
\node[anchor=west] at (.25,3.74){全体 100 人};
\foreach \j in {0,...,9}{\foreach \i in {0,...,9}{
\pgfmathtruncatemacro{\success}{(\j==0 && \i<8)||(\j>0&&\i<2)}
\ifnum\success=1 \filldraw[fill=sun,draw=gold,line width=.42pt] (.62+.317*\i,3.18-.302*\j) circle (.114);
\else\draw[teal,line width=.8pt] (.62+.317*\i,3.18-.302*\j) circle (.097);\fi}}
\draw[muted,densely dashed] (.4,3.03)--(3.69,3.03);
\draw[gold] (3.64,3.2) -- (4.04,3.2);\node[anchor=west] at (4.08,3.2){首行　熟手赢了 $8/10$};
\draw[teal] (3.64,2.82)--(3.81,2.82)--(3.81,.39)--(3.64,.39);
\node[anchor=west] at (4.08,2.14){其余　新手赢了 $18/90$};
\node[anchor=west,muted] at (4.08,.94){实心胜，空心负};
\node[gold] at (13.83,3.62){只留下 26 张黄签};
\foreach \i in {0,...,25}{
\pgfmathtruncatemacro{\k}{mod(\i,13)}
\pgfmathtruncatemacro{\r}{floor(\i/13)}
\ifnum\i<8\fill[gold] (11.50+.386*\k,2.76-.5*\r) circle (.136);\else\fill[sun] (11.50+.386*\k,2.76-.5*\r) rectangle ++(.253,.253);\fi}
\node[gold] at (13.83,1.55){圆点为熟手，方块为新手};
\node[font=\sffamily\bfseries] at (13.83,.64){熟手占 $8/26\approx30.8\%$};
}
\sub{为什么两个分数都用了八？}
圈住那些“既是熟手又赢了”的人，两次圈出来的都是同样八个人。先知道身份，你只能在十个熟手里找。先知道结果，就得把十八个赢了的新手也请回来。
\eqb{P(\text{赢}\mid\text{熟手})=\frac{8}{10},\qquad P(\text{熟手}\mid\text{赢})=\frac{8}{8+18}}
\closepic{熟手和新手各来五十人，组内胜率照旧呢？}{熟手赢四十人，新手赢十人。抽到黄签时，背面写着熟手的机会就变成了 $40/(40+10)=80\%$。这次两个分数碰巧一样大。}{\readbook{239}{回到第 16 章，从格子推到贝叶斯公式}}
\beginpic{3}{右边多赢了四十局，就值得加光圈吗？}{teal}{实验设计　 /　 让数据回答事先定好的问题}
如果先玩左边，再玩右边，你可能只是在第二次更熟练了。换个办法，给八百位新玩家随机分组，每组四百人，每人只玩自己分到的版本，记录第一局是否通过。
\boxpic{
\fill[mist,rounded corners=4pt](0,0) rectangle (7.25,4);
\fill[pale,rounded corners=4pt](7.48,0) rectangle (16.8,4);
\node[anchor=west] at (.2,3.53){首次通过人数};
\foreach \y/\l/\w/\v/\c in {2.52/A/2/200/sky,1.44/B/2.4/240/teal}{
\node at (.54,\y){\l};
\fill[ink!12](1,\y-.19) rectangle (5,\y+.19);
\fill[\c](1,\y-.19) rectangle (1+\w,\y+.19);
\node[anchor=west] at (5.12,\y){$\v/400$};}
\node[muted] at (3.62,.51){A 无灯　　B 有灯};
\node[anchor=west] at (7.66,3.53){提升幅度及其近似 95\% 置信区间};
\draw[muted,->] (8.18,1.32)--(16.29,1.32);
\foreach \x/\t in {8.30/0,10.20/5,12.10/10,14/15,15.9/20}{
\draw[muted] (\x,1.32)--++(0,-.09) node[below]{\t};}
\draw[rust,dashed] (10.2,1.35)--(10.2,2.82) node[above]{门槛};
\draw[teal,line width=1.7pt] (9.4932,2.04)--(14.7068,2.04);
\draw[teal] (9.4932,1.88)--++(0,.32) node[above left=-1pt]{3.14};
\draw[teal] (14.7068,1.88)--++(0,.32) node[above]{16.86};
\fill[teal] (12.1,2.04) circle (.10) node[above=3pt]{10};
\node[muted] at (12.1,.33){单位为百分点};}
\sub{只看中间的点，还是看整条线？}
两版的首次通关率是 $200/400=50\%$ 和 $240/400=60\%$，相差十个百分点。事先约好，只有区间下端也超过五个百分点才推广。按独立两组的正态近似，先估计这个差的标准误，也就是重复抽样时差值通常会波动多大。
\eqb{\sqrt{\frac{0.5\times0.5}{400}+\frac{0.6\times0.4}{400}}=0.035}
\closepic{线段跨过了五，却没跨过零。这说明什么？}{正态曲线中间约 95\% 的面积落在正负 1.96 个标准差之间。区间下端为 $0.10-1.96\times0.035=0.0314$。数据支持光圈有帮助，但提升也可能只有四个百分点。按约定暂缓推广。}{\readbook{550}{回到第 36 章，复算检验和区间}\qquad\href{\home labs/ab.html}{改变样本量再试一次}}
\beginpic{4}{机械臂每次只走剩下的一半，能放准吗？}{rust}{跨到控制论　 /　 从一行更新读懂反馈}
先让机械臂只沿一条直线移动。方块中心离靶心还有 8 厘米，进入 1 厘米以内就算对准，刚好 1 厘米也算。相机每秒拍 20 帧，每拍一帧，控制器就让夹爪走完剩余距离的一半。先假设测量准确，动作在下一帧之前完成。
\boxpic{
\fill[mist,rounded corners=4pt] (0,0) rectangle (9.14,4.45);
\fill[rust!7,rounded corners=4pt] (9.36,0) rectangle (16.8,4.45);
\node[anchor=west] at (.22,4.02){相机读到的距离（厘米）};
\fill[teal!16] (.82,.86) rectangle (8.75,1.155);
\draw[teal,dashed](.82,1.155)--(8.78,1.155);
\node[teal,anchor=west] at (.85,1.49){验收线};
\draw[muted,->] (.82,.86)--(8.84,.86);
\draw[muted,->] (.82,.86)--(.82,3.66);
\draw[thick,rust] (1.26,3.22)--(3.04,2.04)--(4.82,1.45)--(6.6,1.155)--(8.38,1.0075);
\foreach \x/\y/\v/\z in {1.26/3.22/8/0,3.04/2.04/4/50,4.82/1.45/2/100,6.6/1.155/1/150,8.38/1.0075/0.5/200}{
\fill[rust] (\x,\y) circle (.078) node[above=1pt]{\v};
\node[muted] at (\x,.52){\z};}
\node[muted] at (7.12,3.4){横轴为毫秒};
\node[anchor=west] at (9.62,4.02){每轮都重新看一次};
\foreach \x/\l in {10.67/测距离,13.08/算一半,15.49/移动}{
\node[draw=rust,fill=white,rounded corners=3pt,minimum width=1.86cm,minimum height=.83cm] at (\x,2.79){\l};}
\draw[->,rust](11.61,2.79)--(12.12,2.79);
\draw[->,rust](14.02,2.79)--(14.53,2.79);
\draw[->,rust,rounded corners=4pt](15.49,2.35)--(15.49,1.63)--(10.67,1.63)--(10.67,2.35);
\node[rust] at (13.08,.86){下一帧测量新的距离};}
\sub{每次只走一半，三次也够了}
把第 $k$ 帧读到的距离记作 $e_k$。下一次看到的距离，等于这次的距离减去刚走过的那一半。下标 $k+1$ 就像数组里的下一项。
\eqb{e_{k+1}=e_k-\tfrac12 e_k=\tfrac12 e_k,\qquad e_3=8\times(\tfrac12)^3=1}
\closepic{第一帧记作零时刻，需要等多久？}{两帧相隔 $1/20$ 秒，即 50 毫秒。三次更新共 150 毫秒。若改成严格小于 1 厘米，就要等到 200 毫秒。算整机成功率时，每次搬运只记一个结果。}{\href{\home control.html\#control/robot}{打开机器人分支，继续看传感器和反馈}}
\end{document}
'''
(out/'guide.tex').write_text(pre+pages)
for _ in range(2):
 with open(out/'pass.txt','w') as f:
  sp.run(['xelatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','guide.tex'],cwd=out,stdout=f,check=True)
log=(out/'guide.log').read_text()
assert not re.search(r'Overfull|Missing character|Undefined control',log)
pdf=P('build/editions/Illustrated-Atlas.pdf')
stamp(out/'guide.pdf',pdf)
assert len(PdfReader(pdf).pages)==4
print(pdf)
