#!/usr/bin/env python3
"""Generate realistic 90-day sample data for the paid-media-agents demo.

Fictional brand: PulseKit — a UK DTC ecommerce brand selling home fitness kits.
Target CPA ~ GBP 25. Currency: GBP.

Planted anomalies (so every agent has something real to find):
  1. Google "Search - Generic" CPA spikes ~+60% in the last 7 days (CPC inflation).
  2. Meta "Prospecting - Broad" delivery drops ~70% in the last 3 days (budget cut).
  3. Meta ad "UGC-Video-Sarah" fatigues: frequency climbs past 3, CTR decays ~35%.
  4. Search terms contain irrelevant themes (jobs, free, diy, courses) plus
     competitor-brand terms, concentrated in the generic campaign.
  5. "Search - Brand" quietly budget-limited with CPA well under target.
  6. Budget plan set so Google generic paces hot (~1.2) and Meta paces cold (~0.8).
  7. Two Meta prospecting ad sets overlap heavily (nested lookalikes, no exclusions).

Run:  python3 scripts/generate_sample_data.py
Outputs into sample-data/ (overwrites).
"""

import csv
import math
import os
import random
from datetime import date, timedelta

random.seed(42)

END = date(2026, 7, 26)          # last full day of data (a Sunday)
DAYS = 90
START = END - timedelta(days=DAYS - 1)
OUT = os.path.join(os.path.dirname(__file__), "..", "sample-data")


def drange():
    for i in range(DAYS):
        yield START + timedelta(days=i)


def weekday_factor(d):
    # weekends slightly softer for search, slightly stronger for social
    return {5: 0.85, 6: 0.8}.get(d.weekday(), 1.0)


def noisy(x, pct=0.12):
    return x * random.uniform(1 - pct, 1 + pct)


# ---------------------------------------------------------------- Google ----
GOOGLE_CAMPAIGNS = {
    # name: (daily_budget, base_spend, base_cpc, base_cvr)
    "Search - Brand":        (40.0, 38.0, 0.55, 0.085),   # budget-limited winner
    "Search - Generic":      (120.0, 105.0, 1.60, 0.032),  # CPA spike in last 7d
    "Performance Max":       (80.0, 70.0, 0.90, 0.028),
    "Search - Competitors":  (25.0, 18.0, 2.10, 0.012),
}

def google_rows():
    rows = []
    for d in drange():
        days_from_end = (END - d).days
        for name, (budget, base_spend, base_cpc, base_cvr) in GOOGLE_CAMPAIGNS.items():
            spend = noisy(base_spend * weekday_factor(d), 0.10)
            cpc = noisy(base_cpc, 0.08)
            cvr = base_cvr

            if name == "Search - Generic" and days_from_end < 7:
                # anomaly 1: auction CPC inflation -> CPA spike
                cpc *= 1.45
                cvr *= 0.88
            if name == "Search - Brand":
                # anomaly 5: pinned at budget nearly every day
                spend = min(spend * 1.15, budget * random.uniform(0.97, 1.0))

            clicks = max(1, int(spend / cpc))
            imps = int(clicks / random.uniform(0.055, 0.075)) if "Brand" not in name \
                else int(clicks / random.uniform(0.16, 0.22))
            convs = round(clicks * noisy(cvr, 0.25))
            rows.append([d.isoformat(), "Google Ads", name, "Enabled",
                         imps, clicks, round(spend, 2), convs,
                         round(convs * random.uniform(55, 75), 2)])
    return rows


SEARCH_TERM_THEMES = {
    "relevant_conv": [
        ("home gym kit uk", "Search - Generic"), ("adjustable dumbbells set", "Search - Generic"),
        ("resistance bands set with handles", "Search - Generic"), ("compact home workout equipment", "Search - Generic"),
        ("pulsekit", "Search - Brand"), ("pulsekit discount code", "Search - Brand"),
        ("pulsekit reviews", "Search - Brand"), ("best home fitness kit", "Performance Max"),
    ],
    "relevant_unproven": [
        ("small space workout equipment", "Search - Generic"), ("home gym starter set", "Search - Generic"),
        ("kettlebell and bands bundle", "Search - Generic"), ("apartment friendly gym equipment", "Search - Generic"),
    ],
    "irrelevant": [
        ("gym instructor jobs london", "Search - Generic"), ("free workout plan pdf", "Search - Generic"),
        ("diy dumbbells from concrete", "Search - Generic"), ("personal trainer course online", "Search - Generic"),
        ("gym equipment repair near me", "Search - Generic"), ("second hand gym equipment", "Search - Generic"),
        ("how to cancel gym membership", "Search - Generic"), ("fitness instructor salary uk", "Search - Generic"),
    ],
    "competitor": [
        ("gymshark equipment", "Search - Competitors"), ("mirafit home gym", "Search - Competitors"),
        ("decathlon dumbbells", "Search - Competitors"), ("technogym home", "Search - Competitors"),
    ],
}

def search_term_rows():
    rows = []
    for d in drange():
        days_from_end = (END - d).days
        for theme, terms in SEARCH_TERM_THEMES.items():
            for term, campaign in terms:
                if random.random() < 0.55:
                    continue  # not every term fires daily
                clicks = random.randint(1, 6 if theme != "relevant_conv" else 14)
                cpc = {"relevant_conv": 1.2, "relevant_unproven": 1.4,
                       "irrelevant": 1.1, "competitor": 2.3}[theme]
                # anomaly 4: a NEW bad theme emerges only in the last 3 days
                spend = round(clicks * noisy(cpc, 0.2), 2)
                convs = 0
                if theme == "relevant_conv":
                    convs = round(clicks * random.uniform(0.05, 0.11))
                imps = clicks * random.randint(9, 20)
                rows.append([d.isoformat(), campaign, "Ad group 1", term,
                             imps, clicks, spend, convs])
        if days_from_end < 3:
            for term in ["gym flooring for garage cheap", "protein powder deals",
                         "fitness first careers"]:
                clicks = random.randint(3, 9)
                rows.append([d.isoformat(), "Search - Generic", "Ad group 1", term,
                             clicks * random.randint(9, 16), clicks,
                             round(clicks * noisy(1.15, 0.15), 2), 0])
    return rows


# ------------------------------------------------------------------ Meta ----
META_ADSETS = {
    # campaign, adset, ad: (base_spend, base_cpm, base_ctr, base_cvr)
    ("Prospecting - Broad", "Broad UK 25-54", "UGC-Video-Sarah"): (55.0, 6.5, 0.021, 0.020),
    ("Prospecting - Broad", "Broad UK 25-54", "Static-Bundle-Offer"): (35.0, 6.2, 0.016, 0.022),
    ("Prospecting - LAL", "LAL 1% Purchasers", "UGC-Video-Marcus"): (40.0, 8.0, 0.018, 0.026),
    ("Prospecting - LAL", "LAL 5% Purchasers", "Carousel-Product-Set"): (30.0, 7.2, 0.014, 0.018),
    ("Retargeting", "Visitors 30d + ATC", "Testimonial-Static"): (25.0, 11.0, 0.028, 0.055),
}

def meta_rows():
    camp_rows, ad_rows = [], []
    daily_by_camp = {}
    for d in drange():
        days_from_end = (END - d).days
        for (camp, adset, ad), (base_spend, base_cpm, base_ctr, base_cvr) in META_ADSETS.items():
            spend = noisy(base_spend, 0.12)
            cpm, ctr, cvr = noisy(base_cpm, 0.08), base_ctr, base_cvr
            freq = 1.6 if "Prospecting" in camp else 4.2

            if camp == "Prospecting - Broad" and days_from_end < 3:
                spend *= 0.30                      # anomaly 2: delivery cliff
            if ad == "UGC-Video-Sarah":
                # anomaly 3: fatigue building over final 4 weeks
                fat = max(0, 28 - days_from_end) / 28
                ctr *= (1 - 0.38 * fat)
                cpm *= (1 + 0.25 * fat)
                freq = 1.7 + 1.8 * fat            # ends ~3.5
                cvr *= (1 - 0.30 * fat)

            imps = int(spend / cpm * 1000)
            reach = int(imps / noisy(freq, 0.05))
            clicks = max(1, round(imps * noisy(ctr, 0.15)))
            convs = round(clicks * noisy(cvr, 0.3))
            ad_rows.append([d.isoformat(), camp, adset, ad, imps, reach,
                            round(imps / reach, 2), clicks,
                            round(clicks / imps * 100, 3), round(cpm, 2),
                            round(spend, 2), convs,
                            round(convs * random.uniform(52, 70), 2)])
            key = (d.isoformat(), camp)
            agg = daily_by_camp.setdefault(key, [0, 0, 0, 0, 0.0, 0, 0.0])
            for i, v in enumerate([imps, reach, clicks, convs, spend]):
                agg[[0, 1, 2, 3, 4][i] if i < 4 else 4] += v
            agg[5] += convs
    for (d, camp), (imps, reach, clicks, convs, spend, _, _) in sorted(daily_by_camp.items()):
        camp_rows.append([d, "Meta", camp, "Active", imps, clicks,
                          round(spend, 2), convs, ""])
    return camp_rows, ad_rows


def audience_rows():
    # anomaly 7: nested LALs overlap; broad overlaps everything a bit
    return [
        ["Broad UK 25-54", "LAL 1% Purchasers", 18, "no mutual exclusions"],
        ["Broad UK 25-54", "LAL 5% Purchasers", 24, "no mutual exclusions"],
        ["LAL 1% Purchasers", "LAL 5% Purchasers", 61, "1% nested inside 5%, no exclusion"],
        ["Broad UK 25-54", "Visitors 30d + ATC", 6, "prospecting does not exclude purchasers"],
        ["LAL 5% Purchasers", "Visitors 30d + ATC", 9, "no purchaser exclusion"],
    ]


def budget_rows():
    # anomaly 6: monthly plan for July 2026
    return [
        ["Google Ads", "Search - Brand", 1200, "always-on"],
        ["Google Ads", "Search - Generic", 2800, "always-on"],
        ["Google Ads", "Performance Max", 2200, "always-on"],
        ["Google Ads", "Search - Competitors", 600, "always-on"],
        ["Meta", "Prospecting - Broad", 3100, "always-on"],
        ["Meta", "Prospecting - LAL", 2300, "always-on"],
        ["Meta", "Retargeting", 800, "always-on"],
    ]


def write(path, header, rows):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {path}: {len(rows)} rows")


def main():
    write("google/campaign_daily.csv",
          ["date", "platform", "campaign", "status", "impressions", "clicks",
           "cost", "conversions", "conversion_value"], google_rows())
    write("google/search_terms.csv",
          ["date", "campaign", "ad_group", "search_term", "impressions",
           "clicks", "cost", "conversions"], search_term_rows())
    camp, ads = meta_rows()
    write("meta/campaign_daily.csv",
          ["date", "platform", "campaign", "status", "impressions", "clicks",
           "cost", "conversions", "conversion_value"], camp)
    write("meta/ad_creative_daily.csv",
          ["date", "campaign", "ad_set", "ad", "impressions", "reach",
           "frequency", "clicks", "ctr_pct", "cpm", "spend", "conversions",
           "conversion_value"], ads)
    write("meta/audience_overlap.csv",
          ["audience_a", "audience_b", "overlap_pct", "note"], audience_rows())
    write("budgets.csv",
          ["platform", "campaign", "monthly_budget_gbp", "flighting"],
          budget_rows())
    print("done — brand: PulseKit, target CPA ~GBP 25, data through", END)


if __name__ == "__main__":
    main()
