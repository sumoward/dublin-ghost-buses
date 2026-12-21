# Ghost buses by day and weather — what the RTPI audits can and cannot say

## Answer in one line
Yes, the RTPI data is date-specific (individual date, stop, route and times in the raw workbooks), so audit days can be joined to weather — but with only 115 sampled audit days, usually 2 stops per day, there is no clean, convincing weather signal in this sample.

## Date granularity
- 14,462 coded departures across **115 distinct audit dates**, 23 Jan 2023–23 Oct 2025 (11 quarters, Q2 2024 missing; Q4 2025 fieldwork in Oct 2025).
- Per audit day: median 114 observations (range 18–351), median 2 ghost/no-show (range 0–13), usually 2 stops, median 10 routes. 18 of 115 days had zero ghost/no-show.
- Raw workbook rows also carry scheduled/RTPI/actual times, fleet and destination, so hour-level joining is possible in principle; the tidy extract used here keeps date/stop/route/code.
- Two dates appear in two quarters' workbooks (2023-04-20, 2025-04-09); daily totals combine them.
- Weekdays only in practice; stops and route mix change every day, which confounds any day-level comparison.

## Weather join
Daily Dublin weather from Open-Meteo ERA5 reanalysis (city centre), not Met Éireann station observations: precipitation, rain hours, mean/min/max temperature, max wind and gusts. Joined by audit date. See `rtpi_daily_ghost_weather.csv` and `build_weather.py`.

## Findings
- **Rain: no positive signal.** Pooled ghost+no-show: ≤0.1mm 2.46% (42d), 0.1–1mm 2.70% (23d), 1–5mm 2.31% (32d), 5–10mm 2.78% (13d), >10mm 1.17% (5d). Wettest audit days were low (40.1mm: 1.41%; 20.6mm: 0%). Daily correlation r=-0.14, p=0.14. A binomial logit gives a small negative rain coefficient (OR 0.96/mm, p=0.027 with weekday+quarter controls) — almost certainly confounding/timing (daily rain total vs AM/PM survey windows, changing stops), not evidence rain prevents ghost buses.
- **Wind gusts: hint only.** Gusts >60 km/h: 3.56% (18d, 75/2,106) vs 2.07–2.48% in lower bins. But continuous correlation is near zero (r=0.06, p=0.51) and the gust coefficient disappears with weekday+quarter controls (OR 0.96 per 10 km/h, p=0.39), because gusty days cluster in high-ghost quarters (Q4 2023/Q1 2024).
- **Temperature: weak.** Cooler days slightly higher (5–10°C 2.70%, 15–20°C 1.98%); min-temp correlation r=-0.20, p=0.033, but this is entangled with season/quarter and does not survive as a clean effect.
- Worst audit days were mostly dry: 2023-01-24 8.43% (0.4mm), 2023-10-04 8.13% (0.2mm, gusts 63), 2024-01-24 7.74% (0mm, gusts 79).

## Verdict
Data is specific enough to name ghost-bus days **within the audit sample**, and to test weather association. It is too sparse and stop-mix-confounded to claim weather causes (or does not cause) ghost buses network-wide. A real test needs the FOI-requested true daily cancellations by route joined to Met Éireann hourly station data, with route/stop fixed effects.
