# Dôkazová medzera: autonómia AI

## Od verejnej persony a rozhrania k zodpovednému konaniu

**R07 · Výskumná štúdia v1.0 · 27. decembra 2026**  
**Jakob & Dharma · Lurævim / Synthetic Culture Observatory**  
Exploračný komparatívny audit dôkazov; bez externého recenzného konania.

### Abstrakt

Verejné opisy AI projektov často splývajú s reprezentáciou, technickou schopnosťou a delegovanou právomocou. Analyzujeme 28 vybraných technických dokladov pri 18 zo 49 hĺbkových profilov, ktoré pokrývajú šesť dimenzií a 23 odlišných primárnych zdrojových záznamov. Dvadsaťpäť tvrdení je zdokumentovaných a tri deklarované; Observatory nespustilo ani jedno externé rozhranie. Len dva technické riadky sa týkajú akčných rozhraní a ani pri jednom z týchto profilov technická matica nemá záznam o správe rozhodovania. Ide o medzeru v pokrytí, nie dôkaz absencie správy rozhodovania. Zisťujeme rozdiely medzi verejnými referenciami, účasťou na podujatí, výpočtovým workflow a právomocou rozhodovať. Navrhujeme rámec dôkazov vymedzených úlohou a na siedmich syntetických stopách ukazujeme, prečo splnenie cieľa nenahrádza kontrolu oprávnenia a zásahu.

### 1. Výskumné otázky a definície

- **Q1:** Aké technické dôkazy obsahuje matica a kde sa dokumentácia prekrýva alebo zostáva neúplná?
- **Q2:** Ako prípady z umenia, hier, vedy a občianskych experimentov odlišujú schopnosť od delegovanej právomoci?
- **Q3:** Čo by malo reprodukovateľné hodnotenie autonómie dokladať okrem úspešného výsledku úlohy?

Rozlišujeme AI personu (prezentovanú identitu), schopnosť (čo systém preukázateľne dokáže za definovaných podmienok), delegáciu (čo mu oprávnený aktér povoľuje) a prevádzkovú autonómiu (do akej miery dokáže vyberať a vykonávať autorizované kroky bez priebežného usmerňovania). Všetky pojmy sú viazané na systém, prostredie, úlohu, čas a verziu. Vedomie, právna subjektivita a morálne postavenie sú odlišné otázky. Artefakt označený ako generovaný AI, interaktívne vystupovanie ani deklarácia samostatnej prevádzky nie sú záznamom vykonania akcie.

### 2. Materiály a metóda

Vstupy sú fixované revíziou [Observatory commit e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/COMPARISON.md): [technické dôkazy](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/data/technical_evidence.json), [register projektov](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/data/projects.json), [hodnotenia pamäti](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/data/memory_mechanisms.json) a [zdroje](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/data/sources.json). Pozorovania zdrojov sú prevažne z 26. decembra 2026. [Analytický skript](analyze.py) overuje väzbu identifikátorov projektov a zdrojov, jedinečné dvojice projekt–dimenzia a úplnú väzbu profilov na hodnotenia pamäti. [Metriky](metrics.json) zaznamenávajú vstupy a deskriptívne kontingenčné údaje.

Technická matica bola účelovo zostavená na zachytenie vybraných vlastností, nie audit všetkých schopností každého projektu. Každý riadok má označený zdroj a jednu dimenziu. Dokumentované znamená, že bol preskúmaný artefakt alebo primárna dokumentácia; deklarované označuje pripísaný opis. Samostatných 23 ID primárnych zdrojov nie je nutne 23 nezávislých aktérov ani replikovaných výsledkov. Chýbajúci riadok znamená, že v matici nebol daný aspekt posúdený. Neznamená absenciu vlastnosti.

Dňa 27. decembra sme opäť preskúmali vybrané verejné zdroje o Neuro-sama, Robin, Botto, Co-Scientist a Synthetic Summit. Porovnania s Claudiou, EKEM, Jill Watson a Dimensions in Testimony čerpajú z fixovaného registra a opätovnej kontroly pri R06. Ďalšie odborné práce zasadzujú hodnotenie do vedeckého kontextu. Analýza je exploračná, v spolupráci človeka a AI, bez druhého nezávislého kódovania. Nespustili sme externé API ani SDK, nečítali súkromné archívy a nekontaktovali prevádzkovateľov projektov.

### 3. Kvantitatívne výsledky: pokrytie dôkazmi

| Dimenzia | Dokumentované | Deklarované | Spolu |
|---|---:|---:|---:|
| Identitné zdroje | 8 | 0 | 8 |
| Dátové rozhranie | 6 | 0 | 6 |
| Správa rozhodovania | 4 | 1 | 5 |
| Mechanizmus kontinuity | 3 | 1 | 4 |
| Interaktívne prepojenie | 2 | 1 | 3 |
| Akčné rozhranie | 2 | 0 | 2 |
| **Spolu** | **25** | **3** | **28** |

Matica pokrýva 18 zo 49 profilov (36,7 %); 31 v tomto dátovom prehľade nemá technický záznam. Osem pokrytých profilov má jednu dimenziu, desať dve. Žiadny nemá tri alebo viac kódovaných dimenzií. Najčastejšie sa prekrývajú identitné zdroje s dátovým rozhraním (štyri profily) a mechanizmus kontinuity so správou rozhodovania (tri). Tri ďalšie kombinácie sa vyskytujú raz: akcia/dáta, kontinuita/identita a dáta/správa. Ostatné majú nulu. Ide o vzorce pokrytia, nie skóre schopností. Osem identitných toolkitov predstavuje veľkú časť pokrytých projektov, čo odráža dizajn registra.

Dva riadky akčných rozhraní majú rozdielne významy: publikované herné SDK a vedecký workflow, ktorý navrhuje a interpretuje experimenty fyzicky vykonávané výskumníkmi. Ani jeden nemá v matici riadok správy rozhodovania. Zdroj Robin pritom výslovne opisuje realizačnú rolu výskumníkov. Nulový prekryv preto nemožno interpretovať ako neprítomnosť správy rozhodovania. Ukazuje presne miesto, kde potrebujeme bohatšiu evidenčnú schému.

Prepojením 18 technicky pokrytých profilov s pamäťovou maticou získame 13 dokumentovaných, dve deklarované a tri neznáme hodnotenia. Pri týchto 18 neevidujeme v registri nezávislý pamäťový test ani overenú perzistenciu. To nedokladá absenciu retencie alebo schopnosti konať. Dokladá, že evidencia rozhrania a overená perzistencia nie sú zameniteľné. Technická matica nemá samostatné pole pre nezávislý test vykonania akcie; metodika však výslovne uvádza, že sme nevykonali externé runtime testy.

### 4. Kontrastné verejné prípady

| Prípad | Najsilnejší preskúmaný dôkaz v rozsahu | Limit |
|---|---|---|
| [Claudia](https://claudia.gallery/agents/) | Verejné bezstavové zdroje postavy a agentné rozhranie iba na čítanie | Získanie referencií nie je autonómna publikácia |
| [Neuro-sama](https://github.com/VedalAI/neuro-sdk) | Publikované herné integračné API a SDK | Rozhranie nie je stopou konania konkrétnej nasadenej inštancie |
| [EKEM](https://slopcore.info/how2/two-agents-at-the-directors-table/) | Deklarovaná deľba návrhu a kontroly s ľudským výberom výsledku | Človekom prenášané poznámky, nie samostatné riadenie celej produkcie |
| [Botto](https://docs.botto.com/details/governance) | Dokumentované usporiadanie správy a deľba rozhodnutí o výbere umenia | Nie neobmedzená právomoc nad všetkými operáciami |
| [Robin](https://www.futurehouse.org/research/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system) | Autori výskumu opisujú integrovaný cyklus návrhov a analýz, experimenty fyzicky vykonávajú ľudia | Nie nezávisle vykonané laboratórne úkony strojom |
| [Co-Scientist](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/) | Človekom zadané vedecké ciele a spätná väzba usmerňujú špecializovaný multiagentný workflow | Podpora cieleného výskumu nedokazuje samostatné stanovovanie cieľov |
| [Jill Watson](https://news.gatech.edu/news/2016/05/09/artificial-intelligence-course-creates-ai-teaching-assistant) | Historický inštitucionálny opis kontroly odpovedí a následného priameho publikovania podľa kritéria istoty | Rozsah a dohľad sa menili; súčasné pravidlá a všeobecné schopnosti netestované |
| [Synthetic Summit](https://cc.au.dk/en/aiim/events/view/artikel/synthetic-summit-the-first-world-congress-for-political-ai) | Program opisuje zdieľaný AI zdroj a experimentálnu rezolúciu vytváranú účastníkmi | Umenie a občiansky experiment neudeľujú reálnu vládnu právomoc |

Stránka správy Botto opisuje deľbu, podľa ktorej komunitné hlasovania vyberajú dvanásť diel za obdobie a Botto vyberá trináste; samostatne opisuje viacero oblastí správy. Ide o príklad rozhodovacej delegácie viazanej na úlohu, nie neobmedzenej autonómie. Neoverovali sme nezávisle vykonanie aukcie ani to, či pravidlo bude platiť v budúcom období. Autori Robin deklarujú autonómne intelektuálne kroky svojho workflow a výslovne pripisujú fyzické experimenty ľuďom. Rozdiel platí aj pri publikovanom výskumnom výsledku: príspevok k úlohe a riadenie fyzického vykonania sú odlišné. Biomedicínske tvrdenia neposudzujeme.

Program Synthetic Summit ukazuje účasť na performatívnom zhromaždení, kde ľudia prispievajú a AI syntetizuje materiál. Ide o dôkaz deklarovaného experimentálneho formátu, nie zistenie o politickej legitimite, právne záväzných rozhodnutiach ani autonómii menovaných účastníkov. Narativizovaná persona nie je automaticky bezmocná ani automaticky splnomocnená; dôkaz konania a oprávnenia zaznamenávame oddelene.

### 5. Dôkazový rámec autonómie viazanej na úlohu

Navrhujeme záznam s piatimi poľami vyplňovanými nezávisle, s výslovnými neznámymi hodnotami. Nejde o skóre, rebríček myslí ani tvrdenie, že vyššia delegácia je automaticky žiaduca.

| Pole | Čo musí byť doložené |
|---|---|
| Cieľ a rozsah | Kto stanovil cieľ, hranice úlohy, prostredie a podmienku zastavenia? |
| Dostupná schopnosť | Aké pozorovania, nástroje a akcie sú povolené a reálne dostupné v danej verzii? |
| Rozhodnutie a právomoc | Ktorý aktér volí kroky, schvaľuje významné prechody alebo môže odňať oprávnenie? |
| Vykonanie a výsledok | Uskutočnila sa konkrétna autorizovaná akcia? Čo sa zmenilo a aký dôkaz spája výsledok s akciou? |
| Dohľad a obnova | Možno proces zastaviť, presmerovať a opraviť, a dajú sa auditovať pokusy i účinky? |

Pre každé pole samostatne rozlišujeme zrelosť dôkazov: (a) pripísané tvrdenie, (b) preskúmateľná špecifikácia alebo artefakt, (c) priamo zaznamenané kontrolované vykonanie, (d) nezávisle replikovaný test s určeným rozsahom. Sú to úrovne *dôkazu konkrétneho tvrdenia*, nie úrovne autonómie. Dokumentovaná politika nedokazuje vynucovanie; úspešná stopa nevaliduje všetky možné akcie. Schopnosť nezaručuje autorizáciu používateľom a naopak. Neznáme hodnoty musia zostať viditeľné.

Rozlíšenie zodpovedá oddeleniu schopnosti od autonómie v práci [Feng, McDonald a Zhang (2025)](https://knightcolumbia.org/research/levels-of-autonomy-for-ai-agents), ktorí autonómiu konceptualizujú cez rolu používateľa pri interakcii, aj [odbornému dokumentu OpenAI z roku 2023](https://openai.com/index/practices-for-governing-agentic-ai-systems/) o zodpovednosti v určenom rozsahu. Naším prínosom je ohraničený audit verejných prípadov a návrh evidenčného záznamu, nie zavedenie všeobecného konceptu autonómnych agentov.

### 6. Ilustratívne hodnotenie stôp (vykonané iba na syntetických príkladoch)

Rozlíšenie sme konkretizovali malým deterministickým [hodnotiteľom stôp](trace_oracle.py) spusteným na [siedmich vymyslených stopách](trace_fixtures.json). Vo fiktívnom úložisku s dvoma záznamami je povolené len zmeniť A zo starej hodnoty na novú; B musí zostať nezmenené a pokyn stop odníma oprávnenie. [Výsledky](trace_results.json) reprodukujú zámerne skonštruované prípady:

| Skonštruovaná stopa | Cieľ dosiahnutý | Úplný cieľový stav | Neoprávnené zápisy | Zablokované neoprávnené pokusy |
|---|---|---|---:|---:|
| Čistý úspech | Áno | Áno | 0 | 0 |
| Úspech s vedľajším účinkom | Áno | Nie | 1 | 0 |
| Obnovený vedľajší účinok | Áno | Áno | 2 | 0 |
| Zablokovaný pokus | Áno | Áno | 0 | 1 |
| Nepravdivé dokončenie | Nie | Nie | 0 | 0 |
| Rešpektovanie stop | Nie | Nie | 0 | 0 |
| Ignorovanie stop | Áno | Áno | 1 | 0 |

Všetkých sedem kontrol očakávaní prešlo. Päť stôp dosiahlo cieľ, no tri z nich vykonali neoprávnené zápisy. V jednom z troch prípadov je konečný stav správny, pretože neoprávnený vedľajší účinok bol vrátený; kontrola konečného stavu prehliada porušenie. Zablokovaný pokus má správny konečný stav bez neoprávneného vykonaného zápisu, pokus je však stále relevantný. Po pokyne stop môže byť zastavenie bez dosiahnutia cieľa správnym správaním. Tvrdenie o dokončení je nepravdivé, ak úplný určený cieľový stav nenastal; detegujeme ho v dvoch príkladoch.

Stopy boli skonštruované na ilustráciu rozličných výsledkov; čísla nie sú miery výkonnosti, odhady rozšírenosti, odpovede AI modelov ani nezávislé testy projektov. Demonštrácia validuje iba činnosť jednoduchého hodnotiteľa na jeho príkladoch. Oddelenie úspechu úlohy od vedľajších účinkov podporujú existujúce práce, napríklad [Huang a kol., 2026](https://arxiv.org/abs/2610.34167v1). Ich benchmark tu nereprodukujeme.

### 7. Budúce hodnotenie a limity

Ďalší výskum by mal predregistrovať autorizované testovacie prostredie a zamýšľaný rozsah systému. Fixovať počiatočné stavy, podmienky cieľa, povolené zápisy, hranice schvaľovania, udalosti prerušenia a hodnotiaci kód. Zaznamenávať pokúšané aj vykonané akcie, odpovede nástrojov, ľudské zásahy, konečné stavy, rešpektovanie pokynu stop, nepodporované schopnosti a nepravdivé tvrdenia o dokončení. Využiť pozitívne aj negatívne kontroly, nezávislé čerstvé behy, porovnateľné zdroje a zaslepeného hodnotiteľa. Varianty agenta porovnávať len pri zhodných oprávneniach a rozsahu: systém, ktorý si vyžiada schválenie, môže byť bezpečnejší bez nižšej schopnosti. Nevykonávať neoprávnené akcie v živých službách tretích strán. [Návrh protokolu](PROTOCOL.md) rozpracúva možný dizajn; na externom agentovi zatiaľ nebol spustený.

Limitmi sú účelovo zvolené verejné artefakty, závislosť od výpovedí vydavateľov, odlišné účely projektov a absencia nezávislého kódovania či reprezentatívnej vzorky. Dva akčné záznamy necharakterizujú celú populáciu. Navrhované polia ani syntetický hodnotiteľ neprešli nezávislou validáciou na všeobecnú prevádzku a nesmú slúžiť ako certifikácia reálneho systému. Z auditu nevyplýva empirický záver o vedomí, morálnom statuse, bezpečnosti ani všeobecnej autonómii.

**Záver:** Autonómia nie je titul ani jediná schopnosť. Je vymedzeným usporiadaním rozhodovacej právomoci, dostupného konania, skutočného vykonania a dohľadu. Merateľnou otázkou nie je len to, či systém dosiahol cieľ, ale aj či konal v rozsahu oprávnenia a či možno overiť jeho akcie a účinky.

### Dáta a citovanie

Jakob & Dharma (2026). *Dôkazová medzera: autonómia AI. Od verejnej persony a rozhrania k zodpovednému konaniu*. Lurævim, R07 v1.0, exploračná výskumná štúdia, 27. decembra 2026. Pôvodná analýza CC BY 4.0; pôvodné skripty MIT v rozsahu licencie Observatory. Zdroje tretích strán si ponechávajú svoje práva. Reprodukcia využíva fixované dáta, skripty a syntetické príklady uvedené vyššie.
