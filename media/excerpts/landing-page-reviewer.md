# Landing Page Review — PulseKit Home Gym Kit
**Page:** `sample-data/landing-page/pulsekit-home-gym.html` (saved copy — live rendering, speed and JS behaviour not assessable; see Unverified)
**Date:** 2026-07-27 (run date; data through 2026-07-26) | **Target CPA:** £25 | **Traffic:** ALL paid traffic (Google generic search + Meta prospecting) lands here

---

## 1. Verdict

**This is a corporate "Welcome" homepage, not a landing page — the headline matches none of the ads or keywords sending traffic to it, there is no product, price or buy path above the fold, and (in this saved copy) a newsletter popup with no close button covers the entire page 3 seconds after load.** High-intent buyers searching "adjustable dumbbells set" land on "Redefining Fitness Excellence Through Innovation" and a 7-field "Get In Touch" form. Fixing message match and giving traffic a direct purchase path should push conversion rate up materially and pull the Google generic campaign CPA (£55.86, spiking) back toward the £13–19 CPAs the best keywords already achieve. Direction of impact: large positive on CVR for both Google (3.2%) and Meta (2.0%) traffic.

---

## 2. Scorecard

| # | Area | Score | Evidence |
|---|------|:---:|----------|
| 1 | Message match | **1/5** | Headline "Welcome to PulseKit — Redefining Fitness Excellence Through Innovation" vs top keyword "home gym kit uk" and Meta promise "complete home gym kit, free UK delivery" — zero shared words; kit, price and free UK delivery never appear on the page. |
| 2 | Above-the-fold clarity | **1/5** | Title is "PulseKit \| Welcome"; hero shows a vague tagline, an unlabelled lifestyle image and a grey "Learn More" button — in 5 seconds you cannot tell what is sold, for how much, or what to do. |
| 3 | Offer & CTA | **1/5** | Only CTAs are generic "Learn More" (navigates away to /products) and "Submit" on a contact form — high-intent product searchers get a lead-gen offer and no way to buy; cold Meta traffic gets no offer at all. |
| 4 | Friction | **1/5** | Full 7-link nav (Home/About/Blog/Products/Careers/Wholesale/Contact) leaks paid clicks; 7-field form requires phone and "Tell us about your fitness goals"; popup at 3s (`setTimeout(...,3000)`) is `position:fixed;inset:0` with **no close button or dismiss handler** — as coded, the page becomes unusable. |
