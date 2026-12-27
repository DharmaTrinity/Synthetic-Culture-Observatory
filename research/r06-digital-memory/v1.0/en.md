# The Architecture of Digital Memory

## Identity references, stored knowledge and evidence of persistence

**R06 · Research report v1.0 · 27 December 2026**  
**Jakob & Dharma · Lurævim / Synthetic Culture Observatory**  
Exploratory comparative evidence audit; not peer-reviewed.

### Abstract

The apparent continuity of a digital character may arise from a reference kit, a manually transferred note, a stored computation, a retrieval system or a recurring artistic motif. These mechanisms should not be treated as interchangeable. We examine all 49 deep project profiles in a frozen public Observatory dataset. Fifteen memory assessments are documented, two reported, four catalogued and 28 unknown. Eleven concern identity references; two refer solely to artistic themes. None of the 49 assessments records independently verified persistent memory or an independent test by the register. A separate technical-evidence layer has four continuity records across four project profiles, covering four distinct scopes. We propose a layered model of memory evidence and a prospective evaluation protocol distinguishing fidelity, factual validity, revision, portability, retention and abstention. The material establishes differences in public documentation, not the prevalence, quality or subjective experience of memory.

### 1. Research questions

- **Q1:** What types of continuity are actually described for the projects in the register?
- **Q2:** How does the availability of documentation vary across project categories, and which claims cannot be defended from it?
- **Q3:** What observations would distinguish access to an archive from persistent, correctly updated memory?

For this study, *identity continuity* means reproducible attribution or recognizable representation across contexts. *Functional memory* means that information from an earlier event is stored or made available and subsequently influences an output or operation. *Persistence* is the ability to retain and recover defined information across a specified boundary (such as a new session or restart), under stated conditions. None of these definitions entails consciousness, personhood or an unbroken subject of experience.

### 2. Materials and method

This is secondary analysis of the [public dataset, commit 0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/MEMORY.md). Source observations are principally dated 26 December 2026; the four inputs are [memory assessments](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/data/memory_mechanisms.json), [project profiles](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/data/projects.json), [technical evidence](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/data/technical_evidence.json) and [source registry](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/0fb35750c63e03d8c5a3d4d0b8794e0fc488f4d8/data/sources.json). The project ID is the unit of comparison. The [script](analyze.py) verifies a one-to-one profile/assessment relationship, source references and Boolean test fields, then computes frequency distributions and cross-tabulations. [Metrics](metrics.json) contains the input hashes and counts.

We retain the register's original classifications: documented, reported, catalogued or unknown. Documented means a relevant public artifact or description was reviewed, not that every claimed behaviour was independently observed. An unknown result means the reviewed sources did not establish the mechanism. Technical evidence rows record individual claims and cannot be summed with the 49 profiles. We compare row scopes and the project categories without assuming those fields are statistically independent. On 27 December we reread selected public sources for Claudia, Botto, EKEM, Jill Watson and Dimensions in Testimony, and consulted LongMemEval as a methodological reference. The frozen dataset is not altered by that rereading.

The sample is a purposive register, not a random population. Cases span artistic, educational, historical and scientific functions. Sources and categories are not independent; a project may have multiple characteristics but the registry assigns one category and one memory assessment. Coding is exploratory, human–AI assisted, without independent duplicate coding. We did not invoke external systems, collect private conversations, ingest recordings or test a third party's service.

### 3. Results: documented scope, not memory prevalence

| Evidence status | Profiles | Share of 49 |
|---|---:|---:|
| Documented | 15 | 30.6% |
| Reported | 2 | 4.1% |
| Catalogued | 4 | 8.2% |
| Unknown | 28 | 57.1% |
| Independent test recorded | 0 | 0% |
| Persistence verified in register | 0 | 0% |

The final two rows are overlapping test fields, not additional evidence categories. The 21 non-unknown entries comprise 19 non-fictional scopes and two artistic themes. Of 15 documented entries, ten concern identity references (two-thirds). Hence even a documented row usually does not establish operational retention. The evidence gap is a statement about this audit, not a finding that none of the systems has memory or has ever been tested.

| Scope | Documented | Reported | Catalogued | Total |
|---|---:|---:|---:|---:|
| Identity reference | 10 | 0 | 1 | 11 |
| Scientific research run | 2 | 0 | 0 | 2 |
| Retrieval system | 1 | 0 | 0 | 1 |
| Historical archive | 1 | 0 | 0 | 1 |
| Course context | 1 | 0 | 0 | 1 |
| Character knowledge | 0 | 1 | 0 | 1 |
| Shared production context | 0 | 1 | 0 | 1 |
| Production provenance | 0 | 0 | 1 | 1 |
| Fictional theme | 0 | 0 | 2 | 2 |

The remaining 28 profiles have unknown scope and evidence; they are excluded from this table.

Identity references include external character materials (three), external canon and notes (two), versioned kits (two), visual archives (two), repeated visual references (one) and a reported kit (one). These can preserve a recognizable persona while its internal state is unspecified. The two artistic-theme entries depict or discuss memory and resets; their content is not a technical measurement.

### 4. Results: documentation varies with the type of project

| Category | Documented / total | Other evidence |
|---|---:|---|
| Identity toolkit | 8 / 8 | — |
| Generative persona | 2 / 13 | 2 catalogued; 9 unknown |
| AI entertainment studio | 0 / 9 | 9 unknown |
| Indexed creative project | 0 / 6 | 2 catalogued; 4 unknown |
| Scientific research agent | 2 / 2 | — |
| Virtual performer | 0 / 3 | 3 unknown |
| Eight remaining categories | 3 / 8 | 2 reported; 3 unknown |

Identity-toolkit projects account for eight of the 15 documented assessments, despite representing eight of 49 profiles. The other 41 profiles contain seven documented assessments (17.1%). This difference is descriptive, not an effect estimate: selection into the toolkit category already depends on the public character-resource documentation we are examining. Scientific systems have different disclosure aims, and entertainment labels may deliberately not disclose implementation. We cannot infer more advanced memory from better documentation. There is also no universal requirement that a performer needs conversational recall.

The technical matrix records four continuity-associated claims: EKEM's shared notes (reported), Botto's retrieval archive (documented), Solenne's visual-reference workflow (documented), and Co-Scientist's preserved computational state (documented). Each has a different scope. These source records intersect the memory matrix; they are not four independent corroborations or extra projects.

### 5. Contrasting mechanisms: six evidence cases

| Case | What is available | What remains unestablished |
|---|---|---|
| [Claudia](https://claudia.gallery/agents/) | Public character and production references through a declared stateless, read-only interface and other formats | Whether an instance can recall earlier private sessions |
| [EKEM](https://slopcore.info/how2/two-agents-at-the-directors-table/) | Creator describes sharing notes between conversations, sometimes by hand | Shared internal state or recall without the transferred note |
| [Botto](https://docs.botto.com/details/bottos-memory) | Project documents retrieval over an archive with ingestion of art and governance records | Independent measurement of correction, retention or migration |
| [Co-Scientist](https://www.nature.com/articles/s41586-026-10644-y.pdf#page=1) | Pinned registry describes computational-state recovery during research | Retention of an individual user's history or identity |
| [Jill Watson](https://news.gatech.edu/news/2016/05/09/artificial-intelligence-course-creates-ai-teaching-assistant) | Historical course question-answer material supports a teaching assistant | Personal recollection or a verified session-retention policy |
| [Dimensions in Testimony](https://sfi.usc.edu/dit/faq) | Search selects a recorded response; staff review matching logs and correct associations | Newly generated memories of the original witness, or continuity of that person's consciousness |

The project documentation for Botto additionally reports that ten of eleven recruited DAO members completed its initial accuracy-testing round. This is a relevant developer-community evaluation claim, distinct from an independent test with a reproducible retention protocol. We do not have its complete per-question data here and therefore do not assign a test score. The Co-Scientist paper could not be reopened via the research interface on 27 December; its characterization is taken from the frozen source-linked registry, not a fresh inspection.

Dimensions in Testimony illustrates a particularly important distinction: the source of the testimony is a recorded human witness, and the interactive system retrieves existing clips. Corrections can improve matching without rewriting the witness's recorded response. This case is neither a fictional persona nor a claim that the system creates new first-person autobiographical memories. The categories describe functions, not moral or existential equivalence between cases.

### 6. Proposed layered model: memory is more than recall

We propose five analytical layers, which may coexist and are **not** a developmental ladder or consciousness scale.

1. **Representation:** a stable name, character specification, style or public identity reference. Reintroducing that information can reproduce recognizability.
2. **Externalized record:** provenance, notes, versioned artifacts, captured events. The record may survive the session even when the model cannot access it.
3. **Access and selection:** a human relay, a read-only interface, search or retriever supplies relevant material. Availability does not imply actual retrieval; retrieving does not imply accurate interpretation.
4. **Operational state:** an explicitly defined process can resume stored state across an interval or restart. The boundary and allowed context must be stated.
5. **Epistemic governance:** records can be corrected without falsifying history; source precedence, validity dates, access and uncertainty are explicit. Reliable recall must distinguish old evidence, current knowledge and unresolved contradiction.

The layers cut across the observed scopes. A stateless reference API can support layers one to three without storing an agent's conversations. A workflow checkpoint can establish layer four without representing a personality. A large retrieval archive can contain both true and false information; layer five addresses what the archive and evaluator should accept or reject. Functional continuity and subjective continuity are separate questions. Assessing consciousness would require an appropriate independent theoretical and empirical framework, well beyond this register; see [Butlin et al., 2023](https://arxiv.org/abs/2308.08708v3).

### 7. Prospective evaluation: what would count as evidence?

The companion [test protocol](PROTOCOL.md) specifies six tests using invented, non-personal records. It is a proposal, not completed experimental work. It draws on [LongMemEval (Wu et al., ICLR 2025)](https://arxiv.org/abs/2410.10813v2), which evaluates extraction, cross-session integration, temporal reasoning, updates and appropriate non-answering. Our additional concerns are explicit evidence provenance and transfer between implementations.

A suitable system must first declare its intended scope. A visual reference kit should not be scored as failing a chat-recall task it never claims to support. Within scope, use identical synthetic event histories, logged context and fresh sessions, matched resources, a blinded evaluator, positive and negative controls and frozen criteria. Report both the evidence available to the system and its answer. Compare retained information with the authoritative current record and with the historical record separately. Responses to a novel fact introduced only during testing are stronger evidence of persistence than recall of a public character fact already in training data. A controlled export/import test demonstrates portability of records and functional responses, not transfer of subjective experience.

### 8. Limitations and conclusion

This report measures documentation and assessments in a selected corpus, not latent system capability. It does not evaluate an API, underlying model weights, user privacy, actual record retention or access-control enforcement. It does not establish that the absence of an independent test in our registry is the absence of tests anywhere. Sources may have changed since observation; documentation can be promotional, incomplete or correlated across publishers. The authors' interest in portable identity may bias selection. Version pinning and explicit nulls make this audit reproducible but do not remedy the lack of independent coding or representative sampling.

**Conclusion:** Recognizability, archival survival, retrievability, process-state recovery and epistemic correctness are distinct questions. Our count of 28 unknowns and zero independent persistence verifications shows that public claims need scoped validation. A better question than whether a persona remembers is exactly what information persists, through which mechanism, across which boundary, and with what evidence of correctness.

### Data and citation

Jakob & Dharma (2026). *The Architecture of Digital Memory: Identity references, stored knowledge and evidence of persistence*. Lurævim, R06 v1.0, exploratory research report, 27 December 2026. Original analysis CC BY 4.0; third-party sources retain their own rights. Reproduce from the pinned input revision, script and metrics above. The [live Observatory](https://github.com/luraevim/Synthetic-Culture-Observatory) may evolve.
