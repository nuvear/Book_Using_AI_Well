from pathlib import Path as P
from lxml import html
import csv,json,hashlib,subprocess,sys,re,collections
from urllib.parse import urljoin,urlsplit
def load(k):return json.loads(P(k+'.json').read_text())
def norm(t):return ''.join(t.split())
D=P('dist')
U=load('urls');docs={v:html.fromstring((D/v/'index.html').read_text()) for v in U.values()}
err=[];ext=set();n=0;figs=[];tot=collections.Counter()
for path,d in docs.items():
 ids=d.xpath('//@id')
 assert len(ids)==len(set(ids)),path
 assert len(d.xpath('//h1'))==1 and d.xpath('//main') and not d.xpath('//img[not(@alt)]')
 for u in d.xpath('//@href|//@src'):
  p=urlsplit(urljoin('https://test/'+path,u));r=p.path[1:];n+=1
  if p.netloc!='test':ext.add(u);continue
  if r not in U.values() and not (D/r).is_file() and not (D/r/'index.html').exists() or p.fragment and not docs[r].xpath('//*[@id=$a]',a=p.fragment):err.append((path,u))
for k in load('book'):
 d=docs[U[k]]
 for r in load('content/'+k):
  s=r['s'];tot[s]+=1
  if s in ['Title','Subtitle','Heading 1'] and k!='rights':continue
  a=d.xpath('//*[@id=$i]',i=r['id'])
  if not a:err.append((k,r['id']));continue
  if s=='Captioned Figure':
   assert a[0].xpath('.//figcaption')[0].text.startswith(r['cap'])
   figs.append(r['img']);continue
  if s=='table':
   data=[[cell.text_content() for cell in row.xpath('th|td')] for row in a[0].xpath('.//tr')]
   original=json.loads(r['t'])
   assert len(data)==len(original) and all(len(a)==len(b) and all(norm(x) in norm(y) for x,y in zip(a,b)) for a,b in zip(original,data)),r['id']
   continue
  if norm(r['t']) not in norm(a[0].text_content()):err.append((k,r['id'],r['t'][:50]))
for m in load('manifest'):
 if m['kind']=='Captioned Figure':assert hashlib.sha256((D/'assets'/(m['id']+'.png')).read_bytes()).hexdigest()==m['sha256']
assert len(set(figs))==99 and tot['table']==18 and tot['Source Code']==46
for c,i in [(7,'w2405'),(11,'w2410')]:
 out=subprocess.check_output([sys.executable,'dist/practice/chapter%d.py'%c],text=True)
 assert out.strip()==next(r['t'] for r in load('content/E') if r['id']==i),out
 print(out[-235:])
assert list(csv.reader(open('dist/practice/valuations.csv')))[1:]==[['2015-12-11',''],['2024-10-02','157'],['2025-03-31','300'],['2026-03-31','852']]
for k in ['c18','checklist']:assert len(docs[U[k]].xpath('//fieldset//input'))==17
for c in range(1,19):assert docs[U['c'+str(c)]].xpath('//details[@class="answer"]//details')
for u,*_ in load('dist/search'):
 p=urlsplit(u);assert not p.fragment or docs[p.path].xpath('//*[@id=$a]',a=p.fragment),u
print('units',len(docs),'links/assets',n,'external',len(ext),'errors',len(err),err[:18])
P('external.txt').write_text('\n'.join(sorted(ext)))
assert not err
frozen={'editions/first/'+v:html.fromstring((D/'editions/first'/v/'index.html').read_text()) for v in U.values()}
anchors={k:set(x.xpath('//@id')) for k,x in (docs|frozen).items()}
for src,x in frozen.items():
 for u in x.xpath('//@href|//@src'):
  p=urlsplit(urljoin('https://test/'+src,u));path=p.path[1:]
  if p.netloc=='test':
   assert path in anchors or (D/path).is_file(),(src,u)
   assert not p.fragment or p.fragment in anchors[path],(src,u)
print('PASS archived links, assets and fragments')
