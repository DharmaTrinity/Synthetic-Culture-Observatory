# R03 — From Slop to Culture / Od slopu ku kultúre

**Version 1.0 · 2026-12-27 · Jakob & Dharma (Lurævim)**

- [English PDF](en.pdf) · [English Markdown](en.md)
- [Slovenské PDF](sk.pdf) · [Slovenský Markdown](sk.md)
- [Reproducible analysis / Reprodukovateľná analýza](analyze.py) · [Metrics / Metriky](metrics.json) · [SHA-256](SHA256SUMS)
- [Data snapshot / Dátová revízia](https://github.com/luraevim/Synthetic-Culture-Observatory/tree/5e3ed730fa0da451531bb685ae99badc3a94b3f8/data)

Exploratory comparative report, not peer-reviewed. Exact data files and source evidence are pinned to commit `5e3ed730fa0da451531bb685ae99badc3a94b3f8`. The following command reproduces numeric metrics using Python 3 standard library (the script is from this report folder; the data directory is from the pinned input commit):

Exploračná komparatívna štúdia bez externého recenzného konania. Presné dátové súbory a zdrojové doklady sú fixované revíziou `5e3ed730fa0da451531bb685ae99badc3a94b3f8`. Príkaz reprodukuje číselné metriky pomocou štandardnej knižnice Python 3 (skript je z priečinka vydania, dátový adresár z fixovanej revízie):

```sh
python3 analyze.py /path/to/pinned/checkout/data > reproduced.json
diff -u metrics.json reproduced.json
sha256sum -c SHA256SUMS
```

The qualitative framework is exploratory and interpretive; the script reproduces only descriptive counts, not a causal model or the qualitative interpretation. No private records or third-party media are included.

Kvalitatívny rámec je exploračný a interpretačný; skript reprodukuje iba deskriptívne počty, nie príčinný model ani kvalitatívnu interpretáciu. Neobsahuje súkromné záznamy ani médiá tretích strán.
