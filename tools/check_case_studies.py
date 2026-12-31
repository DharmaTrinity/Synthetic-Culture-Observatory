"""Integrity checks for the separate versioned cultural case-study series."""
import hashlib,json,re
from datetime import date
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
repo='luraevim/Synthetic-Culture-Observatory'
data=json.loads((ROOT/'case-studies/catalog.json').read_text())
assert data['schema_version']=='1.0' and data['count']==len(data['studies'])
assert len({s['id'] for s in data['studies']})==len(data['studies'])
projects={x['id'] for x in json.loads((ROOT/'data/projects.json').read_text())}
def check(v):
    assert v['repository']==repo and v['path'].startswith('case-studies/')
    p=ROOT/v['path']; assert p.is_file() and p.resolve().is_relative_to(ROOT/'case-studies')
    assert v['url']==f'https://github.com/{repo}/blob/main/{v["path"]}'
    assert v['raw_url']==f'https://raw.githubusercontent.com/{repo}/main/{v["path"]}'
    assert v['sha256']==hashlib.sha256(p.read_bytes()).hexdigest()
    return p
seen=set()
for st in data['studies']:
    assert re.fullmatch(r'SC-\d{3}',st['id'])
    assert date.fromisoformat(st['release_date']).isoformat()==st['release_date']
    assert st['review_status']=='not externally peer-reviewed'
    assert set(st['project_ids'])<=projects
    assert set(st['editions'])=={'en','sk'}
    for l,e in st['editions'].items():
        for typ,suf in (('markdown','.md'),('pdf','.pdf')):
            p=check(e[typ]);assert p.suffix==suf and p not in seen;seen.add(p)
            if suf=='.pdf':assert p.read_bytes().startswith(b'%PDF-') and e[typ]['pages']>0
            else:
                t=p.read_text()
                assert not re.search(r'https?://chatgpt\.com/|github\.com/luraevim/(?:DPIA|Possible-Universe)|libfile_',t,re.I)
                assert st['edition'] in t
    method=check(st['method']); manifest=check(st['checksums'])
    for line in manifest.read_text().splitlines():
        digest,name=line.split('  ',1);p=manifest.parent/name
        assert p.resolve().is_relative_to(manifest.parent) and p.is_file()
        assert digest==hashlib.sha256(p.read_bytes()).hexdigest()
    assert {p.name for p in manifest.parent.iterdir()}=={'README.md','SHA256SUMS','en.md','en.pdf','sk.md','sk.pdf'}
print(f'OK: {data["count"]} versioned case studies; {len(seen)} verified manuscript files')
