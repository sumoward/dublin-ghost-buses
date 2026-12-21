# Winter and weather — ghost buses in the RTPI audits

63 Jan/Feb/Oct audit days, 7,822 coded departures, pooled Ghost+No Show **2.86%** (224).
**No November or December audits exist** — Christmas/winter proper cannot be tested.
Weather: Open-Meteo ERA5 reanalysis, Dublin city centre, daily + hourly joined at due hour
(not Met Éireann station observations). Sampled stops, usually 2/day, weekdays; stops/routes
change daily. P-values naive (ignore day/stop clustering).

## Headline
Winter looks worse than summer in-sample, but it is **one bad winter, not a repeating
seasonal law**, and within winter the weather itself explains almost nothing. The peak is
Oct 2023–Feb 2024; the following winter sampled (Feb/Oct 2025, Oct 2024) is unremarkable.
Frost/ice cannot be tested: ERA5 never goes ≤0°C on a winter audit day.

## Season / months
- Core winter Jan–Feb **3.21%** (117/3,643, 30d); October 2.56% (107/4,179, 33d);
  summer Jul–Aug **1.73%** (72/4,168, 30d); Apr/Jun(+Mar 1d) 2.35%.
- By month: Jan **3.96%** (70/1,768, 15d), Feb 2.51%, Oct 2.56%.
- By year-month the story collapses to a period effect: Oct 2023 4.02%, Jan 2024 4.25%,
  Feb 2024 5.24% (only 3d) — then Oct 2024 1.67%, Feb 2025 1.43%, Oct 2025 1.99%.
  Jan 2023 3.63% is the only other elevated winter month. Jul 2025 (3.02%, 4d) beats
  most winter months. Season logit (weekday+hour controls, no quarter/stop): Jan–Feb
  OR 1.36 p=0.06, October OR 1.07 p=0.68, summer OR 0.74 p=0.09 vs Apr/Jun base —
  suggestive, not settled, and quarter/stop cannot be added without absorbing season.
- Same-stop overlap (29 stops audited winter+summer): winter 3.44% vs summer 1.56%;
  stops with n≥50 both seasons (20): 3.37% vs 1.61%, winter higher at 13/20
  (sign p=0.26, median diff +1.52pp). Same-route overlap (87 routes): 2.83% vs 1.75%;
  n≥50 both (28 routes): 2.95% vs 1.76%, winter higher 19/28 (sign p=0.087).
  This is the best evidence winter is genuinely worse — but winter observations are
  disproportionately from the bad 2023–24 period, so year still confounds it.
- Time of day in winter: Jan afternoons brutal (15–17: 5.61%, 17–19: 5.67% vs 07–09
  3.00%); Feb peaks 12–15 (5.45%); Oct rises 1.73% → 3.42% by 15–17. Darkness/peak
  overlap is plausible storytelling, not identified here.

## Weather within winter only (63 days)
- **Cold/frost/ice: untestable.** Daily min temp range 0.7–16.0°C; overnight (00–07)
  min ≤0°C on **0 days**, ≤2°C on 2 days (2.67%, 5/187 — no elevation); any hour ≤0°C:
  0 days; precipitation while ≤2°C: 0 days; snow >0: 1 day (3.57%, 3/84). Hourly temp
  at due hour ≤2°C: 47 departures, 1 day. ERA5 city-centre grid also smooths frost
  hollows/depot microclimates. Anyone claiming ice explains these ghosts has no data here.
- **Temperature gradient: none.** Daily-min bins: 0–2°C 2.42%, 2–5 2.83%, 5–8 3.33%,
  >8 2.74%. Correlations: min temp r=-0.06 p=0.62, overnight min r=-0.03, mean r=+0.03.
  Hourly-temp bins flat 2.57–3.00% above 2°C. Controlled hourly logit: temp OR 1.03/°C p=0.42.
- **Rain: none.** Bins ≤0.1mm 2.68% (27d), 0.1–1 3.70%, 1–5 2.47%, 5–10 3.57%, >10 0.60% (1d).
  r=-0.13 p=0.31. Hourly precip: dry hours 3.03% vs wet hours 1.58–2.42% — if anything
  inverse, almost certainly stop/day confounding. Daily logit rain OR 0.97/mm p=0.23
  (weekday controls); 0.94 p=0.015 with quarter controls — a negative "effect" that
  indicts the design, not the rain.
- **Gusts: the only hint, and it does not survive controls.** Daily max gust >60 km/h:
  **3.94%** (63/1,601, 14d) vs ≤60: 2.59%; bins ≤30 3.11%, 30–40 1.57%, 40–50 2.68%,
  50–60 2.66%, >60 3.94% — non-monotonic, calm days also elevated. r=0.09 p=0.49.
  Daily logit gust OR 1.07/10km/h p=0.12 (weekday), flipping to 0.94 p=0.31 with
  quarter controls — gusty days cluster in Q4 2023/Q1 2024. Hourly gust >60 at due
  hour: 5.66% but only 159 departures/7 days; controlled hourly logit gust OR 0.87
  p=0.014 (negative — quarter/hour/stop-mix artefacts dominate).

## Worst winter days (case studies, `rtpi_winter_worst_days_cases.csv`)
- 2023-01-24 Tue **8.43%** (7/83), stops 395/767, dry 0.4mm, min 5.7°C, gusts 23 — calm, mild, worst day.
- 2023-10-04 Wed **8.12%** (13/160), stops 1076/7391, dry, min 11.9°C, gusts 63; 15A/15B/83 heavy.
- 2023-10-10 Tue 7.89% (6/76), 4.0mm, min 13.7°C — warm.
- 2024-01-24 Wed 7.74% (12/155), stops 1076/7391 again, dry, min 4.3°C, gusts 79 — the one stormy case.
- 2024-02-01 Thu 7.00% (7/100), dry, min 3.5°C; 6 of 7 ghosts route 140, all 09–12.
- 2024-02-06 Tue 6.47% (9/139), single stop 747, 6.8mm, gusts 62; 6 ghosts route 145.
Pattern: specific stop pairs (1076/7391 twice) and specific routes (145, 140, 83, 15-family)
on specific days — operational/local failure, not a weather front. Only 6 of 63 winter
days had zero ghosts.

## Verdict
1. Winter (Jan especially) is worse in-sample, including at the same stops/routes — but
   driven by Oct 2023–Feb 2024; later winter months look normal. Do not quote a generic
   "winter effect" without that caveat, and never for December (no data).
2. Within winter, rain/cold/frost show **no** association; frost/ice exposure barely
   exists in the sample. Gusts >60 km/h are elevated raw but vanish/flip under controls.
3. What would settle it: FOI true daily cancellations by route (requested) over multiple
   full winters including Dec, joined to Met Éireann hourly station data (frost, ice
   warnings, named storms), with route/stop fixed effects and school-term controls.

Files: charts 21–23 (PNG/SVG), `rtpi_winter_*.csv` (season, year-month, daily weather,
bins, frost/ice flags, correlations, logits, same-stop/route overlap, worst-day cases),
rebuild `build_winter_weather.py`.
