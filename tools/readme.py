from common import *
import sys
D=elements()
n=len(D)
page='''<p align="center"><img src="media/graduation.webp" alt="钻木取火一班毕业了。按一下就着。" width="394"></p>

# 回归基本功 · Back to Basics

**[打开在线读本](https://chenyang1999.github.io/BackToBasics/)　｜　[搜索课程](https://chenyang1999.github.io/BackToBasics/#catalog)　｜　[知识地图](BackToBasics-Map.pdf)**

> “钻木取火一班”刚毕业，面试官掏出个打火机，说了句“按一下就着”。

有了 AI，为什么还要重学工科？

我当然会用打火机。可要是连一只电阻为什么放在那儿都讲不明白，AI 画错了电路板，我怎么知道？于是我打算让 AI 陪我，把那些大家觉得有了 AI 就不用学的东西，正儿八经地学一遍。

这是一本公开的中文自学读本。每节课从一件具体的事开始，给出可以手算的例子，留一道能推翻直觉的小题。书名借了大乱斗里的梗。项目与游戏官方无关。

## 最近更新

**2027-01-02** · 《把经验写进模型》参数化记忆图解讲义，202 页。可选 [网页版](https://chenyang1999.github.io/BackToBasics/Parametric-Memory.html)、[Markdown 源稿](Parametric-Memory.md) 或 [PDF](Parametric-Memory.pdf)。同一句话转述十遍，算几条证据？[第 49 页](https://chenyang1999.github.io/BackToBasics/Parametric-Memory.html#p049) 展示重复写入怎样放大误差，[第 81 页](https://chenyang1999.github.io/BackToBasics/Parametric-Memory.html#p081) 起介绍八个应用的实验设计。[参数化记忆实验室](https://chenyang1999.github.io/BackToBasics/labs/memory.html) 支持低秩训练、顺序纠错、两跳读出和重复证据对照。八个应用各有一个可调算例，另附 64 个虚构配对案例。

## 从这里开始

| 想先弄明白什么 | 先玩一遍 | 接着读 |
| --- | --- | --- |
| 明明已经松手，指针怎么还在动？ | [停在青区](https://chenyang1999.github.io/BackToBasics/labs/dial.html) | [状态空间与反馈](https://chenyang1999.github.io/BackToBasics/#u03) |
| 把更新步长调大，房间为什么忽冷忽热？ | [欧拉法和精确解](https://chenyang1999.github.io/BackToBasics/labs/state.html) | [数学建模](https://chenyang1999.github.io/BackToBasics/#b01) |
| 猜了“明月亮”，后面的逗号还能要吗？ | [投机解码](https://chenyang1999.github.io/BackToBasics/labs/draft.html) | [循环推理](https://chenyang1999.github.io/BackToBasics/#u05) · [Python 复算](labs/speculative_decoding.py) |

## 已经可以读到什么

- 共同基础分为 12 组，每组 4 门课。另有 56 个分科方向。合计 **336 节短课、104 个可交互的图表实验、56 道跨科案例**。进入章节可读手算过程、自测解答和延伸资料。
- [大模型与生成式 AI · 五条学习主线](AI-Five-Tracks.pdf) 是 196 页专题讲义，含投机解码、架构、控制、记忆与可解释性。[从一只旋钮学工科](Engineering-Core.pdf) 是共同基础课的路线图。
- [学科总图](media/framework.jpg) 覆盖的范围比目前的正文更广。这里是一套入门读本，并未把每个课名扩写成独立的大学教材。

'''
if '--pdf' in sys.argv:page=page.replace('**[打开在线读本]', '**[下载《回归基本功》520 页 PDF](BackToBasics.pdf)　｜　[打开在线读本]')
a=''
for d in D:
 if d['group']!=a:
  if a:page+='\n</details>\n\n'
  a=d['group'];page+='<details><summary>'+a+'</summary>\n\n'
 page+='- [%s　%s](%s#%s)　%s\n'%(d['id'].upper(),d['title'],web,d['id'],d['case'][0] if d['case'] else d['q'])
page+='''
</details>

## 学科地图

[项目介绍图](media/project.jpg) · [放大查看](media/framework.jpg) · [带章节链接的矢量 PDF](BackToBasics-Map.pdf)

![48 门共同基础课、56 个学科方向与五条 AI 主线](media/framework.jpg)

## 离线阅读与勘误

[下载分章 Markdown 笔记和图表 CSV](BackToBasics-Notes.zip) · [横版分享卡](media/social.jpg)\n\n下载并解压本仓库，打开 index.html 即可阅读正文和操作图表。三个独立实验在 labs 目录。使用支持 MathML 的新版浏览器阅读公式。阅读进度只保存在当前浏览器，清除本地存储会重置进度。

项目有 AI 参与编写、绘图与复核。实验以题设和合成数据为主，不代表真实设备、市场或临床结果。欢迎在 [Issues](https://github.com/chenyang1999/BackToBasics/issues) 里附章节号、原句与可复算的反例。
'''
P('release/README.md').write_text(page)
t=P('release/README.md')
s=t.read_text()
s=s.replace('## 从这里开始','## 数学基础 · 离散结构、概率与实验\n\n[先读第一章 · 18 页图解样章](Discrete-Sample.pdf)　明明停在青区，怎么没得分？用两次操作分清三种判分程序。\n\n## 从这里开始')
s+="""
## 许可

项目原创教材、代码、绘图配方与编书工作流采用 [MIT + No Capture License 1.1](LICENSE)（LicenseRef-MITNC-1.1）。[上游文本](https://github.com/the-shop/mitnc/tree/v1.1) 对特定主体及使用场景设有限制。请保留完整许可与署名。开篇网络梗图、引用的外部资料、第三方工具和字体的权利归各自权利人，本项目不为其另行授权。
"""
t.write_text(s)
s=t.read_text().replace('## 数学基础 · 离散结构、概率与实验','## 数学基础 · 离散结构、概率与实验').replace('18 页图解样章','20 页图解样章')
s=s.replace('[先读第一章', '[专题全卷 · 577 页](Discrete.pdf)　｜　[先读第一章')
intro="""[四幅图，四个问题 · 4 页看图题](Illustrated-Atlas.pdf)　和戴学士帽的小猩猩一起选桥、抽签、试旋钮，最后让机械臂把方块放准。[插图与绘图指令](插图资源库/绘图提示词.md)

从第 8 页的判分器、第 239 页的贝叶斯更新到第 550 页的随机对照实验，沿着一款旋钮游戏学完 36 章。每节都能从一张图读到具体推导和条件变化。

[玩判分器](https://chenyang1999.github.io/BackToBasics/labs/judge.html) · [看分母怎样换](https://chenyang1999.github.io/BackToBasics/labs/bayes.html) · [光圈实验](https://chenyang1999.github.io/BackToBasics/labs/ab.html) · [用 Python 复算](labs/reproduce.py)

[展开控制与系统导图](https://chenyang1999.github.io/BackToBasics/control.html#control)　从自动化与机器人找到对应的技术原理、短课和交互实验。

"""
s=s.replace('## 从这里开始',intro+'## 从这里开始').replace('## 学科地图','''## 专题书架

每个专题独立按 500–1000 页编排，通读本单独计算。首卷已形成可读全稿。其余分册列出课程顺序、预习材料、计算例题与计划实验。

'''+' · '.join('['+p.name[3:]+']('+p.name+'/README.md)' for p in sorted(P('.').glob('[0-9][0-9]-*')))+'''

## 学科地图''')
s=s.replace('三个独立实验在 labs 目录','七个独立实验在 labs 目录').replace('## 许可','''## 一起编书

使用 AI 辅助编书时，可先读[模型选用建议](教材编写规范/模型选用建议.md)，也可以[按任务选模型，复制任务说明](https://chenyang1999.github.io/BackToBasics/教材编写规范/选模型.html)。

[编写约定](AGENTS.md) · [写作与审稿](教材编写规范/写作与审稿.md) · [源稿](src/discrete) · [绘图程序](tools) · [插图与 Mermaid](插图资源库) · [工作流](.agents/skills) · [编译说明](PDF编译系统) · [任务进度](项目进度管理/状态.md)

## 许可''')
t.write_text(s)
