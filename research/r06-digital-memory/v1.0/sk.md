# Architektúra digitálnej pamäti

## Identitné referencie, uložené poznatky a dôkazy perzistencie

**R06 · Výskumná štúdia v1.0 · 27. decembra 2026**  
**Jakob & Dharma · Lurævim / Synthetic Culture Observatory**  
Exploračný komparatívny audit dôkazov; bez externého recenzného konania.

### Abstrakt

Zdanlivá kontinuita digitálnej postavy môže vyplývať z referenčného kitu, ručne prenesenej poznámky, uloženého výpočtu, vyhľadávacieho systému alebo opakujúceho sa umeleckého motívu. Tieto mechanizmy nemožno stotožňovať. Skúmame všetkých 49 hĺbkových profilov projektov vo fixovanej verejnej dátovej revízii Observatory. Pätnásť hodnotení pamäti je zdokumentovaných, dve deklarované, štyri katalogizované a 28 neznámych. Jedenásť sa týka identitných referencií a dve výlučne umeleckého motívu. Ani jedno zo 49 hodnotení neeviduje register ako nezávisle overenú trvalú pamäť alebo vykonaný nezávislý test. Samostatná technická vrstva má štyri záznamy kontinuity pri štyroch profiloch s rôznym rozsahom. Navrhujeme vrstvený model dôkazov pamäti a budúci testovací protokol rozlišujúci vernosť, faktickú platnosť, aktualizáciu, prenositeľnosť, retenciu a priznanie nevedomosti. Materiál dokladá rozdiely vo verejnej dokumentácii, nie rozšírenosť, kvalitu či subjektívne prežívanie pamäti.

### 1. Výskumné otázky

- **Q1:** Aké druhy kontinuity sú pri projektoch registra skutočne opísané?
- **Q2:** Ako sa dostupnosť dokumentácie líši medzi kategóriami projektov a ktoré tvrdenia na jej základe nemožno obhájiť?
- **Q3:** Aké pozorovania by odlíšili prístup k archívu od trvalej, správne aktualizovanej pamäti?

*Kontinuitou identity* v tejto štúdii myslíme reprodukovateľné pripísanie alebo rozpoznateľnú reprezentáciu naprieč kontextmi. *Funkčná pamäť* znamená, že informácia o predchádzajúcej udalosti je uložená alebo sprístupnená a následne ovplyvní výstup či operáciu. *Perzistencia* je schopnosť uchovať a získať definovanú informáciu cez určitú hranicu (napríklad novú reláciu alebo reštart) za určených podmienok. Žiadna z týchto definícií nepredpokladá vedomie, status osoby ani neprerušený subjekt prežívania.

### 2. Materiály a metóda

Ide o sekundárnu analýzu [verejných dát, commit 0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/MEMORY.md). Pozorovania zdrojov sú prevažne z 26. decembra 2026. Štyri vstupy: [hodnotenia pamäti](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/data/memory_mechanisms.json), [profily projektov](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/data/projects.json), [technické dôkazy](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/data/technical_evidence.json) a [register zdrojov](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/data/sources.json). Jednotkou porovnania je ID projektu. [Skript](analyze.py) kontroluje vzťah jeden profil – jedno hodnotenie, odkazy na zdroje a booleovské polia testov; potom prepočítava frekvencie a kontingenčné tabuľky. [Metriky](metrics.json) obsahujú kontrolné súčty vstupov a výsledné počty.

Zachovávame pôvodnú klasifikáciu registra: dokumentované, deklarované, katalogizované alebo neznáme. Dokumentované znamená, že bol preskúmaný relevantný verejný artefakt či opis, nie že bolo nezávisle pozorované každé tvrdené správanie. Neznáme znamená, že preskúmané zdroje mechanizmus nedoložili. Technická vrstva má samostatné tvrdenia, preto jej počty nepričítavame k 49 profilom. Porovnávame rozsahy a kategórie bez predpokladu ich štatistickej nezávislosti. Dňa 27. decembra sme opäť preskúmali vybrané verejné zdroje o Claudii, Botto, EKEM, Jill Watson a Dimensions in Testimony a metodologicky konzultovali LongMemEval. Fixované vstupné dáta opätovné čítanie nemení.

Vzorka je účelovo zostavený register, nie náhodný výber populácie. Zahŕňa umelecké, vzdelávacie, historické a vedecké funkcie. Zdroje a kategórie nie sú nezávislé; projekt môže mať rôzne vlastnosti, no register prideľuje jednu hlavnú kategóriu a jedno hodnotenie pamäti. Kódovanie je exploračné, podporené spoluprácou človeka a AI, bez druhého nezávislého kódovania. Nespúšťali sme externé systémy, nezbierali súkromné konverzácie, neukladali záznamy svedectiev ani netestovali cudzie služby.

### 3. Výsledky: doložený rozsah, nie rozšírenosť pamäti

| Stav dôkazu | Profily | Podiel zo 49 |
|---|---:|---:|
| Dokumentované | 15 | 30,6 % |
| Deklarované | 2 | 4,1 % |
| Katalogizované | 4 | 8,2 % |
| Neznáme | 28 | 57,1 % |
| Evidovaný nezávislý test | 0 | 0 % |
| Perzistencia overená v registri | 0 | 0 % |

Posledné dva riadky sú prekrývajúce sa testovacie polia, nie dodatočné dôkazové kategórie. Z 21 záznamov s iným stavom než neznámych je 19 nefikčných rozsahov a dva umelecké motívy. Z 15 dokumentovaných hodnotení sa desať týka identitných referencií (dve tretiny). Ani dokumentovaný záznam teda väčšinou nedokazuje prevádzkovú retenciu. Dôkazová medzera je konštatovanie o tomto audite, nie zistenie, že žiadny systém nemá pamäť alebo nikdy neprešiel testovaním.

| Rozsah | Dokumentované | Deklarované | Katalogizované | Spolu |
|---|---:|---:|---:|---:|
| Identitná referencia | 10 | 0 | 1 | 11 |
| Vedecko-výskumný beh | 2 | 0 | 0 | 2 |
| Vyhľadávací systém | 1 | 0 | 0 | 1 |
| Historický archív | 1 | 0 | 0 | 1 |
| Kontext kurzu | 1 | 0 | 0 | 1 |
| Znalosti postavy | 0 | 1 | 0 | 1 |
| Zdieľaný produkčný kontext | 0 | 1 | 0 | 1 |
| Proveniencia produkcie | 0 | 0 | 1 | 1 |
| Fikčný motív | 0 | 0 | 2 | 2 |

Zvyšných 28 profilov má neznámy rozsah aj dôkazový stav, preto ich táto tabuľka nezahŕňa.

Identitné referencie zahŕňajú externé podklady o postave (tri), externý kánon a poznámky (dve), verzované kity (dve), vizuálne archívy (dva), opakovane používané vizuálne referencie (jeden) a deklarovaný kit (jeden). Môžu zachovať rozpoznateľnosť persony, ktorej vnútorný stav zostáva neurčený. Dva umelecké motívy zobrazujú alebo tematizujú pamäť a reset; obsah diela nie je technické meranie.

### 4. Výsledky: dokumentácia sa líši podľa druhu projektu

| Kategória | Dokumentované / spolu | Ostatné dôkazy |
|---|---:|---|
| Identitný toolkit | 8 / 8 | — |
| Generatívna persona | 2 / 13 | 2 katalogizované; 9 neznámych |
| AI zábavné štúdio | 0 / 9 | 9 neznámych |
| Indexovaný kreatívny projekt | 0 / 6 | 2 katalogizované; 4 neznáme |
| Vedecko-výskumný agent | 2 / 2 | — |
| Virtuálny interpret | 0 / 3 | 3 neznáme |
| Osem zostávajúcich kategórií | 3 / 8 | 2 deklarované; 3 neznáme |

Identitné toolkity predstavujú osem z 15 dokumentovaných hodnotení, hoci tvoria len osem zo 49 profilov. Zo zvyšných 41 profilov je sedem dokumentovaných (17,1 %). Ide o deskriptívny rozdiel, nie odhad účinku: zaradenie do kategórie toolkit už závisí od verejnej dokumentácie referencií, ktorú skúmame. Vedecké systémy majú iné ciele zverejňovania a zábavné značky nemusia implementáciu zverejňovať zámerne. Z lepšej dokumentácie nevyvodzujeme pokročilejšiu pamäť. Nie je ani univerzálnou požiadavkou, aby interpret mal schopnosť vybaviť si konverzácie.

Technická matica eviduje štyri tvrdenia o kontinuite: zdieľané poznámky EKEM (deklarované), vyhľadávací archív Botto (dokumentované), vizuálne referencie Solenne (dokumentované) a uchovaný stav výpočtu Co-Scientist (dokumentované). Každé má iný rozsah. Záznamy sa prekrývajú s pamäťovou maticou; nejde o štyri nezávislé potvrdenia alebo ďalšie projekty.

### 5. Kontrastné mechanizmy: šesť prípadov

| Prípad | Čo je dostupné | Čo zostáva nedoložené |
|---|---|---|
| [Claudia](https://claudia.gallery/agents/) | Verejné referencie postavy a produkcie cez deklarované bezstavové rozhranie iba na čítanie a iné formáty | Či si inštancia vybaví predchádzajúce súkromné relácie |
| [EKEM](https://slopcore.info/how2/two-agents-at-the-directors-table/) | Tvorca opisuje zdieľanie poznámok medzi konverzáciami, niekedy ručne | Spoločný vnútorný stav alebo vybavenie bez prenesenej poznámky |
| [Botto](https://docs.botto.com/details/bottos-memory) | Projekt dokumentuje vyhľadávanie v archíve s príjmom záznamov o umení a správe | Nezávislé meranie opráv, retencie alebo migrácie |
| [Co-Scientist](https://www.nature.com/articles/s41586-026-10644-y.pdf#page=1) | Fixovaný register opisuje obnovu stavu výpočtu počas výskumu | Uchovanie histórie individuálneho používateľa alebo identity |
| [Jill Watson](https://news.gatech.edu/news/2016/05/09/artificial-intelligence-course-creates-ai-teaching-assistant) | Historické otázky a odpovede z kurzov podporujú asistentku výučby | Osobné spomienky alebo overené pravidlá retencie relácií |
| [Dimensions in Testimony](https://sfi.usc.edu/dit/faq) | Vyhľadávanie zvolí nahratú odpoveď; pracovníci kontrolujú logy priraďovania a opravujú spojenia | Nové spomienky pôvodného svedka alebo kontinuita jeho vedomia |

Dokumentácia Botto navyše uvádza, že úvodné kolo testovania presnosti dokončilo desať z jedenástich oslovených členov DAO. Ide o relevantnú deklaráciu hodnotenia vývojárskej komunity, odlišnú od nezávislého testu s reprodukovateľným retenčným protokolom. Nemáme tu úplné údaje po jednotlivých otázkach, preto neprideľujeme skóre. Článok Co-Scientist sa 27. decembra nepodarilo opätovne otvoriť cez výskumné rozhranie; jeho charakteristika vychádza z fixovaného registra s odkazom, nie z nového čítania.

Dimensions in Testimony ukazuje zvlášť dôležité rozlíšenie: zdrojom svedectva je nahratý ľudský svedok a interaktívny systém vyhľadáva existujúce videozáznamy. Opravy môžu zlepšiť priraďovanie bez prepisovania pôvodnej odpovede svedka. Nejde o fikčnú personu ani tvrdenie, že systém vytvára nové autobiografické spomienky v prvej osobe. Kategórie opisujú funkcie, nie morálnu ani existenčnú rovnocennosť prípadov.

### 6. Navrhovaný vrstvený model: pamäť je viac než vybavenie

Navrhujeme päť analytických vrstiev, ktoré môžu koexistovať a **nie sú** vývojovým rebríčkom ani stupnicou vedomia.

1. **Reprezentácia:** stabilné meno, špecifikácia postavy, štýl alebo verejná identitná referencia. Opätovným poskytnutím informácie možno obnoviť rozpoznateľnosť.
2. **Externalizovaný záznam:** proveniencia, poznámky, verzované artefakty, zaznamenané udalosti. Záznam môže prežiť reláciu aj vtedy, keď k nemu model nemá prístup.
3. **Prístup a selekcia:** človek, rozhranie iba na čítanie, vyhľadávanie alebo retriever poskytujú relevantný materiál. Dostupnosť nie je automatickým vybavením; vybavenie nie je správnou interpretáciou.
4. **Prevádzkový stav:** explicitne definovaný proces sa môže obnoviť z uloženého stavu po časovom intervale alebo reštarte. Hranica a povolený kontext musia byť uvedené.
5. **Epistemická správa:** záznamy možno opravovať bez falšovania histórie; priorita zdrojov, časová platnosť, prístup a neistota sú transparentné. Spoľahlivé vybavenie musí rozlíšiť starší dôkaz, aktuálny poznatok a nevyriešený rozpor.

Vrstvy prechádzajú pozorovanými rozsahmi. Bezstavové referenčné API môže podporovať prvé tri vrstvy bez ukladania konverzácií agenta. Kontrolný bod workflow môže dokladať štvrtú vrstvu bez reprezentácie osobnosti. Rozsiahly vyhľadávací archív môže obsahovať pravdivé i nepravdivé informácie; piata vrstva rieši, čo má archív a hodnotiteľ prijať alebo odmietnuť. Funkčná kontinuita a subjektívna kontinuita sú odlišné otázky. Posudzovanie vedomia by vyžadovalo adekvátny samostatný teoretický a empirický rámec presahujúci tento register; pozri [Butlin a kol., 2023](https://arxiv.org/abs/2308.08708v3).

### 7. Budúce hodnotenie: čo by predstavovalo dôkaz?

Sprievodný [testovací protokol](PROTOCOL.md) špecifikuje šesť testov s vymyslenými neosobnými záznamami. Ide o návrh, nie uskutočnený experiment. Vychádza z [LongMemEval (Wu a kol., ICLR 2025)](https://arxiv.org/abs/2410.10813v2), ktorý hodnotí extrakciu, integráciu medzi reláciami, časové uvažovanie, aktualizáciu a primerané nezodpovedanie otázky. Naším doplnkom je explicitná proveniencia dôkazov a prenos medzi implementáciami.

Vhodný systém musí najskôr deklarovať zamýšľaný rozsah. Vizuálny referenčný kit nemá zlyhať v teste vybavenia chatu, ktorý nikdy nesľuboval. V rámci rozsahu používajme rovnakú syntetickú históriu udalostí, zaznamenaný kontext a čerstvé relácie, porovnateľné zdroje, zaslepeného hodnotiteľa, pozitívne aj negatívne kontroly a fixované kritériá. Uvádzajme, aký dôkaz mal systém k dispozícii aj akú odpoveď podal. Uchovanú informáciu porovnávajme oddelene s autoritatívnym aktuálnym záznamom a historickým záznamom. Odpoveď na nový fakt zavedený iba počas testovania je silnejším dôkazom perzistencie než vybavenie verejného faktu o postave, ktorý už mohol byť v tréningových dátach. Kontrolovaný export/import demonštruje prenositeľnosť záznamov a funkčných odpovedí, nie prenos subjektívneho prežívania.

### 8. Limity a záver

Štúdia meria dokumentáciu a hodnotenia vo vybranom korpuse, nie latentné schopnosti systémov. Nehodnotí API, váhy modelov, súkromie používateľov, skutočnú retenciu záznamov ani vynucovanie prístupových práv. Absencia nezávislého testu v našom registri neznamená absenciu testov kdekoľvek inde. Zdroje sa mohli od pozorovania zmeniť; dokumentácia môže byť propagačná, neúplná či prepojená medzi vydavateľmi. Záujem autorov o prenositeľnú identitu môže skresľovať výber. Fixovaná verzia a explicitné neznáme hodnoty umožňujú reprodukciu auditu, ale nenahrádzajú nezávislé kódovanie ani reprezentatívnu vzorku.

**Záver:** Rozpoznateľnosť, prežitie archívu, vyhľadateľnosť, obnova stavu procesu a epistemická správnosť sú odlišné otázky. Našich 28 neznámych a nula nezávislých overení perzistencie ukazujú potrebu presne vymedzenej validácie verejných tvrdení. Lepšia otázka než či si persona pamätá znie, presne ktorá informácia pretrváva, akým mechanizmom, cez akú hranicu a s akým dôkazom správnosti.

### Dáta a citovanie

Jakob & Dharma (2026). *Architektúra digitálnej pamäti: Identitné referencie, uložené poznatky a dôkazy perzistencie*. Lurævim, R06 v1.0, exploračná výskumná štúdia, 27. decembra 2026. Pôvodná analýza CC BY 4.0; zdrojom tretích strán zostávajú ich vlastné práva. Reprodukcia využíva fixovanú revíziu vstupov, skript a metriky. [Živé Observatory](https://github.com/luraevim/Synthetic-Culture-Observatory) sa môže vyvíjať.
