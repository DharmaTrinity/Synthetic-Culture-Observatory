"""Validate the independent dated Slopcore catalogue traversal; do not rewrite its earlier research sample."""
import json, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(n):return json.loads((root/'data'/n).read_text(encoding='utf-8'))
def norm(s):return ' '.join(unicodedata.normalize("NFKC",s).casefold().split())
sources={x["id"]:x for x in read("sources.json")}
creators={x["id"]:x for x in read("community_creators.json")}
prior={x["id"]:x for x in read("slopcore_work_index.json")["rows"]}
data=read("slopcore_catalogue_20261228.json")
assert data["schema_version"]==1 and data["observed"]=="2026-12-28"
cov=data["coverage"];pages=data["pages"];rows=data["rows"]
assert [p["page"] for p in pages]==list(range(1,64))
assert len({p["source_id"] for p in pages})==63
assert all(p["url"]==sources[p["source_id"]]["url"] for p in pages)
positions=defaultdict(list); pairs=defaultdict(list); ids=set()
for r in rows:
    assert r["id"] not in ids;ids.add(r["id"])
    sid=r["page_source_id"]
    assert sid in sources and sid.startswith("slop-videos-")
    p=int(sid.rsplit("-",1)[1])
    assert r["id"]==f"slop-catalogue-20261228-p{p}-{r['ordinal_on_page']}"
    assert r["title"].strip() and r["displayed_credit"].strip() and r["evidence"]=="catalogued"
    positions[sid].append(r["ordinal_on_page"])
    pairs[norm(r["displayed_credit"]),norm(r["title"])].append(r["id"])
    cid=r["directory_label_match_id"]
    if cid:
        assert norm(creators[cid]["name"])==norm(r["displayed_credit"])
        assert r["creator_associated_project_ids"]==creators[cid]["project_ids"]
    else:assert not r["creator_associated_project_ids"]
    if r["previous_sample_work_url"]:
        old=prior[r["previous_sample_observation_id"]]
        assert old["work_url"]==r["previous_sample_work_url"]
        assert (norm(old["creator_label"]),norm(old["title"]))==(norm(r["displayed_credit"]),norm(r["title"]))
    else:assert r["previous_sample_observation_id"] is None
for p in pages:
    assert positions[p["source_id"]]==list(range(1,p["row_count"]+1))
    assert p["row_count"]==(3 if p["page"]==63 else 18)
assert len(rows)==cov["observation_rows"]==1119
assert len(pairs)==cov["distinct_normalized_credit_title_pairs"]==1117
assert len({k[0] for k in pairs})==cov["distinct_normalized_displayed_credits"]==231
assert cov["pages_observed"]==cov["directory_total_pages_reported"]==63 and not cov["pages_not_observed"]
assert cov["repeated_pair_groups"]==sum(len(v)>1 for v in pairs.values())
assert cov["extra_repeated_pair_rows"]==sum(len(v)-1 for v in pairs.values())
assert {(x["normalized_displayed_credit"],x["normalized_title"]):x["observation_ids"] for x in data["repeated_pair_groups"]}=={k:v for k,v in pairs.items() if len(v)>1}
assert cov["rows_with_exact_directory_label_match"]==sum(r["directory_label_match_id"] is not None for r in rows)
assert cov["rows_with_associated_project_lookup"]==sum(bool(r["creator_associated_project_ids"]) for r in rows)
assert cov["rows_with_prior_sample_url_not_rechecked"]==sum(bool(r["previous_sample_work_url"]) for r in rows)
assert cov["source_age_counts"]==dict(Counter(p["provider_reported_crawl_age"] for p in pages))
print("OK: 63 page positions, 1119 observations, 1117 normalized credit/title pairs, 231 credit labels; two repeat groups retained.")
