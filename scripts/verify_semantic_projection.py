#!/usr/bin/env python3
"""Check the semantic graph, generated human projection and discovery parity."""
import json, subprocess, sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote,urljoin
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'site'; HOST='https://status.fountain.coach/'
class Page(HTMLParser):
 def __init__(self):super().__init__();self.ids=set();self.links=[];self.meta={};self.h1=0;self.ld=[];self.script=False;self.text=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if 'id' in a:assert a['id'] not in self.ids,('duplicate id',a['id']);self.ids.add(a['id'])
  if t=='h1':self.h1+=1
  if t in ('a','link') and a.get('href'):self.links.append(a['href'])
  if t=='meta':self.meta[a.get('name') or a.get('property')]=a.get('content')
  if t=='script' and a.get('type')=='application/ld+json':self.script=True
 def handle_endtag(self,t):
  if t=='script':self.script=False
 def handle_data(self,d):
  if self.script:self.ld.append(d)
  else:self.text.append(d)
def main():
 a=json.loads((SITE/'business-architecture.json').read_text());b=json.loads((SITE/'for-agents/bootstrap.json').read_text());s=json.loads((SITE/'business-architecture.schema.json').read_text())
 import jsonschema
 jsonschema.Draft202012Validator.check_schema(s);jsonschema.validate(a,s,format_checker=jsonschema.FormatChecker())
 assert (SITE/'.well-known/agent-bootstrap.json').read_bytes()==(SITE/'for-agents/bootstrap.json').read_bytes()
 assert a['semanticRevision']==b['semanticRevision']==b['strategicBusinessArchitecture']['semanticRevision']
 assert a['lastReviewed']==b['lastReviewed']==b['freshness']['snapshotAsOf']
 assert a['semanticRevision'] in (SITE/'llms.txt').read_text()
 ids=[a['institution']['id']]; claims=[x['id'] for x in a['evidenceLedger']]
 for k in ('capabilities','assets','products','markets','businessModelPortfolio','semanticComponents','strategicHypotheses'):ids.extend(x['id'] for x in a[k])
 assert len(set(ids))==len(ids) and len(set(claims))==len(claims)
 for r in a['relationships']:assert r['source'] in ids and r['target'] in ids and r['claim'] in claims,r
 assert len({(r['source'],r['predicate'],r['target']) for r in a['relationships']})==len(a['relationships'])
 assert all(n['entity'] in ids for n in a['narrative'])
 for x in a['products']+a['semanticComponents']:assert x['assessment']['development']==x['state']
 pages={}
 for f in SITE.rglob('index.html'):
  q=Page();q.feed(f.read_text());assert q.h1==1,f;pages[f]=q
  if f.parent.name=='references':continue
  assert q.meta['fountain:semantic-revision']==a['semanticRevision'],f
  assert q.meta['og:title'] and q.meta['og:url'] and q.meta['twitter:card'],f
  ld=json.loads(''.join(q.ld));assert any(x.get('@type')=='Organization' and x['name']=='Fountain Coach' for x in ld['@graph']),f
  assert '/for-agents/bootstrap.json' in q.links and '/business-architecture.json' in q.links,f
 for f,q in pages.items():
  base=HOST+f.relative_to(SITE).as_posix()
  for link in q.links:
   u=urlsplit(urljoin(base,link))
   if u.scheme not in ('http','https') or u.netloc!='status.fountain.coach':continue
   path=unquote(u.path).lstrip('/');dest=SITE/path
   if dest.is_dir():dest=dest/'index.html'
   assert dest.is_file(),(str(f.relative_to(SITE)),link)
   if u.fragment and dest in pages:assert unquote(u.fragment) in pages[dest].ids,(str(f.relative_to(SITE)),link)
 home=' '.join(pages[SITE/'index.html'].text); evidence=pages[SITE/'evidence/index.html']; assert all(n['title']['en'] in home and n['text']['en'] in home for n in a['narrative'])
 assert set(claims)<=evidence.ids
 subprocess.run([sys.executable,str(ROOT/'scripts/render_semantic_projection.py'),'--check'],check=True)
 print('STATUS_GRAPH_AND_DISCOVERY_VERIFIED',len(ids),'entities',len(a['relationships']),'relationships',len(claims),'claims',len(pages),'HTML routes')
if __name__=='__main__':main()
