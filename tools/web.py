from common import *
import sys
D=elements()
m=mathjax([l[3] for c in D for l in c['ls']])
for c in D:
 for l in c['ls']:
  assert '<math ' in m[l[3]],l
  l[3]=m[l[3]]
 assert all('u'+row in [v['id'] for v in D] for row in c['cross']),c['cross']
tmp=P('src/web/index.html').read_text()
js=P('src/web/reader.js').read_text()
out=tmp.replace('READERJS',js).replace('BOOKLINK','<a href="BackToBasics.pdf">回归基本功 · 全书 PDF ↗</a>' if '--pdf' in sys.argv else '').replace('BOOKDATA',json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</',r'<\/'))
P('release/index.html').write_text(out)
print(len(D),'chapters',len(m),'distinct formulas',len(out.encode()),'bytes')
