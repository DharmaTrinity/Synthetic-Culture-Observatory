# R06 — The Architecture of Digital Memory / Architektúra digitálnej pamäti

**Version 1.0 · 2026-12-27 · Jakob & Dharma (Lurævim)**

- [English PDF](en.pdf) · [English Markdown](en.md)
- [Slovenské PDF](sk.pdf) · [Slovenský Markdown](sk.md)
- [Analysis / Analýza](analyze.py) · [Metrics / Metriky](metrics.json) · [Prospective protocol / Návrh protokolu](PROTOCOL.md) · [SHA-256](SHA256SUMS)
- [Data snapshot / Dátová revízia](https://github.com/luraevim/Synthetic-Culture-Observatory/tree/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/data)

Exploratory comparative evidence audit, not peer-reviewed. The report analyses the fixed public data revision, and does not include private identity records. The prospective behavioral protocol has not been run. / Exploračný komparatívny audit dôkazov bez externého recenzného konania. Analyzuje fixované verejné dáta a nezahŕňa súkromné identitné záznamy. Návrh behaviorálneho protokolu zatiaľ nebol vykonaný.

The following reproduces the numeric metrics using Python 3 standard library, from the script at this edition and the data directory at the pinned input commit. / Príkaz reprodukuje číselné metriky pomocou štandardnej knižnice Python 3, zo skriptu vydania a adresára data fixovanej revízie.

```sh
python3 analyze.py /path/to/pinned/checkout/data > reproduced.json
diff -u metrics.json reproduced.json
sha256sum -c SHA256SUMS
```

Source descriptions and functional categories are evidence of documented claims, not validation of external memory mechanisms. / Opisy zdrojov a funkčné kategórie dokladajú dokumentované tvrdenia, nie validáciu externých mechanizmov pamäti.
