"""Reproduce the R04 baseline. This script does not perform network requests."""
import argparse, collections, hashlib, json, pathlib, urllib.parse
p=argparse.ArgumentParser()
p.add_argument("data",type=pathlib.Path)
p.add_argument("--baseline",type=pathlib.Path,default=pathlib.Path(__file__).with_name("baseline.json"))
args=p.parse_args()
raw={n:(args.data/n).read_bytes() for n in ["projects.json","sources.json"]}
raw["baseline.json"]=args.baseline.read_bytes()
projects,sources,baseline=[json.loads(raw[n]) for n in ["projects.json","sources.json","baseline.json"]]
src={x["id"]:x for x in sources}
assert len({x["id"] for x in projects})==len(projects)
assert len(src)==len(sources)
assert all(x["source_id"] in x["source_ids"] and set(x["source_ids"])<=set(src) for x in projects)
cohort={x["id"]:x for x in baseline["cohort"]}
assert set(cohort)=={x["source_id"] for x in projects}
assert len(cohort)==len(baseline["cohort"])
assert {k for k,v in cohort.items() if v["excluded"]}=={"stuff-channel","stuff-index"}
for id,row in cohort.items():
    assert row["url"]==src[id]["url"] and row["kind"]==src[id]["kind"]
    assert row["project_ids"]==[x["id"] for x in projects if x["source_id"]==id]
rows=baseline["observations"]
assert len(rows)==len({x["source_id"] for x in rows})
assert {x["source_id"] for x in rows}=={k for k,v in cohort.items() if not v["excluded"]}
for r in rows:
    a=cohort[r["source_id"]]
    assert all(r[k]==a[k] for k in ["url","kind","project_ids"])
    assert r["status"] in {"text-retrieved","provider-unavailable"}
    if r["status"]=="text-retrieved":assert r["returned_url"] and r["crawl_age"]
    else:assert r["returned_url"] is None
def host(url):return urllib.parse.urlparse(url).hostname
def counts(values):return dict(sorted(collections.Counter(values).items()))
hosts_by_project={x["id"]:{host(src[id]["url"]) for id in x["source_ids"]} for x in projects}
source_ids=set(id for x in projects for id in x["source_ids"])
all_hosts=set.union(*hosts_by_project.values())
result={
  "input_sha256":{n:hashlib.sha256(v).hexdigest() for n,v in raw.items()},
  "profiles":len(projects),
  "project_link_cohort":len(cohort),
  "excluded_urls":sum(x["excluded"] for x in cohort.values()),
  "excluded_profile_main_links":sum(len(x["project_ids"]) for x in cohort.values() if x["excluded"]),
  "eligible_urls":len(rows),
  "retrieval_status":counts(r["status"] for r in rows),
  "retrieval_by_kind":{k:counts(r["status"] for r in rows if r["kind"]==k) for k in ["primary","secondary"]},
  "reported_crawl_age":counts(r["crawl_age"] for r in rows if r["status"]=="text-retrieved"),
  "returned_url_differs":sum(r["returned_url"]!=r["url"] for r in rows if r["status"]=="text-retrieved"),
  "supplementary_search":counts(x["result"] for x in baseline["additional_search"]),
  "cohort_hostname_counts":counts(host(r["url"]) for r in rows),
  "cohort_distinct_hostnames":len({host(r["url"]) for r in rows}),
  "profile_source_ids_total":len(source_ids),
  "profile_hostnames_total":len(all_hosts),
  "profile_counts_by_number_of_source_ids":counts(len(x["source_ids"]) for x in projects),
  "profile_counts_by_number_of_hostnames":counts(len(h) for h in hosts_by_project.values()),
  "host_failure_exposure":{h:{"profiles_with_host":sum(h in hs for hs in hosts_by_project.values()),"profiles_exclusively_on_host":sum(hs=={h} for hs in hosts_by_project.values())} for h in sorted(all_hosts)},
}
print(json.dumps(result,indent=2,ensure_ascii=False))
