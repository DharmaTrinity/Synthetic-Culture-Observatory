# R04 — Digital Identity Fragility / Krehkosť digitálnej identity

**Version 1.0 · 2026-12-27 · Jakob & Dharma (Lurævim)**

- [English PDF](en.pdf) · [English Markdown](en.md)
- [Slovenské PDF](sk.pdf) · [Slovenský Markdown](sk.md)
- [Baseline / Východiskové meranie T0](baseline.json) · [Analysis / Analýza](analyze.py) · [Metrics / Metriky](metrics.json) · [Follow-up protocol / Protokol](PROTOCOL.md) · [SHA-256](SHA256SUMS)
- [Data snapshot / Dátová revízia](https://github.com/luraevim/Synthetic-Culture-Observatory/tree/41007a8aee6d33c58b55991f5092c73ff6b7e0af/data)

Measured baseline, not a completed longitudinal study and not a definitive HTTP availability audit. The 43 URLs and retrieval results are frozen; the follow-up protocol defines later comparable waves. / Zmeraný východiskový stav, nie dokončená longitudinálna štúdia ani definitívny audit HTTP dostupnosti. 43 URL a výsledky získavania textu sú fixované, protokol definuje ďalšie porovnateľné vlny.

The following reproduces the numeric analysis of the recorded T0 observations and pinned input data; it does not re-query the internet (Python 3 standard library). / Príkaz reprodukuje číselnú analýzu zaznamenaných T0 pozorovaní a fixovaných vstupných dát; internet opätovne nedotazuje (štandardná knižnica Python 3).

```sh
python3 analyze.py /path/to/pinned/checkout/data > reproduced.json
diff -u metrics.json reproduced.json
sha256sum -c SHA256SUMS
```
