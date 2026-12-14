"""Run an isolated release rehearsal. No production upload or real approvals."""
import tempfile,subprocess,json,sys,shutil,hashlib
from pathlib import Path as P
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory() as name:
 d=P(name)
 for p in ['content','practice','first-edition','assets']:shutil.copytree(p,d/p)
 for p in ['release.json','book.json','app.js','labs.js','style.css','cover.webp','facts.json','sources.json','build.py','manifest.json']:shutil.copy(p,d/p)
 def run(valid=True):
  r=subprocess.run([sys.executable,'build.py'],cwd=d,capture_output=True)
  assert (r.returncode==0)==valid,r.stderr
 def write(k,o):(d/k).write_text(json.dumps(o))
 run()
 path='chapters/02/index.html';live=d/'dist'/path;old=d/'dist/editions/first'/path
 backup=digest(live),digest(old)
 f=json.loads((d/'facts.json').read_text());s=json.loads((d/'sources.json').read_text())
 key='f12-1';x=f[key];v=s[key]
 write('proposal.json',{'claim':'PRIVATE-DRAFT-REHEARSAL'});run()
 assert not any(b'PRIVATE-DRAFT-REHEARSAL' in p.read_bytes() for p in (d/'dist').rglob('*') if p.is_file())
 v.update(url='https://example.org/',verified='2026-12-14');write('sources.json',s)
 x.update(revision=2,status='current',claim='TEST-ONLY-CHANGE',reviewDue='2025-01-01')
 x['approval']=hashlib.sha256(json.dumps([x,v],sort_keys=True).encode()).hexdigest()
 write('facts.json',f);run()
 for p in [live,d/'dist/appendices/platform-facts/index.html',d/'dist/search.json']:
  assert 'TEST-ONLY-CHANGE' in p.read_text() and 'Review overdue' in p.read_text()
 assert digest(old)==backup[1]
 x['claim']='Changed after test approval';write('facts.json',f);run(False)
 x['source']='bad-id';x['status']='snapshot';write('facts.json',f);run(False)
 for p in ['sources.json','facts.json']:shutil.copy(p,d/p)
 run();assert backup==(digest(live),digest(old))
 print('PASS draft isolation, shared fact, overdue, frozen edition, approval invalidation, source rejection and rollback')
