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
