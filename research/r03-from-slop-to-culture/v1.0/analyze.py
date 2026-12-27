"""Reproduce the descriptive counts for R03 from a checkout of the pinned Observatory dataset."""
import argparse, collections, hashlib, json, pathlib, unicodedata
p = argparse.ArgumentParser()
p.add_argument("data", type=pathlib.Path, help="data directory at the documented commit")
args = p.parse_args()
files = ["manifestos.json", "cultural_infrastructure.json", "slopcore_work_index.json", "sources.json"]
raw = {name: (args.data / name).read_bytes() for name in files}
m, i, w, s = [json.loads(raw[name]) for name in files]
def counts(values):
    return dict(sorted(collections.Counter(values).items()))
def norm(s):
    return unicodedata.normalize("NFC", s).strip().lower()
rows = w["rows"]
pairs = collections.Counter((x["creator_directory_id"], norm(x["title"])) for x in rows)
creators = collections.Counter(x["creator_directory_id"] for x in rows)
ids = {x["id"] for x in s}
assert len(ids) == len(s)
assert all(set(x["source_ids"]) <= ids for x in m["entries"] + i["nodes"] + i["workflows"] + w["selected_work_details"])
assert all(x["source_id"] in ids for x in i["edges"])
assert all(x["page_source_id"] in ids for x in rows)
assert len({x["id"] for x in rows}) == len(rows)
result = {
    "input_sha256": {k: hashlib.sha256(v).hexdigest() for k,v in raw.items()},
    "rows": len(rows),
    "pages_observed": len(set(x["page_source_id"] for x in rows)),
    "pages_declared": w["coverage"]["directory_total_pages"],
    "page_counts": counts(x["page_source_id"] for x in rows),
    "distinct_creator_title_pairs": len(pairs),
    "duplicate_creator_title_pairs": [{"creator_id":k[0],"normalized_title":k[1],"rows":v} for k,v in sorted(pairs.items()) if v>1],
    "distinct_creator_labels": len(creators),
    "creator_frequency_distribution": {str(k):v for k,v in sorted(collections.Counter(creators.values()).items())},
    "largest_two_creator_labels_rows": sum(sorted(creators.values(), reverse=True)[:2]),
    "rows_with_creator_profile_links": sum(bool(x["creator_associated_project_ids"]) for x in rows),
    "rows_with_work_urls": sum(bool(x["work_url"]) for x in rows),
    "selected_work_details": len(w["selected_work_details"]),
    "manifesto_kinds": counts(x["kind"] for x in m["entries"]),
    "workflow_evidence": counts(x["evidence"] for x in i["workflows"]),
    "node_evidence": counts(x["evidence"] for x in i["nodes"]),
    "edges": len(i["edges"]),
    "publisher_outgoing_edges": sum(x["from"]=="stagerbn" for x in i["edges"]),
    "distinct_edge_source_ids": len(set(x["source_id"] for x in i["edges"])),
    "source_registry_entries": len(s),
}
assert result["rows"] == w["coverage"]["observation_rows"]
assert result["distinct_creator_title_pairs"] == w["coverage"]["distinct_creator_title_pairs"]
assert result["distinct_creator_labels"] == w["coverage"]["creator_labels"]
assert result["rows_with_creator_profile_links"] == w["coverage"]["rows_with_creator_profile_links"]
print(json.dumps(result, indent=2, ensure_ascii=False))
