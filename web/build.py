import re,json,datetime,shutil,os,math,hashlib
from pathlib import Path as P
from html import escape as e
from lxml import html
def load(k):return json.loads(P(k+'.json').read_text())
def save(k,x):P(k+'.json').write_text(json.dumps(x,ensure_ascii=False))
B=load('book');R={k:load('content/'+k) for k in B};F=load('facts');S=load('sources')
today=datetime.date.today();rev=load("release")["revision"];dest=P('dist');dest.mkdir(exist_ok=True)
for f in ['assets','practice']:shutil.copytree(f,dest/f,dirs_exist_ok=True)
for f in ['style.css','app.js','cover.webp','labs.js']:shutil.copy(f,dest/f)
impact={};seen=set()
for key,x in F.items():
 assert x['status'] in ['current','snapshot'] and x['source'] in S and x['claim'] and x['revision']>=1
 src=S[x['source']];datetime.datetime.strptime(re.search(r'[0-9]+ [A-Za-z]+ [0-9]{4}',x['checked'])[0],'%d %b %Y')
 scope=tuple(x[a] for a in ['provider','topic','plan','region','surface','model','effective'])
 assert scope not in seen,scope
 seen.add(scope)
 if x['status']=='current':
  assert src['url'].startswith('https://') and src['verified'] and src['locator'] and x['approval']==hashlib.sha256(json.dumps([{k:v for k,v in x.items() if k!='approval'},src],sort_keys=True).encode()).hexdigest()
  datetime.date.fromisoformat(src['verified'])
 impact[key]=['A']+['c'+i for i in re.findall(r'\d+',x['chapters'])]
 if datetime.date.fromisoformat(x['reviewDue'])<today:print('Overdue',key,impact[key])
save('impact',impact)
chap=['c'+str(i) for i in range(1,19)]
parts=['p'+str(i) for i in range(1,7)]
apps=list('ABCDEFH')
routes={k:k+'/' for k in B}
routes.update({k:'chapters/'+k[1:].zfill(2)+'/' for k in chap})
routes.update({k:'parts/'+k[1:].zfill(2)+('/notes/' if k.startswith('n') else '/') for k in B if k[0] in 'np'})
routes.update(dict(zip(apps,['appendices/platform-facts/','appendices/training/','glossary/','prompts/','appendices/answers/','sources/','mind-maps/'])))
extra={'contents':'Table of contents','author':'About the author','privacy':'Privacy and reading data','changes':'Revision history','corrections':'Report a correction','checklist':'AI verification checklist','practice':'Practice files','saved':'Saved reading','resources':'Resources'}
routes.update({k:k+'/' for k in extra});routes['home']=''
names={k:x['title'] for k,x in B.items()}|extra|{'home':'Using AI Well'}
def short(k):return names[k].split(' · ')[-1]
def members(p):return [k for k in chap if B[k]['part']==p]
paths={'Full book':chap,'Beginner':chap[:5]+['c8','c18'],'Working professional':chap[4:11]+chap[15:],'Business leader':['c1','c3','c6','c7','c9','c17','c18']}
save('dist/routes',paths)
def url(k,a=''):return base+routes[k]+('#'+a if a else '')
def link(k,label='',a='',cls=''):return f'<a class="{cls}" href="{url(k,a)}">{label or names[k]}</a>'
def icon(i):
 ds={'book':'M12 6Q7 3 2 5V20Q7 18 12 21Q17 18 22 20V5Q17 3 12 6V21','search':'M17 17l5 5M18 10a8 8 0 1 1-16 0 8 8 0 1 1 16 0','save':'M5 3h14v18l-7-5-7 5z','moon':'M21 14A9 9 0 0 1 10 3a9 9 0 1 0 11 11','menu':'M3 5h18M3 12h18M3 19h18','list':'M8 6h13M8 12h13M8 18h13M3 6h.1M3 12h.1M3 18h.1','share':'M9 8l3-4 3 4M12 4v12M6 11H3v10h18V11h-3','1':'M12 5a4 4 0 0 0-8 1q-4 4-1 8-1 6 4 6 4 3 5-1V5a4 4 0 0 1 8 1q4 4 1 8 1 6-4 6-4 3-5-1M4 6l3 2m-4 6 4-2m13-6-3 2m4 6-4-2M8 16l4-3 4 3','2':'M3 4h18v13H9l-6 4z','3':'M17 17l5 5M18 10a8 8 0 1 1-16 0 8 8 0 1 1 16 0','4':'M5 2h14v20H5zM8 6h8M9 11h.1m5.9 0h.1M9 15h.1m5.9 0h.1M9 18h.1m5.9 0h.1','5':'M3 3h18v18H3zM3 18l6-6 3 3 5-6 4 4M10 8a2 2 0 1 1-4 0 2 2 0 1 1 4 0','6':'M1 12l5 5L16 6M10 15l2 2L23 6'}
 return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{ds[str(i)]}"/></svg>'
def badge(i):return f'<span class="badge b{i}">{icon(i)}</span>'
def toc(tree=False):
 out=link('about','About this book') if tree else ''
 for i,p in enumerate(parts+['reference'],1):
  group=members(i) if i<7 else apps
  tail='n'+str(i)
  title=short(p) if i<7 else 'Appendices'
  label=names[p].split(' · ')[0] if i<7 else 'Reference'
  out+=f'<details data-group="{i}" {"open" if tree and k in group+[tail,p] else ""}><summary>{badge(i) if i<7 else icon("book")}<span><small>{label}</small>{title}</span><em>{len(group)} {"chapters" if i<7 else "appendices"}</em></summary><div>'+link(p,'View '+label)+''.join(link(c,'<b>'+c.lstrip('c')+'</b><span>'+short(c)+('' if tree else '<small>'+B[c]['summary']+'</small>')+'</span>',cls='current' if c==k else '') for c in group)+(link(tail) if i<7 else '')+'</div></details>'
 return out
def pathselect():return '<label class="path">Reading path <select id="path">'+''.join(f'<option>{x}</option>' for x in paths)+'</select></label><div id="pathlinks"></div>'
def contents():return '<section class="catalog" id="contents"><div class="row"><h2>Table of contents</h2>'+pathselect()+'</div>'+toc()+'</section>'
def resources():return ''.join(link(x,short(x)) for x in ['checklist','D','C','practice','H','E','A','F','changes'])
def home():
 return f'''<section class="hero"><div class="wrap"><img fetchpriority="high" src="cover.webp" alt=""><div class="intro"><div class="badges">{''.join(badge(i) for i in range(1,7))}</div>
 <h1>Using AI Well</h1><p>How AI assistants work, what they can do,<br> and how to check their work</p>
 <div class="by">Rajkumar Rajagobalan</div><div class="edition">First edition <span>·</span> 15 December 2026</div>
 <div class="cta">{link('about',icon('book')+'Start reading',cls='primary resume')}<a href="#contents">{icon('list')}Browse contents</a></div></div></div></section>
 <div class="wrap">{contents()}<div class="info"><section><h2>About this book</h2><p>{R['about'][1]['t']}</p><blockquote>{next(x['t'] for x in R['about'] if x['id']=='w24')}</blockquote>{link('about')} · {link('changes',rev)}</section><nav><h2>Resources</h2>{resources()}</nav></div></div>'''
def ref(m):
 v=m[0]
 if v.startswith('Chapter '):return link('c'+v.split()[1],v)
 if v.startswith('Appendix '):return link(v[-1],v)
 if v.startswith('Figure '):
  n=v.split()[1];j=n.split('.')[0];a='fig-'+n.replace('.','-')
  if P('assets/'+a+'.png').exists():return link('c'+j if j.isdigit() else j,v,a)
  return v
 u=v.rstrip('.,')
 return '<a href="'+('' if u.startswith('http') else 'https://www.' if u.startswith(('batamfast.com/','sindoferry.com.sg/')) else 'https://')+u+'">'+u+'</a>'+v[len(u):]
def rich(r):
 h=r.get('html',e(r['t'],quote=False))
 return re.sub(r'\b(?:Chapter (?:1[0-8]|[1-9])\b|Appendix [A-FH]\b|Figure (?:\d+|B|H)\.\d+|(?:https?://|[\w.-]+\.(?:ai|com|org|dev|sg)/)[\w.\-/?=]+)',ref,h).replace('\n','<br>')
def fact(key):
 f=F[key];s=S[f['source']]
 src=e(s['locator']);src+=f' · <a href="{e(s["url"])}">Provider page</a>' if s['url'] else ' · Link under review'
 src+=' · '+('Edition snapshot' if f['status']=='snapshot' else 'Verified update')
 overdue=' · Review overdue' if f['reviewDue']<str(today) else ''
 return [e(f['topic']),e(f['claim']),', '.join(link(c,c[1:]) for c in impact[key][1:]),src,(s['verified'] or f['checked'])+overdue]
def table(r):
 h='<div class="scroll" tabindex="0" role="region" aria-label="'+e(r['data'][0][0])+'"><table>'
 for j,row in enumerate(r['data']):
  a='';tag='td' if j else 'th scope="col"'
  if isinstance(row,str):
   a=f'id="{row}" data-provider="{F[row]["provider"]}"';cells=fact(row)
  else:cells=[e(x).replace('\n','<br>') for x in row]
  h+=('<thead>' if not j else '')+f'<tr {a}>'+''.join(f'<{tag}>{x}</{tag[:2]}>' for x in cells)+'</tr>'+('</thead><tbody>' if not j else '')
 return h+'</tbody></table></div>'
def render(r):
 s,t,a=r['s'],r['t'],r['id']
 if s=='table':return table(r)
 if s=='Captioned Figure':
  f=r['img'];cap=e(r['cap']);src=base+'assets/'+f+'.png'
  h=f'<figure id="{f}"><a class="zoom" href="{src}"><img loading="lazy" width="{r["w"]}" height="{r["h"]}" src="{src}" alt="{cap}"></a><figcaption id="w{int(a[1:])+1}">{cap} {link(k,"#",f)}</figcaption></figure>'
  if k=='H':h+=outline(int(f[-1]))
  return h
 if s in ['Heading 2','Heading 3']:
  tag='h2' if s=='Heading 2' or k=='C' else 'h3'
  return f'<{tag} id="{a}">'+e(t)+link(k,'#',a,'hash')+f'</{tag}>'
 if s in ['Source Code','Block Text']:return '<div class="copybox"><pre>'+e(t)+'</pre><button class="copy">Copy</button></div>'
 if k=='C' and s=='Compact':return '<div class="term">'+rich(r)+link(k,'#',a,'hash')+'</div>'
 if s=='Compact':return '<div class="item">'+rich(r)+'</div>'
 return '<p class="'+s.replace(' ','-')+'">'+rich(r)+'</p>'
def outline(i):
 return ''.join(f'<p>{link(c)}<br>{B[c]["summary"]}</p>' for c in members(i))
def notes(a):return f'''<div class="notes"><label>Private notes<textarea data-note="{a}" rows="5"></textarea></label><label><input type="checkbox"> Keep on this browser after this session</label><p>Session only by default. Anyone sharing this browser may see saved notes.</p><button class="copy">Copy</button><button class="export">Export text</button><button class="clear">Clear</button></div>'''
def checklist():
 h='<section class="checks" id="checks"><h2 id="verification">Verification checklist</h2><p>Choose a claim to highlight relevant checks. Tick each item when you have evidence.</p><select aria-label="Claim type" id="claim"><option>All checks</option>'
 groups=[[1,2,3,4,5,6],[8,9,10],[11,12],[13,14,15,16],[7],[17]]
 questions=['Before you start · What did it have to work with?','Where did it come from?','How was it produced?','Has it been tested on a case it hasn’t seen?','Where did it go wrong?','Before it acts · Where must it stop?']
 h+=''.join(f'<option>{x}</option>' for x in ['Setup','Source or document','Calculation','Reusable output','Error','Action'])+'</select><output aria-live="polite">0 of 17</output>'
 for j,g in enumerate(groups):
  h+=f'<fieldset><legend>{questions[j]}</legend>'
  for n in g:
   c='c'+str(n);r=next(x for x in R[c] if x['s']=='Panel Check')
   h+=f'<div id="check-{n}"><label><input type="checkbox">{e(r["t"])}</label> {link(c,"Chapter "+str(n),r["id"])}</div>'
  h+='</fieldset>'
 return h+'<label>Missing evidence (temporary)<textarea></textarea></label><div class="evidence"></div><button id="resetchecks">Reset checks</button><button class="print">Print</button> '+link('c18','Read the lesson','w1850')+'</section>'
def downloads():return ''.join(f'<p><a download href="{base}{f}">{f.name}</a> · {f.stat().st_size:,} bytes</p>' for f in sorted(P('practice').glob('*')))
answers={};search=[]
for r in R['E']:
 if r['s']=='Heading 2':
  c='c'+r['t'].split()[1];answers[c]=[r['id'],[]]
 elif answers:answers[c][1].append(r)
def find(c,t):return next(r['id'] for r in R[c] if r['t']==t)
def body():
 if k in parts:return outline(B[k]['part'])+link('H','Part mind map','fig-H-'+k[1:])
 if k=='reference':return ''.join(f'<p>{link(c)}<br>{B[c]["summary"]}</p>' for c in apps)
 if k=='contents':return pathselect()+link('about')+toc()+f'<h2 id="key">How each chapter is laid out</h2><ol>'+''.join('<li>'+r['t'].split(':')[0]+'</li>' for r in R['c1'] if r['s']=='Heading 2')+'</ol>'
 if k=='checklist':return checklist()
 if k=='resources':return '<nav class="res">'+resources()+'</nav>'
 if k=='practice':return f'<p>Download both scripts and the four-row data file. Run locally with Python 3. The Chapter 11 script includes the CSV data.</p>{downloads()}<p>Run <code>python3 chapter7.py</code> to see the unequal swap fail and the S$720 total. Run <code>python3 chapter11.py</code> for the two projections of US$3.06 trillion and US$55.43 trillion.</p>'+link('E','Scripts and complete expected outputs','w2399')+'<h2>Fictional examples</h2>'+link('c5','Dinner committee notes','w447')+' · '+link('c15','Reading notices')
 if k=='author':return '<h2>Rajkumar Rajagobalan</h2><p>Author of <cite>Using AI Well</cite>, first edition, 15 December 2026.</p>'+link('about')
 if k=='privacy':return '<p>Reading progress, bookmarks, preferences and optional saved notes stay in this browser. Clearing site data removes them. Other users of this browser may see them. Notes default to the current tab session. The book uses no analytics or remote search.</p><button class="reset">Clear reading data</button>'
 if k=='saved':return '<p class="progress"></p><div class="saved"></div><button class="reset">Clear reading data</button> '+link('privacy')
 if k=='changes':return f'<h2>{rev}</h2><p>{load("release")["date"]} · Private preview of the first edition dated 15 December 2026. All chapters converted to HTML. Interactive activities added in Chapters 2, 5, 11 and 18. Platform data reproduce the dated manuscript and await independent review.</p>'+link('rights')+' · '+link('A')+' · '+link('contents')+' · <a href="'+base+'editions/first/">First edition snapshot</a>'
 if k=='corrections':return '<p>Copy the template and remove personal details before sharing it with the author. Public issues are visible to others. Nothing is sent here.</p><div class="copybox"><textarea rows="8" aria-label="Correction report"></textarea><button class="copy">Copy</button></div><a href="https://github.com/nuvear/Book_Using_AI_Well/issues">Repository issues</a>'
 out='';section='';anchor='';kind='Chapter' if k in chap else 'Reference'
 if k=='A':out='<p class="Panel-Change">First-edition records. Dates are from the book. Recheck provider information before use.</p><div id="filters"><label>Provider<select><option value="">All providers</option>'+''.join('<option>'+x+'</option>' for x in dict.fromkeys(f['provider'] for f in F.values()))+'</select></label><label>Topic<input type="search"></label><label>Plan<input type="search"></label><output></output></div>'
 def end():
  if section=='Try it' and k in chap:
   a,items=answers[k]
   return '<details class="answer"><summary>Reveal answers</summary>'+''.join('<details><summary>Answer '+str(i+1)+'</summary>'+render(x)+'</details>' for i,x in enumerate(items))+link('E','Read in Appendix E',a)+'</details>'
  if section.startswith('Reflection'):return notes(anchor)
  return ''
 for r in R[k]:
  s,t,a=r['s'],r['t'],r['id']
  if s=='Image Caption':continue
  if s=='Heading 2':
   out+=end();section=t;anchor=a
  if s=='Heading 1':
   search.append([routes[k],names[k],'',t,kind]);continue
  v=render(r)
  if s.startswith('Heading'):
   out+=v
   if k in ['D','E'] and t.startswith('Chapter '):
    c='c'+t.split()[1].rstrip(':');out+=link(c,'Return to '+c.replace('c','Chapter '),find(c,'Try it'))
  else:out+=f'<div id="{a}">{v}</div>'
  if a=='w22':out+=link('contents','Chapter layout key','key')
  if a=='w2399':out+=downloads()
  if s=='table':
   if k=='A':
    for rid in r['data'][1:]:
     search.append([routes[k]+'#'+rid,names[k],section,' '.join(html.fromstring('<div>'+' '.join(fact(rid))+'</div>').itertext()),'Platform'])
    continue
   t=' '.join(html.fromstring(v).itertext())
  if s=='Captioned Figure':t=r['cap'];a=r['img']
  if t:search.append([routes[k]+ '#'+a,names[k],section,t,'Figure' if s=='Captioned Figure' else {'D':'Prompt','C':'Glossary','A':'Platform','F':'Source'}.get(k,kind)])
 out+=end()
 if k.startswith('n'):out+=notes(k)+link('H','Reflection and mind map','fig-H-'+k[1:])
 if k in chap:
  if any(x['t'].startswith('Chapter '+k[1:]+' ·') for x in R['D']):
   out+='<p>'+link('D','Prompts for this chapter',next(x['id'] for x in R['D'] if x['t'].startswith('Chapter '+k[1:]+' ·')))+'</p>'
  data=[j for j in F if k in impact[j]]
  if data:
   out+='<details class="facts"><summary>Platform notes from Appendix A</summary>'
   for j in data:
    topic,claim,_,src,dt=fact(j)
    out+='<p>'+link('A',F[j]['provider']+' · '+topic,j)+'<br>'+claim+f'<small>{src} · {dt}</small></p>'
   out+='</details>'
  if k in ['c7','c11']:out+=link('practice','Download practice files')
  if k in ['c2','c5','c11','c18']:
   title={'c2':'Tokens and prediction','c5':'CRAFT prompt builder','c11':'Valuation calculator','c18':'Verification checklist'}[k]
   out='<a class="lablink" href="#activity">Interactive · '+title+'</a>'+out+'<section id="activity">'+(checklist() if k=='c18' else f'<h2 id="interactive">{title}</h2><div id="lab"><noscript>Use the worked example above with JavaScript disabled.</noscript></div>')+link(k,'Return to the lesson',find(k,'How it works'))+'</section>'
  out+='<button id="complete">Mark chapter complete</button><span class="progress"></span>'
 return out
def page():
 desc=B.get(k,{}).get('summary') or names[k]+' · How AI assistants work, what they can do, and how to check their work'
 meta={'@context':'https://schema.org','@type':'Chapter' if k in chap else 'Book','name':names[k],'author':{'@type':'Person','name':'Rajkumar Rajagobalan'},'inLanguage':'en-GB'}
 h=f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(names[k])}{" · Using AI Well" if k!="home" else " | Rajkumar Rajagobalan"}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex,nofollow"><link rel="canonical" href="{url(k)}"><meta property="og:title" content="{e(names[k])}"><meta property="og:image" content="{base}cover.webp"><script type="application/ld+json">{json.dumps(meta)}</script><link rel="stylesheet" href="{base}style.css"><script defer src="{base}app.js"></script></head>
 <body data-id="{k}" data-base="{base}" data-rev="{rev}"><a class="skip" href="#main">Skip to content</a><header><div class="wrap">{link('home',icon('book')+'Using AI Well',cls='brand')}<nav>{link('contents','Contents')}{link('resources')}{link('saved',icon('save')+'Saved')}</nav><button class="search" aria-label="Search book">{icon('search')}<span>Search book</span><kbd>/</kbd></button><button id="theme" aria-label="Switch theme">{icon('moon')}</button><button id="menu" aria-label="Menu">{icon('menu')}</button></div></header><div id="notice" role="status"></div>'''
 if k=='home':h+='<main id="main">'+home()+'</main>'
 else:
  v=body();o=html.fromstring('<div>'+v+'</div>');p=B.get(k,{}).get('part',0)
  nav=''.join(link(k,z.text_content().rstrip('#'),z.get('id')) for z in o.xpath('.//h2[@id]'))
  order=list(B);prev=nextlink=''
  if k in B:
   j=order.index(k);prev=link(order[j-1],'Previous · '+names[order[j-1]]) if j else ''
   nextlink=link(order[j+1],'Next · '+names[order[j+1]]) if j<len(order)-1 else link('home','Back to book')
  crumb=link('home','Home')+' / '+link('contents','Contents')+(' / '+link('p'+str(p),names['p'+str(p)].split(' · ')[0]) if 0<p<7 else '')
  info=f'{math.ceil(len(o.text_content().split())/220)} min read · First edition · PDF p. {B[k]["page"]} · '+link('changes',rev) if k in B else ''
  h+=f'''<div class="bar"><button id="tree">{icon("list")}Contents</button><button id="bookmark" aria-label="Bookmark section">{icon("save")}</button><button id="share" aria-label="Copy link">{icon("share")}</button><button id="type">Aa</button><button class="print">Print</button><button id="outline">On this page</button></div>
  <div class="layout" data-part="{p}"><aside class="tree"><h2>Contents</h2>{toc(True)}<p class="progress"></p>{link("saved","Saved reading")}</aside>
  <main id="main"><article><div class="crumb">{crumb}</div><small>{names[k].split(" · ")[0] if " · " in names[k] else ""}</small><h1>{short(k)}</h1><div class="meta">{info}</div>{v}</article>
  <div id="suggest"></div><nav class="next">{prev}{nextlink}</nav><div class="meta">{("Updated " + B[k]["updated"] + " · Verified " + (B[k]["verified"] or "pending") + " · ") if k in B else ""}First edition · 15 December 2026 · {link("changes","Revision history")} · <a id="report" href="{url("corrections")}">Report a correction</a></div></main>
  <aside class="outline"><h2>On this page</h2>{nav or link(k,"Top")}<hr>{link("resources")}{link("checklist")}</aside></div>'''
 h=h.replace('class="hash"','aria-label="Link to section" class="hash"')
 return h+f'''<footer><div class="wrap"><span>© 2026 Rajkumar Rajagobalan</span>{''.join(link(j,short(j)) for j in ['about','author','F','rights','privacy','corrections','changes'])}</div></footer><dialog><button class="close" aria-label="Close">×</button><div id="modal"></div></dialog><div id="toast" role="status"></div></body></html>'''
for k,route in routes.items():
 base='../'*route.count('/') or './';folder=dest/route;folder.mkdir(exist_ok=True,parents=True)
 (folder/'index.html').write_text(page())
save('dist/search',search);save('urls',routes)
manifest=load('manifest')
for m in manifest:
 k=m['unit'];m['url']=routes[k]+('#'+m['id'] if m['reason'] not in ['page break','print line to notes','generated contents','page title'] and k not in parts+['reference'] else '')
save('coverage',manifest)
(dest/'robots.txt').write_text('User-agent: *\nDisallow: /')
(dest/'404.html').write_text('<title>Page unavailable</title><h1>Page unavailable</h1><a href="/">Home and search</a> · <a href="/contents/">Contents</a>')
# Freeze an independent, text-first reader. Original figure binaries are shared by checksum.
archive=dest/'editions/first'
if not P('first-edition').exists():
 for k,route in routes.items():
  depth='../'*(2+route.count('/'))
  target=P('first-edition')/route;target.mkdir(exist_ok=True,parents=True)
  h=(dest/route/'index.html').read_text()
  h=h.replace('<body ', '<body ').replace('<header>',f'<div class="archive">First edition archive · <a href="{depth+route}">View latest version</a></div><header>')
  h=h.replace('href="../editions/first/"','href="../"')
  h=re.sub(r'((?:src|href)=")(?:[./]+)(assets/|cover.webp)',r'\g<1>'+depth+r'\g<2>',h)
  (target/'index.html').write_text(h)
 for name in ['style.css','app.js','labs.js','routes.json','search.json']:shutil.copy(dest/name,'first-edition/'+name)
 shutil.copytree('practice','first-edition/practice',dirs_exist_ok=True)
shutil.copytree('first-edition',archive,dirs_exist_ok=True)
if not (archive/'cover.webp').exists():shutil.copy('cover.webp',archive/'cover.webp')
# The ordinary reader build must never retain the private author workspace.
if (dest/'review').is_dir():shutil.rmtree(dest/'review')
if os.environ.get('AUTHOR_PREVIEW')=='1':
 from review.build_review import generate
 generate(dest)
