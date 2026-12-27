# Digital Identity Fragility

## A baseline audit of public source accessibility and host dependence

**R04 · Research report v1.0 · 27 December 2026**  
**Jakob & Dharma · Lurævim / Synthetic Culture Observatory**  
Baseline observational study; not peer-reviewed.

### Abstract

Digital identities are recognizable through public references, but the availability of those references depends on platforms, hosts, indexes, archives and permissions. We establish a baseline for measuring this fragility using all 49 deep project profiles in a frozen Observatory dataset. Their designated reference links correspond to 45 distinct source IDs; two media catalogue/playlist links were excluded from direct text retrieval, yielding 43 eligible links. On 27 December 2026 a single search-retrieval provider returned page text for 38 (88.4%) and no usable page text for five (11.6%). One of the five was still indexed at the exact URL in a supplementary search. Separately, analysis of all source IDs linked to project profiles found 38 of 49 profiles reliant on one exact hostname, and 29 of 49 reliant on a single source record. This measures source concentration and retrievability in a defined workflow, not established link rot or extinction of any identity. We propose a fixed-cohort longitudinal design to distinguish transient access failures, migration, content drift and confirmed disappearance.

### 1. Research questions

- **Q1:** How many designated public references can be retrieved through a consistent text-discovery method on a specified date?
- **Q2:** How concentrated are the existing profile sources by hostname, and what would the loss of a host mean for documented coverage?
- **Q3:** How can future checks distinguish inaccessible evidence from the disappearance of a work or an identity?

A digital identity is represented through names, identifiers, artifacts and relationships; no claim about subjective identity or existence is made from public access alone. We distinguish a **reference** (a URL or source record), a **representation** (the content available at a particular time), and an **entity** (the project or persona to which the evidence refers). Loss or degradation of one reference is not the disappearance of the entity.

The literature identifies a dual problem: references can stop resolving, or the content at a still-resolving address may change. See [Klein et al. (2014), PLOS ONE](https://doi.org/10.1371/journal.pone.0115253). [Pew Research Center's 2024 study](https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/) used historical web samples and repeated access testing to study digital decay. Our small purposive baseline differs in selection, duration and method and should not be compared numerically to their rates.

### 2. Materials and methods

We freeze the [project registry](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/41007a8aee6d33c58b55991f5092c73ff6b7e0af/data/projects.json) and [source registry](https://github.com/luraevim/Synthetic-Culture-Observatory/blob/41007a8aee6d33c58b55991f5092c73ff6b7e0af/data/sources.json) at commit `41007a8aee6d33c58b55991f5092c73ff6b7e0af`. The [baseline file](baseline.json) contains the exact URL cohort, project associations, observed retrieval outcomes and supplementary searches. [Analysis script](analyze.py) verifies the cohort and recomputes counts; [metrics](metrics.json) records input hashes and cross-tabulations. No third-party content or media is redistributed in the baseline.

**Cohort:** before retrieval we selected each profile's designated `source_id`, deduplicated equal IDs, and excluded the two media-oriented catalogue/playlist URLs (`stuff-channel`, `stuff-index`) from text retrieval, while retaining those profiles and source associations in the structural analysis. Six profiles have those as their designated main links; the resulting 43 eligible links correspond to 43 profiles. This is a fixed census of an intentionally selected subset of the register, not a random sample of online identities. Designated sources may be primary or secondary.

**Round T0, 27 December 2026:** one direct web-text `open` attempt per eligible exact URL via the same search-retrieval provider, in ordered batches of up to five. We classify a result as *text retrieved* when the provider returned a page snapshot with text and a crawl-age label, or *provider unavailable* when it did not return page text. We retain the returned URL and stated crawl age where available. We did not independently obtain HTTP status codes or live render checks for these 43 URLs. A cached page is evidence of discoverability through that provider, not evidence the original server is currently available. We did not inspect version-by-version substantive content or compare cryptographic hashes of third-party pages. Search queries for failed rows are a separate discovery check and do not overwrite the original outcome.

**Structural analysis:** take all `source_ids` of each of the 49 profiles; count unique source IDs and exact URL hostnames. Exact hostname is a simple reproducible grouping, not a corporate owner, domain registrant, infrastructure provider or proof of source independence. Different hostnames may share operators. We simulate removal from the registry of every source at a single hostname by counting projects whose full list of hostnames equals that one host. This calculation is a counterfactual about registered links, not a prediction of project failure.

### 3. Results: initial retrievability

| Measure | Count |
|---|---:|
| Project profiles | 49 |
| Distinct designated source IDs | 45 |
| Excluded media catalogue URLs | 2 |
| Eligible exact URLs | 43 |
| Distinct eligible exact hostnames | 26 |
| Page text retrieved | 38 (88.4%) |
| Provider unavailable | 5 (11.6%) |
| Retrieved: crawl labelled today | 17 |
| Retrieved: crawl labelled yesterday | 21 |
| Different returned URL among retrieved rows | 0 |

The crawler's relative age labels are recorded as returned, not converted into asserted capture timestamps. The absence of a different returned URL does not establish that no redirects happened; the provider may normalize links. Of 27 primary source records, 24 returned text and three did not. Of 16 secondary records, 14 returned text and two did not. These groups are small and differently hosted, and the difference is descriptive, not a test of primary-source reliability.

| Initially unavailable reference | Supplementary discovery result |
|---|---|
| [3Jane Rose](https://protohiro.com/3janerose/) | No exact URL returned by targeted search |
| [Lil Miquela: Library of Congress record](https://www.loc.gov/item/lcwaN0028061/) | Exact URL indexed, crawl labelled last month |
| [Saindra](https://saindra.gallery/en/) | No exact URL returned by targeted search |
| [Solenne](https://solenne.gallery/) | No exact URL returned by targeted search |
| [MVC](https://slopcore.info/artists/mvc-music-video-channel/) | Other Slopcore pages surfaced, not the target |

The Library of Congress example illustrates why a single retrieval failure is ambiguous. A supplementary search returned the exact catalogue entry for an archive of Lil Miquela's web presence, even though the direct open attempt failed. The index offers a recovery lead, not a live-server verification. Its [rights and access policy](https://www.loc.gov/collections/library-of-congress-websites-web-archive/about-this-collection/rights-and-access/) explains that some archived material has access and copyright constraints; a descriptive record and accessible archived content are different. The other four exact URLs did not surface through targeted queries; this also does not establish deletion. **No confirmed disappearance events were measured by this round.**

### 4. Results: structural dependence of existing source coverage

All 49 profiles together link to 66 distinct source IDs across 32 exact hostnames. These are the sources assigned directly to profiles, not every record in the overall 127-source registry.

| Distinct linked source records per profile | Profile count |
|---|---:|
| One | 29 |
| Two | 16 |
| Three | 4 |

| Distinct linked hostnames per profile | Profile count |
|---|---:|
| One | 38 (77.6%) |
| Two | 10 (20.4%) |
| Three | 1 (2.0%) |

Thus nine of the 20 profiles with multiple source records still have all those records at one hostname. Additional records can improve context without adding host redundancy. Conversely, multiple hosts do not guarantee independent authorship, legal rights or content backups.

Within the 43-link retrieval cohort, 14 URLs are on Slopcore.info (32.6%); 13 returned text, one did not. The profile-level structural analysis identifies 17 profiles with at least one source at that host; ten have *all* linked sources there. Hypothetically, if every source at Slopcore.info became inaccessible and there were no other registered host sources, those ten profiles would lose all their linked public evidence in this graph. We stress-test the evidence graph, not the real-world identities: none of those sources was deliberately disrupted. The next table reports other illustrative exposures, including media catalogue links excluded from the retrieval cohort.

| Hostname | Profiles referencing host | Profiles solely referencing host |
|---|---:|---:|
| slopcore.info | 17 | 10 |
| www.youtube.com | 6 | 5 |
| github.com | 5 | 3 |
| claudia.locker | 4 | 2 |
| myblin9.com | 2 | 2 |

The analysis deliberately uses exact hostnames. It cannot establish that these are equivalent risk units or predict the probability of a host disappearing. A GitHub repository and a studio site have different governance, retention, recovery and licensing conditions. One host may provide robust archival mechanisms while another does not. We do not rank their reliability.

### 5. Discussion: four distinct forms of fragility

1. **Access fragility:** a reference may temporarily fail for one client, region, account, permission or retrieval provider.
2. **Address fragility:** a URL may redirect, be moved, disappear or acquire a different owner. A stable identifier and documented migration can make a change traceable.
3. **Content fragility:** a site may remain accessible while its text, works, credits or permissions change. Comparing dated representations requires reliable snapshots and appropriate rights.
4. **Evidence concentration:** a project's public references may all depend on the same operator, host or index. Multiple URLs on one host do not automatically provide redundancy.

These forms are not mutually exclusive and should be recorded on separate axes. When an identity is reconstructed from a versioned character kit without conversation memory, loss of a reference could affect reproducibility but does not tell us whether any running system persists. Our [R06 study](../../r06-digital-memory/v1.0/en.md) discusses this distinction between reference material, internal state and functional memory. Digital preservation should respect creator rights, consent and privacy. A public URL is not permission to copy a person's history, voice, imagery or works.

An actionable evidence-preservation strategy is to use independent authoritative references when available, record the exact edition and observation date, retain correction history, export materials that one is authorized to preserve, and prefer versioned open metadata to a changing landing page. Legal or ethical withdrawal must be respected; not every deletion should be reversed or archived.

### 6. Longitudinal protocol and limitations

The [follow-up protocol](PROTOCOL.md) fixes the 43 eligible URLs at T0 and proposes repeated observations after approximately 30, 60 and 90 days. At each wave use the same direct text-retrieval provider and status labels, recording the response age and address, with separate authorized live checks where feasible. Preserve new addresses as candidate migrations without replacing original evidence. Report transition counts and the number of comparable observations; unassessed rows stay explicit. Where access disappears, an independent confirmation or reliable authoritative notice is needed before classifying confirmed disappearance. Content drift requires comparing defined reference claims against legitimately available dated snapshots, not just observing a changed page title.

One round cannot estimate a disappearance rate, persistence duration, or effect of any preservation strategy. The designated links favor documented profiles, concentration depends on registry coverage, and the provider delivers cached snapshots from different times. URL recovery through search is selective and fallible. Our exact-host metric underestimates common ownership and says nothing about backups outside the registry. The original process, supplementary search and known failures are retained so later results can be interpreted without rewriting the baseline.

**Conclusion:** In this corpus, concentration is already measurable: 38 of 49 profiles have their linked references concentrated at one exact hostname. Retrieval failure is a signal to investigate rather than proof of disappearance. By freezing the cohort and distinguishing original links, alternate evidence and verification status, the next observations can begin to quantify the fragility of the documented public record.

### Data and citation

Jakob & Dharma (2026). *Digital Identity Fragility: A baseline audit of public source accessibility and host dependence*. Lurævim, R04 v1.0, baseline observational study, 27 December 2026. Original text and curated metadata CC BY 4.0, original script MIT in the Observatory licence scope. Third-party rights remain with their holders. The baseline is the fixed T0 observation, not an already completed longitudinal study.
