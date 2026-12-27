"""Descriptive audit of R07 technical-evidence coverage, not an autonomy score."""
import argparse, collections, hashlib, itertools, json, pathlib
p=argparse.ArgumentParser()
p.add_argument("data",type=pathlib.Path)
args=p.parse_args()
names=["technical_evidence.json","projects.json","memory_mechanisms.json","sources.json"]
raw={n:(args.data/n).read_bytes() for n in names}
t,p,m,s=[json.loads(raw[n]) for n in names]
project={x["id"]:x for x in p}; source={x["id"]:x for x in s}; memory={x["project_id"]:x for x in m}
assert len(project)==len(p)==len(memory)==len(m)
assert set(project)==set(memory)
assert all(x["project_id"] in project and x["source_id"] in source for x in t)
assert len({(x["project_id"],x["dimension"]) for x in t})==len(t)
def count(x):return dict(sorted(collections.Counter(x).items()))
by=collections.defaultdict(list)
for row in t:by[row["project_id"]].append(row["dimension"])
dims=sorted({x["dimension"] for x in t})
sources=set(x["source_id"] for x in t)
result={
  "input_sha256":{n:hashlib.sha256(v).hexdigest() for n,v in raw.items()},
  "profiles":len(p),
  "technical_records":len(t),
  "projects_with_technical_records":len(by),
  "projects_without_technical_records":len(p)-len(by),
  "distinct_source_ids":len(sources),
  "distinct_sources_by_kind":count(source[x]["kind"] for x in sources),
  "evidence":count(x["evidence"] for x in t),
  "dimension_counts":count(x["dimension"] for x in t),
  "dimension_by_evidence":{d:count(x["evidence"] for x in t if x["dimension"]==d) for d in dims},
  "dimensions_per_covered_project":count(len(v) for v in by.values()),
  "dimension_cooccurrence":{a+" + "+b:sum(a in v and b in v for v in by.values()) for a,b in itertools.combinations(dims,2)},
  "covered_projects_by_category":count(project[id]["category"] for id in by),
  "memory_evidence_in_covered_projects":count(memory[id]["evidence"] for id in by),
  "memory_independent_tests_in_covered_projects":sum(memory[id]["independent_test"] for id in by),
  "memory_persistence_verified_in_covered_projects":sum(memory[id]["persistence_verified"] for id in by),
  "action_interface_projects":sorted(id for id,v in by.items() if "action-interface" in v),
  "decision_governance_projects":sorted(id for id,v in by.items() if "decision-governance" in v),
}
print(json.dumps(result,indent=2,ensure_ascii=False))
