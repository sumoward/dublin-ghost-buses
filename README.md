# Dublin Ghost Buses — NTA / Dublin Bus Route 14 FOI Archive

A public, searchable archive of Freedom of Information (FOI) material about Dublin Bus
Route 14 "ghost buses" — buses that count down on real-time displays and then vanish
without arriving — collated by Brian Ward from five FOI requests to the National
Transport Authority (NTA), TD representations, and published performance data.

**Clone it, search it, check the figures yourself.** That is the point of this repo.

## Summary

In the year to February 2026 the NTA's own contact centre logged **6,656 "Ghost
Bus/No show bus" complaints** — after the NTA had refused an FOI request saying
"ghost bus" is not a term it uses. In 2025 Route 14 cancelled **75,985 km, 6.49% of
its scheduled kilometres**, against a contractual cap of 2.0%; a third of
cancellations were written off as "non-deductible", so public reports show only
4.32%. The route breached its lost-km cap in **30 of 33 periods** (2023–2025) and
its Excess Wait Time target in **27 of 29**. Meanwhile AM-peak timetables across
Dublin's high-frequency network were padded by **+2% to +16%** ("runtime creep")
while actual journeys still slowed, and the NTA holds zero records assessing the
impact on passengers. This archive publishes the evidence — decision letters,
performance workbooks, 11 quarterly RTPI audits, the TD survey and the full
correspondence trail — so anyone can verify the campaign's findings. Detailed
wiki: [wiki/Home.md](wiki/Home.md), [Key Findings](wiki/Key-Findings.md),
[Timeline](wiki/Timeline.md), [FOI Requests](wiki/FOI-Requests.md),
[Data Guide](wiki/Data-Guide.md), [Glossary](wiki/Glossary.md),
[FAQ](wiki/FAQ.md), [AI and This Archive](wiki/AI-and-This-Archive.md).

## Headline findings (campaign findings from the FOI data)

These are the campaign's findings as documented in the
[Master Collated Dossier](00_Master_Dossier_and_Drafts/NTA_Dublin_Bus_Master_Collated_Dossier.md);
verify them against the raw data in this repo before citing.

- **6,656** customer complaints were logged by the NTA under "Ghost Bus / No show bus"
  (FOI 2026-0076, Record 044 — see provenance note below).
- In 2025 Route 14 cancelled **75,985 km — 6.49% of its scheduled kilometres** —
  against a contractual Minimum Performance Standard of **2.0%** deductible lost km.
  About a third of cancellations were written off as "non-deductible", so public
  reports show a lower figure (4.32% annualised deductible).
- Route 14 breached its 2.0% lost-km cap in **30 of 33** reported periods
  (P7 2023–P13 2025) and its Excess Wait Time target in **27 of 29** periods.
- Timetables on high-frequency routes were padded ("runtime creep") by +2% to +16%
  in the AM peak between Feb 2023 and Feb 2025, while actual journeys still slowed.
- 11 quarterly RTPI accuracy audits (Q1 2023–Q4 2025) are included in full.


## Ask an AI

Point any AI assistant at [`llms.txt`](llms.txt) or https://sumoward.github.io/dublin-ghost-buses/llms.txt — structured data in [`data/`](data/) (JSON/CSV: cases, timeline, complaints, findings), citation rules in [`AI-QUERY.md`](AI-QUERY.md) and [`AGENTS.md`](AGENTS.md). Data landing page: https://sumoward.github.io/dublin-ghost-buses/data.html

## Route comparison graphics (21 December 2026)

All-route charts comparing Dublin Bus routes, built from the FOI data in this
archive: [docs/route-graphics-2026-12-21/](docs/route-graphics-2026-12-21/README.md)
(15 charts as SVG, underlying CSVs, methodology and rebuild scripts).

- Worst sampled RTPI Ghost+No Show rate (routes with n≥100): **Route 145, 12.7%**
  (35/275); network 2.45%; Route 14 1.55% (10/646, rank 29/42) — street audits
  flatter Route 14 versus its lost-km record.
- 25 routes failed punctuality in every assessed period; Routes 27, 145 and 15
  failed the lost-km standard in 100% of periods; Route 14 failed lost km in
  23/26 periods (mean 4.18%, 6th worst) and EWT in 24/26.

Caveats: RTPI figures are sampled stops only (20–24 stops/quarter, 11 quarters,
Q2 2024 missing), not a census of cancellations; only 42 of 112 audited routes
have n≥100 and are rankable — sample sizes and min-n flags are in the CSVs.
Ghost = bus arrived but never appeared on RTPI; No Show = appeared then vanished.

![Worst RTPI ghost/no-show routes](docs/route-graphics-2026-12-21/09_rtpi_ghost_noshow_worst20_routes.svg)

![Lost-km failures by route](docs/route-graphics-2026-12-21/13_lost_km_failure_worst20_routes.svg)

## Quick start

- **Journalists / TDs:** read the dossier executive summary, then
  [wiki/Key-Findings.md](wiki/Key-Findings.md) and [wiki/Timeline.md](wiki/Timeline.md).
- **Researchers:** start with [wiki/Data-Guide.md](wiki/Data-Guide.md) — what each
  dataset is, its provenance, and how to recompute the headline figures.
- **Everyone:** [wiki/FAQ.md](wiki/FAQ.md) and [wiki/Glossary.md](wiki/Glossary.md).

## Contents

| Folder | What is in it |
|---|---|
| `00_Master_Dossier_and_Drafts/` | Master collated dossier (md/pdf/docx), draft letters to TDs, media and the Information Commissioner, pack index |
| `01_FOI_Decisions_and_Schedules/` | NTA decision letters, internal review decisions, schedules of records for FOI 2026-0030, -0042, -0060, -0061, -0076 |
| `02_NTA_Performance_and_Runtime_Data/` | Route 14 lost-km and Excess Wait Time workbooks, running-times export, NTA reliability/punctuality reports |
| `03_NTA_Quarterly_RTPI_Audits_2023-2025/` | All 11 quarterly Tracsis RTPI audit workbooks released under FOI 2026-0060 |
| `03_RTPI_Audit_Summary_2023-2025/` | Summary analysis of the 11 audits (from the Press & TD starter pack) |
| `04_TD_Survey_and_Original_Google_Docs/` | Shay Brennan TD "Left Waiting" survey (852 respondents), original campaign documents as PDFs |
| `05_Email_Correspondence_Archive/` | 32 email threads: NTA FOI unit, Information Commissioner, TDs, Dublin Bus via TDs, school correspondence |
| `wiki/` | Wiki pages ready to publish to the GitHub wiki (see below) |
| `docs/` | GitHub Pages-ready landing page |

Full file list with sizes and SHA-256 hashes: [MANIFEST.md](MANIFEST.md).

## Searching

- On GitHub: use code search in this repo (Markdown and text are indexed; PDFs and
  spreadsheets are not full-text indexed — clone for those).
- Locally: `git grep -i "ghost"`, or `grep -ri "6.49" .` after cloning.
- Spreadsheets: open the `.xlsx` workbooks in `02_` and `03_` folders; sheet names
  and period labels (P1–P13, quarters) are documented in the Data Guide.

## Provenance

Compiled 8 December 2026 from two packs Brian assembled:
`NTA_Dublin_Bus_Complete_Evidence_Pack_2026-12-08.zip`
(SHA-256 `f8de2fbfe216a31d4660825232c6fe128f8781791e1e3e2b7ebd937a625f4e3d`) and
`NTA_Dublin_Bus_Press_and_TD_Starter_Pack_2026-12-08.zip`
(SHA-256 `31518f2790a74162819f0253b34f0f3d5831ff51554be471cd8a577c1c0cb899`).
The starter pack is a subset of the evidence pack plus the RTPI summary in
`03_RTPI_Audit_Summary_2023-2025/`; duplicates were merged, original filenames kept.
FOI releases: 2026-0030, 2026-0042, 2026-0060, 2026-0061, 2026-0076 (NTA).
Note: the 51-record FOI 2026-0076 SFTP bundle referenced in the pack index is not
yet in this repo; adding it before its expiry (17 April 2027) is a known TODO.

## Redactions

Before publication, the following categories were redacted (marked `[REDACTED]`)
throughout, including in PDF, DOCX and spreadsheet text layers: the FOI 2026-0076
SFTP bundle URL/host and password; personal email addresses of family members and
third parties; Brian's work email addresses; a school principal's personal-name
email address (the school's role address remains); two staff mobile numbers; and
the NTA FOI fee payment IBAN. NTA officials' work email addresses and Brian's
campaign email remain, as they are part of the public correspondence record.
No documents were withheld; every file was cleanly redacted and verified.

## How AI was used

AI agents helped collate, cross-reference and draft; Brian directed the campaign and
verified figures against source documents. See
[AI-Lessons-Learned.md](AI-Lessons-Learned.md) for an honest account, including what
AI did **not** verify.

## Licence and citation

Documents and data: [CC BY 4.0](LICENSE) unless a file states otherwise. FOI-released
records remain the copyright of their creators; reuse of public-sector information is
encouraged with attribution. Please cite as: *Brian Ward, Dublin Ghost Buses — NTA /
Dublin Bus Route 14 FOI Archive, github.com/sumoward/dublin-ghost-buses*, with the
FOI reference for the specific record.

## Corrections and contact

Found an error, or are you named in a document and want a correction? Open an issue
or email brian.g.ward@gmail.com. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Wiki

`wiki/` contains pages ready for the GitHub wiki. Once this repo is published and the
wiki is enabled in repo settings (creating the first page in the web UI creates the
`.wiki.git` repo), push the contents of `wiki/` to
`https://github.com/sumoward/dublin-ghost-buses.wiki.git`.
