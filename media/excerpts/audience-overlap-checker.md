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
