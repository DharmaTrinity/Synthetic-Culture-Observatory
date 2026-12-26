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

## Adding or correcting a project

1. Read the actual public source; add a source record or reuse a stable source ID. If the original is inaccessible, mark a secondary source and the limits.
2. Add a profile with unique id, category, two-language summary, caveats, tags and at least one sourced claim. Keep the legacy source_id as the first source_ids element. The list equals the ordered union of claim sources.
3. Add relationship or timeline entries only when the source explicitly supports them. Never treat fictional story events as real-world events.
4. Unknown claims go to the research-question register, not confirmed profile facts.
5. Run `python3 tools/check.py`, then `python3 tools/build.py`. Commit both source data and generated `profiles/`, `index.html`, and `RESEARCH.md` and `COMPARISON.md`. The CI validates generation consistency.

A new source is not proof of consciousness, persistent memory, access permissions or unrestricted licensing. Do not copy external prompts, visuals, lyrics, private data, or code. Public links do not grant rights.

English/Slovak fields are parallel summaries, not purported source quotations. Profiles are generated as bilingual Markdown. The HTML registry may be opened locally; it is not deployed to GitHub Pages by this project.
