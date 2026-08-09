# Budget Pacing Review — Monday 27 July 2026

**Data:** `sample-data/budgets.csv` vs `sample-data/google/campaign_daily.csv` + `sample-data/meta/campaign_daily.csv`. Brand: PulseKit (UK home-fitness-kit ecommerce, GBP, target CPA £25).

**Period:** July 2026 (1–31 Jul, 31 days). **Elapsed basis:** full days of data available = 26 days (1–26 Jul), not the 27 Jul run date — exports lag a day. % month elapsed = 26 ÷ 31 = **83.9%**.

## Verdict

Projected month-end spend is **£12,128 vs a £13,000 total budget (93.3%)** — the account nets out slightly under, but that headline hides two real problems pulling in opposite directions: **Search - Generic is on track to blow through its £2,800 cap around 28 Jul** (already 93.7% consumed with 83.9% of the month gone, momentum projects 111.7%), while **Meta Prospecting - Broad has been sitting ~70% below its normal daily spend since 24 Jul** (the account-auditor's flagged delivery cliff), dragging the account-level number down and masking the Generic overspend. **Today's action: cut Search - Generic bids/tCPA ~20% now** (mirrors the account-auditor's directive) — it is both pacing hot and running the worst CPA in the account, the single worst combination a budget can be in.

## Pacing table

Linear = (MTD spend ÷ 26 elapsed days) × 31. Momentum = last-7-day daily average × 5 remaining days + MTD spend, except where noted. Required £/day = (budget − MTD spend) ÷ 5 remaining days.

| Campaign | Platform | Budget | MTD Spend | % Consumed | % Elapsed | Pacing Index | Linear Proj. | Momentum Proj. | Required £/day | Flag |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:--:|
| Search - Brand | Google | £1,200 | £991 | 82.6% | 83.9% | 0.98 | £1,181 | £1,180 | £41.82 | ⚪ budget-limited winner |
| Search - Generic | Google | £2,800 | £2,624 | 93.7% | 83.9% | **1.12** | £3,129 | £3,128 | £35.19 | 🔴 Overspend risk |
| Performance Max | Google | £2,200 | £1,710 | 77.7% | 83.9% | 0.93 | £2,039 | £2,044 | £97.97 | 🟡 Underspend risk |
| Search - Competitors | Google | £600 | £447 | 74.5% | 83.9% | 0.89 | £533 | £533 | £30.66 | 🟡 Underspend (zero-conv, deferred) |
| Prospecting - Broad | Meta | £3,100 | £2,144 | 69.2% | 83.9% | 0.82 | £2,556 | £2,280* | £191.18 | 🟡 Underspend — see 🔴 audit cliff |
| Prospecting - LAL | Meta | £2,300 | £1,827 | 79.4% | 83.9% | 0.95 | £2,178 | £2,177 | £94.58 | 🟡 Underspend (marginal, 94.6%) |
| Retargeting | Meta | £800 | £662 | 82.8% | 83.9% | 0.99 | £790 | £787 | £27.54 | — on pace |
| **Total** | | **£13,000** | **£10,405** | **80.0%** | **83.9%** | **0.95** | **£12,406** | **£12,128*** | **£518.94** | |

*Prospecting - Broad momentum uses an adjusted figure — see below, not the raw 7-day average.

**Step-change note (Prospecting - Broad):** daily spend held ~£90/day from 17–23 Jul, then dropped to ~£27/day for 24–26 Jul (−70%, persisting 3 days) — a level shift *inside* the last-7-day window, so the blended 7-day average (£63.42/day) is stale. Momentum uses the post-change run rate instead: £2,144 MTD + (£27.11/day × 5 remaining days) = **£2,280**, i.e. only 73.5% of its £3,100 budget, not the 82.6% the pacing index alone implies. The two projections disagree by −10.8% (linear £2,556 vs adjusted momentum £2,280); trusting momentum here per the divergence rule.

## Flags & actions

### 🔴 Search - Generic — Overspend risk (pacing index 1.12, momentum 111.7% of budget)
93.7% of a £2,800 budget already spent with only 83.9% of the month gone. At the last-7-day run rate (£100.73/day), the remaining £176 headroom is consumed in **1.7 days — it busts its £2,800 monthly budget around 28 Jul** (£2,624 MTD + £100.73 × 2 = £2,825 by 28 Jul close). This is also the account-auditor's 🔴 flag (30d CPA £55.86 vs £25 target, driven by CPC inflation) — hot pacing on the account's worst-CPA campaign, the first source of funds by the reallocation rules.
**Action (today, 27 Jul):** cut tCPA/bids ~20% as the account-auditor recommended. That pulls the run rate from £100.73/day toward the £35.19/day required-to-land-on-budget pace — comfortably enough to avoid a hard overspend even accounting for a lag before bid changes bite.

### 🟡 Performance Max — Underspend risk (momentum 92.9% of budget)
Pacing index 0.93 is inside the normal band, but the momentum projection (£2,044) is below the 95% threshold. No daily-cap pattern in the data (spend ranges £52–£77/day, no flat ceiling), so this looks like softer auction volume, not a budget constraint — consistent with the account-auditor's 🟡 slow-CPA-drift watch (3d CPA £36.73 vs 30d £32.89, below their £41 action line).
**Action:** no budget move — watch alongside the auditor's CPA drift; if 3d CPA crosses £41, this becomes a bid problem before it's a budget problem.

### 🟡 Search - Competitors — Underspend risk, zero conversions (deferred)
Pacing index 0.89, momentum £533 (88.9% of £600). Per the account-auditor: 30 days, £447 spent, zero conversions. This is pause-or-decide territory, **not** a pace-chasing target — under the reallocation rules a zero-conversion line never gets more budget just because it's pacing cold.
**Action:** no reallocation. Awaiting the auditor's pause/keep decision (proposed hard £15/day cap if kept).

### 🟡 Prospecting - Broad (Meta) — Underspend, budget-limited action blocked by 🔴 audit flag
Pacing index 0.82 and adjusted momentum 73.5% both clear the underspend threshold, but the cause is the account-auditor's 🔴 delivery-cliff flag (spend cut ~70% around 24 Jul, likely an unintended budget/cap edit). CPA is unaffected (£20.33 on the account-auditor's 3d window), so this is a delivery problem, not a performance one.
**Action:** **no budget increase recommended here** — the reallocation guardrail explicitly blocks funding a campaign the auditor currently flags 🔴. If the cut is confirmed unintended and reversed, step it back **≤20%/day** to avoid tripping a Meta learning-phase reset on a budget change >20%/day in one day.

### 🟡 Prospecting - LAL (Meta) — Underspend risk, marginal
Pacing index 0.95 (fine), but momentum lands at £2,177 = 94.6% of £2,300 — just under the 95% line. This is a £17 gap on a £2,300 budget, essentially noise; flagging for completeness, not urgency.
**Action:** none this week; recheck next Friday.

## Reallocation

**Move ≈£30/day (≈£150 over the remaining 5 days of July) from Search - Generic to Search - Brand**, both Google Ads lines (respects the platform-level split in the budget plan):

- **Source — Search - Generic** (pacing 1.12, CPA £55.86, 🔴 flagged): the ~20% bid/tCPA cut above should bring its run rate down from £100.73/day to roughly the £35.19/day required-to-land-on-budget pace, freeing capacity without needing a manual daily-cap change.
- **Destination — Search - Brand** (pacing 0.98 but effectively daily-cap-limited): daily spend has sat at £33–£40/day essentially every day this month against a budget-implied cap of £38.71/day (£1,200 ÷ 31) — the account-auditor independently inferred a ~£40 cap here. CPA is £6.57 (best in the account, well under the £25 target) with a **9.8x ROAS** in July (£9,711 conversion value on £991 spend) — this is the auditor's stated first candidate for freed budget.
- **Proposed change:** raise the Search - Brand monthly budget line from **£1,200 → £1,350** (+£150), lifting its effective daily cap by ~£30/day for the remaining 5 days of the month, so the campaign can capture demand it's currently being capped out of.
- **Not touched:** Prospecting - Broad is excluded from receiving funds per the 🔴-audit-flag guardrail above, even though its pacing index (0.82) is the coldest in the account. Search - Competitors is excluded per the zero-conversion guardrail.

This reallocation is **unchecked beyond the account-auditor's 27 Jul findings** referenced above (`examples/audit-2026-07-27.md`) — re-verify against a fresher audit if more than a few days have passed.

## Next week's watch

With only 5 days left in July, "next week" spans month-end plus the first days of a fresh August budget cycle:

- **Search - Generic** — if the bid cut isn't made today, this flips from "overspend risk" to a **hard overspend** by ~28 Jul; recheck spend on 29 Jul regardless.
- **Prospecting - LAL** — sitting right at the 94.6%/95% momentum line; one soft day either way moves it in or out of flag. Recheck at next Friday's review before treating it as a trend.
- **Prospecting - Broad** — if the delivery cliff is still unresolved by 1 Aug, the campaign carries essentially no spend history into the new budget month; its August pacing index will be meaningless for the first several days until a normal run rate re-establishes. Get the change-history check (audit's recommended action) closed out before then.
- **Performance Max** — CPA drift (3d £36.73 vs 30d £32.89) is the audit's watch item; if it crosses £41 the campaign will likely also need a bid pull-back, which would show up here as a budget-pacing effect the following week.

---
*Generated by `budget-monitor` from `sample-data/`. Pacing basis: 26 of 31 days elapsed (83.9%) as of 26 Jul 2026 data; run date 27 Jul. All figures GBP, rounded to the nearest £1 on projections per the account's currency.*
