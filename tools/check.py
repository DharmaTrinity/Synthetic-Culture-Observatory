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
 assert https(b['url']) and b['url'].startswith('https://github.com/luraevim/Dharma-Publications/')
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

# Slopcore community data is a separate evidence layer. Every cross-reference
# must resolve to a public source or a researched project; unknown is explicit.
creators=index(read('community_creators.json'))
snapshots=index(read('directory_snapshots.json'))
elements=index(read('elements.json'))
publishers=index(read('publishers.json'))
crossovers=index(read('crossovers.json'))
memory=read('memory_mechanisms.json')
for c in creators.values():
 dual(c,['name'])
 assert c['status']=='catalogued' and c['source_id'] in sources
 dated(c['observed'])
 assert isinstance(c['project_ids'],list) and len(set(c['project_ids']))==len(c['project_ids']) and set(c['project_ids'])<=projects.keys()
for s in snapshots.values():
 refs(s['source_ids'],sources); dated(s['observed'])
 if s['as_of'] is not None: dated(s['as_of'])
 dual(s,['limits'])
 assert s['metrics'] and all(valid_id(x.replace('_','-')) and type(v)==int and v>=0 for x,v in s['metrics'].items())
directory=snapshots['slopcore-four-pages']
assert len(creators)==directory['metrics']['artist_entries']
assert len(directory['source_ids'])==directory['metrics']['pages']
assert all(c['source_id'] in directory['source_ids'] for c in creators.values())
from collections import Counter
assert Counter(c['source_id'] for c in creators.values())=={'slop-artists-1':60,'slop-artists-2':60,'slop-artists-3':60,'slop-artists-4':52}
assert len({r['number'] for r in elements.values()})==len(elements)
for e in elements.values():
 dated(e['observed']);dual(e,['name'])
 assert type(e['number'])==int and 1<=e['number']<=118 and e['source_id'] in sources and e['publisher_id'] in projects and e['runtime_memory']=='unknown'
 assert e['status'] in {'documented','open'}
 if e['status']=='documented':
  assert e['project_id'] in projects and e['source_id'] in projects[e['project_id']]['source_ids']
  assert nonempty(e['work']) and nonempty(e['model_credit']) and https(e['work_url'])
 else:
  assert all(e[k] is None for k in ['project_id','model_credit','work','work_url'])
for p in publishers.values():
 refs(p['project_ids'],projects);refs(p['source_ids'],sources)
 dated(p['observed']);dual(p,['name','limits'])
 assert valid_id(p['kind'])
 assert isinstance(p['roster'],list) and len(set(p['roster']))==len(p['roster']) and all(nonempty(x) for x in p['roster'])
for r in crossovers.values():
 refs(r['project_ids'],projects);dated(r['observed']);dual(r,['work','description','description_sk'])
 assert r['source_id'] in sources and r['status'] in evidence and valid_id(r['kind'])
 assert len(r['participants'])>=2 and len(set(r['participants']))==len(r['participants']) and all(nonempty(x) for x in r['participants'])
 assert r['source_url'] is None or https(r['source_url'])
 if r['status']=='documented':assert sources[r['source_id']]['kind']=='primary'
assert len(memory)==len(projects) and {r['project_id'] for r in memory}==projects.keys()
for r in memory:
 refs(r['source_ids'],sources)
 assert set(r['source_ids'])<=set(projects[r['project_id']]['source_ids'])
 assert r['evidence'] in evidence|{'unknown'} and valid_id(r['mechanism']) and valid_id(r['scope'])
 assert r['independent_test'] is False and r['persistence_verified'] is False
 if r['evidence']=='unknown':assert r['mechanism']==r['scope']=='unknown'
 if r['evidence']=='documented':assert any(sources[s]['kind']=='primary' for s in r['source_ids'])
 dual(r,['en','sk'])
print('OK:',len(creators),'directory entries;',len(publishers),'publisher/creator profiles;',len(crossovers),'work crossovers;',len(elements),'element positions;',len(memory),'memory assessments')

# Validate the independent infrastructure and bounded work-observation layer.
import runpy
runpy.run_path(str(root/'tools/check_infrastructure.py'),run_name='__main__')

# Validate the later full traversal separately from the fixed R03 sample.
runpy.run_path(str(root/'tools/check_catalogue.py'),run_name='__main__')

# Separate interpretive case-study editions (not registry statistics or R-series).
runpy.run_path(str(root/'tools/check_case_studies.py'),run_name='__main__')
