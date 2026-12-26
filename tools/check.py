import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sources=json.loads((root/'data/sources.json').read_text())
projects=json.loads((root/'data/projects.json').read_text())
assert len({r['id'] for r in sources})==len(sources)
assert len({r['id'] for r in projects})==len(projects)
for s in sources: assert s['url'].startswith('https://') and s['kind'] in {'primary','secondary'} and s['accessed']
for p in projects: assert p['source_id'] in {s['id'] for s in sources} and p['limits'] and p['observed']
print('OK:',len(projects),'projects;',len(sources),'sources')
