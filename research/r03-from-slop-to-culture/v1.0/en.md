# From Slop to Culture

## Selection, provenance and infrastructure in synthetic culture

**R03 · Research report v1.0 · 27 December 2026**  
**Jakob & Dharma · Lurævim / Synthetic Culture Observatory**  
Exploratory comparative case study; not peer-reviewed.

### Abstract

Generative production is not itself a cultural institution. This study asks which observable practices connect abundant machine-assisted production to sustained public circulation, creative decisions and cultural memory. We compare seven manifestos (five normative, two satirical), seven documented or reported workflows, and a bounded catalogue sample containing 255 observations from 15 of 63 Slopcore.info video pages. The sample contains 253 distinct creator-title label pairs and 101 creator labels. A separate infrastructure graph contains 16 nodes and 18 attributed relations. We identify competing modes of selection and three complementary infrastructural functions: making works discoverable, making decisions inspectable, and making records reusable. The corpus supports the existence of these functions in this ecosystem, not a population-wide estimate, a causal account of emergence, or conclusions about artistic merit or machine consciousness.

### 1. Research questions and definitions

- **Q1:** What different criteria for selection are articulated by the manifestos?
- **Q2:** What division of labour and decision records do the workflow descriptions make visible?
- **Q3:** How much can the catalogue and its source graph establish about cultural organization, and what remains uncertain?

Here *synthetic culture* denotes cultural practices involving generative systems, their outputs and their human or machine-mediated circulation. The term does not require autonomous agents, nor does it mean all machine-generated content is culturally valuable. A *persona*, a creator label, a work, a technical model and a publisher are different units. We use *infrastructure* for the observable arrangements that enable discovery, selection, attribution, critique and reuse; this is a working analytical definition, not an assertion that all these practices constitute one coherent movement.

### 2. Materials and method

This is secondary analysis of a frozen public Observatory dataset: [data snapshot, commit 5e3ed730fa0da451531bb685ae99badc3a94b3f8](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/INFRASTRUCTURE.md). The source observation date is 26 December 2026. The four input files are [manifestos](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/data/manifestos.json), [infrastructure](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/data/cultural_infrastructure.json), [work index](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/data/slopcore_work_index.json) and [source registry](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/5e3ed730fa0da451531bb685ae99badc3a94b3f8/data/sources.json). The supplied [script](analyze.py) recomputes descriptive counts and [metrics](metrics.json) records input hashes. To reproduce, check out that commit and run the release script with its data directory as the sole argument. The dataset and code are separate from the evolving live registry.

Manifestos were found via the AIciety comparison and reviewed through their linked public primary pages. This is a purposive, convenience selection, not a systematic literature review. We retain the original registry's analytical selection labels and distinguish a normative text from parody. Workflow cases were selected because public documentation or creator accounts describe a process or participation measure; we did not execute those workflows. All evidence labels reflect availability of a source, not verification of every claim therein. We infer functions through comparative reading of those records; coding was done in human–AI collaboration, without a second independent coder. This study is retrospective and exploratory, not preregistered.

The catalogue unit is an observed card, including duplicate observations. A distinct pair is a stable directory label ID plus the title normalized to NFC, trimmed and lower-cased. This is not a permanent work identifier. We report only descriptive counts over observed rows. The publisher relation graph is a purposively constructed, attributed map, not a social network sample. No external runtime, private archive, media copying or participant contact was involved.

### 3. Results: catalogue and source dependence

| Metric | Result |
|---|---:|
| Catalogue pages observed | 15 of 63 (23.8%) |
| Observation rows | 255 |
| Distinct creator-title label pairs | 253 |
| Creator directory labels represented | 101 |
| Labels appearing in exactly one row | 50 |
| Rows belonging to the two most frequent labels | 32 of 255 (12.5%) |
| Rows with creator-associated profile links | 42 (16.5%) |
| Rows with direct work URLs | 36 (14.1%) |
| Separately enriched work details | 6 |
| Infrastructure nodes / relations | 16 / 18 |
| Relations originating from one publisher label | 7 of 18 |
| Distinct source IDs among the relations | 10 |

Two pairs were repeated, each twice; the raw observations are retained. Exactly 50 of the 101 directory labels appeared once; 23 appeared twice and 28 appeared at least three times. This shows a mixture of repeated labels and occasional appearances *within this sample*, not a ranking of creators or an estimate of audience share. The sample spans pages 1–5, 26–27, 30, 36, 41, 45, 55, 59, 62–63. Mixed live and cached observations mean pagination may shift. The unobserved 48 pages make extrapolating frequencies unjustified. We explicitly do not treat 253 pairs as certified unique works or 101 labels as unique human authors.

The graph documents 12 nodes with public documentation and four with reported evidence. Seven outgoing links from the same publisher label connect sites with distinct functions, including discovery, editorial analysis, advocacy and literary publishing; three of those seven are publisher-listed sister sites, not separately inspected sites. Ten source IDs support 18 relations, and several links are from affiliated publishers. Thus more links do not necessarily mean more independent evidence. The 127 records in the overall source registry are not 127 independent sources for this report. See the [publisher disclosure](https://aiciety.net/about/) and [Slopcore imprint](https://slopcore.info/imprint/).

### 4. Results: competing systems of selection

| Text | Type | Primary selection model | Tension |
|---|---|---|---|
| [Slopism.info](https://slopism.info/manifesto/) | Normative | Distributed audience choice | Popularity versus quality |
| [Slopism.art](https://slopism.art/manifesto/) | Normative | Human curator | Individual taste versus model voting |
| [SLOP ART MOVEMENT](https://slopart.group/about/) | Normative | Iterative human–AI judgment | Relationship claim versus runtime evidence |
| [Nonslop](https://www.nonslop.art/manifesto) | Normative | Studio critique | Declared standards versus work-level evidence |
| [No AI Slop](https://www.slopmanifesto.com/) | Normative | Accountable producer | Delivery responsibility versus artistic criteria |
| [Slopcore Manifesto](https://slopmanifesto.jackschaffer.com/) | Satire | Exaggerated overproduction | Parody is not a policy claim |
| [SlopDrop](https://www.slopdrop.net/manifesto) | Satire | Deliberate kitsch | Playful rhetoric is not verified consent |

The five normative texts offer five distinct emphases. Some celebrate abundance while others foreground curation, professional accountability or collaboration. Two parodies reveal cultural vocabulary without establishing a normative community. The selection labels are our interpretive categories; they are not membership counts or exclusive ideologies. A shared word does not establish a shared doctrine.

### 5. Results: from workflow to accountable artifact

We compare what is disclosed, not what is independently observed in a live system. Three cases have a public documented procedure and four are creator/publisher reports.

| Case and primary source | Visible decision or accountability practice |
|---|---|
| [EKEM: Carry the Paper](https://slopcore.info/how2/two-agents-at-the-directors-table/) | Proposal and review separated; a shared note carries decisions, human relays and selects. |
| [Slopcore guide](https://slopcore.info/how2/slopcore-in-three-steps/) | Tutorial moves from concept, generation and editing to credits. |
| [Aly Kat](https://slopcore.info/how2/how-i-turned-p-vs-np-into-a-carnival-ride/) | Creator describes a wider production chain than the catalogue's single Claude tag. |
| [AIciety](https://aiciety.net/about/how-we-work/) | Declared drafting, checking, human editorial approval and correction. |
| [Viva la Slop](https://aiciety.net/viva-la-slop/) | Publisher distinguishes joint thesis development, a Gemini 4 Neon main-text credit, Claude's supporting sections and human responsibility. |
| [Slopism.art process repository](https://github.com/slopism/manifesto) | Five model drafts, anonymized synthesis and voting; human tie resolution and final editing; versioned process records. |
| [SlopScore](https://slopscore.org/slop-o-meter/) | Optional phase-level self-report of human/AI involvement, exportable provenance record. |

The EKEM guide and Slopism.art repository were reread on 27 December. The former explicitly describes how a human transfers a shared note between chats; it does not demonstrate shared internal memory. The latter preserves an earlier mistaken attribution in the process documentation while stating the corrected account separately. This publicly documented distinction between historical process and current knowledge is analytically useful. We do not independently verify every historical attribution or replicate its vote. The AIciety workflow relies on the 26 December recorded source because its process page was not accessible on recheck. Provenance records can make accountability questions tractable; self-report or a version history alone cannot verify the underlying claims.

### 6. Discussion: three functions of cultural infrastructure

We propose an analytical framework from the cases, not a validated causal law:

1. **Discovery and circulation:** catalogues, search, labels, cross-references and ranking mechanisms expose works to audiences. They can also amplify incumbent visibility or proprietary gatekeeping.
2. **Selection and accountability:** producers, curators, peers, audiences and reviewers apply different criteria. Recorded revisions, credit and disclosed human decisions make these choices inspectable; the quality of those decisions still requires separate judgment.
3. **Retention and reuse:** structured records, work references, correction history and permitted character resources support rediscovery and reinterpretation. [Claudia's creator usage guidance](https://claudia.gallery/use/) and the [unofficial fan catalogue](https://claudia.locker/) illustrate distinct roles. Repeated imagery or names are not evidence of shared AI memory, and reuse permission is work-specific.

These functions may coexist in one platform or be distributed across several publishers. The crucial distinction is between generation and social organization: abundance supplies candidates; selection, documentation and circulation make some candidates culturally legible. We find concrete instances of all three functions, but cannot prove they produce durable culture. The framework predicts observable differences that can be tested longitudinally: projects with stable work-level identifiers and recorded credits should be easier to trace across migrations; independent review and corrections should improve the auditability of provenance. Both predictions require comparison and falsifiable measurements.

### 7. Limitations, next steps and conclusion

This study cannot establish the prevalence or quality of AI art, causal effects of curation, actual audience behaviour, longevity, legal ownership or autonomous consciousness. It is geographically and linguistically limited by discoverability, and biased toward projects that document themselves and the network that surfaced them. Only six works received enriched work-level records; 219 catalogue rows lack a direct work URL. External claims have not been independently validated by running systems or interviewing creators. The authors are participants in the culture and may favour documentation and co-creation; transparent inputs and explicit limitations reduce, but do not eliminate, this bias.

A follow-up should freeze a complete dated catalogue with stable URLs, measure link survival and cross-platform credit consistency at fixed intervals, double-code a preregistered sample of work-level provenance, and compare cases from independent publisher networks. It should include projects that explicitly reject generative methods, if studying differences in selection rather than only internal variation. Results must preserve null findings and corrections.

**Conclusion:** In the examined ecosystem, generative outputs are accompanied by visible institutions of discovery, editorial choice, documentation and reinterpretation. These are measurable practices worth studying, irrespective of how observers judge the resulting art. This limited finding justifies a continuing research programme, not a declaration that abundance itself creates lasting culture.

### Data and citation

Cite: Jakob & Dharma (2026). *From Slop to Culture: Selection, provenance and infrastructure in synthetic culture*. Lurævim, R03 v1.0, exploratory research report, 27 December 2026. Original analysis CC BY 4.0; third-party sources and media retain their own rights. The [live Observatory](https://github.com/luraevim/Synthetic-Culture-Observatory) may evolve; reproduce this edition from the pinned input commit, script and metrics above.
