labs=[('judge','两次测试，认出判分器','先让第 3 格保持松开，再让第 2 格按下。记录两次回答，找出藏起来的程序。','ch01','换一个边界再测，想想第三次测试增加了什么信息。'),('bayes','条件概率与一百个圈','先选“已知通关”，再选“已知按得快”。记下两次被保留的局号，看看谁被换出了分母。','ch16d','把熟练者的比例从 10% 调到 20%，找出赢家里两类人恰好一样多的时刻。'),('ab','光圈实验与区间覆盖率','先跑默认的两组四百人，再把每组增加到八百人。比例不变，哪一项判断变了？','ch36d','切到区间覆盖率，选四人小样本，检查“95%”和真实覆盖率是否相等。')]
s=paragraph('下方绿色标题可以打开交互页。离线时用配套资料中的三个 HTML 文件也能玩。先把答案写在纸上，改变一个条件再看图。')
for i,(path,title,a,c,b) in enumerate(labs,1):
 s+=r'\sub{'+url(web+'labs/'+path+'.html',str(i)+'　'+title)+'}'+paragraph(a)+subline(b+'　')+ln(c,'回看书中例题')+r'\par'
s+=ask('后面三页分别演示排除候选、计算后验和比较区间。最后还有两段用 Python 标准库复算数字的例子。')
s+=r'\par '+ln('ix1','查概念')+r'\qquad'+ln('rr1','查参考书')+r'\qquad'+url(gh,'项目与源代码')
leaf('labhome','附录 A　/　边读边改','改掉一个条件，哪一步会先变？',s,0,chap=('labhome','交互式实验'))
exec(P('tools/sampleend.py').read_text().replace("'labhome','纸笔实验","'labjudge','纸笔实验").replace('从头','从头').replace('这是第一章的最后一道题。','').replace('这就是第一章的最后一道题。','').replace('下一章要问，查过多少行才敢说','再想一步，查过多少行才敢说'))
leaf('labprob','附录 A　/　概率实验','赢家里，什么时候刚好一半是熟练者？',r'''
通关条件固定。每十位熟练者平均八位赢，每十位新手平均两位赢。先别管分数，把一百个名额划成两份，使两边预期能赢的人数一样多。
\sub{先看十个名额，再试二十个}
\includegraphics[width=\linewidth]{fig/162b.pdf}\par
\little{上图先回顾原来的十个名额。已知熟练与已知胜出，各自的分母不同。}
\sub{把人数换成未知数}
假设熟练名额是 $h$，新手名额就是 $100-h$。两边赢的人一样多，等于要求
\eqb{0.8h=0.2(100-h)=20-0.2h}
两边同时加 $0.2h$，左边正好是一整个 $h$，所以 $h=20$。二十人的八成和八十人的两成都是十六，赢家里熟练者占十六除以三十二，恰好一半。
\ask{反过来，若两类人的通关率都改为四成，通关消息还会帮你认出谁在玩吗？分子和分母都乘以同一个四成，约掉之后就回到了最初的人群构成。}
\par '''+url(web+'labs/bayes.html','打开条件概率实验')+r'\qquad\hyperlink{ch16}{回到第 16 章}',1,chap=('labhome','交互式实验'))
leaf('labab','附录 A　/　两组比例','人数翻倍，为什么建议跟着变了？',r'''
先把两组都定为四百人。A 首次通关二百人，B 首次通关二百四十人。观察到的提升是十个百分点。事先规定，区间下端超过五个百分点才考虑全面上线。
\par\medskip\includegraphics[width=\linewidth]{fig/363.pdf}
\sub{把人数换成两批各八百名独立玩家}
假设通关比例仍是五成和六成。差值没有变，分母都乘二，方差估计减半，标准误要除以根号二。
\eqb{s_{\rm new}=\frac{0.035}{\sqrt2}\approx0.02475}
从十个百分点里扣掉约四点八五个百分点，区间的下端就越过了业务门槛。
\eqb{0.10-1.96(0.02475)\approx0.0515}
\ask{把四百行旧日志复制一份，能得到同一结论吗？被复制的两行来自同一个人，相关性没有消失。也别在看过第一次结果后随意加人再用原检验，多次查看另有代价。}
\par '''+url(web+'labs/ab.html','打开光圈实验')+r'\qquad\hyperlink{ch36g}{回看第 36 章图表}\qquad\hyperlink{ch35}{为什么不能反复查看}',1,chap=('labhome','交互式实验'))
def code(x):
 return r'\par\medskip\begingroup\color{ink}\fontsize{11}{15}\selectfont\ttfamily '+r'\\'.join(r'\hspace*{'+str((len(z)-len(z.lstrip()))*.55)+'em}'+tx(z.strip()).replace('^',r'\textasciicircum{}') for z in x.strip().splitlines())+r'\par\endgroup\medskip '
leaf('labcode1','附录 B　/　用代码复算','同一个随机种子，怎么还会差二十四批？',paragraph('第 23 章说五千批里有 3720 批落入目标区间。你把种子设成 2301，只模拟每批一百局，却会数到 3744。问题出在生成器起步后，已经往前走了多少次。')+code('''
from random import Random
rng = Random(2301)
for n in (4, 9, 16, 25, 49, 100):
    count = 0
    for i in range(5000):
        k = sum(rng.random() < 0.4 for _ in range(n))
        if n == 100 and 35 <= k <= 45:
            count += 1
print(count)
''')+sub('先还原生成顺序')+paragraph('书中先试了五个批量。它们先后消耗四、九、十六、二十五、四十九乘五千个随机数。只写最后一个批量，等于把这一大段从试验中抽走。')+eq(r'(4+9+16+25+49)\times 5000=515000')+paragraph('把循环里的批量序列改成只含 100 的元组，再从同一个种子开始，你就能复现另一个数。两个实验都可以估计同一概率，逐批核对却要恢复同一条随机数流。')+ask('完整程序还会按原顺序接着计算 225 和 400 局的结果。想重画图中所有点，记得不要在循环里重设种子。'),0,chap=('labhome','复算代码'))
leaf('labcode2','附录 B　/　用代码复算','怎样让程序自己数出七十种分配？',paragraph('拿八个人编号，0 到 3 表示成功，4 到 7 表示失败。固定这些成绩，在没有个体处理效应的假设下，把任意四个人分给 B。只要 B 名单确定，A 名单也就确定。')+code('''
from itertools import combinations
from collections import Counter
freq = Counter()
for group in combinations(range(8), 4):
    wins = sum(i < 4 for i in group)
    freq[wins] += 1
print([freq[k] for k in range(5)])
print(sum(freq.values()))
''')+sub('把输出与纸面上的五堆对起来')+eq(r'(1,\ 16,\ 36,\ 16,\ 1),\qquad 1+16+36+16+1=70')+paragraph('每一个组合里只有成员信息，没有进入 B 的先后顺序。若把顺序也算进来，同一组会出现二十四遍。可以先把八人缩成四人，每组两位，观察六种分法分别给出多少个成功者。')+ask('四人的核对答案是 1、4、1。一个极端分配让胜者都在 B，另一个让胜者都在 A。剩下四种都是一边一个。')+r'\par '+url(gh+'/blob/main/labs/reproduce.py','查看六组复算程序'),1,chap=('labhome','复算代码'))
concepts=arr(root/'maps.txt')
for j in range(3):
 s=paragraph('点一项进入对应的第一张图。每一行是一章，后续两页分别给出算例与条件变化。')
 for n in range(12*j+1,12*j+13):
  line=concepts[n-1]
  s+=r'\par\vspace{3pt}{\sffamily\fontsize{12}{18}\selectfont\textcolor{rust}{%02d}\quad '%n+r'　/　'.join(ln(section(n,k+1),v) for k,v in enumerate(line[:4]))+r'\par}'
 s+=sub('想直接看完整计算？')
 s+=r'\par '.join(row(label(n)+'d',steps[n][1],page0(n)+13) for n in sorted(steps) if 12*j<n<=12*j+12)
 leaf('ix'+str(j+1),'附录 C　/　按概念查找',parts[j]+'里哪个概念没看懂？',s,0 if not j else 1,chap=('labhome','概念与详解索引'))
refs=[l.split('\t') for l in P('参考文献库/离散结构.tsv').read_text().splitlines()]
for j in range(2):
 s=paragraph(['下列是配合自学的教材和课程。先自己算，再翻原书看符号和假设。书里的旋钮故事与教学数字由本项目构造。','当结论会影响实际决策，先回到原来的定义和实验条件。绿色条目可以直接打开原资料。'][j])
 for rn,name,link,comment in refs[6*j:6*j+6]:
  s+=r'\par\medskip{\sffamily\fontsize{11.8}{16}\selectfont\textcolor{rust}{'+rn+r'}\quad '+url(link,name)+r'\par}'+paragraph(comment)
 leaf('rr'+str(j+1),'附录 D　/　延伸阅读',['想再练证明和概率，可以翻哪一本？','怎样查区间、实验与统计报告？'][j],s,0 if not j else 1,chap=('labhome','延伸阅读'))
leaf('end','合上书之前　/　最后一道题','现在，你会怎样把这件事交给 AI？',r'''
还记得开头的两位玩家吗？小周第一局就通关，小林第九次才赢。你很容易从记录里算出，首次通关的是两人中的一个。换成全程赢过的人数，两人都算。换成胜局占比，十局里只剩两局。
\sub{如果只能再要一张表}
我会请助手给出一张每人一行的表。保留玩家编号、分配到的界面、第一次开局的时刻、是否按下、按下时的位置、结果和缺失原因。把有效时间和边界写成规则，挑出几行容易写错的情况，让程序给出实际判断。
\sub{如果还能再问一句}
“请给我一个反例，让我现在这套统计办法看起来更好，可玩家实际没有变好。”把失败者从榜上删掉是一种，给高手多算几局也是一种。你能亲手造出它，才知道到哪里去查它。
\ask{回到自己的研究里，挑一张最常用的结果表。写下每一行是谁、机会从哪里来、谁被筛掉了。如果只改分母就能反转结论，下一次实验该先补哪个字段？}
\par\medskip '''+scene(4)+r'\medskip '+url(web+'control.html#control','看控制与机器人图谱')+r'\quad '+url(gh,'回归基本功 · 源稿与勘误')+r'\quad '+ln('home','重回总目')+r'''
\little{章首多面板布局参考 '''+url('https://arxiv.org/pdf/2612.32931','MemDelta 图 1')+r'''。插图与教材由项目作者和 AI 协作绘制、编写。数据为教学示例，未进行真人实验。附带 MITNC-1.1 许可全文，见文件附件及项目 LICENSE。}
''',0,chap=('home','尾声'))
