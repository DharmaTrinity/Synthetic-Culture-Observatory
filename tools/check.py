import json,re
from datetime import date
from pathlib import Path
from urllib.parse import urlparse
root=Path(__file__).resolve().parents[1]
def read(n): return json.loads((root/'data'/n).read_text(encoding='utf-8'))
def valid_id(x): return isinstance(x,str) and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',x)
def nonempty(x): return isinstance(x,str) and bool(x.strip())
def dated(x):
 assert isinstance(x,str) and date.fromisoformat(x).isoformat()==x
def https(x):
 p=urlparse(x)
 return p.scheme=='https' and bool(p.hostname) and p.username is None and p.password is None
def index(rows):
 result={}
 for r in rows:
  assert valid_id(r['id']) and r['id'] not in result, r['id']
  result[r['id']]=r
 return result
def refs(items,registry):
 assert isinstance(items,list) and items and len(set(items))==len(items) and set(items)<=registry.keys(),items
def dual(r,keys):
 for k in keys: assert nonempty(r[k]),k
sources=index(read('sources.json'))
projects=index(read('projects.json'))
categories=read('categories.json')
relationships=index(read('relationships.json'))
timeline=index(read('timeline.json'))
questions=index(read('research_questions.json'))
bibliography=index(read('bibliography.json'))
evidence={'documented','reported','catalogued'}
assert len({s['url'] for s in sources.values()})==len(sources)
for s in sources.values():
 assert https(s['url']) and s['kind'] in {'primary','secondary'}
 dated(s['accessed'])
 dual(s,['title','limits'])
for k,v in categories.items():
 assert valid_id(k); dual(v,['en','sk'])
for p in projects.values():
 dual(p,['name','summary','summary_sk','limits','limits_sk'])
 assert p['category'] in categories and p['status'] in evidence
 dated(p['observed'])
 refs(p['source_ids'],sources)
 assert p['source_id']==p['source_ids'][0]
 assert p['tags'] and len(set(p['tags']))==len(p['tags']) and all(valid_id(x) for x in p['tags'])
 assert p['claims']
 union=[]
 for c in p['claims']:
  dual(c,['en','sk'])
  refs(c['source_ids'],sources)
  assert c['evidence'] in evidence
  if c['evidence']=='documented':
   assert any(sources[x]['kind']=='primary' for x in c['source_ids']),p['id']
  union+=c['source_ids']
 assert list(dict.fromkeys(union))==p['source_ids']
for r in relationships.values():
 assert r['from_id'] in projects and r['to_id'] in projects and r['from_id']!=r['to_id']
 assert r['source_id'] in sources and valid_id(r['kind'])
 assert r['source_id'] in projects[r['from_id']]['source_ids']
 dated(r['observed']); dual(r,['description','description_sk'])
for t in timeline.values():
 assert t['project_id'] in projects and t['source_id'] in sources
 assert t['source_id'] in projects[t['project_id']]['source_ids']
 assert t['evidence'] in evidence
 if t['precision']=='day': dated(t['date'])
 elif t['precision']=='month':
  assert re.fullmatch(r'\d{4}-\d{2}',t['date'])
  dated(t['date']+'-01')
 else: raise AssertionError(t)
 dual(t,['en','sk'])
for q in questions.values():
 assert q['status'] in {'open','resolved'}
 refs(q['project_ids'],projects); refs(q['source_ids'],sources); dual(q,['en','sk'])
for b in bibliography.values():
 assert https(b['url']) and b['url'].startswith('https://github.com/Ligethazy/Dharma-Publications/')
 dual(b,['title','role'])
technical=read('technical_evidence.json')
dims={'identity-resources','data-interface','continuity-mechanism','decision-governance','action-interface','interaction-link'}
unique=set()
for r in technical:
 assert r['project_id'] in projects and r['dimension'] in dims
 key=(r['project_id'],r['dimension'])
 assert key not in unique
 unique.add(key)
 assert r['source_id'] in projects[r['project_id']]['source_ids']
 assert r['evidence'] in evidence
 dual(r,['en','sk'])
print('OK:',len(technical),'technical observations (no runtime tests)')
print('OK:',len(projects),'projects;',len(sources),'sources;',sum(len(p['claims']) for p in projects.values()),'claims;',len(relationships),'relationships;',len(timeline),'events;',len(questions),'research questions')
