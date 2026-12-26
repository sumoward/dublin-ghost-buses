# Dublin Bus routes compared — graphics pack

<style>
figure.chart{margin:1.5em 0;padding:0}
figure.chart img{display:block;width:100%;max-width:100%;height:auto}
figure.chart figcaption{font-size:.9em;color:#555;margin-top:.35em}
</style>
21 December 2026. FT style (salmon/ink/claret/teal, serif). Route 14 in claret throughout.

## Headline rankings
| Measure | Worst | Best | Route 14 |
|---|---|---|---|
| Timetable creep Feb 2023→2025 | 15: +16.4% (+12.83 min) | 40: +2.3% | +9.5% / +7.3% by direction |
| Actual slowdown | 27: +10.03 min | 40: +1.43 min | +9.38 min Dundrum→Kilmore (2nd worst), +6.69 back |
| Actual vs planned Feb 2025 | E1: +10.89 min | 140: +0.68 min | +3.97 / +4.53 min |
| RTPI Ghost+No Show pooled | Network 2.45% (354/14,462) | — | 1.55% (10/646) — audits flatter Route 14 |
| Punctuality failures | 74: 19/19 periods | — | Lost km failed 30/33, EWT 27/29 |

## Charts
1. `01_timetable_creep_by_route.svg` — every timetable padded, 15 worst.
2. `02_actual_slowdown_by_route.svg` — actual journeys slowed more.
3. `03_actual_vs_planned_2025.svg` — E1 10.9 min behind new timetable.
4. `04_rtpi_ghost_rate_network_vs_route14.svg` — quarterly ghost+no-show %, Q2 2024 missing, Route 14 n=20–97/quarter (noisy; Q1 2025 spike = 2/20).
5. `05_rtpi_outcomes_pooled.svg` — 305 Ghost + 49 No Show network (2.45%, n=14,462); Route 14 9+1.
6. `06_route14_actual_vs_deductible_2025.svg` — 6.49% actual vs 4.32% published; 60.3% excused in P13.
7. `07_route14_longitudinal_breaches.svg` — 2023–2025, EWT P10–13 2025 withheld.
8. `08_punctuality_74_116.svg` — 74 failed 19/19, 116 failed 18/26.


<figure class="chart"><img width="100%" src="01_timetable_creep_by_route.svg" alt="Timetable creep" loading="lazy" decoding="async"><figcaption>Timetable creep — <a href="01_timetable_creep_by_route.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="02_actual_slowdown_by_route.svg" alt="Actual slowdown" loading="lazy" decoding="async"><figcaption>Actual slowdown — <a href="02_actual_slowdown_by_route.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="03_actual_vs_planned_2025.svg" alt="Actual vs planned" loading="lazy" decoding="async"><figcaption>Actual vs planned — <a href="03_actual_vs_planned_2025.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="04_rtpi_ghost_rate_network_vs_route14.svg" alt="RTPI ghost rate" loading="lazy" decoding="async"><figcaption>RTPI ghost rate — <a href="04_rtpi_ghost_rate_network_vs_route14.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="05_rtpi_outcomes_pooled.svg" alt="RTPI outcomes" loading="lazy" decoding="async"><figcaption>RTPI outcomes — <a href="05_rtpi_outcomes_pooled.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="06_route14_actual_vs_deductible_2025.svg" alt="Route 14 lost km" loading="lazy" decoding="async"><figcaption>Route 14 lost km — <a href="06_route14_actual_vs_deductible_2025.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="07_route14_longitudinal_breaches.svg" alt="Route 14 longitudinal" loading="lazy" decoding="async"><figcaption>Route 14 longitudinal — <a href="07_route14_longitudinal_breaches.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="08_punctuality_74_116.svg" alt="Punctuality 74 116" loading="lazy" decoding="async"><figcaption>Punctuality 74 116 — <a href="08_punctuality_74_116.svg">open full size</a></figcaption></figure>


## Methodology & caveats
- Running times AM peak 07:00–09:30, Feb 2023 vs Feb 2025 (FOI 2026-0060); Route 14 by direction; E1 no baseline.
- RTPI: Tracsis audits 20–24 stops/quarter, 11 quarters, Q2 2024 omitted; Stop 2848 dropped 2025; Q4 2025 zero Incorrect/No Show network-wide. Ghost = arrived, never on RTPI; No Show = on RTPI, vanished. Neither measures cancellations.
- Lost km actual vs deductible (FOI 2026-0030 Record 1), standard 2.0%; EWT standard 1.40 min.
- 6,656 ghost/no-show complaints not route-split in material held — no per-route complaint chart possible yet.

## CSVs
`running_times_high_frequency.csv`, `rtpi_quarterly_network_vs_route14.csv`, `route14_lost_km_2025.csv`, `route14_longitudinal_2023_2025.csv`, `punctuality_routes_74_116_summary.csv`. Rebuild: `build_graphics.py`.

## All-route raw extraction (21 Dec 2026)
Yes: ghost-bus data exists across all routes, in the RTPI audits. Parsed raw:
- **RTPI:** 11 workbooks, `Dublin Bus Stop Data` sheet, departure coding (col R), route col D.
  Raw coded rows **14,462** (Correct 14,025 / Ghost 305 / Incorrect 83 / No Show 49) vs workbook
  Overall Summary totals **14,459** (Ghost 297 / No Show 48 in summaries). Difference +3 rows,
  concentrated Q4 2023, Q1 2024, Q1/Q2/Q4 2025 — see `rtpi_reconciliation_by_quarter.csv`.
  Charts/CSVs use raw rows. **112 routes** appear; only **42 have n≥100** (rankable), 57 n≥50.
- **Punctuality (low-freq):** route-by-route PDF tables P7 2023–P6 2025 extracted, 108 routes,
  failures vs MPS A=70/B=76/C·Express=80 (membership eras per PDF p.2). Routes 1,2,3,4,5,11B,26,
  65A(2024),G1,G2,S2 have no MPS in the lists — left unassessed. One row dropped: 27A 2023 (blank cell in PDF).
- **Lost km (reliability):** 123 routes, failure = deductible lost km >2%.
- **EWT (high-freq):** 22 routes, failure = EWT above route MPS (PDF p.1).

### Headlines (all routes)
| Measure | Worst | Best | Route 14 |
|---|---|---|---|
| RTPI Ghost+No Show, n≥100 | **145: 12.7% (35/275)** — 3× next worst; concentrated stops 747/770, Q1 2024 spike | 26, 33, G1: 0% (n=174/122/123) | 1.55% (10/646), rank 29/42 — audits flatter it |
| RTPI next worst | 15B 4.6%, 122 4.4%, 70 4.2%, 1 4.1%, 155/41C/83 ~4.0% | 16: 0.85% (n=468), E1 0.82% | network 2.45% |
| Punctuality failures | 25 routes failed **every** assessed period; lowest means 7B 55.4%, 44 55.5%, 7A 59.2% (26/26) | — | n/a (high-freq/EWT) |
| Lost-km failures | 27, 145, 15 failed 100% of periods (means 6.6/4.6/4.2%); 44D mean 6.5% | 69, 68, 60, 40B: 0% failures | **23/26 (88.5%), mean 4.18%** — 6th worst |
| EWT failures | 123: 26/26, E1 6/6, 145 20/21, 27/13 24/26 | 26, G1: 0/6; 40: 1/26 | **24/26 (92.3%), mean 1.88 min** vs 1.40 MPS |

### New charts 09–15
09 worst-20 ghost routes · 10 best-15 · 11 all 112 routes n vs rate · 12 punctuality failures ·
13 lost-km failures · 14 EWT failures · 15 ghost rate by year network vs 14.
New CSVs: `rtpi_by_route_pooled_2023-2025.csv` (with min-n flags + rank), `rtpi_by_route_by_quarter.csv`,
`rtpi_by_route_by_year.csv`, `rtpi_network_by_quarter.csv`, `rtpi_observations_tidy.csv`,
`rtpi_reconciliation_by_quarter.csv`, `punctuality_low_frequency_by_route_period.csv`,
`punctuality_by_route_summary.csv`, `lost_km_by_route_period.csv`, `lost_km_by_route_summary.csv`,
`ewt_high_frequency_by_route_period.csv`, `ewt_by_route_summary.csv`. Rebuild: `build_all_routes.py`.

### Caveats
- RTPI = sampled stops (20–24/quarter), departure coding; Ghost = bus arrived never on RTPI,
  No Show = on RTPI then vanished. Neither counts cancellations. Route sample sizes reflect which
  stops were audited, not route size — 145's rate is driven by stops 747/770.
- Q2 2024 RTPI missing; Q4 2025 zero Incorrect/No Show network-wide (implausibly clean).
- Punctuality/lost-km/EWT periods are 4-week contract periods P7 2023–P6 2025 (26 periods max),
  deductible/excused-adjusted where applicable; means are unweighted period means.
- 6,656 ghost/no-show complaints still not route-split in material held.



<figure class="chart"><img width="100%" src="09_rtpi_ghost_noshow_worst20_routes.svg" alt="Chart 09" loading="lazy" decoding="async"><figcaption>Chart 09 — <a href="09_rtpi_ghost_noshow_worst20_routes.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="10_rtpi_ghost_noshow_best15_routes.svg" alt="Chart 10" loading="lazy" decoding="async"><figcaption>Chart 10 — <a href="10_rtpi_ghost_noshow_best15_routes.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="11_rtpi_all_routes_n_vs_ghost_rate.svg" alt="Chart 11" loading="lazy" decoding="async"><figcaption>Chart 11 — <a href="11_rtpi_all_routes_n_vs_ghost_rate.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="12_punctuality_failure_worst20_routes.svg" alt="Chart 12" loading="lazy" decoding="async"><figcaption>Chart 12 — <a href="12_punctuality_failure_worst20_routes.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="13_lost_km_failure_worst20_routes.svg" alt="Chart 13" loading="lazy" decoding="async"><figcaption>Chart 13 — <a href="13_lost_km_failure_worst20_routes.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="14_ewt_failure_high_frequency_routes.svg" alt="Chart 14" loading="lazy" decoding="async"><figcaption>Chart 14 — <a href="14_ewt_failure_high_frequency_routes.svg">open full size</a></figcaption></figure>


<figure class="chart"><img width="100%" src="15_rtpi_ghost_rate_by_year_network_vs_14.svg" alt="Chart 15" loading="lazy" decoding="async"><figcaption>Chart 15 — <a href="15_rtpi_ghost_rate_by_year_network_vs_14.svg">open full size</a></figcaption></figure>



## Weather, date patterns and winter (charts 16–23)

Sampled RTPI audits only (115 audit dates, no May/Sep/Nov/Dec, no weekends). Weather is Open-Meteo ERA5 reanalysis, not station observations. Rain shows no positive signal; gusts are a hint only; afternoons run roughly double mornings. See `weather-correlation-note.md`, `date-patterns-note.md` and `winter-weather-note.md` in this folder for full caveats — no causal claim is made.

<figure class="chart"><img width="100%" src="16_rtpi_daily_ghost_vs_weather.svg" alt="Chart 16: daily ghost rate vs weather" loading="lazy" decoding="async"><figcaption>Chart 16: daily ghost rate vs weather — <a href="16_rtpi_daily_ghost_vs_weather.svg">open full size</a></figcaption></figure>

<figure class="chart"><img width="100%" src="17_rtpi_ghost_rate_weather_bins.svg" alt="Chart 17: ghost rate by weather bins" loading="lazy" decoding="async"><figcaption>Chart 17: ghost rate by weather bins — <a href="17_rtpi_ghost_rate_weather_bins.svg">open full size</a></figcaption></figure>

<figure class="chart"><img width="100%" src="18_rtpi_ghost_by_weekday_month_hour.svg" alt="Chart 18: ghost rate by weekday, month and hour" loading="lazy" decoding="async"><figcaption>Chart 18: ghost rate by weekday, month and hour — <a href="18_rtpi_ghost_by_weekday_month_hour.svg">open full size</a></figcaption></figure>

<figure class="chart"><img width="100%" src="19_rtpi_daily_ghost_timeline.svg" alt="Chart 19: daily ghost timeline" loading="lazy" decoding="async"><figcaption>Chart 19: daily ghost timeline — <a href="19_rtpi_daily_ghost_timeline.svg">open full size</a></figcaption></figure>

<figure class="chart"><img width="100%" src="20_rtpi_audit_calendar.svg" alt="Chart 20: audit calendar" loading="lazy" decoding="async"><figcaption>Chart 20: audit calendar — <a href="20_rtpi_audit_calendar.svg">open full size</a></figcaption></figure>

<figure class="chart"><img width="100%" src="21_rtpi_winter_season_yearmonth.svg" alt="Chart 21: winter season by year-month" loading="lazy" decoding="async"><figcaption>Chart 21: winter season by year-month — <a href="21_rtpi_winter_season_yearmonth.svg">open full size</a></figcaption></figure>

<figure class="chart"><img width="100%" src="22_rtpi_winter_weather_bins.svg" alt="Chart 22: winter weather bins" loading="lazy" decoding="async"><figcaption>Chart 22: winter weather bins — <a href="22_rtpi_winter_weather_bins.svg">open full size</a></figcaption></figure>

<figure class="chart"><img width="100%" src="23_rtpi_winter_daily_vs_cold_gust.svg" alt="Chart 23: winter daily ghost rate vs cold and gusts" loading="lazy" decoding="async"><figcaption>Chart 23: winter daily ghost rate vs cold and gusts — <a href="23_rtpi_winter_daily_vs_cold_gust.svg">open full size</a></figcaption></figure>

## Correction 26 Dec 2026 — charts 04 and 05
- Chart 04: Route 14 quarterly rate was divided by the "correct" count instead of Route 14 n
  (build_graphics.py index bug); fixed. Q1 2025 now 10.0% (2/20, was 11.1%), Q3 2025 4.12%
  (4/97, chart label 4.1). Network series also moved from workbook-summary totals to raw coded
  rows, so the footnote reads 14,462 obs, matching charts 09–15.
- Chart 05: refreshed from summary totals (297 Ghost + 48 No Show, 2.39%, n=14,459) to raw rows
  (305 + 49 = 354, 2.45%, n=14,462); clipped subtitle shortened. Route 14 unchanged (10/646, 1.55%).
