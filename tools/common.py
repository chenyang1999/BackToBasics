import re,glob,subprocess,math,json
from pathlib import Path as P
from html import escape as E
def groups(path):
 return [[l.split('|') for l in g.splitlines()] for g in P('src/previous/'+path).read_text().strip().split('\n\n')]
base=groups('corelab/courses')
s=groups('series/data')
f=groups('frontiers/cards')
ns=[x[0][0] for x in s+f]+P('src/maker_names.txt').read_text().strip().splitlines()
assert len(ns)==56
block=['数学、计算与智能','芯片、市场与心智','可信系统与制造','科学、社会与证据','游戏、设计与空间','机器、能源与材料','仿真、信息与思想']
def rows(fn,count):
 if not P(fn).exists():return []
 a=[l.strip().split('|') for l in P(fn).read_text().strip().splitlines() if l.strip()]
 for q in a:assert len(q)==count,(fn,len(q),q[:2])
 return a
def bundle(suff,n):return [r for stem in ('core','field','maker') for r in rows(f'src/{stem}{suff}.txt',n)]
def dlab(a):
 v=lambda arr:list(map(float,arr.split(',')))
 x=v(a[5])
 series=[(y.split(':')[0],v(y.split(':')[1])) for y in a[6:8] if y]
 assert all(a<b for a,b in zip(x,x[1:])) and all(len(z)==len(x) for k,z in series)
 return dict(head=a[1],intro=a[2],xname=a[3],yname=a[4],x=x,lines=series,text=a[8:])
lessons=bundle('',9)+bundle('_more',9)
labs={int(a[0]):dlab(a) for a in bundle('_lab',12)}
links=bundle('_links',4)
def unit(i):
 slides=[a[1:] for a in lessons if int(a[0])==i]
 return dict(no=i,title=ns[i-1],group=block[(i-1)//8],lessons=slides,lab=labs[i],links=[a[1:] for a in links if int(a[0])==i])
units=[unit(i) for i in range(1,57)]
def normal(m):
 return re.sub(r'\{\\rm\s+([^{}]+)\}',r'{\\mathrm{\1}}',m).replace(r'\rm ',r'\mathrm ')
def mathjax(eqs):
 eqs=list(dict.fromkeys(eqs))
 z=subprocess.run(['pandoc','-f','markdown','-t','html','--mathml','--wrap=none'],input='\n\n'.join('$$'+normal(a)+'$$' for a in eqs),capture_output=True,text=True)
 ar=re.findall(r'<p>(.*?)</p>',z.stdout,re.S)
 assert len(ar)==len(eqs),(len(ar),len(eqs),z.stderr[:600])
 for e,r in zip(eqs,ar):
  if '<math ' not in r:print('unrendered',e)
 return dict(zip(eqs,ar))
if __name__=='__main__':
 print(len(units),len(lessons),len(links),len(labs))
 print(len(mathjax([a[4] for a in lessons])))
topics=rows('src/topics.txt',3)
names=ns.copy()
for i,t in {12:'Chip for AI · 人工智能加速器',13:'AI for Chip · 智能 EDA',17:'网络安全与智能体防护',20:'软件架构、形式化与可靠性',23:'电力系统、能源与算力',24:'制造、工业视觉与质控',25:'材料、热力学与逆向设计',27:'医学成像与计算病理',29:'人因、交互与自动化偏差',30:'技术经济与组织制度',31:'数字人文、考古与媒介鉴证'}.items():names[i-1]=t
gh='https://github.com/chenyang1999/BackToBasics'
web='https://chenyang1999.github.io/BackToBasics/'
cases=rows('src/cases.txt',5)
base_lessons=bundle('_base',9)
base_labs=bundle('_base_lab',12)
def elements():
 out=[]
 for k,g in enumerate(base,1):
  l=[a[1:] for a in base_lessons if int(a[0])==k]
  r=[dlab(a) for a in base_labs if int(a[0])==k]
  if len(l)!=4 or len(r)!=4:continue
  out.append(dict(id='b%02d'%k,no=k,group='共同基础',title=g[0][0],q=g[0][1],topics=[t[0] for t in g[1:5]],ls=l,ex=r,case=None,project=g[-1][0],links=[],extra=[v[1] for v in g[1:5]],cross=g[0][2].split('、')))
 for i,o in enumerate(units,1):
  ca=cases[i-1];assert int(ca[0])==i
  links=o['links']
  assert all(v[1].startswith('https://') for v in links)
  if i==5:links=links+[['LoopMax · 共享权重与末轮前缀缓存','https://arxiv.org/abs/2612.11533','比较并行草稿的输入与完整验证路径，区分复用预训练权重、前缀缓存和候选位置的激活。']]
  extra=[z[1] for z in s[i-1][1:7]] if i<=16 else [z[0] for z in f[i-17][2:8]] if i<33 else []
  out.append(dict(id='u%02d'%i,no=i,group=o['group'],title=o['title'],q=ca[2],topics=topics[i-1],ls=o['lessons'],ex=[o['lab']],case=ca[1:],project=s[i-1][-1][0] if i<17 else f[i-17][-1][0] if i<33 else '',extra=extra,links=links,cross=[ca[-1]]))
 return out
