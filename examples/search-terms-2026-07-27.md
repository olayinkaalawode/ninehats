# Search Terms Review — PulseKit (Google Ads)

**Run date:** 2026-07-27 (data through 2026-07-26)
**Windows:** 30d = 27 Jun–26 Jul | 15d = 12 Jul–26 Jul | 7d = 20 Jul–26 Jul | 3d = 24 Jul–26 Jul
**Target CPA:** £25 (1.5× threshold = £37.50)
**Source:** `sample-data/google/search_terms.csv` (994 rows, 27 unique terms, 4 campaigns: Search - Generic, Search - Brand, Search - Competitors, Performance Max)

**Business context used:** PulseKit sells home fitness kits (dumbbells, resistance bands, kettlebell bundles) DTC in the UK. NOT offered: personal-training courses/certification, equipment repair, second-hand equipment, gym memberships, protein/supplements, gym flooring, or job/career information — this list was inferred from what the account itself pays for and confirmed against the brand's known product line; no matched-keyword/match-type column is present in the export, so keyword-promotion "not already exact" calls are flagged as unverified rather than asserted.

---

## 1. Waste summary

| Window | Spend on ❌ irrelevant terms | Total spend (incl. PMax) | % of total | Search-only spend (excl. PMax) | % of search spend |
|---|---:|---:|---:|---:|---:|
| 30 days | **£522.26** | £2,181.60 | 23.9% | £2,051.94 | **25.5%** |
| Last 7 days | **£150.83** | £652.34 | 23.1% | £637.39 | 23.7% |
| Last 3 days | **£95.35** | £318.11 | **30.0%** | £316.18 | 30.2% |

**The leak is growing.** Waste sits at ~24–26% of spend over 30 days but rose to **30% in the last 3 days**, driven by three brand-new bad terms that all first appeared on 24 Jul (see §4). Roughly £1 in every £4 of search spend is going to queries PulseKit cannot monetise. All 11 irrelevant terms sit in a single place — **Search - Generic / Ad group 1** — none leaked into Brand, Competitors or PMax.

Stripping the waste out of Search - Generic would take its effective CPA from £37.99 (blended, 34 conv/£1,291.64) to **~£22.63** (£769.38 relevant spend ÷ 34 conv) — under the £25 target.

### ❌ Irrelevant terms (30d, all zero conversions)

| Search term | Theme | 30d cost | 7d cost | 3d cost | First seen |
|---|---|---:|---:|---:|---|
| diy dumbbells from concrete | DIY | £82.37 | £20.50 | £2.25 | 4 May |
| personal trainer course online | courses/certification | £68.81 | £19.91 | £10.68 | 8 May |
| gym instructor jobs london | jobs | £59.47 | £11.25 | £9.35 | 28 Apr |
| how to cancel gym membership | gym memberships | £58.74 | £8.40 | £0.00 | 28 Apr |
| fitness instructor salary uk | jobs | £55.89 | £6.97 | £3.49 | 28 Apr |
| gym equipment repair near me | repair | £55.52 | £5.74 | £0.00 | 29 Apr |
| free workout plan pdf | free-seeking | £49.52 | £17.40 | £10.10 | 29 Apr |
| second hand gym equipment | second-hand | £37.15 | £5.87 | £4.69 | 28 Apr |
| protein powder deals | supplements — **NEW** | £19.55 | £19.55 | £19.55 | **24 Jul** |
| fitness first careers | jobs — **NEW term** | £18.94 | £18.94 | £18.94 | **24 Jul** |
| gym flooring for garage cheap | gym flooring — **NEW** | £16.30 | £16.30 | £16.30 | **24 Jul** |
| **Total** | | **£522.26** | **£150.83** | **£95.35** | |

---

## 2. Negative keyword list (ready to upload)

**Proposed shared negative list: `PulseKit - Irrelevant Themes`** — applied to Search - Generic (where all current waste lives), and precautionarily to Search - Brand and Search - Competitors so the same themes can't leak in there via broad-match expansion. Shared lists don't attach to Performance Max — no irrelevant terms surfaced there, so no PMax action is needed right now.

| Negative | Match type | Level | Covers |
|---|---|---|---|
| "jobs" | Phrase | Shared list | gym instructor jobs london |
| "careers" | Phrase | Shared list | fitness first careers |
| "salary" | Phrase | Shared list | fitness instructor salary uk |
| "diy" | Phrase | Shared list | diy dumbbells from concrete |
| "course" | Phrase | Shared list | personal trainer course online |
| "repair" | Phrase | Shared list | gym equipment repair near me |
| "second hand" | Phrase | Shared list | second hand gym equipment |
| "membership" | Phrase | Shared list | how to cancel gym membership |
| "flooring" | Phrase | Shared list | gym flooring for garage cheap |
| "protein" | Phrase | Shared list | protein powder deals |
| "free workout plan" | Phrase | Shared list | free workout plan pdf |
| [free workout plan pdf] | Exact | Campaign: Search - Generic | belt-and-braces backup on the highest-spend free-seeking query |

**Deliberate exclusion — do not negative the bare word "free":** none of the 8 relevant-converting or 4 relevant-expensive terms in this export contain "free", so there's no observed collision today. But PulseKit sells dumbbells/kettlebells, which the fitness category commonly searches as **"free weights"** — a bare "free" phrase negative would risk blocking that intent if it ever appears. "free workout plan" is narrow enough to catch the actual leak without that risk. All other negatives above are single-theme words the business categorically does not serve (courses, repair, memberships, careers, flooring, supplements), so single-word phrase match is safe against the current term list.

Ready-to-upload CSV: [`negative-keywords-2026-07-27.csv`](./negative-keywords-2026-07-27.csv) (same folder — columns: negative, match_type, level, list).

---

## 3. Keyword promotion candidates (bucket 1: ≥3 conv/30d, CPA within 110% of campaign average)

Campaign average CPAs (30d): Search - Generic £37.99 · Search - Brand £15.60 · Performance Max £12.97.

| Search term | Campaign | 30d conv | 30d CPA | % of campaign avg | Recommendation |
|---|---|---:|---:|---:|---|
| home gym kit uk | Search - Generic | 14 | £13.43 | 35% | Promote to exact match |
| resistance bands set with handles | Search - Generic | 9 | £14.51 | 38% | Promote to exact match |
| adjustable dumbbells set | Search - Generic | 7 | £18.98 | 50% | Promote to exact match |
| compact home workout equipment | Search - Generic | 4 | £19.84 | 52% | Promote to exact match |
| best home fitness kit | Performance Max | 10 | £12.97 | 100% | PMax carries no keywords — **add as an exact keyword in Search - Generic** to buy this intent deliberately at a proven £12.97 CPA |
| pulsekit reviews | Search - Brand | 9 | £15.18 | 97% | Promote to exact (verify not already covered) |
| pulsekit | Search - Brand | 9 | £15.68 | 101% | Qualifies on CPA, but this bare brand term is almost certainly already an exact keyword — **verify before adding**, don't duplicate |
| pulsekit discount code | Search - Brand | 3 | £16.63 | 107% | Promote to exact (smallest conversion count of the batch — keep watching before committing budget) |

Caveat: the export has no matched-keyword/match-type column, so "not already an exact keyword" could not be verified for any of the above — check Google Ads before adding, especially for the two bare-brand terms.

---

## 4. Emerging patterns (7/3-day slices)

**Three irrelevant terms appeared for the first time on 24 Jul** (the last 3 days) and are already burning **£54.79 combined (~£18/day)**:

- `protein powder deals` — £19.55 — **new theme: supplements**, a category PulseKit doesn't sell
- `fitness first careers` — £18.94 — new variant of the existing jobs theme ("careers" wasn't previously blocked)
- `gym flooring for garage cheap` — £16.30 — **new theme: gym flooring**, also not a PulseKit product

All three arrived on the same day with no prior history, which reads as a match-type or broad-match expansion event pulling in adjacent-category intent rather than organic query drift. The negatives in §2 close all three immediately. This is the main reason 3-day waste share (30.0%) is running ahead of the 30-day share (25.5%).

Also worth watching: `technogym home` (competitor) spend is accelerating — £66.28 of its £141.90 30-day total landed in the last 7 days (47%); and the relevant-but-expensive terms below deserve a funnel look, not a negative.

### ⚠️ Relevant-expensive (on-intent, 30d spend > £37.50, 0 conversions — NOT negatives)

| Search term | 30d spend | 7d spend | Action |
|---|---:|---:|---|
| kettlebell and bands bundle | £71.45 | £32.79 | Core product query, converting at £0 for 30 days — check the bundle landing page and stock status |
| small space workout equipment | £61.64 | £28.90 | On-intent, no conversions — review ad/LP relevance and consider bidding down |
| home gym starter set | £61.55 | £4.30 | Same — spend has cooled in the last 7d, watch rather than act yet |
| apartment friendly gym equipment | £43.91 | £5.11 | Same |

£238.55 of on-intent 30-day spend with zero conversions. Fix the funnel (landing page, bid, or offer match) rather than blocking this traffic — the intent is right.

---

## 5. Competitor spend report (bucket 5 — conquesting appears deliberate; no auto-negatives)

Campaign: **Search - Competitors**. 30d: **£432.60 spend, 190 clicks, 2,666 impressions, 7.1% CTR, 0 conversions** — a healthy CTR for pure conquesting, but no purchases attributed to it in 30 days.

| Term | 30d cost | Clicks | CTR | Conv | 7d cost |
|---|---:|---:|---:|---:|---:|
| technogym home | £141.90 | 63 | 6.9% | 0 | £66.28 |
| decathlon dumbbells | £120.64 | 52 | 7.4% | 0 | £50.72 |
| mirafit home gym | £110.54 | 49 | 7.1% | 0 | £20.64 |
| gymshark equipment | £59.52 | 26 | 7.4% | 0 | £7.37 |

**Recommendation:** treat this as a deliberate strategy decision, not an error — but it's 21% of total search spend (excl. PMax) with zero conversions at an average CPC of ~£2.28, and £117 of the last 7 days went to `technogym home` + `decathlon dumbbells` alone. Either (a) cap this campaign's daily budget explicitly, (b) route it to a comparison-focused landing page to give it a real shot at converting, or (c) keep it as an accepted awareness/defensive line item with the CPA-less spend signed off explicitly rather than left as an unexamined default.

### ❓ Ambiguous
None. All 27 search terms in the export classified confidently against the stated PulseKit offer list — nothing needed a human tiebreak this cycle.

---
*Generated by `search-terms-reviewer` from `sample-data/google/search_terms.csv`. Windows: 30/15/7/3 days through 2026-07-26. Negative CSV: `negative-keywords-2026-07-27.csv`.*
