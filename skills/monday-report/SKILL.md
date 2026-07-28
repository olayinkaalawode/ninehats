---
description: Build the Monday weekly performance report (previous Mon–Sun vs the week before, plus month-to-date). Use on Mondays or when the user says "Monday report", "weekly report", or "how did last week go".
---

# Monday Report

Build the weekly performance report.

1. Delegate to the **reporter** agent for the default Monday report: previous Mon–Sun week vs the week before, plus a month-to-date section.
2. Before the reporter runs, check the project for last week's agent outputs (`audit-*.md`, `fatigue-check-*.md`, `budget-review-*.md`, `weekly-wrap-*.md`) and tell the reporter which exist — they are the "why" behind the numbers.
3. Deliver `report-YYYY-MM-DD.md`. If `$ARGUMENTS` says "client" or names a format (HTML/DOCX), also produce the client-ready rendered version.

If `$ARGUMENTS` names a different period ("month", "yesterday", a date range), pass that period to the reporter instead of the default week.
