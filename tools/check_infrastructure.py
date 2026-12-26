"""Validate public cultural-infrastructure and bounded work observation datasets."""
import json, re
from pathlib import Path
from datetime import date
from urllib.parse import urlparse
root=Path(__file__).resolve().parents[1]
def read(name): return json.loads((root/'data'/name).read_text(encoding='utf-8'))
def ix(rows):
 result={}
 for row in rows:
  i=row['id']
  assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',i) and i not in result,i
  result[i]=row
 return result
def refs(ids,index,allow_empty=False):
 assert isinstance(ids,list) and (allow_empty or ids) and len(ids)==len(set(ids)) and set(ids)<=index.keys(),ids
def dates(s): assert date.fromisoformat(s).isoformat()==s
def https(s):
 p=urlparse(s)
 assert p.scheme=='https' and p.hostname and not p.username and not p.password,s
src=ix(read('sources.json')); creators=ix(read('community_creators.json')); projects=ix(read('projects.json'))
infra=read('cultural_infrastructure.json'); manifests=read('manifestos.json'); work=read('slopcore_work_index.json')
for d in (infra,manifests,work):
 assert d['schema_version']==1
 dates(d['observed'])
nodes=ix(infra['nodes']); edges=ix(infra['edges']); flows=ix(infra['workflows']); observations=ix(infra['observations'])
for n in nodes.values():
 refs(n['source_ids'],src); dates(n['observed'])
 assert n['evidence'] in {'documented','reported','catalogued'} and n['en'] and n['sk']
for e in edges.values():
 assert e['from'] in nodes and e['to'] in nodes and e['from']!=e['to'] and e['source_id'] in src
 dates(e['observed'])
for w in flows.values():
 refs(w['source_ids'],src); refs(w['project_ids'],projects,True)
 assert w['steps'] and w['en'] and w['sk']
for o in observations.values():
 assert o['node_id'] in nodes
 refs(o['source_ids'],src); dates(o['observed'])
 assert all(type(v)==int and v>=0 for v in o['metrics'].values())
tools=infra['slopcore_tool_labels']
assert len(tools)==len(set(tools))
m=ix(manifests['entries'])
assert manifests['comparison_source_id'] in src
for r in m.values():
 refs(r['source_ids'],src); dates(r['observed'])
 assert r['kind'] in {'normative','satirical'} and r['en'] and r['sk'] and r['tension_en'] and r['tension_sk']
rows=ix(work['rows']); positions=set(); pages=set()
for r in rows.values():
 c=creators[r['creator_directory_id']]
 assert r['creator_label'].casefold()==c['name'].casefold(),r['id']
 assert r['creator_associated_project_ids']==c['project_ids']
 assert r['page_source_id'] in src and r['page_source_id'].startswith('slop-videos-')
 page=int(r['page_source_id'].split('-')[-1]); pages.add(page)
 pos=(page,r['ordinal_on_page'])
 assert pos not in positions and r['ordinal_on_page']>=1; positions.add(pos)
 assert r['evidence']=='catalogued'; dates(r['observed'])
 if r['work_url'] is not None: https(r['work_url'])
c=work['coverage']
assert sorted(pages)==c['pages_observed'] and sorted(set(range(1,c['directory_total_pages']+1))-pages)==c['pages_not_observed']
assert len(rows)==c['observation_rows']
assert len({(r['creator_label'].casefold(),r['title'].casefold()) for r in rows.values()})==c['distinct_creator_title_pairs']
assert len({r['creator_directory_id'] for r in rows.values()})==c['creator_labels']
assert sum(bool(r['creator_associated_project_ids']) for r in rows.values())==c['rows_with_creator_profile_links']
assert {x['page'] for x in c['source_ages']}==pages
for w in ix(work['selected_work_details']).values():
 refs(w['source_ids'],src); refs(w['explicit_participant_project_ids'],projects,True)
 assert w['creator_directory_id'] in creators
 assert w['workflow_id'] is None or w['workflow_id'] in flows
 assert w['tool_labels'] is None or (len(w['tool_labels'])==len(set(w['tool_labels'])) and set(w['tool_labels'])<=set(tools))
 if w['catalogue_published_date'] is not None: dates(w['catalogue_published_date'])
 assert w['runtime_memory']=='unknown'; dates(w['observed'])
print(f"OK: {len(nodes)} infrastructure nodes, {len(edges)} links, {len(flows)} workflow cases, {len(m)} manifestos; {len(rows)} work observations on {len(pages)} of {c['directory_total_pages']} pages (partial coverage).")
