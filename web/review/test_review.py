"""Test the private bundle and its exclusion from a normal build."""
import os,sys,json,subprocess
from pathlib import Path
from urllib.parse import urljoin,urlsplit
from lxml import html
def build(private):
    subprocess.run([sys.executable,'build.py'],check=True,env={**os.environ,'AUTHOR_PREVIEW':str(int(private))})
build(False)
assert not Path('dist/review').exists()
assert 'Author review' not in Path('dist/index.html').read_text()
build(True)
items=json.load(open('dist/review/queue.json'))['items']
assert len(items)==79 and len({x['id'] for x in items})==79
assert sum(x['kind']=='Editorial' for x in items)==14
assert {x['id'] for x in items if x['kind']=='Platform'}==set(json.load(open('facts.json')))
assert 'review/' not in Path('dist/search.json').read_text()
assert 'Author review' not in Path('dist/editions/first/index.html').read_text()
for x in items:
    assert x['proposal'].strip() and x['before'].strip() and len(x['version'])==64
    for url in x['links'].values():
        p=urlsplit(urljoin('https://test/review/',url))
        doc=html.fromstring((Path('dist')/p.path.strip('/')/'index.html').read_text())
        assert not p.fragment or doc.xpath('//*[@id=$a]',a=p.fragment),(x['id'],url)
print('PASS 79 proposals, reader links, version keys and private build isolation')
