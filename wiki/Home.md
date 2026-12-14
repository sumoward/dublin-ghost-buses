# Dublin Ghost Buses — NTA / Dublin Bus Route 14 FOI Archive

A public, searchable archive of Freedom of Information (FOI) material about Dublin
Bus **Route 14 "ghost buses"** — buses that count down on real-time displays and
then vanish without arriving — collated by Brian Ward from five FOI requests to
the National Transport Authority (NTA), TD representations, and published
performance data.

**Clone it, search it, check the figures yourself.** That is the point of this
archive. Repository: https://github.com/sumoward/dublin-ghost-buses ·
Brian's site: https://sumoward.github.io/

> **Status of the figures:** everything below is a *campaign finding* computed
> from the FOI-released data in the repository. The raw workbooks and decision
> letters are included precisely so journalists, TDs and researchers can
> recompute every number before citing it. See [[Data-Guide]] for how.

## What is a ghost bus?

A "ghost bus" is the commuter experience of standing at a stop — often in the
rain, often with children trying to get to school — watching a bus count down
on the TFI Live app or on-street RTPI sign from five minutes to "due", and then
watching it disappear from the display without ever arriving. The next bus may
be 15–40 minutes later, if it comes at all.

Two related failure modes appear in the NTA's own audit vocabulary (see
[[Glossary]]):

- **No Show** — the bus appeared on real-time information and vanished without
  arriving. This is the classic ghost bus.
- **Ghost** (audit sense) — the bus arrived physically but never appeared on
  real-time information at all.

The campaign's central questions: how often does this happen, why does the
official reporting not show it, and why did the NTA initially refuse FOI
requests on the basis that "ghost bus" is merely a media term and no records
exist — while its own systems logged thousands of cases under that exact name?

## Headline findings

Campaign findings from the FOI data; detail and sources in [[Key-Findings]].

1. **6,656 ghost-bus complaints.** The NTA's TFI Contact Centre logged 6,656
   customer cases categorised "Ghost Bus/No show bus" between 1 March 2025 and
   23 February 2026 (FOI 2026-0076, Record 044) — after the NTA had refused an
   earlier FOI saying "ghost bus" is not a term it uses.
2. **Route 14 cancelled 6.49% of its scheduled kilometres in 2025** — 75,985 km
   of 1,170,298 planned — against a contractual Minimum Performance Standard of
   **2.0%** deductible lost km. About a third of cancellations (25,436 km,
   33.5%) were written off as "non-deductible", so public reports show only
   4.32%. In the worst period (P13 2025), 60.3% of cancelled kilometres were
   excused.
3. **Chronic contractual failure, 2023–2025.** Route 14 breached its 2.0%
   lost-km cap in **30 of 33** reported periods (P7 2023–P13 2025) and its
   Excess Wait Time target of 1.40 minutes in **27 of 29** periods. It never
   once met 2.0% on *actual* lost kilometres in any period of 2025.
4. **Runtime creep.** AM-peak timetables on every unchanged high-frequency
   Dublin Bus route were padded by **+2% to +16%** (+1.25 to +12.83 minutes per
   trip) between February 2023 and February 2025, while actual journeys still
   slowed. Route 14's Dundrum–Kilmore timetable grew +7.58 minutes (+9.5%);
   actual duration grew +9.38 minutes. The NTA admitted under FOI that it holds
   zero records assessing how this affects passengers.
5. **RTPI audits quantify the problem — and its blind spots.** Eleven quarterly
   Tracsis street audits (Q1 2023–Q4 2025, FOI 2026-0060) recorded 14,459
   observations: 97.04% Correct, 297 Ghost, 48 No Show. The Q2 2024 audit was
   silently omitted from one release; the Ballinteer stop at the heart of the
   campaign (Stop 2848, Broadford Road) was dropped from auditing in 2025.
6. **FOI obstruction patterns.** Section 30(1)(a) withholdings spiked eightfold
   in early 2026; internal-review fees initially demanded bank drafts or postal
   orders until the policy reversed 48 hours after a complaint to the
   Information Commissioner. Fifteen documented inconsistencies are catalogued
   in the dossier.
7. **Passengers have noticed.** Shay Brennan TD's *Left Waiting* survey
   (September 2026, 852 respondents) found 2.3/5 average satisfaction, 29%
   reporting ghost buses, and 54% switching to cars, taxis or lifts.

## How to use this archive

- **Journalists / TDs:** read the executive summary of the Master Collated
  Dossier (`00_Master_Dossier_and_Drafts/` in the repo), then [[Key-Findings]]
  and [[Timeline]]. Every claim links back to a source document.
- **Researchers / data people:** start with [[Data-Guide]] — what each dataset
  is, its provenance, and exactly how to recompute the headline figures.
- **Commuters:** [[FAQ]] and [[Glossary]] explain the jargon (RTPI, EWT, lost
  km, deductible vs actual) in plain language.
- **FOI campaigners:** [[FOI-Requests]] documents each request, decision and
  appeal; [[AI-and-This-Archive]] explains how AI agents were used to collate
  and cross-reference the material, and what humans still had to verify.

## Contents map

| Folder | What is in it |
|---|---|
| `00_Master_Dossier_and_Drafts/` | Master collated dossier (md/pdf/docx), draft letters to TDs, media and the Information Commissioner, pack index |
| `01_FOI_Decisions_and_Schedules/` | NTA decision letters, internal review decisions, schedules of records for FOI 2026-0030, -0042, -0060, -0061, -0076 |
| `02_NTA_Performance_and_Runtime_Data/` | Route 14 lost-km and Excess Wait Time workbooks, running-times export, NTA reliability/punctuality reports |
| `03_NTA_Quarterly_RTPI_Audits_2023-2025/` | All 11 quarterly Tracsis RTPI audit workbooks released under FOI 2026-0060 |
| `03_RTPI_Audit_Summary_2023-2025/` | Summary analysis of the 11 audits |
| `04_TD_Survey_and_Original_Google_Docs/` | Shay Brennan TD "Left Waiting" survey (852 respondents), original campaign documents as PDFs |
| `05_Email_Correspondence_Archive/` | 32 email threads: NTA FOI unit, Information Commissioner, TDs, Dublin Bus via TDs, school correspondence |
| `wiki/` | These wiki pages |
| `docs/` | GitHub Pages landing page |

Full file list with sizes and SHA-256 hashes: `MANIFEST.md` in the repo root.

## Provenance and redactions

Compiled 8 December 2026 from two packs Brian assembled (complete evidence pack
and press/TD starter pack; hashes in the repo README). FOI releases:
2026-0030, 2026-0042, 2026-0060, 2026-0061, 2026-0076 (NTA). The 51-record
FOI 2026-0076 bundle is not yet in the repo; adding it before its expiry
(17 April 2027) is a known TODO — see [[FOI-Requests]].

Before publication, personal email addresses, staff mobile numbers, a payment
IBAN and the FOI bundle credentials were redacted (marked `[REDACTED]`),
including in PDF and spreadsheet text layers. NTA officials' work contact
details and Brian's campaign email remain, as part of the public correspondence
record. No documents were withheld.

## Licence and citation

Documents and data: CC BY 4.0 unless a file states otherwise. FOI-released
records remain the copyright of their creators; reuse of public-sector
information is encouraged with attribution. Cite as: *Brian Ward, Dublin Ghost
Buses — NTA / Dublin Bus Route 14 FOI Archive,
github.com/sumoward/dublin-ghost-buses*, with the FOI reference for the specific
record. Corrections: open an issue or email brian.g.ward@gmail.com.
