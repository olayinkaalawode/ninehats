# Audience Overlap Check — Monday 27 July 2026

**Data:** `sample-data/meta/audience_overlap.csv` (measured overlap export, 4 pairs), cross-referenced against `sample-data/meta/ad_creative_daily.csv` (ad-set-level spend/reach/frequency, 90 days through 26 Jul) and `sample-data/meta/campaign_daily.csv`. Brand: PulseKit (UK home-fitness-kit ecommerce, GBP). Account has 4 Meta ad sets across 3 campaigns: Prospecting - Broad (`Broad UK 25-54`), Prospecting - LAL (`LAL 1% Purchasers` + `LAL 5% Purchasers`), Retargeting (`Visitors 30d + ATC`).

## Verdict

Worst overlap: **`LAL 1% Purchasers` nested inside `LAL 5% Purchasers` at 61%, with no exclusion between them** — this is the only pair over the 30% flag threshold. Canonical estimate of duplicated-auction spend: **£544/month** (61% × £891.95 30-day spend of the smaller ad set, `LAL 5% Purchasers`). Two cross-checks come in lower but same order of magnitude — £259–£359/month — so treat **£260–£550/month** as the working range, not a single number. Three more pairs are missing exclusions below the 30% overlap threshold (18–24% Broad-vs-LAL, 6–9% prospecting-vs-retargeting) — the exclusion problem there is real even though the overlap % doesn't clear the auction-competition flag. Separately, the account has a **fragmentation problem**: 3 prospecting ad sets, all under 50 conversions/week (17, 15, 7), which is the same structural root cause as the nested-LAL overlap.

## Overlap matrix

| Pair | Overlap % | Source | Symptom / note |
|---|---:|:--:|---|
| `LAL 1% Purchasers` × `LAL 5% Purchasers` | **61%** | Measured | 1% nested inside 5%, no exclusion. **Flagged — over 30% threshold.** CPA gap between them is the delivery tell (see below). |
| `Broad UK 25-54` × `LAL 5% Purchasers` | 24% | Measured | No mutual exclusions. Under 30% threshold — not an auction-competition flag on its own, but still worth an exclusion once the LAL side is consolidated (see Restructure, step 3). |
| `Broad UK 25-54` × `LAL 1% Purchasers` | 18% | Measured | No mutual exclusions. Same as above — sub-threshold, exclusion-only concern. |
| `LAL 5% Purchasers` × `Visitors 30d + ATC` | 9% | Measured | No purchaser exclusion. Low overlap %, but this is a **missing-exclusion** issue regardless of size — prospecting dollars are landing on warm/near-purchase users. |
| `Broad UK 25-54` × `Visitors 30d + ATC` | 6% | Measured | Prospecting does not exclude purchasers/warm visitors. Same missing-exclusion issue as above, on the account's biggest prospecting ad set (£2,492/30d spend), so the absolute waste is larger even though the % is smallest in the matrix. |

**Delivery symptoms cross-checked against `ad_creative_daily.csv` (30-day window through 26 Jul):**

| Ad set | 30d spend | 30d CPM | 30d CPA | 7d reach trend |
|---|---:|---:|---:|---|
| `Broad UK 25-54` | £2,491.91 | £6.73 | £20.77 | declining wk25→wk29 (59.4k→42.4k) before a separate budget-cap event on ~24 Jul (already flagged by `account-auditor` — not attributed to overlap here) |
| `LAL 1% Purchasers` | £1,204.28 | £8.06 | **£17.20** | flat (~21–23k/wk) |
| `LAL 5% Purchasers` | £891.95 | £7.20 | **£28.77** | flat (~16–18k/wk) |
| `Visitors 30d + ATC` | £759.08 | £10.92 | £7.30 | flat (~3.8k/wk) |

The nested-LAL pair shows the classic self-competition signature: reach and frequency for both ad sets are flat week-over-week (no sibling growing while the other stalls — so this is *not* a reach-cliff case), but **`LAL 1% Purchasers` converts at £17.20 while its own superset `LAL 5% Purchasers` converts at £28.77 (+67%)**. That gap is consistent with the 1% skimming the best-converting users out of the 5% pool it's nested inside, leaving the 5%-only remainder to carry a worse blended CPA — this is a cross-check on the headline figure, not the headline itself (method below). CPMs for both LAL ad sets also run 7–20% above the non-overlapping `Broad UK 25-54` baseline (£6.73), which is the second cross-check.

Combined-frequency note: per-ad-set 7-day frequency is `LAL 1%` 1.64 and `LAL 5%` 1.60. True deduplicated frequency for a user reached by both isn't computable from this export (no user-level join) — bounded estimate is **at least 1.64 (the max) and at most 3.24 (the sum), weighted toward the low end by the 61% overlap (~2.6)**. Label this an estimate, not a measurement.

**Headline method (canonical):** duplicated-auction spend = overlap% × monthly spend of the smaller ad set in each flagged (>30%) pair, summed. Only one pair clears 30%: 61% × £891.95 = **£544/month**.

**Cross-checks (informational, not summed into the headline):**
- CPA-gap method: (CPA₅% − CPA₁%) × conversions in the 5% ad set = (£28.77 − £17.20) × 31 = **£359/month**.
- Isolated-CPM-inflation method: (CPM of each LAL ad set − CPM of non-overlapping `Broad UK 25-54`) × its impressions = £199 (1%) + £58 (5%) = **£257/month**.
- These three methods span **£257–£544**, a ~2x range — smaller than the 5–10x spread the method sometimes produces, but still worth carrying as a range rather than a point estimate.

## Restructure recommendation

**Target structure:** 1 broad prospecting ad set, 1 tested LAL ad set (not two nested ones), 1 consolidated retargeting ad set. This account is already close to that shape — the fix is consolidating the LAL pair and adding the missing exclusions, not a full rebuild.

Sequenced so learning resets don't hit all spend at once:

**Step 1 (this week — low risk, no reach/learning disruption to the LAL structure itself):** Add purchaser/warm-visitor exclusions to both prospecting ad sets and the retargeting ad set. This is an isolated edit per ad set and addresses the sub-30% missing-exclusion pairs immediately.

**Step 2 (next week, once Step 1 has settled):** Consolidate the nested LAL pair. `LAL 1% Purchasers` is the better performer (£17.20 CPA vs £28.77) at meaningful but thin volume (15 conv/week) — pause `LAL 5% Purchasers`, fold its £892/month budget into `LAL 1% Purchasers`, and monitor CPA as it scales (watch for CPA drift past ~£25 target CPA as the audience widens with more spend). This is the single highest-impact change (removes the £257–£544/month overlap) and the biggest learning-phase disruption, so it runs alone, not bundled with Step 1 or Step 3.

**Step 3 (2+ weeks after Step 2 stabilises):** Only if the sub-30% Broad↔LAL overlap (18–24%) still looks wasteful once the LAL side is a single ad set, add a light mutual exclusion (exclude the consolidated LAL audience from `Broad UK 25-54`) so Broad stays genuinely exploratory rather than re-finding the same LAL pool. Lower priority — do this last since it touches the account's largest spend line (£2,492/30d).

**Exclusion map (explicit, post-restructure):**

| Ad set | Must exclude |
|---|---|
| `Broad UK 25-54` (Prospecting - Broad) | Purchasers (all-time customer list); `Visitors 30d + ATC` custom audience; consolidated LAL audience (Step 3, deferred) |
| `LAL 1% Purchasers` (retained, Prospecting - LAL) | Purchasers (all-time customer list, refresh the LAL source itself off this list too); `Visitors 30d + ATC` custom audience |
| `LAL 5% Purchasers` | Paused in Step 2 — no longer needed once folded into `LAL 1% Purchasers` |
| `Visitors 30d + ATC` (Retargeting) | Purchasers (post-purchase exclusion, so converters stop being retargeted) |

## New audience ideas

Ranked by expected signal quality and account fit. Total account conversion volume is ~64/week (17 Broad + 15 LAL 1% + 7 LAL 5% + 25 Retargeting, 7d), which clears the ≥50/week bar for broad + creative-as-targeting testing.

1. **Refresh the LAL source itself — Purchasers-only 1–2% LAL, single ad set (replaces the nested pair).** Signal quality: purchasers > leads/engagers, so this stays the top-ranked source. Size band: ~600k–1.2M UK. Rationale: the current £17.20 CPA on `LAL 1% Purchasers` shows the purchaser-sourced LAL works; the fix here is structural (one ad set, not two nested percentages), not a new source.
   *Exclusions on day one:* Purchasers, `Visitors 30d + ATC`.

2. **Broad + creative-as-targeting (Advantage+-style, no interest layer), UK 25-54, fed with the account's proven creative** (`UGC-Video-Sarah` and `Testimonial-Static` are the account's best-performing formats per the fatigue-check). Size band: full UK 25-54 population (~15–20M, unconstrained). Rationale: with 3 prospecting ad sets already under 50 conv/week each — the fragmentation check's exact trigger condition (3+ prospecting ad sets, most under 50/week) — broad delivery is more likely to add incremental reach than a fourth narrow interest ad set would.
   *Exclusions on day one:* Purchasers, `Visitors 30d + ATC`, and (once live for 1–2 weeks) the consolidated LAL ad set once it has enough delivery to compare against.

3. **Adjacent equipment-interest cluster: "Home gym", "Resistance band", "Kettlebell training", "Dumbbell".** Size band: ~800k–1.5M UK 25-54. Rationale: these are equipment-adjacent to what PulseKit sells and untested in the current structure (which only runs Broad/LAL/Retargeting, no interest stack) — a genuinely new signal rather than a re-slice of the existing purchaser pool.
   *Exclusions on day one:* Purchasers, `Visitors 30d + ATC`, existing LAL ad set (to avoid recreating the same nested-overlap problem this report just flagged).

4. **Home-workout brand-affinity cluster: "Joe Wicks / The Body Coach", "Peloton", "HIIT workout", "Gymshark".** Size band: ~1–2M UK. Rationale: brand/behaviour affinity to home-workout content is a plausible adjacent pool for a home-fitness-kit ecommerce brand, and the account's top creative is UGC/testimonial-style video, which tends to perform well with this kind of community-affinity audience. Treat as more speculative than #3 — test at lower budget first.
   *Exclusions on day one:* Purchasers, `Visitors 30d + ATC`, existing LAL ad set.

Sources checked for adjacent-audience framing (general Meta interest-targeting practice, not PulseKit-specific — PulseKit is a demo brand with no real-world footprint to search):
- [Audiences - Understanding them to get more from your Meta Ads](https://www.herdmarketing.co.uk/audiences-understanding-them-and-using-them-to-get-more-sales-from-your-meta-ads/)
- [How to Build Interest-Based Audiences for Meta Ads](https://www.adamigo.ai/blog/how-to-build-interest-based-audiences-for-meta-ads)
- [Meta Ads for UK Ecommerce Brands: Complete 2026 Guide](https://mhigrowthengine.com/blog/meta-ads-for-uk-ecommerce/)

---
*Generated by `audience-overlap-checker` from `sample-data/meta/audience_overlap.csv` + `ad_creative_daily.csv` + `campaign_daily.csv`. Meta retired its native Audience Overlap tool; the overlap % in the matrix above comes from a provided export and is labeled "Measured" throughout — all delivery-symptom, frequency-bound, and fragmentation figures are derived/inferred from ad-set-level exports and are labeled as such. No Google Ads keyword-overlap data was available in `sample-data/` for this account, so check 5 (Google side) is not applicable this run.*
