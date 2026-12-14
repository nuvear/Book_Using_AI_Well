"""Generate an author-only review queue after building the reader."""
import re, json, hashlib, shutil
from pathlib import Path

def read(name):
    return json.loads(Path(name+'.json').read_text())

def generate(dest):
    root=Path('review')
    parts=re.split(r'^### \d+\. [^\n]+\n', (root/'proposals.md').read_text(), flags=re.M)[1:]
    edition=read('release')['revision']
    urls=read('urls')
    queue=[]
    comparison_file=root/'comparisons.json'
    comparisons=json.loads(comparison_file.read_text()) if comparison_file.exists() else {}
    def add(item):
        if item['id'] in comparisons:
            old=comparisons[item['id']]
            item['note']=(item['before']+' '+item['note']).strip()
            item['before']=old['before']
            item['links']=old['links']
            item['revised']=True
        item['version']=hashlib.sha256(json.dumps(item,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
        queue.append(item)
    def ref(k,a=''):
        return '../'+urls[k]+('#'+a if a else '')
    def passage(k,a):
        return next(r['t'] for r in read('content/'+k) if r['id']==a)
    for i,(key,title,context,page) in enumerate([
        ('preface','Author’s preface','Add before the existing introduction.','about'),
        ('bio','About the author','Expand the existing byline.','author'),
        ('credits','Acknowledgements','Add a credit to the front matter.','F'),
        ('disclosure','AI assistance disclosure','Add a disclosure to the front matter.','rights'),
        ('drce','Appendix G · Applying DRCE','Insert before Appendix H, preserving its numbering.','reference')
    ]):
        p=parts[[0,1,2,3,5][i]].strip().split('\n\n')
        note=p.pop() if i else ''
        add(dict(id=key,kind='Editorial',title=title,group='Front matter' if i<4 else 'Appendices',before=context,proposal='\n\n'.join(p).replace('*',''),note=note,links={'View in book':ref(page)}))
    changes=[l.strip('|').split('|') for l in parts[4].splitlines() if l.startswith('| ')][1:]
    specs=[
        ('numbering','Appendix numbering',[('reference',''),('H','')]),
        ('key','Chapter layout reference',[('about','w22')]),
        ('training','What shapes an AI response',[('c1','w47')]),
        ('ferry','Sindo Ferry clause numbers',[('c9','w854'),('c9','w929')]),
        ('memory','Testing in a fresh chat',[('c15','w1517'),('c16','w1636')]),
        ('context','Visible chat and supplied context',[('c18','w1854')]),
        ('tools','Evidence of tool use',[('c18','w1856')]),
        ('dates','Platform verification dates',[('A','w1955'),('F','w2412')]),
        ('scripts','Python download formatting',[('E','w2399'),('practice','')])]
    for (loc,summary,change),(key,title,refs) in zip(changes,specs,strict=True):
        links={('Passage '+str(i+1) if a else k.title()):ref(k,a) for i,(k,a) in enumerate(refs)}
        before='\n\n'.join(passage(k,a) for k,a in refs if a) or summary.strip()
        add(dict(id=key,kind='Editorial',title=title,group='Print · '+loc.strip(),before=before,proposal=change.strip(),note='',links=links))
    sources=read('sources')
    for key,x in read('facts').items():
        s=sources[x['source']]
        links={'Appendix A':ref('A',key)}
        for c in read('impact')[key][1:]:
            links['Chapter '+c[1:]]=ref(c)
        add(dict(id=key,kind='Platform',title=x['topic'],group=x['provider'],before=x['claim'],proposal=x['claim'],links=links,source=s,record=x,note=''))
    assert len(queue)==79 and len(set(x['id'] for x in queue))==79
    out=dest/'review'
    out.mkdir(exist_ok=True)
    for name in ['index.html','review.css','review.js']:
        shutil.copy(root/name,out/name)
    (out/'queue.json').write_text(json.dumps(dict(edition=edition,items=queue),ensure_ascii=False))
    home=dest/'index.html'
    home.write_text(home.read_text().replace('</footer>','<div class="wrap"><a href="./review/">Author review</a></div></footer>'))
