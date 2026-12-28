# Slopcore video catalogue / Katalóg diel Slopcore
**Observation / Pozorovanie:** 2026-12-28 · SCO live register / živý register

[JSON dataset / Dátový súbor](data/slopcore_catalogue_20261228.json) · [Earlier bounded sample / Pôvodná ohraničená vzorka](data/slopcore_work_index.json) · [Data guide](DATA_GUIDE.md)

## Coverage / Rozsah

| Metric / Ukazovateľ | Count / Počet |
|---|---:|
| Catalogue page positions retrieved / Získané pozície strán | 63/63 |
| Listed work observations / Pozorovania diel | 1,119 |
| Distinct normalized displayed-credit-title pairs / Odlišné normalizované dvojice kredit–názov | 1,117 |
| Distinct normalized displayed credits / Rozdielne kreditné označenia | 231 |
| Repeated pair groups / Skupiny opakovaných dvojíc | 2 |
| Exact directory-label matches / Presné zhody s adresárom | 1,119 |
| Observations linked to associated project lookups / Pozorovania s odkazom na priradený profil | 155 |
| Historical explicit work URLs from previous sample / Historické priame URL z predchádzajúcej vzorky | 34 |
| Newly registered catalogue page sources / Nové záznamy strán katalógu | 48 |

We followed the catalogue's sequential pagination through all 63 page positions using a text retrieval provider. Pages 1–62 returned 18 observations each; page 63 returned three. Source-reported crawl ages: 60 pages today, one yesterday, two three days ago. The catalogue can change during and between crawls; this is complete traversal of the observed pagination, not a fully synchronized or deduplicated census.

Prešli sme sekvenčné stránkovanie katalógu až po poslednú z 63 strán prostredníctvom poskytovateľa textového vyhľadávania. Strany 1–62 obsahovali po 18 pozorovaní, strana 63 tri. Podľa poskytovateľa bolo 60 strán indexovaných dnes, jedna včera a dve pred tromi dňami. Katalóg sa môže meniť počas indexácie aj medzi návštevami; ide o úplný prechod pozorovanou pagináciou, nie o simultánny ani deduplikovaný súpis.

## Data interpretation / Interpretácia dát

- A row identifies a dated page position; displayed credits are recorded as seen, including composite labels. Normalization uses NFKC, casefold and collapsed whitespace. The two repeated pairs remain separate page observations, not adjudicated duplicate works.
- All rows match a previously observed directory label under that normalization. Project associations are navigation hints from that directory, not evidence that a specific persona appears in a work. Direct URLs copied from the older sample are marked historical, not reverified; no URL is guessed from a title.
- The publication contains only catalogue metadata and source links. No videos, audio recordings, lyrics, visual assets or personal contact details are copied. Source entries are not independent confirmations, licenses or evidence of memory or autonomy.

- Riadok označuje dátumovanú pozíciu na stránke; zobrazované kredity zachovávame vrátane zložených názvov. Normalizácia používa NFKC, zjednotenie veľkosti písmen a medzier. Dve opakované dvojice ponechávame ako samostatné pozorovania; nejde o rozhodnutie o totožnosti diel.
- Každý riadok sa zhoduje s označením v staršom adresári po normalizácii. Priradenie profilu slúži na navigáciu, nie ako dôkaz účasti persony v diele. Priame URL z predchádzajúcej vzorky označujeme ako historické, bez opätovného overenia; žiadne adresy neodvodzujeme z názvov.
- Vydanie obsahuje iba katalógové metadáta a odkazy. Nekopírujeme videá, audio, texty skladieb, vizuály ani osobné kontaktné údaje. Zdrojové záznamy nie sú nezávislé potvrdenia, licencie ani dôkazy pamäti či autonómie.

The fixed R03 research edition and earlier 255-observation dataset remain untouched. Validate the new snapshot using `python3 tools/check.py` (includes `tools/check_catalogue.py`).

Fixované vydanie R03 a predchádzajúca vzorka 255 pozorovaní zostávajú nedotknuté. Nový snímok overí `python3 tools/check.py`.
