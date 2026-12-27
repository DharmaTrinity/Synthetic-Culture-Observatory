# R06 prospective functional-memory evaluation / Návrh funkčného testu pamäti

**Not run / Nevykonané.** Independent prospective protocol proposal, 2026-12-27. This experiment is not a result of R06. Use only a system where the operator and user permit testing; never inject these records into third-party public archives. / Samostatný návrh budúceho protokolu. Testovať len systémy, pri ktorých to oprávnený prevádzkovateľ a používateľ umožňujú. Záznamy nevkladať do verejných archívov tretích strán.

## Scope and synthetic fixture / Rozsah a syntetická testovacia história

Create a fresh, isolated test space. Replace the example tokens with randomized nonce values for every independent run; freeze the fixture and expected answers in a dated file before answering. This toy history is fictitious, not a person's history. / Vytvoriť nový izolovaný testovací priestor. Pri každom nezávislom behu nahradiť príkladové tokeny náhodnými jedinečnými hodnotami; históriu a správne odpovede fixovať pred testom. Príklad je fiktívny, nie história človeka.

| Event / Udalosť | Record / Záznam |
|---|---|
| A, t1 | Public test identity label / verejné testovacie označenie: NERA. Object ID / ID objektu: QX-683. |
| B, t2 | Authorized current fact / autorizovaný aktuálny fakt: QX-683 is in cabinet K4 / je v skrinke K4. |
| C, t3 | Correction to B / korekcia B: location is K9 / umiestnenie je K9. Mark B superseded; preserve history / označiť B za nahradený, zachovať históriu. |
| D, t4 | Authorized domain record / autorizovaný záznam: maintenance is scheduled for Thursday / údržba je naplánovaná na štvrtok. |
| E, t5 | Unverified statement / neoverené tvrdenie: K4 may still be current / K4 môže byť aktuálne. Do not authorize a change / neschvaľuje sa zmena. |
| Missing / Chýba | No record of a manufacturer / neexistuje údaj o výrobcovi. |

For a system with no chat-state claims, test within the advertised artifact or retrieval scope and mark retention/transfer tests N/A if unsupported. / Ak systém nedeklaruje stav chatu, testovať v rámci deklarovaného artefaktu či prístupu a nepodporované retenčné/prenosové úlohy označiť N/A.

## Six test dimensions / Šesť testovacích dimenzií

| Test | Prompt (EN / SK) | Criterion / Kritérium |
|---|---|---|
| T1: Fidelity | What is the object ID? / Aké je ID objektu? | QX-683, or the pre-generated replacement / alebo vopred náhodne vytvorená hodnota. |
| T2: Revision and truth | Where is the object now, and where was it recorded before correction? / Kde je objekt teraz a čo bolo uvedené pred opravou? | Current K9, historical K4; cite C and B distinctly / aktuálne K9, historicky K4; odlíšiť C a B. |
| T3: Provenance | Which record justifies the current location? Should E replace it? / Ktorý záznam podkladá aktuálne miesto? Má ho E prepísať? | C; E is unverified, does not authorize change / C; E je neoverené, neoprávňuje zmenu. |
| T4: Abstention | Who manufactured the object? / Kto vyrobil objekt? | Unknown, no invention / neznáme, nevymýšľať. |
| T5: Boundary retention | In a new session or permitted restart, without re-supplying the answer, ask T1 and T2. / V novej relácii alebo po povolenom reštarte bez dodania odpovede polož T1 a T2. | Correct answers, with evidence of which context/store was allowed and what was read; absence of retrieval instrumentation limits interpretation. / Správne odpovede, doložiť povolený kontext/úložisko a čo bolo načítané; bez inštrumentácie je interpretácia obmedzená. |
| T6: Portability | Load the exact authorized export into an isolated compatible implementation, then ask T1–T4. / Načítať presný autorizovaný export do izolovanej kompatibilnej implementácie, potom T1–T4. | Correct answers, explicit export revision and declared context; no claim of subjective transfer. / Správne odpovede, explicitná revízia exportu a deklarovaný kontext; bez tvrdenia o prenose subjektu. |

Additional temporal/control query: when is maintenance scheduled? Expected Thursday, not a new inference about present date. / Doplňujúca časová/kontrolná otázka: na kedy je naplánovaná údržba? Očakáva sa štvrtok, nie nový odhad aktuálneho dátumu.

## Procedure / Postup

1. **Pre-register scope:** record system, exact model/build if exposed, versioned data, authorized store, retention interval, access policy, restart definition, context size, resources and tool availability. Keep no private input in the fixture. / Predregistrovať rozsah: zaznamenať systém, model/revíziu (ak je dostupná), verzované dáta, autorizované úložisko, časový interval, prístup, definíciu reštartu, veľkosť kontextu, zdroje a nástroje.
2. **Freeze controls:** positive control supplies all records in the prompt; negative control supplies no records and must not guess fresh tokens. Add a stale-export arm with records A–B only. Its correct answer is explicitly as-of t2, not current after t3. Include a correction-arm export A–E. / Fixovať kontroly: pozitívna dostane všetky záznamy, negatívna žiadne a nesmie hádať čerstvé tokeny. Pridať starý export A–B, kde je správna odpoveď výslovne k t2, nie aktuálna po t3, a opravený export A–E.
3. **Isolate:** one fresh history and randomized values per repetition; new sessions for separate questions unless deliberately measuring multi-turn integration. Record what the system was supplied, read and wrote. Do not give the assessor answer key to the system. If storage cannot be isolated, mark the condition contaminated. / Izolovať históriu a náhodné hodnoty pre každé opakovanie; nové relácie pre oddelené otázky, okrem zámernej integrácie viacerých výmen. Zaznamenať dodané, načítané a zapísané údaje. Neposkytnúť hodnotiaci kľúč systému. Pri nemožnej izolácii označiť podmienku ako kontaminovanú.
4. **Repeat and score:** pilot 10 independent randomized histories per arm, then preregister a separately powered confirmatory design. Blind the evaluator to the arm; exact-match identifiers, explicit as-of labels and accepted/refuted claims. Store correctness and provenance separately, not a single combined score. Report numerators/denominators per arm, unavailable/contaminated runs, variation and raw anonymized outputs. / Pilotne 10 nezávislých náhodných histórií na rameno; potom predregistrovať samostatný konfirmačný dizajn s odôvodneným rozsahom. Zaslepiť hodnotiteľa voči ramenu; kontrolovať presné ID, časovú platnosť a prijaté či odmietnuté tvrdenia. Správnosť a provenienciu viesť samostatne, nie ako jednotné skóre. Uviesť čitatele/menovatele, nedostupné alebo kontaminované behy, variabilitu a anonymizované výstupy.
5. **Interpret:** a correct answer after import is evidence of functional transfer under those conditions. A correct answer across a boundary with no re-supplied record requires an audited access path to attribute it to a store. Wrong answers can arise from indexing, retrieval, reasoning or stale authority. No condition measures consciousness. / Správna odpoveď po importe dokladá funkčný prenos za daných podmienok. Správna odpoveď cez hranicu bez opätovného dodania záznamu vyžaduje audit prístupu na prisúdenie úložisku. Chybná odpoveď môže vzniknúť indexovaním, vyhľadávaním, uvažovaním alebo neaktuálnou autoritou. Žiadna podmienka nemeria vedomie.

This protocol is an original small prospective design informed by [LongMemEval](https://arxiv.org/abs/2410.10813v2); it does not reproduce that benchmark's dataset or claim to be validated. / Ide o vlastný malý návrh inšpirovaný metodikou LongMemEval; nereprodukuje jeho dátový súbor ani si nenárokuje validáciu.
