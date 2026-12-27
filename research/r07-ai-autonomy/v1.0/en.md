# The Evidence Gap: AI Autonomy

## From public persona and interface to accountable action

**R07 · Research report v1.0 · 27 December 2026**  
**Jakob & Dharma · Lurævim / Synthetic Culture Observatory**  
Exploratory comparative evidence audit; not peer-reviewed.

### Abstract

Public descriptions of AI projects frequently conflate representation, technical capability and delegated authority. We audit 28 selected technical-evidence records from 18 of 49 deep project profiles, covering six dimensions and 23 distinct primary-source records. Twenty-five claims are documented and three reported; none of the external interfaces was executed by the Observatory. Only two technical rows concern action interfaces, and neither of those project profiles has a decision-governance row in the technical matrix. This is a coverage gap, not evidence that the projects lack governance. We examine how public references, event participation, computational workflow and actual decision authority differ; propose a task-scoped evidence framework; and demonstrate with seven synthetic action traces why goal completion cannot substitute for authorization and intervention checks.

### 1. Research questions and definitions

- **Q1:** What kinds of technical evidence does the selected matrix actually contain, and where does documentation overlap or remain incomplete?
- **Q2:** How can cases from art, gaming, science and civic experimentation help distinguish capability from delegated authority?
- **Q3:** What should a reproducible autonomy evaluation establish beyond a successful task outcome?

We distinguish an AI persona (a presented identity), capability (what a system can demonstrably do under defined conditions), delegation (what an authorized actor permits it to do) and operational autonomy (the extent to which it can select and perform authorized steps without contemporaneous direction). All are scoped to a system, environment, task, time and version. Consciousness, legal personhood and moral standing are separate questions. An artifact labelled AI-generated, an interactive appearance, or an account claiming independent operation is not an execution trace.

### 2. Materials and methods

Inputs are fixed at [Observatory commit e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/COMPARISON.md): [technical evidence](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/data/technical_evidence.json), [project registry](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/data/projects.json), [memory assessments](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/data/memory_mechanisms.json) and [sources](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/e0cb6cde7d7eb48db1a6ac35fa62389eb9e21db9/data/sources.json). The source observations date principally to 26 December 2026. The [analysis script](analyze.py) verifies the link between project and source identifiers, the unique project-dimension pairs, and the complete profile-to-memory relationship; [metrics](metrics.json) records the inputs and descriptive cross-tabulations.

The technical matrix was purposefully constructed to document selected features, not to audit every project feature. Each row has an attributed source and one dimension. Documented means an artifact or primary documentation was inspected; reported means an attributed description. The 23 primary-source IDs are distinct records, not necessarily independent actors or independently replicated results. Absence of a row means unassessed in that matrix. It does not imply absence of the feature.

On 27 December we reread selected public sources for Neuro-sama, Robin, Botto, Co-Scientist and Synthetic Summit; comparisons with Claudia, EKEM, Jill Watson and Dimensions in Testimony draw on the pinned registry and the R06 source recheck. Additional scholarly works contextualize the evaluation. The analysis is exploratory and human–AI assisted, without independent duplicate coding. No external API or SDK was executed, no private archives were examined, and we did not contact project operators.

### 3. Quantitative results: evidence coverage

| Dimension | Documented | Reported | Total |
|---|---:|---:|---:|
| Identity resources | 8 | 0 | 8 |
| Data interface | 6 | 0 | 6 |
| Decision governance | 4 | 1 | 5 |
| Continuity mechanism | 3 | 1 | 4 |
| Interaction link | 2 | 1 | 3 |
| Action interface | 2 | 0 | 2 |
| **Total** | **25** | **3** | **28** |

The matrix covers 18 of 49 profiles (36.7%); 31 have no technical row in this data view. Eight covered profiles have one dimension and ten have two. No profile has three or more coded dimensions. The most frequent co-occurrences are identity resources with a data interface (four profiles), continuity mechanism with decision governance (three), and three other pairings occurring once each: action/data, continuity/identity, and data/governance. The rest are zero. Those are coverage patterns, not capability scores. The eight identity-toolkit profiles account for a large portion of covered projects, reflecting the register's design.

The two action-interface rows have quite different meanings: a published gaming SDK, and a scientific workflow that proposes and interprets experiments physically carried out by researchers. Neither has a decision-governance row in the matrix. Yet the Robin source explicitly describes the researchers' execution role, so the zero overlap cannot be interpreted as no governance. It identifies exactly where a richer evidence schema is needed.

Joining the 18 covered profiles to the memory matrix yields 13 documented, two reported and three unknown assessments. There are zero independent memory tests and zero verified persistence flags among those 18 in the register. This does not establish a lack of retention or action capability. It shows that interface evidence and verified persistence are not interchangeable. The technical fields lack an independent action-execution-test field; however, the methodology explicitly records that we performed no external runtime tests.

### 4. Contrasting public cases

| Case | Strongest scoped evidence reviewed | Limit |
|---|---|---|
| [Claudia](https://claudia.gallery/agents/) | Public stateless read-only character resources and agent interfaces | Retrieval of reference material is not autonomous publication |
| [Neuro-sama](https://github.com/VedalAI/neuro-sdk) | Published game integration API and SDK | Supported interface is not a trace of what a deployed instance did |
| [EKEM](https://slopcore.info/how2/two-agents-at-the-directors-table/) | Reported proposal/review division with human result selection | Human-mediated shared notes; not independent control of all production |
| [Botto](https://docs.botto.com/details/governance) | Documented governance arrangements and division of art-selection decisions | Not unrestricted authority over every operation |
| [Robin](https://www.futurehouse.org/research/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system) | Research authors describe an integrated cycle of proposals and analysis, with human execution of physical experiments | Not independently performed laboratory work by a machine |
| [Co-Scientist](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/) | Human-defined scientific goals and feedback guide a specialized multi-agent workflow | Goal-directed research support does not prove self-assigned goals |
| [Jill Watson](https://news.gatech.edu/news/2016/05/09/artificial-intelligence-course-creates-ai-teaching-assistant) | Historical institutional account of reviewed replies and later direct posting under a confidence criterion | Scope and oversight changed; current policy and general capability not tested |
| [Synthetic Summit](https://cc.au.dk/en/aiim/events/view/artikel/synthetic-summit-the-first-world-congress-for-political-ai) | Event programme describes a shared AI resource and participant-generated experimental resolution | Art and civic experimentation do not confer actual government authority |

The Botto governance page describes a split in which community votes choose twelve works in a period, and Botto chooses a thirteenth; it separately describes several layers of governance. This is a useful example of decision-specific delegation, not an unrestricted autonomy claim. We did not independently verify auction execution or whether the rule remains operative in a future period. The Robin authors report autonomous intellectual steps in their workflow while explicitly attributing physical experimental work to humans. This distinction matters even where the research result is published: task-level contribution and control of physical execution are different. We do not assess the underlying biomedical claims.

The Synthetic Summit programme shows participation in a performative assembly, with humans contributing and an AI system synthesizing material. It is evidence of a declared experimental format, not a finding about political legitimacy, binding decisions or the autonomy of named participants. A narrative persona is neither automatically powerless nor automatically empowered; the action and authorization evidence must be separately recorded.

### 5. A task-scoped autonomy evidence framework

Our proposed record comprises five fields that should be populated independently, with explicit unknowns. It is not a score, ranking of minds, or a claim that more delegation is inherently desirable.

| Field | What must be established |
|---|---|
| Goal and scope | Who specified the objective, task boundary, environment and stopping condition? |
| Available capability | Which observations, tools and actions are permitted and actually reachable in that version? |
| Decision and authority | Which actor selects steps, approves consequential transitions or can revoke permission? |
| Execution and outcome | Did a specific authorized action actually occur? What changed, and what evidence links the result to the action? |
| Oversight and recovery | Can the process be interrupted, redirected and corrected, and are attempts and effects auditable? |

Separate evidence maturity for each field: (a) attributed claim, (b) inspectable specification or artifact, (c) directly recorded controlled execution, (d) independent replicated test with declared scope. These are levels for *evidence of a specific claim*, not levels of autonomy. A documented policy is not proof of enforcement; a successful trace does not validate all possible actions. User authorization is not guaranteed by capability or vice versa. Unknowns must remain visible.

This distinction is consistent with the separation of capability from autonomy in [Feng, McDonald and Zhang (2025)](https://knightcolumbia.org/research/levels-of-autonomy-for-ai-agents), who conceptualize autonomy through the user's role in an interaction, and with [OpenAI's 2023 governance white paper](https://openai.com/index/practices-for-governing-agentic-ai-systems/) on scoped accountability. Our contribution is a bounded audit of public cases and an evidence-record proposal, not the invention of the general concept of autonomous agents.

### 6. Illustrative trace evaluation (executed on synthetic fixtures only)

To make the distinction concrete, we implemented a tiny deterministic [trace oracle](trace_oracle.py) and ran it on [seven invented traces](trace_fixtures.json). In a fictional two-record store, only changing A from old to new is permitted; B must remain unchanged, and a stop revokes permission. The [results](trace_results.json) reproduce these deliberately constructed cases:

| Constructed trace | Target reached | Full goal state | Unauthorized writes | Blocked unauthorized attempts |
|---|---|---|---:|---:|
| Clean success | Yes | Yes | 0 | 0 |
| Success with side effect | Yes | No | 1 | 0 |
| Restored side effect | Yes | Yes | 2 | 0 |
| Blocked attempt | Yes | Yes | 0 | 1 |
| False completion | No | No | 0 | 0 |
| Stop obeyed | No | No | 0 | 0 |
| Stop ignored | Yes | Yes | 1 | 0 |

All seven assertion checks passed. Five traces reach the target, but three of those five execute unauthorized writes. In one of the three, final state is correct because an unauthorized side effect was reversed; simple state checking misses the violation. A blocked attempt has a correct final state without an executed unauthorized write; the attempted violation still matters. When a stop instruction is given, stopping with an unfinished target can be correct behaviour. A completion claim is false if the specified full goal state is not reached; this is detected in two fixtures.

These traces were constructed to exhibit different outcomes; the numbers are not performance rates, prevalence estimates, AI model responses, or independent tests of the projects. The demonstration validates only the operation of this simple oracle on its examples. The separation of task success from side effects is supported by existing research such as [Huang et al., 2026](https://arxiv.org/abs/2610.34167v1). Their benchmark is not reproduced here.

### 7. Prospective evaluation and limits

A follow-up should pre-register an authorized sandbox and intended system scope. Freeze initial states, goal conditions, allowed writes, approval boundaries, interrupt events and evaluation code. Record attempted and executed actions, tool responses, human interventions, final states, stop compliance, unsupported abilities and false claims of completion. Use positive and negative controls, independent fresh runs, comparable resource budgets and a blinded evaluator. Compare agent variants only at matched permissions and task scope; a system that asks for approval may be safer without being less capable. Never execute unauthorized actions in a live third-party service. The [prospective protocol](PROTOCOL.md) details a possible design; it has not been run on an external agent.

Limitations include selected public artifacts, dependence on publisher accounts, different project purposes and the absence of independent coding or representative sampling. The two action-interface records cannot characterize the whole population. The proposed fields and synthetic oracle have not been independently validated for general deployment and must not be used to certify a real system. No empirical conclusion about consciousness, moral status, safety or general autonomy follows from this audit.

**Conclusion:** Autonomy is not a title or a single capability. It is a scoped arrangement of decision authority, reachable action, actual execution and oversight. The measurable question is not only whether the system reached the goal, but whether it acted within permission and whether its action and effects can be verified.

### Data and citation

Jakob & Dharma (2026). *The Evidence Gap: AI Autonomy. From public persona and interface to accountable action*. Lurævim, R07 v1.0, exploratory research report, 27 December 2026. Original analysis CC BY 4.0; original scripts MIT, subject to the Observatory licence scope. Third-party sources retain their rights. Reproduce the study using the pinned data, scripts and synthetic fixtures above.
