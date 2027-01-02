"""Stage reviewed publication inputs only. No account data or external fonts."""
from pathlib import Path as P
import shutil,os,re
whitelist=['[0-9][0-9]-*/README.md','.agents/skills/*/SKILL.md','.agents/skills/*/agents/openai.yaml','教材编写规范/*','总体知识图谱/*','已出版教材/*','参考文献库/*','插图资源库/**/*','交互式实验/*','PDF编译系统/*','项目进度管理/*','tools/*.py','tools/*.sh','tools/*.cjs','src/discrete/*.q','src/discrete/*.txt','src/discrete/*.tsv','src/discrete/fig/*.py','src/*.txt','src/web/*','src/previous/corelab/courses','src/previous/frontiers/cards','src/previous/series/data','src/previous/tracks/pre','src/previous/speculative-widget.html','requirements.txt','LICENSE','AGENTS.md']
files=[p for g in whitelist for p in P('.').glob(g) if p.is_file() and p.name!='.DS_Store']
for p in files:
 t=p.read_text()
 if p.name not in ['audit.py','stage.py'] and re.search(r'(/Users/[a-z]|/home/[a-z]|/mnt/data/|/private/|@gmail[.]com|sk-proj-|ghp_[a-zA-Z0-9]{12})',t):raise ValueError(p)
 q=P('release')/p;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
print(len(files),'public text files staged')
P('release/labs').mkdir(parents=True,exist_ok=True)
for p in P('assets/discrete').glob('*.jpg'):
 q=P('release')/p;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
for f,k in [('光圈实验.html','ab.html'),('条件概率.html','bayes.html'),('判分器.html','judge.html'),('reproduce.py','reproduce.py')]:
 shutil.copyfile(P('交互式实验')/f,P('release/labs')/k)
shutil.copyfile('总体知识图谱/控制与系统.html','release/control.html')

# Keep the authoring layout separate from the public PDF and lab URLs.
memory_pdf = P('04-人工智能/Parametric-Memory.pdf')
memory_lab = P('交互式实验/记忆门槛.html')
if memory_pdf.is_file() and memory_lab.is_file():
    shutil.copyfile(memory_pdf, P('release/Parametric-Memory.pdf'))
    P('release/labs/memory.html').write_text(
        memory_lab.read_text().replace('../release/Parametric-Memory.html', '../Parametric-Memory.html')
        .replace('../release/index.html', '../')
    )
