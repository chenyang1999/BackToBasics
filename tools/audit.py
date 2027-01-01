from pypdf import PdfReader
import ast
from PIL import Image
from common import *
a=PdfReader('release/BackToBasics.pdf')
assert len(a.pages)==520
dest=a.named_destinations
count=0;webrefs=set()
for v in a.pages:
 for nn in v.get('/Annots',[]):
  x=nn.get_object().get('/A',{})
  if x.get('/S')=='/GoTo':assert x['/D'] in dest;count+=1
  elif x.get('/S')=='/URI':webrefs.add(str(x['/URI']))
print('Resolved',count,'internal links,',len(webrefs),'distinct web links')
n=12
D=json.loads(json.dumps(elements()))
def chk(tag,n):
 assert a.get_destination_page_number(dest[tag])==n-1,(tag,n,a.get_destination_page_number(dest[tag])+1)
for d in D:
 chk(d['id'],n)
 for j in range(len(d['ls'])+len(d['ex'])):
  n+=1;chk(d['id']+'-'+str(j+1),n)
 n+=1
assert n==520
chk('review',520)
for sheet,img,nom in [('qr','BackToBasics-Poster',900),('qrmap','BackToBasics-Map',1860)]:
 p=P('build/'+sheet+'.txt').read_text().splitlines();x,y,w,n=ast.literal_eval(p[0]);u=w/(n+8)
 im=Image.open('dist/'+img+'.jpg').convert('L'); k=im.width/nom
 assert sum((im.getpixel((int(k*(x+(4.5+j)*u)),int(k*(y+(4.5+i)*u))))<127)!=int(v) for i,row in enumerate(p[1:]) for j,v in enumerate(row))==0
 print('Checked QR matrix:',img)
t=P('release/index.html').read_text()
data=json.loads(t.split('id="raw">')[1].split('</script>')[0])
assert len(data)==68
assert sum(len(c['ls']) for c in data)==336 and sum(len(c['ex']) for c in data)==104
assert all('<math ' in row[3] for c in data for row in c['ls'])
assert all([c['q'],c['topics'],c['ex'],c['links']]==[d['q'],d['topics'],d['ex'],d['links']] for c,d in zip(data,D))
for c,d in zip(data,D):
 for x,y in zip(c['ls'],d['ls']):assert x[:3]+x[4:]==y[:3]+y[4:]
print(len(data),'chapters,',sum(len(t[1]) for c in data for e in c['ex'] for t in e['lines']),'chart values')
for path in P('release').rglob('*.html'):
 if path.is_relative_to(P('release/src')): continue
 txt=path.read_text()
 for z in re.findall(r'(?:src|href)="(.*?)"',txt):
  if not z or z.startswith(('#','https:','http:','\'')) or '+' in z:continue
  assert (path.parent/z.split('#')[0]).exists(),(path,z)
 assert not re.search('(/Users/|OpenEngineeringUniversity|\\.env|sk-proj-)',txt)
assert not re.search(r'Overfull|Missing character|^! |LaTeX Warning:',P('build/run2.log').read_text(),re.M)
print('PDF content, pagination, internal targets and page assets OK')
