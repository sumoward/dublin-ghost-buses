# Data Guide — datasets, search, verification, citation

How to find things in this archive and recompute every headline figure from
the raw records. Findings: [[Key-Findings]]. Provenance of each release:
[[FOI-Requests]]. Terms: [[Glossary]].

## The datasets

### `02_NTA_Performance_and_Runtime_Data/`

| File | What it is | Source |
|---|---|---|
| `Record 1 - Route 14 Lost KMs P1-13 2025.xlsx` | Planned / operated / actual lost / deductible lost km by 4-week period, full-year 2025 | FOI 2026-0030 |
| `Record 2 - Route 14 EWT P1-9 2025.xlsx` | Excess Wait Time by period, 2025 P1–P9 (P10–P13 withheld) | FOI 2026-0030 |
| `Dublin Bus Route 14 - Lost KM performance reports Period 1-9 2025.xlsx` | Earlier P1–P9 lost-km release | FOI 2026-0030 |
| `Copy of Dublin Bus Route 14 - EWT performance reports Period 1-9 2025.xlsx` | Earlier P1–P9 EWT release | FOI 2026-0030 |
| `Running Times Export - Dublin Bus high frequency routes February - 2023-2025.xlsx` | Planned vs actual AM-peak running times by route, Feb 2023 vs Feb 2025 | FOI 2026-0060 |
| `Q3-2023-to-Q2-2025-Dublin-Bus-Performance-Report-Reliability.pdf` | NTA published reliability report (deductible lost km only) | NTA publication |
| `Q3 2023 to Q2 2025 Dublin Bus Performance Report - Punctuality.pdf` | NTA published punctuality/EWT report, incl. deduction formulas | NTA publication |
| `Q3-2023-to-Q2-2025-Dublin-Bus-Punctuality-Report-Route-by-Route.pdf` | Route-by-route punctuality (Routes 74, 116 etc.) | NTA publication |

### `03_NTA_Quarterly_RTPI_Audits_2023-2025/`

Eleven Tracsis quarterly street-audit workbooks, Q1 2023–Q4 2025
(`3743-IRE` … `3964-IRE`), released under FOI 2026-0060. Each records
stop-level observations classified Correct / Incorrect / Ghost / No Show, with
summary sheets; later workbooks are ~6 MB due to embedded screenshots
(including copy-pasted April 2024 comment sheets — see dossier Inconsistency
13). **Q2 2024 (`3844-IRE`) is missing** from this release; it is listed in
the FOI 2026-0076 schedule and pending addition with that bundle.

### `03_RTPI_Audit_Summary_2023-2025/`

`NTA_RTPI_11_Quarter_Audit_Analysis_2023-2025.md` — computed summary across the
11 audits: quarterly totals, arrival-time summary, Stop 2848 (Broadford Road)
local analysis, every non-correct Route 14 / Stop 2848 observation, and
Tracsis dispute comments. Start here before opening the raw workbooks.

### Documents and correspondence

- `00_Master_Dossier_and_Drafts/` — the collated dossier (md/pdf/docx; the md
  is the searchable master), draft letters to TDs/media/OIC, pack index.
- `01_FOI_Decisions_and_Schedules/` — decision letters, internal review
  decisions, schedules of records, s.30(1)(a) usage logs (`.xlsm`).
- `04_TD_Survey_and_Original_Google_Docs/` — *Left Waiting* survey report and
  the six original campaign documents as PDFs.
- `05_Email_Correspondence_Archive/` — 32 dated email threads in Markdown.
- `MANIFEST.md` — every file with size and SHA-256; use it to verify your
  clone is complete and unaltered.

## Verify the headlines yourself

1. **6.49% actual lost km (2025):** open `Record 1 - Route 14 Lost KMs P1-13
   2025.xlsx`; sum actual lost km (75,985.20) ÷ planned km (1,170,297.63).
   Compare the deductible column total (50,549.5 km, 4.32%) — that is the
   figure in the public Reliability Report PDF. The difference (25,435.7 km)
   is the "non-deductible" excused share. Period table: dossier §4.1.
2. **30/33 and 27/29 breach counts:** period tables in dossier §4.2 against
   the workbooks above and the published reports. Standards: deductible lost
   km ≤ 2.0%; EWT ≤ 1.40 min.
3. **Runtime creep:** `Running Times Export...xlsx` — planned vs actual AM-peak
   duration by route/direction, Feb 2023 vs Feb 2025. Dossier §4.3 table.
4. **Ghost / No Show observations:** summary counts in
   `03_RTPI_Audit_Summary_2023-2025/`, then the raw audit workbooks'
   Correct/Incorrect/Ghost/No Show columns. Dossier §4.4.
5. **6,656 complaints:** FOI 2026-0076 schedule Record 044
   (`01_.../Schedule of Records - FOI 2026-0076.pdf`); the underlying log is in
   the pending 51-record bundle — until it lands, this figure rests on the
   schedule and decision letter, and is flagged as such.
6. **s.30(1)(a) spike:** count uses in the 2024/2025 `.xlsm` logs in `01_.../`
   (5 of 598, 2023–2025) against early-2026 decisions in the same folder.

## Searching

- **On GitHub:** code search indexes Markdown/text (dossier, emails, wiki) —
  try `ghost`, `6.49`, `s.30(1)(a)`, a route number, an FOI reference. PDFs
  and spreadsheets are **not** full-text indexed on GitHub.
- **Locally (recommended):** clone, then `git grep -in "ghost"`,
  `grep -rin "deductible" --include="*.md" .`, etc.
- **PDFs:** `pdftotext file.pdf - | grep -i term` (poppler), or any PDF reader
  search. Decision letters are text PDFs.
- **Spreadsheets:** LibreOffice/Excel; for scripted checks, Python
  (`openpyxl`/`pandas`) reads the `.xlsx` workbooks directly. Note the
  misnamed "Route 15" tab in the FOI 2026-0030 lost-km workbook — the data is
  Route 14 (dossier Inconsistency 13).
- **Email archive:** filenames start with the thread date (`2026-02-23_...`),
  so directory listing is a chronology; see also [[Timeline]].

## File formats and integrity

Markdown (dossier, emails, wiki), PDF (decisions, reports, survey), DOCX
(dossier, two FOI letters), XLSX/XLSM (performance, audits, FOI logs), TXT
(indexes/notes). `MANIFEST.md` lists SHA-256 for every file as published,
after the redactions described in the README. Personal data was redacted
before publication, including in PDF/DOCX/XLSX text layers; `[REDACTED]`
markers show where.

## Citing

Cite the archive plus the specific record, e.g.:

> Brian Ward, *Dublin Ghost Buses — NTA / Dublin Bus Route 14 FOI Archive*,
> github.com/sumoward/dublin-ghost-buses — FOI 2026-0030 Record 1, Route 14
> Lost KMs P1–P13 2025.

Licence: CC BY 4.0 for the compilation; FOI-released records remain their
creators' copyright, reuse with attribution. If you recompute a figure and
disagree, open an issue with your workings — corrections are welcome
(see [[FAQ]]).
