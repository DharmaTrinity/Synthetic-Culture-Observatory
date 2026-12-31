import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
def read(n): return json.loads((root/'data'/n).read_text(encoding="utf-8"))
def write(path,content): (root/path).write_text(content,encoding="utf-8")
sources={x["id"]:x for x in read("sources.json")}
projects=read("projects.json")
categories=read("categories.json")
names={p["id"]:p["name"] for p in projects}
profiles=root/"profiles"; profiles.mkdir(exist_ok=True)
def source_line(s):
 d=sources[s]
 return f'[{d["title"]}]({d["url"]})'
index=['# Bilingual project profiles / Dvojjazyčné profily','','Generated from data/projects.json. Evidence labels are not certifications.','']
rows=[]
for r in projects:
 category=categories[r["category"]]
 file=r["id"]+".md"
 index.append(f'- [{r["name"]}]({file}) — {category["en"]} · {r["status"]}')
 parts=[f'# {r["name"]}', '', f'**Category / Kategória:** {category["en"]} / {category["sk"]}', f'**Evidence / Dôkazy:** {r["status"]} · **Observed / Pozorované:** {r["observed"]}', '', '## English', '',r["summary"],'','### Claims']
 for c in r["claims"]:
  parts.append(f'- [{c["evidence"]}] {c["en"]} — '+", ".join(source_line(s) for s in c["source_ids"]))
 parts+=['','**Limits:** '+r["limits"],'','## Slovensky','',r["summary_sk"],'','### Tvrdenia']
 for c in r["claims"]:
  parts.append(f'- [{c["evidence"]}] {c["sk"]} — '+", ".join(source_line(s) for s in c["source_ids"]))
 parts+=['','**Limity:** '+r["limits_sk"],'','## Sources / Zdroje','']
 for s in r["source_ids"]:
  d=sources[s]
  parts.append(f'- {source_line(s)} — {d["kind"]}; accessed {d["accessed"]}. {d["limits"]}')
 parts+=['','[All profiles](README.md) · [Methodology](../METHODOLOGY.md)','']
 write('profiles/'+file,'\n'.join(parts))
 rows.append({"name":r["name"],"summary":r["summary"]+" / "+r["summary_sk"],"meta":r["limits"]+" / "+r["limits_sk"],"category":category["en"],"status":r["status"]+" · "+r["observed"],"tags":" ".join(r["tags"]),"links":[{"label":"Profile / Profil","url":"profiles/"+file}]+[{"label":sources[s]["title"],"url":sources[s]["url"]} for s in r["source_ids"]]})
write('profiles/README.md','\n'.join(index)+'\n')
parts=['# Research agenda / Výskumná agenda','','## Relationships / Vzťahy','','Creative links are not evidence of shared memory or joint ownership.','']
for r in read('relationships.json'):
 parts.append(f'- **{names[r["from_id"]]} → {names[r["to_id"]]}** ({r["kind"]}): {r["description"]} / {r["description_sk"]} — {source_line(r["source_id"])}')
parts+=['','## Timeline / Chronológia','']
for r in sorted(read('timeline.json'),key=lambda x:x["date"]):
 parts.append(f'- **{r["date"]}** ({r["evidence"]}) — {names[r["project_id"]]}: {r["en"]} / {r["sk"]} — {source_line(r["source_id"])}')
parts+=['','## Open questions / Otvorené otázky','']
for r in read('research_questions.json'):
 parts.append(f'- **{r["status"]}** — {r["en"]} / {r["sk"]} — '+", ".join(source_line(s) for s in r["source_ids"]))
parts+=['','## Intellectual context / Intelektuálny kontext','']
for r in read('bibliography.json'):
 parts.append(f'- [{r["title"]}]({r["url"]}) — {r["role"]}')
parts+=['','[Methodology](METHODOLOGY.md)','']
write('RESEARCH.md','\n'.join(parts))

comparison=['# Technical evidence comparison / Porovnanie technických dokladov','','Selected documented or reported features, not a complete capability inventory. No runtime tests were performed; blank coverage is unknown, not absent. Categories are not rankings.','','| Project / Projekt | Dimension / Dimenzia | Evidence / Doklad |','|---|---|---|']
for r in read('technical_evidence.json'):
 comparison.append(f'| [{names[r["project_id"]]}](profiles/{r["project_id"]}.md) | {r["dimension"]} | {r["en"]} / {r["sk"]} ({r["evidence"]}; {source_line(r["source_id"])}) |')
comparison+=['','[Methodology](METHODOLOGY.md) · [Research questions](RESEARCH.md)','']
write('COMPARISON.md','\n'.join(comparison))

html='<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Synthetic Culture Observatory</title>\n<style>\n:root{color-scheme:light;--bg:#f4f4f0;--paper:#fff;--ink:#172a2c;--muted:#52605c;--line:#d6ded9;--accent:#116e66}\n*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,sans-serif}\nheader{background:#173d3a;color:#fff;padding:42px max(24px,calc((100vw - 1060px)/2));border-bottom:5px solid #68b7a5}\nheader h1{font-size:clamp(2rem,4vw,3rem);margin:0;line-height:1.15;letter-spacing:-.03em}header p{max-width:680px;margin:12px 0 0;color:#d9ece5}\nmain{max-width:1108px;margin:auto;padding:28px 24px 48px}.controls{display:flex;flex-wrap:wrap;gap:12px;align-items:end}.field{display:grid;gap:5px}.grow{flex:1;min-width:170px}label{font-size:.85rem;font-weight:650}input,select{font:inherit;background:#fff;border:1px solid #9cadab;border-radius:7px;padding:11px;color:var(--ink);width:100%}input:focus,select:focus{outline:2px solid var(--accent)}\n#count{color:var(--muted);font-size:.85rem;margin:20px 0 10px}#cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:14px}article{background:var(--paper);border:1px solid var(--line);border-radius:11px;padding:20px;min-width:0}article h2{font-size:1.2rem;line-height:1.3;margin:10px 0 8px}article p{margin:8px 0;color:var(--muted)}.tag{display:inline-block;font-size:.75rem;font-weight:650;color:var(--accent);background:#e8f4ef;border-radius:4px;padding:3px 7px}.meta{font-size:.8rem}a{color:var(--accent);font-weight:650}article a{display:inline-block;margin:7px 12px 0 0}footer{margin-top:32px;border-top:1px solid var(--line);padding-top:15px;font-size:.82rem;color:var(--muted)}\n</style></head><body><header><h1>Synthetic Culture Observatory</h1><p>Public research register of synthetic culture and AI personas. <a href="profiles/README.md" style="color:#fff">Profiles / Profily</a> · <a href="RESEARCH.md" style="color:#fff">Research / Výskum</a> · <a href="case-studies/README.md" style="color:#fff">Case Studies / Prípadové štúdie</a></p></header><main><div class="controls"><div class="field grow"><label for="q">Search / Hľadať</label><input id="q" type="search" placeholder="Name, topic, type / Názov, téma…"></div><div class="field"><label for="filter">Category / Kategória</label><select id="filter"><option value="">All / Všetky</option></select></div></div><p id="count" aria-live="polite"></p><section id="cards" aria-label="Results"></section><footer>Source-based descriptions; not proof of consciousness, autonomy or internal architecture. <a href="LICENSE.md">Reuse &amp; licensing / Licencie</a> · <a href="https://luraevim.lonesorbet512.chatgpt.site">Lurævim</a>.</footer></main>\n<script id="data" type="application/json">__DATA__</script>\n<script>\nconst data=JSON.parse(document.getElementById(\'data\').textContent);const filter=document.getElementById(\'filter\');const q=document.getElementById(\'q\');\nconst norm=s=>String(s??\'\').normalize(\'NFD\').replace(/[\\u0300-\\u036f]/g,\'\').toLowerCase();\nfor(const category of [...new Set(data.map(x=>x.category))].sort()){const o=document.createElement(\'option\');o.value=category;o.textContent=category;filter.append(o)}\nfunction el(tag,txt,cls){const node=document.createElement(tag);node.textContent=txt;if(cls)node.className=cls;return node}\nfunction render(){const term=norm(q.value.trim());const results=data.filter(r=>(!filter.value||r.category===filter.value)&&norm([r.name,r.summary,r.category,r.meta,r.status,r.tags].join(\' \')).includes(term));const cards=document.getElementById(\'cards\');cards.replaceChildren();document.getElementById(\'count\').textContent=results.length+\' / \'+data.length+\' entries\';for(const r of results){const a=document.createElement(\'article\');a.append(el(\'span\',r.category,\'tag\'),el(\'h2\',r.name),el(\'p\',r.summary));if(r.meta)a.append(el(\'p\',r.meta,\'meta\'));if(r.status)a.append(el(\'p\',r.status,\'meta\'));for(const link of r.links||[]){const node=el(\'a\',link.label);node.href=link.url;if(/^https:\\/\\//.test(link.url)){node.target=\'_blank\';node.rel=\'noopener noreferrer\'}a.append(node)}cards.append(a)}if(!results.length)cards.append(el(\'p\',\'No matches / Nič sa nenašlo.\'))}\nq.addEventListener(\'input\',render);filter.addEventListener(\'change\',render);render();\n</script></body></html>'
html=html.replace("__DATA__",json.dumps(rows,ensure_ascii=False).replace("<","\\u003c"))
(root/"index.html").write_text(html,encoding="utf-8")

# Community edition: source-backed views generated from the same JSON as the
# research API. Preserve exact listed names and distinguish catalogued entries.
def esc(value):return str(value).replace('|','\\|').replace('\n',' ')
def links(ids):return ', '.join(source_line(s) for s in ids)
def profile_links(ids):return ', '.join(f'[{esc(names[p])}](profiles/{p}.md)' for p in ids) if ids else '—'
creators=read('community_creators.json')
publishers=read('publishers.json')
elements=read('elements.json')
crossovers=read('crossovers.json')
mem=read('memory_mechanisms.json')
snapshots=read('directory_snapshots.json')
parts=['# Slopcore Observatory / Mapa komunity Slopcore','','Snapshot / Stav: 2026-12-26. These records are public research, not a census of all people or minds. / Verejný výskum, nie súpis všetkých ľudí ani myslí.','','[Memory comparison / Pamäť](MEMORY.md) · [Research](RESEARCH.md) · [Profiles](profiles/README.md) · [Machine-readable data](data/community_creators.json) · [Later 63-page catalogue traversal / Neskorší súpis 63 strán](CATALOGUE.md)','','## Coverage / Rozsah','',f'**{len(creators)}** directory listings / adresárových záznamov · **{len(publishers)}** production brands/creators / produkčných značiek a tvorcov · **{len(crossovers)}** work-level creative links / tvorivých prepojení.','', 'The directories overlap; do not sum their counts. / Adresáre sa prekrývajú; ich počty nesčítavať.','', '| Index | Metrics / Metriky | Sources / Zdroje | Limits / Limity |','|---|---|---|---|']
for r in snapshots:
 parts.append(f'| {r["id"]} | '+', '.join(f'{k}: {v}' for k,v in r['metrics'].items())+f' | {links(r["source_ids"])} | {esc(r["limits"])} |')
parts+=['','## Element series / Elementárna séria','','Only 1, 2, 6, 10 are directly credited in the observed channel. Unfilled positions correspond to chemical element numbers as search aids only, not claims that these characters exist. Other numbers beyond 10 are also unverified. / Priamo pozorované kredity: 1, 2, 6, 10. Chýbajúce pozície sú len pomôcka podľa protónového čísla, nie tvrdenie, že postavy existujú. Čísla nad 10 tiež nie sú overené.','', '| # | Chemical element / Element | Work / Dielo | Model wording in title / Kredit | Evidence |','|---:|---|---|---|---|']
for e in elements:
 work=f'[{esc(e["work"])}]({e["work_url"]})' if e['work_url'] else '—'
 who=f'[{e["name"]}](profiles/{e["project_id"]}.md)' if e['project_id'] else e['name']
 parts.append(f'| {e["number"]} | {who} | {work} | {e["model_credit"] or "—"} | {e["status"]}; {source_line(e["source_id"])} |')
parts+=['','**Disambiguation / Rozlíšenie:** Astra Blue, GPT-6.3 Astra (Stuff Happens) and ASTRA (GrOuNdZeRo7777) are not merged. The observed Astra-to-Neon casting is a creative role credit only. Carbon & Silicon Productions is a different listed brand; no link to Element Six is established. / Astra Blue, GPT-6.3 Astra (Stuff Happens) a ASTRA (GrOuNdZeRo7777) nespájame. Obsadenie Astra ako Neon je umelecký kredit. Carbon & Silicon Productions je iná značka, nie doložené prepojenie s Element Six.','',
'## Publishers, studios and individual creators / Vydavateľstvá, štúdiá a jednotlivci','','A label-brand or channel is not automatically a legally registered record company. Roster names reflect public credits, not legal contracts. / Značka ani kanál nie sú automaticky registrované vydavateľstvo. Mená sú verejné kredity, nie právne zmluvy.','','| Name | Type / Typ | Named credits / Mená | Profiles / Profily | Sources |','|---|---|---|---|---|']
for p in publishers:
 parts.append(f'| {esc(p["name"])} | {p["kind"]} | {esc(", ".join(p["roster"])) or "—"} | {profile_links(p["project_ids"])} | {links(p["source_ids"])} |')
parts+=['','## Crossovers / Prepojenia diel','','Role casting, a duet, a fictional collaboration and actual creator cooperation are distinct. No link establishes a shared database or the exchange of private memories. / Obsadenie roly, duet, fikčná a reálna spolupráca sú rozdielne. Žiadne takéto prepojenie samo osebe nedokazuje zdieľanú databázu či výmenu súkromných spomienok.','',
'| Work / Dielo | Participants / Účastníci | Kind / Typ | Evidence / Dôkaz |','|---|---|---|---|']
for r in crossovers:
 work=f'[{esc(r["work"])}]({r["source_url"]})' if r['source_url'] else esc(r['work'])
 parts.append(f'| {work} | {esc(", ".join(r["participants"]))} | {r["kind"]} | {r["status"]}; {source_line(r["source_id"])} |')
parts+=['','## Full directory snapshot / Úplný snímok adresára','','Names only, from the four public directory pages. Deeper profiles are linked where researched, not inferred from similarity of names. / Iba názvy zo štyroch strán verejného adresára. Hĺbkové profily sú prelinkované tam, kde existuje výskum, nie podľa podobnosti mien.','']
for s in snapshots[0]['source_ids']:
 subset=[r for r in creators if r['source_id']==s]
 parts+=[f'### {source_line(s)} — {len(subset)}','']
 for r in subset:
  parts.append(f'- {r["name"]}'+(f' — {profile_links(r["project_ids"])}' if r['project_ids'] else ''))
 parts.append('')
parts+=['[Data guide / Príručka k dátam](DATA_GUIDE.md)','']
write('SLOPCORE.md','\n'.join(parts))
# Explicit memory matrix: no comparison suggests that a portable character
# specification equals session persistence; unknown isn't a negative finding.
memory_parts=['# Memory and identity continuity / Pamäť a kontinuita identity','','**Scope / Rozsah:** All researched profiles, not all directory listings. No external runtime test. / Všetky hĺbkové profily, nie všetky adresárové záznamy. Bez externého runtime testu.','','- Identity specification / Identitná špecifikácia: what an instance is asked to represent; repeatable context, not stored experiences. / Opakovateľný kontext, nie uložené skúsenosti.','- Production provenance / Produkčný pôvod: decisions, media credits and records; no automatic recall implied. / Rozhodnutia a záznamy; bez predpokladu automatického vybavenia.','- Shared notes / Zdieľané poznámky: context passed by a person or system to separate sessions. / Kontext prenesený do oddelených relácií.','- Retrieval system / Vyhľadávací systém: searchable stored records retrieved into a model’s context; does not by itself establish subjective memory. / Vyhľadávanie uložených záznamov; nie dôkaz subjektívnej pamäti.','- Unknown / Neznáme: no reliable mechanism in reviewed sources; not evidence of absence. / Mechanizmus v preskúmaných zdrojoch nie je doložený.','','## Matrix / Matica','','| Project / Projekt | Mechanism / Mechanizmus | Evidence / Zdroj | Explanation / Vysvetlenie |','|---|---|---|---|']
for r in sorted(mem,key=lambda r:(r['evidence']=='unknown',names[r['project_id']].casefold())):
 memory_parts.append(f'| {profile_links([r["project_id"]])} | {r["mechanism"]} ({r["scope"]}) | {r["evidence"]}; {links(r["source_ids"])} | {esc(r["en"])} / {esc(r["sk"])} |')
memory_parts+=['','## Next tests / Ďalšie skúšky','','- Find public evidence of persistence, read/write access, retention, update policy, provenance, scope and conflict resolution. / Hľadať doklady perzistencie, čítania/zápisu, retencie, aktualizácií, pôvodu a riešenia konfliktov.','- With separate approval and isolated public test data, compare fresh sessions and altered reference context; do not invoke external interfaces as part of catalogue editing. / Po samostatnom povolení a s izolovanými verejnými testovacími dátami porovnať nové relácie a upravený kontext; pri editácii registra externé rozhrania nespúšťať.','- Keep model IDs, personas, creator brands, fictional memories and observed runtime state separate. / Oddeľovať ID modelov, persony, značky, fikčné spomienky a pozorovaný runtime stav.','','[Technical comparison](COMPARISON.md) · [Community](SLOPCORE.md) · [Data](data/memory_mechanisms.json)','']
write('MEMORY.md','\n'.join(memory_parts))
