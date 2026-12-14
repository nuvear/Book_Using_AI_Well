from pathlib import Path as P
from hashlib import sha256
import docx,fitz,sys,json,re,io,datetime
from docx.oxml.ns import qn
from PIL import Image
from html import escape
def sha(b):return sha256(b).hexdigest()
def save(k,o):P(k+'.json').write_text(json.dumps(o,ensure_ascii=False,indent=1))
root=P(sys.argv[1] if len(sys.argv)>1 else 'originals')
w,pdf=[root/('Using_AI_Well_First_Edition_1.'+x) for x in ('docx','pdf')]
assert sha(w.read_bytes())=='76493d39a950549fe41d127298b692e48a20bce64588b051bb6ba2cb57c9e4ac'
assert sha(pdf.read_bytes())=='e4e52694ed70426eb9f4eaf8871dbe8eb8b65812b2db3b59bc4a7be85e4da9e8'
d=docx.Document(w); b=fitz.open(pdf);assert len(b)==245
toc=(b[2].get_text()+b[3].get_text()).splitlines()
for f in ['content','assets','practice']:P(f).mkdir(exist_ok=True)
chap=[5,7,10,13,16,18];pages=iter([5,8,16,23,31,38,46,48,58,67,69,78,88,97,99,110,119,128,130,138,146,155,157,169,178,180,192,202,209,217,227,233])
book={};manifest=[];facts={};sources={};part=ch=0;pars=iter(enumerate(d.paragraphs));tables=iter(enumerate(d.tables,1))
def start(id,title,page,summary=''):
 global rows
 rows=[];book[id]=dict(title=title,page=page,part=part,summary=summary,updated='2026-12-15',verified=None,category='foundational' if id in ['c1','c2','c3','c4','B'] else 'dynamic' if id=='A' else 'applied',rows=rows)
def record(i,s,t,reason='',**kw):
 m=dict(source=i,unit=list(book)[-1],id='w'+str(i),kind=s,sha256=sha(t.encode()),status='transformed' if reason else 'preserved',reason=reason)
 manifest.append(m)
 if reason not in ['print line to notes','page break','generated contents']:rows.append(dict(id=m['id'],s=s,t=t,**kw))
start('rights','Rights and notices',1)
for node in d.element.body:
 if node.tag==qn('w:tbl'):
  j,tab=next(tables);data=[[c.text for c in r.cells] for r in tab.rows]
  if 12<=j<=16:
   for n,r in enumerate(data[1:],1):
    k=f'f{j}-{n}';topic,claim,refs,src,dt=r
    sources[k]=dict(locator=src,url=None,verified=None)
    facts[k]=dict(provider=provider,topic=topic,claim=claim,chapters=refs,source=k,checked=dt,plan=None,region=None,surface=None,model=None,effective=None,revision=1,status='snapshot',reviewDue='2026-12-19')
    data[n]=k
  record('t'+str(j),'table',json.dumps([[c.text for c in r.cells] for r in tab.rows]),data=data);continue
 if node.tag!=qn('w:p'):continue
 i,p=next(pars);s=p.style.name;t=p.text.strip()
 if s=='Title' and i:
  part+=1;start('p'+str(part) if part<7 else 'reference',t,[7,47,68,98,129,156,179][part-1])
 if s=='Subtitle' and i>4:book['p'+str(part)]['title']+=' · '+t
 if s=='Heading 1':
  if t.startswith('Chapter'):ch+=1;k='c'+str(ch)
  elif t.startswith('My'):k='n'+str(part)
  elif t.startswith('Appendix'):k=t[9]
  else:k='about'
  start(k,t,next(pages),toc[toc.index(str(ch) if k.startswith('c') else k,4)+2] if k.startswith('c') or len(k)==1 else '')
 if i in [15,16]:record(i,s,t,'generated contents');continue
 if s=='Captioned Figure':
  cap=d.paragraphs[i+1].text;fid='fig-'+cap.split()[1].replace('.','-')
  blob=d.part.related_parts[p._p.xpath('.//a:blip')[0].get(qn('r:embed'))].blob
  P('assets/'+fid+'.png').write_bytes(blob);im=Image.open(io.BytesIO(blob))
  record(i,s,'','paired with following caption',img=fid,w=im.width,h=im.height,cap=cap);manifest[-1].update(id=fid,sha256=sha(blob));continue
 if not t:record(i,s,t,'print line to notes' if s.startswith('Writing') else 'page break');continue
 if s=='Heading 2' and 1960<=i<=1964:provider=t
 if i in [2403,2408]:P('practice/chapter'+('7' if i==2403 else '11')+'.py').write_text(p.text)
 if i==2408:P('practice/valuations.csv').write_text(t.split('CSV = """')[1].split('"""')[0])
 h=''
 for r in p.runs:
  x=escape(r.text,quote=False)
  for tag,y in [('strong',r.bold),('em',r.italic),('sup',r.font.superscript),('sub',r.font.subscript)]:
   if y and x:x=f'<{tag}>{x}</{tag}>'
  h+=x
 record(i,s,t,'caption in figure' if s=='Image Caption' else 'page title' if s=='Heading 1' or i in [39,40] or (i>4 and s in ['Title','Subtitle']) else '',**({'html':h.strip()} if h.strip()!=escape(t,quote=False) and s!='Source Code' else {}))
for k,u in book.items():save('content/'+k,u.pop('rows'))
if P('links.json').exists():
 for k,v in json.loads(P('links.json').read_text()).items():sources[k].update(v)
P('practice/dinner-notes.txt').write_text(d.paragraphs[447].text)
save('book',book);save('manifest',manifest);save('facts',facts);save('sources',sources)
print(len(book),len(facts),len(manifest),len(list(P('assets').glob('*'))))
