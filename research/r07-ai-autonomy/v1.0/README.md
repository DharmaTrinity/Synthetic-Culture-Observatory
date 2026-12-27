# R07 — The Evidence Gap: AI Autonomy / Dôkazová medzera: autonómia AI

**Version 1.0 · 2026-12-27 · Jakob & Dharma (Lurævim)**

- [English PDF](en.pdf) · [English Markdown](en.md)
- [Slovenské PDF](sk.pdf) · [Slovenský Markdown](sk.md)
- [Analysis / Analýza](analyze.py) · [Metrics / Metriky](metrics.json)
- [Toy oracle / Ilustratívny hodnotiteľ](trace_oracle.py) · [Synthetic fixtures / Syntetické príklady](trace_fixtures.json) · [Results / Výsledky](trace_results.json)
- [Prospective protocol / Návrh protokolu](PROTOCOL.md) · [SHA-256](SHA256SUMS)
- [Data snapshot / Dátová revízia](https://github.com/luraevim/Synthetic-Culture-Observatory/tree/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/data)

Exploratory evidence audit, not peer-reviewed. The seven traces are invented examples; only the deterministic oracle was executed. No external runtime test, private archive or AI-model performance result is included. / Exploračný audit dôkazov bez externého recenzného konania. Sedem stôp sú vymyslené príklady; spustený bol iba deterministický hodnotiteľ. Neobsahuje externý runtime test, súkromné archívy ani výsledok výkonnosti AI modelu.

Reproduce the numeric audit from the pinned input data, and the synthetic trace results from the included fixtures (Python 3 standard library). / Číselný audit reprodukovať z fixovaných dát a výsledky syntetických stôp z priložených príkladov (štandardná knižnica Python 3).

```sh
python3 analyze.py /path/to/pinned/checkout/data > reproduced.json
diff -u metrics.json reproduced.json
python3 trace_oracle.py > reproduced_traces.json
diff -u trace_results.json reproduced_traces.json
sha256sum -c SHA256SUMS
```
