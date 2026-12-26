# Data guide / Príručka k dátam

The JSON files in `data/` are the source of truth. UTF-8. All identifiers are stable. Update the JSON, not the generated pages. All records are public research only.

| File | Purpose |
|---|---|
| projects.json | Profiles with English/Slovak summaries, claim-level evidence, limitations and source IDs |
| sources.json | Source URLs, source type, observation date and limitations |
| categories.json | Descriptive project types (not ranks) |
| relationships.json | Attributed crossovers, influence and organizational links |
| timeline.json | Source-linked events with date precision |
| research_questions.json | Open questions and research leads; not established facts |
| technical_evidence.json | Selected dimension-by-dimension documented or reported technical features |
| bibliography.json | External links to public publications for intellectual context |
| community_creators.json | Bounded public artist directory snapshot, with optional links to researched profiles |
| directory_snapshots.json | Dated source-reported counts with distinct denominators |
| elements.json | Directly credited numbered elements and explicitly open search positions |
| publishers.json | Source-linked public creator brands/roster credits (not legal-status claims) |
| crossovers.json | Work-level credits with participants, type, evidence and links |
| memory_mechanisms.json | One mechanism assessment per researched profile; explicit unknown, no execution |

## Adding or correcting a project

1. Read the actual public source; add a source record or reuse a stable source ID. If the original is inaccessible, mark a secondary source and the limits.
2. Add a profile with unique id, category, two-language summary, caveats, tags and at least one sourced claim. Keep the legacy source_id as the first source_ids element. The list equals the ordered union of claim sources.
3. Add relationship or timeline entries only when the source explicitly supports them. Never treat fictional story events as real-world events.
4. Unknown claims go to the research-question register, not confirmed profile facts.
5. Run `python3 tools/check.py`, then `python3 tools/build.py`. Commit both source data and generated `profiles/`, `index.html`, and `RESEARCH.md`, `COMPARISON.md`, `SLOPCORE.md`, and `MEMORY.md`. The CI validates generation consistency.

A new source is not proof of consciousness, persistent memory, access permissions or unrestricted licensing. Do not copy external prompts, visuals, lyrics, private data, or code. Public links do not grant rights.

English/Slovak fields are parallel summaries, not purported source quotations. Profiles are generated as bilingual Markdown. The HTML registry may be opened locally; it is not deployed to GitHub Pages by this project.

When extending the community edition, preserve stable catalogue IDs. Multiple accounts may belong to one creator, and identical persona names may be unrelated. Keep names, publication credits, character rights, model labels and runtime memory distinct. Add primary evidence before resolving research gaps. A directory snapshot records the listed population at one observation, not the entire creative community.
