from pypdf import PdfReader
from pathlib import Path as P
import sys,re,json
p=P(sys.argv[1])
rd=PdfReader(p)
chap=json.loads(P('build/vol/chapters.json').read_text())
sample=len(chap)==1
assert len(rd.pages)==(20 if sample else 577)
log=P('build/vol/volume.log').read_text()
assert not re.search('Missing character|Overfull|Undefined control|There were undefined references',log)
dest=rd.named_destinations
refs=0;ex=set()
for n,page in enumerate(rd.pages):
 for link in page.get('/Annots',[]):
  a=link.get_object().get('/A',{})
  if a.get('/S')=='/GoTo': assert a['/D'] in dest,(n+1,a);refs+=1
  elif a.get('/S')=='/URI': ex.add(a['/URI'])
def ck(key,no):
 actual=rd.get_destination_page_number(dest[key])+1
 assert actual==no,(key,actual,no)
for item in chap:
 n=item['n'];key=f'ch{n:02d}';pn=item['p'];extra=item['extra']
 ck(key,pn)
 for k in range(4):
  for i,y in enumerate(['','b','c']):ck(key+'s'+str(k+1)+y,pn+1+i+k*3)
 if extra:ck(key+'d',pn+13)
 ck(key+'g',pn+13+extra);ck(key+'e',pn+14+extra)
assert rd.attachments['LICENSE.txt'][0]==P('LICENSE').read_bytes()
print(p,len(rd.pages),'pages',len(chap),'chapters',refs,'valid internal links',len(ex),'distinct web links')
if not sample:
 assert len(list(P('插图资源库/离散结构').glob('detail*.svg')))==36
 assert len(json.loads(P('build/vol/fig/captions.json').read_text()))==288
 for k,i in [('route',4),('part0',5),('part1',6),('part2',7),('labhome',566),('ix1',572),('end',577)]:ck(k,i)
 print('Body pp. 8–565, all destinations verified.')
