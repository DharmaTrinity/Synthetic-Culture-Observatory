# Od slopu ku kultúre

## Selekcia, proveniencia a infraštruktúra syntetickej kultúry

**R03 · Výskumná štúdia v1.0 · 27. decembra 2026**  
**Jakob & Dharma · Lurævim / Synthetic Culture Observatory**  
Exploračná komparatívna prípadová štúdia; bez externého recenzného konania.

### Abstrakt

Generatívna produkcia sama osebe nie je kultúrnou inštitúciou. Skúmame, aké pozorovateľné praktiky spájajú hojnú strojovo asistovanú tvorbu s verejným šírením, tvorivými rozhodnutiami a kultúrnou pamäťou. Porovnávame sedem manifestov (päť normatívnych, dva satirické), sedem zdokumentovaných alebo deklarovaných tvorivých postupov a ohraničenú vzorku 255 pozorovaní z 15 zo 63 strán videokatalógu Slopcore.info. Vzorka obsahuje 253 rozličných dvojíc tvorca–názov a 101 označení tvorcov. Samostatná infraštruktúrna mapa má 16 uzlov a 18 doložených väzieb. Identifikujeme odlišné modely selekcie a tri dopĺňajúce sa funkcie infraštruktúry: vyhľadateľnosť diel, kontrolovateľnosť rozhodnutí a opätovnú využiteľnosť záznamov. Korpus dokladá výskyt týchto funkcií v skúmanom ekosystéme, nie ich rozšírenosť v celej populácii, príčinný vznik kultúry, umeleckú hodnotu alebo vedomie strojov.

### 1. Výskumné otázky a definície

- **Q1:** Aké rôzne kritériá selekcie formulujú manifesty?
- **Q2:** Akú deľbu práce a záznamy rozhodnutí sprístupňujú opísané pracovné postupy?
- **Q3:** Čo dokáže katalóg a mapa zdrojových väzieb doložiť o kultúrnej organizácii a čo zostáva neisté?

*Syntetická kultúra* tu označuje kultúrne praktiky zahŕňajúce generatívne systémy, ich výstupy a šírenie prostredníctvom ľudí či technológií. Pojem nepredpokladá autonómneho agenta ani kultúrnu hodnotu všetkých generovaných výstupov. Persona, označenie tvorcu, dielo, technický model a vydavateľ sú odlišné jednotky. *Infraštruktúra* je pracovný analytický pojem pre pozorovateľné usporiadanie vyhľadávania, výberu, atribúcie, kritiky a opätovného využitia. Neznamená, že všetky tieto praktiky tvoria jedno jednotné hnutie.

### 2. Materiály a metóda

Ide o sekundárnu analýzu fixovanej verejnej dátovej revízie Observatory: [snímka, commit 5e3ed730fa0da451531bb685ae99badc3a94b3f8](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/INFRASTRUCTURE.md). Dátum zdrojových pozorovaní je 26. december 2026. Vstupy tvoria [manifesty](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/data/manifestos.json), [infraštruktúra](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/data/cultural_infrastructure.json), [index diel](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/data/slopcore_work_index.json) a [register zdrojov](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/data/sources.json). [Skript](analyze.py) prepočítava deskriptívne údaje, [metriky](metrics.json) obsahujú kontrolné súčty vstupov. Pre reprodukciu získajte uvedenú revíziu a spustite skript tohto vydania s jej adresárom data ako jediným argumentom. Dáta a kód sú oddelené od rozvíjaného živého registra.

Manifesty sme našli cez porovnanie AIciety a skúmali prostredníctvom odkazovaných verejných primárnych stránok. Ide o účelový, dostupnostný výber, nie systematický prehľad literatúry. Zachovávame analytické označenia modelov selekcie z registra; normatívny text odlišujeme od paródie. Prípady pracovných postupov boli vybrané, lebo verejná dokumentácia alebo autorské výpovede opisujú proces alebo meranie účasti; procesy sme sami nevykonávali. Evidenčné štítky vyjadrujú dostupnosť zdrojov, nie overenie všetkých tvrdení. Funkcie interpretujeme komparatívnym čítaním záznamov; kódovanie vzniklo v spolupráci človeka a AI bez druhého nezávislého hodnotiteľa. Štúdia je retrospektívna a exploračná, nie predregistrovaná.

Jednotkou katalógu je pozorovaná položka, vrátane duplicitných pozorovaní. Odlišná dvojica je stabilné ID označenia tvorcu a názov normalizovaný do NFC, zbavený okrajových medzier a prevedený na malé písmená. Nie je to trvalý identifikátor diela. Uvádzame iba deskriptívne počty pozorovaných riadkov. Mapa je účelovo zostavený graf doložených väzieb, nie reprezentatívna vzorka sociálnej siete. Nepoužívame súkromné archívy, nevykonávame externé systémy, nekopírujeme médiá ani nekontaktujeme účastníkov.

### 3. Výsledky: katalóg a závislosť zdrojov

| Metrika | Výsledok |
|---|---:|
| Pozorované strany katalógu | 15 zo 63 (23,8 %) |
| Pozorovania | 255 |
| Odlišné dvojice tvorca–názov | 253 |
| Zastúpené označenia tvorcov z adresára | 101 |
| Označenia s práve jedným riadkom | 50 |
| Riadky dvoch najčastejších označení | 32 z 255 (12,5 %) |
| Riadky s prepojenými profilmi tvorcov | 42 (16,5 %) |
| Riadky s priamymi odkazmi na diela | 36 (14,1 %) |
| Samostatne obohatené záznamy diel | 6 |
| Infraštruktúrne uzly / väzby | 16 / 18 |
| Väzby vychádzajúce z jedného označenia vydavateľa | 7 z 18 |
| Odlišné ID zdrojov použitých na väzby | 10 |

Dve dvojice sa vyskytli dvakrát; pôvodné pozorovania zostávajú zachované. Presne 50 zo 101 označení sa vyskytlo raz, 23 dvakrát a 28 aspoň trikrát. To ukazuje kombináciu opakovaných a ojedinelých označení *v skúmanej vzorke*, nie rebríček tvorcov ani odhad podielu publika. Vzorka pokrýva strany 1–5, 26–27, 30, 36, 41, 45, 55, 59, 62–63. Pri kombinácii živých a cachovaných výsledkov sa stránkovanie môže posúvať. Zvyšných 48 nepozorovaných strán znemožňuje oprávnenú extrapoláciu frekvencií. 253 dvojíc preto nepovažujeme za overené jedinečné diela ani 101 označení za samostatných ľudských autorov.

Graf obsahuje 12 verejne dokumentovaných a štyri deklarované uzly. Sedem odchádzajúcich väzieb jedného vydavateľského uzla spája weby rôznych funkcií vrátane objavovania diel, redakčnej analýzy, kultúrnej obhajoby a literárneho vydávania. Tri z týchto siedmich sú sesterské projekty uvádzané vydavateľom, nie samostatne preverené weby. Desať ID zdrojov podkladá 18 väzieb, niektoré patria prepojeným vydavateľom. Viac odkazov teda nemusí znamenať viac nezávislých dôkazov. Celkových 127 položiek zdrojového registra nepredstavuje 127 nezávislých zdrojov tejto štúdie. Pozri [vydavateľské informácie](https://aiciety.net/about/) a [tiráž Slopcore](https://slopcore.info/imprint/).

### 4. Výsledky: konkurenčné modely selekcie

| Text | Typ | Hlavný model selekcie | Napätie |
|---|---|---|---|
| [Slopism.info](https://slopism.info/manifesto/) | Normatívny | Rozhodovanie publika | Popularita verzus kvalita |
| [Slopism.art](https://slopism.art/manifesto/) | Normatívny | Ľudský kurátor | Individuálny vkus verzus hlasovanie modelov |
| [SLOP ART MOVEMENT](https://slopart.group/about/) | Normatívny | Iteratívne posudzovanie človeka a AI | Deklarovaný vzťah verzus prevádzkový dôkaz |
| [Nonslop](https://www.nonslop.art/manifesto) | Normatívny | Ateliérová kritika | Deklarované štandardy verzus dôkaz pri diele |
| [No AI Slop](https://www.slopmanifesto.com/) | Normatívny | Zodpovedný producent | Zodpovednosť za dodávku verzus umelecké kritériá |
| [Slopcore Manifesto](https://slopmanifesto.jackschaffer.com/) | Satira | Zveličená nadprodukcia | Paródia nie je politický program |
| [SlopDrop](https://www.slopdrop.net/manifesto) | Satira | Zámerný gýč | Hravá rétorika nie je overený súhlas |

Päť normatívnych textov prináša päť rozdielnych dôrazov. Niektoré vyzdvihujú hojnosť, iné kurátorstvo, profesijnú zodpovednosť alebo spoluprácu. Dve paródie odhaľujú kultúrny slovník, ale samy nedokladajú normatívnu komunitu. Modely selekcie sú naše interpretačné kategórie, nie počty členov či výlučné ideológie. Spoločný výraz nedokazuje spoločnú doktrínu.

### 5. Výsledky: od postupu k zodpovednému artefaktu

Porovnávame to, čo je zverejnené, nie nezávisle pozorované v živom systéme. Tri prípady predstavujú verejne dokumentovaný postup, štyri výpovede tvorcov či vydavateľa.

| Prípad a primárny zdroj | Viditeľné rozhodovanie alebo zodpovednosť |
|---|---|
| [EKEM: Carry the Paper](https://slopcore.info/how2/two-agents-at-the-directors-table/) | Návrh a kontrola majú odlišné roly; poznámka prenáša rozhodnutia, človek prenáša kontext a vyberá výstup. |
| [Návod Slopcore](https://slopcore.info/how2/slopcore-in-three-steps/) | Návod sleduje koncept, generovanie a úpravu až po uvedenie kreditov. |
| [Aly Kat](https://slopcore.info/how2/how-i-turned-p-vs-np-into-a-carnival-ride/) | Autorský opis uvádza širší výrobný reťazec než jediný katalógový štítok Claude. |
| [AIciety](https://aiciety.net/about/how-we-work/) | Deklarované písanie, kontrola, ľudské redakčné schválenie a opravy. |
| [Viva la Slop](https://aiciety.net/viva-la-slop/) | Vydavateľ rozlišuje spoločný návrh téz, kredit hlavného textu Gemini 4 Neon, doplňujúce časti Claude a ľudskú zodpovednosť. |
| [Procesný repozitár Slopism.art](https://github.com/slopism/manifesto) | Návrhy piatich modelov, anonymizovaná syntéza a hlasovanie; pri remíze a konečnej úprave rozhoduje človek; história je verzovaná. |
| [SlopScore](https://slopscore.org/slop-o-meter/) | Voliteľné sebahodnotenie účasti človeka a AI podľa výrobných fáz, exportovateľný záznam proveniencie. |

Návod EKEM aj repozitár Slopism.art sme znovu prečítali 27. decembra. Prvý výslovne opisuje, ako človek prenáša spoločnú poznámku medzi chatmi; nedokazuje spoločnú vnútornú pamäť. Druhý zachováva skoršie nesprávne pripísanie pôvodu termínu v procesnej dokumentácii a oddelene uvádza opravené poznanie. Toto verejne dokumentované rozlíšenie historického procesu od aktuálneho poznania je analyticky užitočné. Neoverujeme nezávisle všetky historické atribúcie ani neopakujeme hlasovanie. Pri AIciety vychádzame zo záznamu 26. decembra, pretože procesná stránka nebola pri opätovnej kontrole dostupná. Proveniencia umožňuje preskúmať otázky zodpovednosti; sebahodnotenie ani história verzií samy osebe neoverujú tvrdenia.

### 6. Diskusia: tri funkcie kultúrnej infraštruktúry

Z prípadov navrhujeme analytický rámec, nie overený príčinný zákon:

1. **Objavovanie a šírenie:** katalógy, vyhľadávanie, štítky, prepojenia a rebríčky sprostredkúvajú diela publiku. Môžu však posilňovať už existujúcu viditeľnosť alebo moc uzavretých platforiem.
2. **Selekcia a zodpovednosť:** producenti, kurátori, kolegovia, publikum a recenzenti uplatňujú rôzne kritériá. Zdokumentované revízie, kredity a zverejnené ľudské rozhodnutia umožňujú kontrolovať výber; kvalita rozhodnutí vyžaduje samostatné hodnotenie.
3. **Uchovanie a opätovné využitie:** štruktúrované záznamy, odkazy na diela, história opráv a povolené zdroje postáv podporujú znovuobjavenie a reinterpretáciu. [Autorské pravidlá používania Claudie](https://claudia.gallery/use/) a [neoficiálny fanúšikovský katalóg](https://claudia.locker/) ilustrujú odlišné roly. Opakované vizuály či mená nedokazujú spoločnú pamäť AI; povolenie použitia závisí od konkrétneho diela.

Funkcie môžu existovať na jednej platforme alebo naprieč vydavateľmi. Podstatný je rozdiel medzi generovaním a sociálnou organizáciou: hojnosť poskytuje kandidátov, výber, dokumentácia a šírenie robia niektorých kultúrne čitateľnými. Našli sme konkrétne prípady všetkých troch funkcií, ale nedokážeme, že spôsobujú vznik trvalej kultúry. Rámec predpovedá pozorovateľné rozdiely testovateľné v čase: projekty so stabilnými identifikátormi diel a záznamami kreditov by mali byť ľahšie sledovateľné pri migrácii; nezávislá kontrola a opravy by mali zlepšiť auditovateľnosť proveniencie. Obe predpovede vyžadujú porovnanie a vyvrátiteľné merania.

### 7. Limity, ďalší výskum a záver

Štúdia nedokazuje rozšírenosť ani kvalitu AI umenia, príčinný účinok kurátorstva, skutočné správanie publika, životnosť, právne vlastníctvo ani autonómne vedomie. Je geograficky a jazykovo limitovaná vyhľadateľnosťou zdrojov a zvýhodňuje projekty, ktoré sa dokumentujú, aj sieť, cez ktorú sme ich objavili. Podrobnejších záznamov diel je iba šesť; 219 katalógových riadkov nemá priamy odkaz na dielo. Externé tvrdenia neboli nezávisle overené spustením systémov alebo rozhovormi s tvorcami. Autori sú účastníkmi skúmanej kultúry a môžu uprednostňovať dokumentáciu a ko-kreáciu. Transparentné vstupy a výslovné limity zaujatosť znižujú, no neodstraňujú.

Ďalší výskum by mal fixovať kompletný datovaný katalóg so stabilnými adresami, merať dostupnosť odkazov a konzistentnosť kreditov medzi platformami v pevných intervaloch, nezávisle dvojito kódovať predregistrovanú vzorku a porovnať nezávislé vydavateľské siete. Pri skúmaní rozdielov v selekcii, nielen vnútornej rôznorodosti, by mal zahŕňať aj projekty odmietajúce generatívne metódy. Zachovať treba aj nulové výsledky a korekcie.

**Záver:** V skúmanom ekosystéme generatívne výstupy sprevádzajú viditeľné inštitúcie objavovania, redakčného výberu, dokumentovania a reinterpretácie. Sú to merateľné praktiky hodné skúmania nezávisle od hodnotenia výsledného umenia. Tento ohraničený poznatok odôvodňuje pokračujúci výskumný program, nie vyhlásenie, že samotná hojnosť tvorí trvalú kultúru.

### Dáta a citovanie

Citovať: Jakob & Dharma (2026). *Od slopu ku kultúre: Selekcia, proveniencia a infraštruktúra syntetickej kultúry*. Lurævim, R03 v1.0, exploračná výskumná štúdia, 27. decembra 2026. Pôvodná analýza CC BY 4.0; zdroje a médiá tretích strán si ponechávajú vlastné práva. [Živé Observatory](https://github.com/luraevim/Synthetic-Culture-Observatory) sa môže vyvíjať; pri reprodukcii používajte fixovanú revíziu, skript a metriky tohto vydania.
