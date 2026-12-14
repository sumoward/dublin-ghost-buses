# Key Findings

Campaign findings from the FOI data in the repository, each with its source
documents so you can verify before citing. Full analysis: Master Collated
Dossier (`00_Master_Dossier_and_Drafts/NTA_Dublin_Bus_Master_Collated_Dossier.md`),
especially §1 (executive summary), §2 (15 documented inconsistencies) and §4
(quantitative tables). How to recompute: [[Data-Guide]]. Terms: [[Glossary]].

## 1. 6,656 "Ghost Bus / No show bus" complaints

The TFI Contact Centre logged **6,656 customer cases** under the CRM category
"Ghost Bus/No show bus" between 1 March 2025 and 23 February 2026.

- **Source:** FOI 2026-0076, Schedule Record 044; decision letter 17 April 2026
  (`01_FOI_Decisions_and_Schedules/Decision Letter FOI 2026-0076.pdf` and
  `Schedule of Records - FOI 2026-0076.pdf`). The underlying 51-record bundle
  is not yet in the repo — see [[FOI-Requests]].
- **Why it matters:** two months earlier the NTA had refused FOI 2026-0042
  (4 February 2026) on the basis that "ghost bus" is a media term, not a
  technical term used by the NTA, and that no records existed. Its own audit
  workbooks use `Ghost` and `No Show` as official column headers and
  error-weighting categories (Ghost = 0.5, No Show = 1.0, Incorrect = 1.0).
  Dossier Inconsistency 1.

## 2. Route 14 cancelled 6.49% of scheduled km in 2025; public reports show 4.32%

In 2025 (periods P1–P13) Dublin Bus planned **1,170,297.63 km** on Route 14,
operated **1,094,312.43 km**, and cancelled **75,985.20 km — 6.49% actual lost
km**. The contractual Minimum Performance Standard is **2.0% deductible** lost
km. **25,435.71 km (33.47% of all cancellations)** were classified
"non-deductible" and excused, so the published figure is 4.32%.

- Route 14 never met 2.0% on *actual* lost km in any 2025 period (range 2.71%
  in P1 to 9.32% in P10). Even on the deductible measure it failed 12 of 13
  periods.
- The excused share rose through the year: 52.6% in P12, **60.3% in P13**
  (4,445 km excused; 7.76% actual vs 3.08% deductible).
- P1 2025 was published as 1.5% ("OK") while 2.71% (2,075 km) was actually
  cancelled.
- **Source:** FOI 2026-0030 Record 1,
  `02_NTA_Performance_and_Runtime_Data/Record 1 - Route 14 Lost KMs P1-13 2025.xlsx`;
  period table in dossier §4.1; compare the NTA Reliability Report PDFs in the
  same folder. Dossier Inconsistency 9.

## 3. Chronic breach of both contractual standards, 2023–2025

- **Lost km:** failed the 2.0% deductible cap in **30 of 33** periods
  (P7 2023–P13 2025, 90.9%). Worst: 10.8% in P8 2023.
- **Excess Wait Time:** target 1.40 minutes; failed in **27 of 29** periods
  (P7 2023–P9 2025, 93.1%), passing only P4 2024 (1.36 min) and P1 2025
  (1.05 min); peaked at 2.42 min in P7 2025. Q4 2025 EWT was withheld under
  s.30(1)(a).
- **2026 continuation:** via TDs, Dublin Bus admitted 2.4% lost km in P1 2026
  (already breaching), EWT passed only in January 2026 and failing from
  February, and year-to-date lost km still breaching target by 0.3% as of
  30 November 2026.
- **Sources:** `Record 2 - Route 14 EWT P1-9 2025.xlsx`, the P1–P9 performance
  workbooks, NTA punctuality/reliability PDFs (`02_.../`); longitudinal table
  in dossier §4.2; TD correspondence in `05_Email_Correspondence_Archive/`.

## 4. Runtime creep: timetables padded +2% to +16%, journeys still slower

Between February 2023 and February 2025, AM-peak (07:00–09:30) planned running
times rose on **every** unchanged high-frequency Dublin Bus route, while actual
detected durations rose further:

| Route | Timetable creep | Actual slowdown |
|---|---|---|
| 14 Dundrum→Kilmore | +7.58 min (+9.5%) | +9.38 min (peak 99.81) |
| 14 Kilmore→Dundrum | +5.97 min (+7.3%) | +6.69 min (peak 98.45) |
| 15 | +12.83 min (+16.4%) | +8.30 min |
| 39A | +12.30 min (+14.4%) | +8.26 min |
| 27 | +12.16 min (+11.9%) | +10.03 min |
| 16 | +9.37 min (+10.5%) | +8.78 min |
| 140 / 9 / N4 / 123 / 1 / 130 / 40 | +1.25 to +8.75 min | +1.43 to +7.84 min |

The new BusConnects E1 averaged 112.91 min actual against 102.02 planned —
10.89 minutes behind its brand-new timetable. Padding timetables flatters
punctuality/EWT metrics while lengthening every passenger's scheduled journey.

- **Source:** `02_.../Running Times Export - Dublin Bus high frequency routes
  February - 2023-2025.xlsx` (FOI 2026-0060); full table dossier §4.3.
- The NTA admitted in FOI 2026-0060 it holds **zero records** assessing how
  runtime creep affects passengers, and zero records measuring what share of
  passengers use TFI Live versus arriving randomly — the assumption its EWT
  metric rests on. Dossier Inconsistency 11.

## 5. RTPI street audits: 14,459 observations, and what they miss

Eleven quarterly Tracsis audits released under FOI 2026-0060 (Q1 2023–Q4 2025)
recorded **14,459 observations** across 228 stop-windows: **14,031 Correct
(97.04%)**, 83 Incorrect, **297 Ghost** (bus arrived, never on RTPI), **48 No
Show** (on RTPI, vanished). On Route 14: 646 observations, 630 Correct,
6 Incorrect, 9 Ghost, 1 No Show.

Caveats documented in the dossier:

- **Q2 2024 was silently omitted** from the FOI 2026-0060 release (neither
  provided nor refused), though the FOI 2026-0076 schedule six days earlier
  listed it as Record 006. Copy-pasted April 2024 Tracsis comment sheets in
  later workbooks prove the audit happened. Inconsistency 4.
- **Stop 2848 (Broadford Road, Ballinteer)** was audited 7 times in 2023–2024
  (134 observations, 100% Correct) then dropped completely in 2025.
- Q4 2025 recorded 0 Incorrect and 0 No Shows in 1,756 observations — the same
  quarter Route 14 lost 7.05–9.32% of scheduled km and thousands of ghost-bus
  complaints were logged. Inconsistency 3.
- **Sources:** `03_NTA_Quarterly_RTPI_Audits_2023-2025/` (11 workbooks),
  `03_RTPI_Audit_Summary_2023-2025/NTA_RTPI_11_Quarter_Audit_Analysis_2023-2025.md`,
  dossier §4.4.

## 6. Neighbouring routes and passenger experience

- **Route 74** failed its 80% punctuality standard in **19 of 19** reported
  periods (2024–P6 2025, scoring 49.5–72.4%). **Route 116** failed 18 of 26
  periods (70% standard), plunging to 26.7% in P11 2023. Source: NTA
  punctuality reports in `02_.../`; dossier §4.2.
- **Shay Brennan TD's *Left Waiting* survey** (September 2026, 852
  respondents): 2.3/5 average satisfaction; 57% rated services 1–2/5; 54%
  (447 people) switching to cars/taxis/lifts; 29% (251) reported ghost buses;
  69% named unreachable destinations (top: St Vincent's University Hospital).
  On Route 14 (153 mentions), 68% named reliability as their main issue and
  48% reported ghost buses. The report issued 58 numbered actions to the NTA,
  Dublin Bus, Go-Ahead Ireland and Dún Laoghaire–Rathdown County Council.
  Source: `04_TD_Survey_and_Original_Google_Docs/Left Waiting Dublin - Rathdown
  Bus Survey - Shay Brennan TD (002).pdf`.

## 7. Governance: FOI handling and contradictory explanations

- **Section 30(1)(a) spike:** used 5 times in 598 FOI requests in 2023–2025
  (0.84%), then 3 of 43 decided requests (7.0%) in early 2026 — an eightfold
  jump — including to withhold provisional Route 14 data that was later
  released before the "quarterly meeting" said to justify withholding, and
  whose P1 2026 figures Dublin Bus disclosed freely to TDs. FOI 2026-0061
  logs in `01_.../`; Inconsistency 8.
- **Payment barrier:** internal-review fees (€30) initially payable only by
  bank draft or postal order; policy reversed to accept EFT on 25 February
  2026, 48 hours after an Information Commissioner complaint and FOI
  2026-0061. Inconsistency 14.
- **Self-contradictory refusals:** early departures simultaneously "not
  recorded" (s.15(1)(a)) and commercially sensitive deduction logs (s.36(1)(b))
  in the same letter (FOI 2026-0060); "zero AVL failure records" while official
  reports exclude days for "AVL technical issues"; "no operator compliance
  records" while the same schedule lists an operator compliance issue log.
  Inconsistencies 5–7.
- **Divergent explanations:** the NTA told a TD (11 March 2026) driver/mechanic
  shortages were to blame and Route 14 timetable adjustments were being worked
  on; Dublin Bus told TDs seven weeks later there were "no plans for changes
  to Route 14" and blamed congestion. A local school received word-for-word
  identical generic NTA replies six months apart. Inconsistency 10;
  correspondence in `05_.../`.

## What the campaign asks for

From the dossier §5 and draft letters in `00_Master_Dossier_and_Drafts/`:
publish **actual** lost km alongside deductible; publish the implementation
date for removing scheduled-time defaults from TFI Live when no vehicle is
tracking; explain the zero assessment of runtime creep; honest reporting and a
reliable Route 14 service. See [[FAQ]] for how to help or challenge these
findings.
