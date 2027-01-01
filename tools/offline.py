from pathlib import Path as P
from zipfile import ZipFile,ZIP_DEFLATED
import csv,json,os,sys,re,shutil
R=P('release'); data=json.loads((R/'index.html').read_text().split('id="raw">')[1].split('</script>')[0])
assert len(data)==68
T=P('build/supplement')
T.mkdir(exist_ok=True)
(T/'数据').mkdir(exist_ok=True)
(T/'笔记').mkdir(exist_ok=True)
(T/'读我.md').write_text('''# 回归基本功 · 离线读本 1.0

把整个目录解压，双击 index.html。用新版 Chrome、Edge、Safari 或 Firefox 可以离线读完 68 章。遇到外部论文、反馈和在线实验链接时才需要联网。进度由浏览器在本机保存。若浏览器禁止本地存储，不影响看书。

第一次读可以先打开 labs/dial.html，把指针停在青区。再到 labs/state.html，把步长从 0.2 调到 2.2。问题出在房间里，还是出在更新程序里？想从大模型开始，就先打开 labs/draft.html，再看 U05 和专题讲义第 8 页。

## 这个目录有什么

- BackToBasics.pdf 是 520 页主册。第 3 页是总目，第 12 页进入共同基础，第 120 页进入分科学习。绿色跳转可用，网页链接需要网络。
- AI-Five-Tracks.pdf 是原有的 196 页大模型专题讲义，两本可以对照读。
- BackToBasics-Map.pdf 是单张矢量地图。共 56 个学科方向，涵盖已写短课与未来延伸内容。
- 笔记文件夹中每章一份 Markdown，可以用 Obsidian 等工具打开、批注或加自己的反例。保留 LaTeX 公式与图表的具体数据。
- 数据文件夹含 104 个图表实验的 1,808 个纵坐标和阅读清单。chart-data.csv 按章节、实验、系列、横坐标排列。每条曲线来自教学问题设定或简化仿真，使用时请连同假设阅读。
- 目录方案中保留了此前的长篇课程设计。里面的目标页数、待写清单与学习建议不代表已经出版的页数。
- 打开终端运行 python3 labs/speculative_decoding.py 即可复算贪心验证和概率校正，无需显卡、模型或第三方库。
- media/project.jpg 是适合分享的项目图，media/framework.jpg 是学科总图的轻量版，高清原图位于另附的分享图片文件夹。

文中对工程、健康、市场的讨论只用来学习建模、测量和验证，不作为真实系统的合规、临床或投资依据。课程为 AI 辅助整理的自学读本，未经过正式教材同行评审。封面及分卷图为新绘插画。

在线读本 https://chenyang1999.github.io/BackToBasics/
项目与勘误 https://github.com/chenyang1999/BackToBasics
''')
from html import unescape
cf=(T/'数据/chart-data.csv').open('w',encoding='utf-8-sig',newline='')
rf=(T/'数据/reading-list.csv').open('w',encoding='utf-8-sig',newline='')
cc=csv.writer(cf);rr=csv.writer(rf)
cc.writerow(['章节编号','章名','图题','横轴','纵轴','系列','x','y'])
rr.writerow(['章节编号','章名','题名','网址','核对要点'])
num=0
index='# 回归基本功 · 章节索引\n\n'
for c in data:
 tag=c['id'].upper()
 name=tag+'.md'
 index+=f"- [{tag} {c['title']}]({name})\n"
 text=f"# {tag}　{c['title']}\n\n[返回目录](00.md)　｜　[网页图表](https://chenyang1999.github.io/BackToBasics/#{c['id']})\n\n"
 text+='## 本章问题\n\n'+c['q']+'\n\n'
 if c['case']:text+='> '+c['case'][2]+'\n\n'
 text+='\\*\\*知识地图\\*\\*\n\n'.replace('\\','')+'\n'.join('- '+v for v in c['topics'])+'\n\n'
 def lab(a):
  global num
  table=['| '+' | '.join([a['xname']]+[t+' · '+a['yname'] for t,v in a['lines']])+' |','|---:'+'|---:'*len(a['lines'])+'|']
  for j,x in enumerate(a['x']):table.append('| '+' | '.join(str(v) for v in [x]+[y[j] for t,y in a['lines']])+' |')
  for t,Y in a['lines']:
   for x,y in zip(a['x'],Y):
    cc.writerow([tag,c['title'],a['head'],a['xname'],a['yname'],t,x,y]);num+=1
  return '## 图表实验　'+a['head']+'\n\n'+a['intro']+'\n\n'+'\n'.join(table)+'\n\n'+'\n\n'.join('**'+t+'**　'+s for t,s in zip(['复算','读图','改变条件','迁移'],a['text']))+'\n\n'
 for j,(name,q,why,m,calc,test,quiz,ans) in enumerate(c['ls']):
  eq=unescape(re.search('<annotation[^>]*>(.*?)</annotation>',m,re.S).group(1))
  text+='## '+name+'\n\n'+q+'\n\n'+why+'\n\n$$\n'+eq+'\n$$\n\n'+calc+'\n\n'+test+'\n\n**自测**　'+quiz+'\n\n> '+ans+'\n\n'
  if not c['case']:text+=lab(c['ex'][j])
 if c['case']:text+=lab(c['ex'][0])
 if c['project']:text+='## 可以做什么\n\n'+c['project']+'\n\n'
 if c['links']:text+='## 延伸阅读\n\n'
 for t,u,r in c['links']:
  text+='- ['+t+']('+u+')　'+r+'\n';rr.writerow([tag,c['title'],t,u,r])
 text+='\n## 换个学科再看\n\n'+' · '.join('[U'+q+'](U'+q+'.md)' for q in c['cross'])+'\n'
 (T/'笔记'/(tag+'.md')).write_text(text)
cf.close();rf.close();assert num==1808
(T/'笔记/00.md').write_text(index)
Z=P('build/BackToBasics-Offline.zip')
with ZipFile(Z,'w',ZIP_DEFLATED,compresslevel=7) as z:
 for a in [R,T]:
  for f in sorted(a.rglob('*')):
   if f.is_file() and f.name not in ('.nojekyll','.DS_Store'):z.write(f,'BackToBasics/'+str(f.relative_to(a)))
 for f in sorted(P('docs/maps').glob('*.pdf')):
  if f.name!='Engineering-Core.pdf':z.write(f,'BackToBasics/目录方案/'+f.name)
 z.write('dist/BackToBasics-Map.jpg','BackToBasics/分享图片/BackToBasics-Map.jpg')
with ZipFile(Z) as z:
 assert not z.testzip()
 print('ZIP files',len(z.namelist()),'bytes',Z.stat().st_size)
 assert z.read('BackToBasics/BackToBasics.pdf')==P('dist/BackToBasics.pdf').read_bytes()
 assert sum(z.read(i).count(b'$$') for i in z.namelist() if i.endswith('md'))==672
