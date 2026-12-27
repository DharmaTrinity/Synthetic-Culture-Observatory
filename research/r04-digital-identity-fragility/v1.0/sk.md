# Krehkosť digitálnej identity

## Východiskový audit dohľadateľnosti verejných zdrojov a závislosti od hostiteľov

**R04 · Výskumná štúdia v1.0 · 27. decembra 2026**  
**Jakob & Dharma · Lurævim / Synthetic Culture Observatory**  
Východisková observačná štúdia; bez externého recenzného konania.

### Abstrakt

Digitálne identity sú rozpoznateľné prostredníctvom verejných referencií, ktorých dostupnosť závisí od platforiem, hostiteľov, indexov, archívov a oprávnení. Stanovujeme východiskové meranie krehkosti na všetkých 49 hĺbkových profiloch fixovaného dátového registra Observatory. Ich hlavné referenčné odkazy zodpovedajú 45 odlišným ID zdrojov; dva mediálne katalógové odkazy sme z priameho získavania textu vylúčili, čím vzniklo 43 vhodných odkazov. Dňa 27. decembra 2026 jediný poskytovateľ vyhľadávania vrátil text 38 stránok (88,4 %) a pri piatich (11,6 %) použiteľný text nevrátil. Jedna z piatich stránok bola pri doplňujúcom vyhľadávaní stále indexovaná na presnej URL. Samostatnou analýzou všetkých zdrojov priradených profilom sme zistili, že 38 zo 49 profilov závisí od jedného presného názvu hostiteľa a 29 zo 49 od jediného zdrojového záznamu. Meriame koncentráciu zdrojov a dohľadateľnosť konkrétnou metódou, nie preukázaný zánik odkazov alebo identít. Navrhujeme longitudinálny dizajn s fixovanou kohortou, ktorý odlíši dočasné výpadky prístupu, migráciu, zmenu obsahu a potvrdený zánik.

### 1. Výskumné otázky

- **Q1:** Koľko hlavných verejných referencií možno k určenému dátumu získať jednotnou metódou textového vyhľadávania?
- **Q2:** Ako koncentrované sú existujúce zdroje profilov podľa hostiteľa a čo by strata hostiteľa znamenala pre evidenčné pokrytie?
- **Q3:** Ako môžu budúce kontroly odlíšiť nedostupný dôkaz od zániku diela alebo identity?

Digitálna identita je reprezentovaná menami, identifikátormi, artefaktmi a vzťahmi; z dostupnosti verejného obsahu nevyvodzujeme subjektívnu identitu či existenciu. Rozlišujeme **referenciu** (URL alebo zdrojový záznam), **reprezentáciu** (obsah dostupný v konkrétnom čase) a **entitu** (projekt alebo personu, ku ktorým sa dôkaz vzťahuje). Strata alebo degradácia jednej referencie neznamená zánik entity.

Literatúra identifikuje dvojitý problém: odkazy môžu prestať fungovať alebo sa môže meniť obsah na adrese, ktorá ešte funguje. Pozri [Klein a kol. (2014), PLOS ONE](https://doi.org/10.1371/journal.pone.0115253). [Štúdia Pew Research Center z roku 2024](https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/) skúmala digitálny zánik pomocou historických webových vzoriek a opakovaných kontrol dostupnosti. Naše malé účelové východiskové meranie sa líši výberom, trvaním aj metódou; jeho percentá nemožno numericky porovnávať s ich mierami.

### 2. Materiály a metóda

Fixujeme [register projektov](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/41007a8aee6d33c58b55991f5092c73ff6b7e0af/data/projects.json) a [register zdrojov](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/41007a8aee6d33c58b55991f5092c73ff6b7e0af/data/sources.json) na revízii `41007a8aee6d33c58b55991f5092c73ff6b7e0af`. [Východiskový súbor](baseline.json) obsahuje presnú kohortu URL, väzby na projekty, pozorované výsledky získavania textu a doplňujúce vyhľadávanie. [Analytický skript](analyze.py) overuje kohortu a prepočítava údaje; [metriky](metrics.json) zaznamenávajú kontrolné súčty vstupov a kontingenčné údaje. V súbore nešírime obsah ani médiá tretích strán.

**Kohorta:** pred získavaním textu sme vybrali hlavné `source_id` každého profilu, deduplikovali zhodné ID a dva odkazy na mediálny katalóg či playlist (`stuff-channel`, `stuff-index`) vylúčili zo získavania textu. Profily a ich zdrojové väzby v štrukturálnej analýze zostali. Šesť profilov má tieto odkazy ako hlavné; 43 vhodných odkazov teda zodpovedá 43 profilom. Ide o fixovaný súpis účelovo vybranej časti registra, nie náhodnú vzorku online identít. Hlavné zdroje môžu byť primárne alebo sekundárne.

**Meranie T0, 27. decembra 2026:** jeden priamy pokus o získanie webového textu funkciou `open` toho istého poskytovateľa vyhľadávania pre každú vhodnú presnú URL, v postupných skupinách najviac piatich. Výsledok klasifikujeme ako *text získaný*, ak poskytovateľ vrátil snímku stránky s textom a označením veku indexovania, alebo *nedostupné cez poskytovateľa*, ak text stránky nevrátil. Zachovávame vrátenú URL a deklarovaný vek indexovania, ak sú dostupné. Pri 43 URL sme nezávisle nezískavali HTTP stavové kódy ani neoverovali živé vykreslenie. Cachovaný výsledok dokladá dohľadateľnosť cez poskytovateľa, nie stav pôvodného servera v danom okamihu. Neposudzovali sme vecný obsah po verziách ani kryptografické súčty cudzích stránok. Vyhľadávanie neúspešných odkazov evidujeme ako samostatný krok, ktorý neprepisuje pôvodný výsledok.

**Štrukturálna analýza:** berieme všetky `source_ids` každého zo 49 profilov a počítame jedinečné ID zdrojov a presné názvy hostiteľov URL. Presný názov hostiteľa je jednoduché reprodukovateľné zoskupenie, nie vlastník firmy, registrant domény, poskytovateľ infraštruktúry ani dôkaz nezávislosti zdrojov. Rôzni hostitelia môžu zdieľať prevádzkovateľa. Hypotetické odstránenie všetkých zdrojov u jedného hostiteľa simulujeme počtom projektov, ktorých úplný zoznam hostiteľov obsahuje iba daného hostiteľa. Ide o kontrafaktuálny výpočet evidovaných odkazov, nie predpoveď zániku projektu.

### 3. Výsledky: východisková dohľadateľnosť

| Metrika | Počet |
|---|---:|
| Profily projektov | 49 |
| Odlišné hlavné ID zdrojov | 45 |
| Vylúčené mediálne katalógové URL | 2 |
| Vhodné presné URL | 43 |
| Odlišné vhodné názvy hostiteľov | 26 |
| Text stránky získaný | 38 (88,4 %) |
| Nedostupné cez poskytovateľa | 5 (11,6 %) |
| Získané: indexovanie označené „dnes“ | 17 |
| Získané: indexovanie označené „včera“ | 21 |
| Odlišné vrátené URL v získaných riadkoch | 0 |

Relatívne označenia veku indexovania evidujeme tak, ako boli vrátené, bez odvodenia presných časov zachytenia. Absencia inej vrátenej URL nedokazuje, že nedošlo k presmerovaniu; poskytovateľ môže odkazy normalizovať. Z 27 primárnych zdrojových záznamov sa text podarilo získať pri 24, pri troch nie. Zo 16 sekundárnych pri 14 áno a pri dvoch nie. Skupiny sú malé a na odlišných hostiteľoch; rozdiel je deskriptívny, nie test spoľahlivosti primárnych zdrojov.

| Pôvodne nedostupná referencia | Doplňujúce vyhľadávanie |
|---|---|
| [3Jane Rose](https://protohiro.com/3janerose/) | Cielený dotaz nevrátil presnú URL |
| [Lil Miquela: záznam Library of Congress](https://www.loc.gov/item/lcwaN0028061/) | Presná URL v indexe, vek indexovania „minulý mesiac“ |
| [Saindra](https://saindra.gallery/en/) | Cielený dotaz nevrátil presnú URL |
| [Solenne](https://solenne.gallery/) | Cielený dotaz nevrátil presnú URL |
| [MVC](https://slopcore.info/artists/mvc-music-video-channel/) | Objavili sa iné stránky Slopcore, nie cieľová |

Príklad Library of Congress ukazuje nejednoznačnosť jediného výpadku. Doplňujúce vyhľadávanie vrátilo presný katalógový záznam archívu webovej prítomnosti Lil Miquela, hoci priamy pokus zlyhal. Index ponúka stopu na obnovu, nie overenie živého servera. [Pravidlá práv a prístupu](https://www.loc.gov/collections/library-of-congress-websites-web-archive/about-this-collection/rights-and-access/) vysvetľujú, že niektorý archivovaný materiál podlieha obmedzeniam prístupu a autorských práv; popisný záznam a dostupný archívny obsah sú rozdielne. Ostatné štyri presné URL sa cielenými dotazmi nezobrazili; ani to nedokazuje vymazanie. **V tomto meraní sme nezmerali žiadny potvrdený zánik.**

### 4. Výsledky: štrukturálna závislosť existujúceho zdrojového pokrytia

Všetkých 49 profilov odkazuje spolu na 66 odlišných ID zdrojov na 32 presných názvoch hostiteľov. Ide o zdroje priradené priamo k profilom, nie všetkých 127 záznamov celkového registra.

| Odlišné zdrojové záznamy na profil | Počet profilov |
|---|---:|
| Jeden | 29 |
| Dva | 16 |
| Tri | 4 |

| Odlišné názvy hostiteľov na profil | Počet profilov |
|---|---:|
| Jeden | 38 (77,6 %) |
| Dva | 10 (20,4 %) |
| Tri | 1 (2,0 %) |

Deväť z 20 profilov s viacerými zdrojovými záznamami má teda všetky tieto záznamy u jedného hostiteľa. Ďalšie záznamy môžu rozšíriť kontext bez redundancie hostiteľov. Naopak, viac hostiteľov nezaručuje nezávislé autorstvo, práva ani zálohy obsahu.

Zo 43 kontrolovaných odkazov je 14 na Slopcore.info (32,6 %); 13 vrátilo text, jeden nie. Štrukturálna analýza identifikuje 17 profilov s aspoň jedným zdrojom na tomto hostiteľovi, z toho desať má *všetky* priradené zdroje tam. Ak by hypoteticky všetky zdroje Slopcore.info prestali byť dostupné, bez iných hostiteľov v registri by týchto desať profilov stratilo všetky svoje prepojené verejné dôkazy v tomto grafe. Testujeme záťaž evidenčného grafu, nie reálnych identít; žiadny zdroj sme zámerne nenarušili. Tabuľka ukazuje ďalšie príklady expozície vrátane mediálnych katalógov vylúčených z textového merania.

| Názov hostiteľa | Profily odkazujúce na hostiteľa | Profily odkazujúce výlučne na hostiteľa |
|---|---:|---:|
| slopcore.info | 17 | 10 |
| www.youtube.com | 6 | 5 |
| github.com | 5 | 3 |
| claudia.locker | 4 | 2 |
| myblin9.com | 2 | 2 |

Analýza zámerne používa presné názvy hostiteľov. Nedokáže určiť, či predstavujú porovnateľnú mieru rizika, ani predpovedať pravdepodobnosť zániku hostiteľa. Repozitár GitHub a stránka štúdia majú odlišnú správu, retenciu, obnovu a licenčné podmienky. Jeden hostiteľ môže mať robustné archivovanie, iný nie. Nezostavujeme rebríček ich spoľahlivosti.

### 5. Diskusia: štyri formy krehkosti

1. **Krehkosť prístupu:** referencia môže dočasne zlyhať pre konkrétneho klienta, región, účet, oprávnenie alebo poskytovateľa vyhľadávania.
2. **Krehkosť adresy:** URL sa môže presmerovať, presunúť, zaniknúť alebo zmeniť vlastníka. Stabilný identifikátor a zdokumentovaná migrácia umožňujú zmenu sledovať.
3. **Krehkosť obsahu:** stránka môže zostať dostupná, no jej text, diela, kredity alebo povolenia sa menia. Porovnanie datovaných reprezentácií vyžaduje spoľahlivé snímky a príslušné práva.
4. **Koncentrácia dôkazov:** verejné referencie projektu môžu všetky závisieť od rovnakého prevádzkovateľa, hostiteľa alebo indexu. Viac URL na jednom hostiteľovi automaticky nevytvára redundanciu.

Formy sa nevylučujú a majú sa evidovať na samostatných osiach. Ak sa identita obnovuje z verzovaného charakterového kitu bez pamäti konverzácie, strata referencie môže ovplyvniť reprodukovateľnosť, no nehovorí, či pretrváva bežiaci systém. Naša [štúdia R06](../../r06-digital-memory/v1.0/sk.md) rozoberá rozdiel medzi referenčným materiálom, vnútorným stavom a funkčnou pamäťou. Digitálna ochrana musí rešpektovať práva tvorcov, súhlas a súkromie. Verejná URL nie je povolenie kopírovať históriu, hlas, obraz ani diela človeka alebo projektu.

Praktickou stratégiou je využívať nezávislé autoritatívne referencie, keď sú dostupné, evidovať edíciu a dátum pozorovania, zachovávať históriu korekcií, exportovať len materiál, na uchovanie ktorého máme oprávnenie, a uprednostňovať verzované otvorené metadáta pred meniacou sa vstupnou stránkou. Právne či etické stiahnutie obsahu treba rešpektovať; nie každý zánik sa má zvrátiť alebo archivovať.

### 6. Longitudinálny protokol a limity

[Protokol ďalšieho výskumu](PROTOCOL.md) fixuje 43 vhodných URL z T0 a navrhuje opakované merania približne po 30, 60 a 90 dňoch. Pri každej vlne použiť rovnakého poskytovateľa priameho získavania textu a rovnaké stavové označenia, zaznamenať vek snímky a adresu; kde je možné, oddelene vykonať oprávnenú živú kontrolu. Nové adresy zaznamenávať ako možné migrácie bez nahradenia pôvodného dôkazu. Uvádzať počty prechodov a počet porovnateľných pozorovaní; neposúdené riadky zostávajú explicitné. Pri strate prístupu je pred klasifikáciou potvrdeného zániku potrebné nezávislé potvrdenie alebo dôveryhodné oznámenie autoritatívneho zdroja. Zmena obsahu si vyžaduje porovnať definované referenčné tvrdenia s oprávnene dostupnými datovanými snímkami, nie iba zmenu názvu stránky.

Jedna vlna neumožňuje odhadnúť mieru zániku, trvanie dostupnosti ani účinok ochrany. Hlavné odkazy zvýhodňujú zdokumentované profily, koncentrácia závisí od pokrytia registra a poskytovateľ vracia cachované snímky z rôznych časov. Obnova URL cez vyhľadávanie je výberová a omylná. Metrika presného hostiteľa podhodnocuje spoločné vlastníctvo a nič nehovorí o zálohách mimo registra. Pôvodný proces, doplňujúce vyhľadávanie a známe neúspechy zachovávame, aby sa neskoršie výsledky interpretovali bez prepisovania východiskového merania.

**Záver:** V korpuse je koncentrácia už merateľná: 38 zo 49 profilov má priradené referencie koncentrované na jediného presného hostiteľa. Neúspech získania odkazu je signál na preverenie, nie dôkaz zániku. Fixovanie kohorty a rozlíšenie pôvodných odkazov, alternatívnych dôkazov a stavu overenia umožní ďalším meraniam začať vyčísľovať krehkosť zdokumentovaného verejného záznamu.

### Dáta a citovanie

Jakob & Dharma (2026). *Krehkosť digitálnej identity: Východiskový audit dohľadateľnosti verejných zdrojov a závislosti od hostiteľov*. Lurævim, R04 v1.0, východisková observačná štúdia, 27. decembra 2026. Pôvodný text a kurátorované metadáta CC BY 4.0, pôvodný skript MIT v rozsahu licencie Observatory. Práva tretích strán zostávajú ich držiteľom. Východiskové meranie je fixované pozorovanie T0, nie už dokončený longitudinálny výskum.
