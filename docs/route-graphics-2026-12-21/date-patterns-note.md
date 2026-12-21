# Patterns in the RTPI audit dates — ranked by evidence strength

115 audit days, 14,462 coded departures, 23 Jan 2023–23 Oct 2025. Pooled Ghost+No Show 2.45% (354).
Every pattern below is inside a **sampled** audit: usually 2 stops/day, weekdays only, stops/routes change
daily. P-values are naive (rows treated independent); clustering by day/stop inflates significance.

## Strongest patterns

1. **The audit calendar is clustered, with long blind gaps (certain — design, not buses).**
   16 clusters of ~10 weekdays; gaps up to 146 days (Feb–Jun 2024, Q2 2024 missing), 102, 97, 87 days.
   Only 8 calendar months ever audited (Jan, Feb, Mar×1 day, Apr, Jun×2, Jul, Aug, Oct); **no May, Sep,
   Nov, Dec, no weekends**. Any "seasonality" is mostly which months Tracsis visited. Chart 20.
2. **Time of day: afternoon worse than morning (strongest substantive signal).**
   07–09: 1.47% (51/3,469); 09–12: 2.13%; 12–15: 2.88%; 15–17: 3.15% (116/3,677); 17–19: 2.97%.
   Monotonic rise through the day; naive χ² p≈6×10⁻⁵; survives quarter+weekday controls in logit
   (see CSV). Hour = estimated due time (actual departure for Ghost rows, which lack due times).
   Caveat: route/stop mix also changes by hour; audits end ~19:00, so evenings/nights unobserved.
3. **Quarter-to-quarter swings are real in-sample but confounded by stop rotation.**
   Worst Q1 2024 4.55% (61/1,342) and Q4 2023 4.02%; best Q3 2023 1.27%. Since Oct 2024 quarters sit
   1.67–2.07%. Naive χ² p≈7×10⁻⁹, but each quarter audits a different 20–24 stops — top 10 stops supply
   48.6% of all ghosts on 36.6% of observations (stop 747 alone 41 ghosts, 5.13%). Quarter effect and
   stop effect cannot be separated with this design.
4. **Bad days cluster / overdispersion.** Daily rates 0–8.43%, median 2.22%; 18/115 days zero ghosts.
   Top 12 days hold 31.1% of ghosts on 13.4% of observations; top 23 days 49.2%. Daily variance is
   2.13× binomial expectation (p≈3×10⁻¹¹) — genuine day-level clustering (or stop-pair effects), not
   smooth daily risk. Worst: 2023-01-24 8.43% (7/83), 2023-10-04 8.13% (13/160), 2023-10-10 7.89%,
   2024-01-24 7.74% (12/155), 2024-02-01 7.00%, 2025-03-03 6.92% (single March day ever audited).

## Moderate / suggestive

5. **Winter (Jan–Feb) worse, summer (Jul–Aug) better.** January 3.96% (70/1,768, 15d) vs Jul–Aug 1.73%
   (72/4,168, 30d); rest-of-sample 2.74%. Consistent with school-holiday/lighter-traffic story, but
   January audits are only 2023+2024 (the two worst quarters) and August only 2025 — year confounded.
   No December data at all, so "Christmas" cannot be tested.
6. **Early-week worse than Friday.** Wed 2.94%, Tue 2.87%, Mon 2.60%, Thu 2.19%, Fri 1.80%
   (naive χ² p=0.019; Mon–Wed remain higher vs Friday with quarter+hour controls, OR ~1.5–1.6).
   No weekend audits, so the full week is unknown.
7. **Downward trend, driven by the Q4 2023–Q1 2024 peak.** 2023: 2.67%, 2024: 2.82% (3 quarters only),
   2025: 1.98%; logit OR 0.84/year naive p=0.004. But 2025 audits cover more stops (67 vs 25 in 2023)
   and Q4 2025 coding looks implausibly clean (zero Incorrect/No Show) — improvement may be sampling.

## Weak / not defensible

8. **Route-mix explains only a little of daily variation:** expected daily rate from that day's route
   mix vs observed r=0.19; expected range 0.90–4.08% vs observed 0–8.43%. Day/stop effects dominate.
9. **March 6.92% / June 0%** are 1–2 audit days — ignore as months.
10. **School-holiday/event proximity:** Jul–Aug proxy above is the only defensible test; no audit dates
    near Christmas/New Year, Easter coverage is incidental (April), and event-level claims would be
    storytelling on 2-stop days. Public-holiday effects untestable (weekday audits avoid them in practice).

## What would settle it
FOI true daily cancellations by route (already requested) joined to calendar/weather with route and
stop fixed effects; plus 2026 audit books to see whether afternoon/winter patterns repeat out of sample.

Files: charts 18–20 (PNG/SVG), `rtpi_date_pattern_*.csv`, `rtpi_daily_patterns.csv`,
`rtpi_audit_clusters.csv`, `rtpi_daily_route_mix_expected.csv`, `rtpi_date_*logit*.csv`,
rebuild `build_date_patterns.py`.
