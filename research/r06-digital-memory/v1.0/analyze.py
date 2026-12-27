"""Reproduce the R06 descriptive audit from the pinned public data."""
import argparse, collections, hashlib, json, pathlib
parser=argparse.ArgumentParser()
parser.add_argument("data", type=pathlib.Path)
args=parser.parse_args()
names=["memory_mechanisms.json","projects.json","technical_evidence.json","sources.json"]
raw={n:(args.data/n).read_bytes() for n in names}
m,p,t,s=[json.loads(raw[n]) for n in names]
ids={x["id"] for x in p}; sources={x["id"] for x in s}
assert len(ids)==len(p)==len(m)==len({x["project_id"] for x in m})
assert ids=={x["project_id"] for x in m}
assert all(set(x["source_ids"])<=sources for x in m)
assert all(x["project_id"] in ids and x["source_id"] in sources for x in t)
assert all(type(x["persistence_verified"]) is bool and type(x["independent_test"]) is bool for x in m)
def count(seq): return dict(sorted(collections.Counter(seq).items()))
categories={x["id"]:x["category"] for x in p}
def cross(key):
    return {k:count(x["evidence"] for x in m if key(x)==k) for k in sorted({key(x) for x in m})}
mem_by_id={x["project_id"]:x for x in m}
technical=[x for x in t if x["dimension"]=="continuity-mechanism"]
result={
    "input_sha256":{n:hashlib.sha256(v).hexdigest() for n,v in raw.items()},
    "profile_count":len(p),
    "source_registry_entries":len(s),
    "evidence":count(x["evidence"] for x in m),
    "scope":count(x["scope"] for x in m),
    "mechanisms":count(x["mechanism"] for x in m),
    "scope_by_evidence":cross(lambda x:x["scope"]),
    "category_by_evidence":cross(lambda x:categories[x["project_id"]]),
    "persistence_verified":sum(x["persistence_verified"] for x in m),
    "independent_test":sum(x["independent_test"] for x in m),
    "non_unknown_non_fictional_scopes":sum(x["scope"] not in {"unknown","fictional-theme"} for x in m),
    "documented_identity_toolkit_profiles":sum(categories[x["project_id"]]=="identity-toolkit" and x["evidence"]=="documented" for x in m),
    "identity_toolkit_profiles":sum(categories[x["project_id"]]=="identity-toolkit" for x in m),
    "continuity_technical_rows":len(technical),
    "continuity_technical_distinct_projects":len({x["project_id"] for x in technical}),
    "continuity_technical_evidence":count(x["evidence"] for x in technical),
    "continuity_technical_scopes":count(mem_by_id[x["project_id"]]["scope"] for x in technical),
}
print(json.dumps(result,indent=2,ensure_ascii=False))
