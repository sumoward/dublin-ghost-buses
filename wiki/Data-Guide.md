# Data Guide — how to search and verify

## Datasets
- `02_NTA_Performance_and_Runtime_Data/`: Route 14 lost km (P1–P13 2025), Excess Wait
  Time (P1–P9 2025), running-times export Feb 2023–Feb 2025, NTA punctuality/reliability
  reports Q3 2023–Q2 2025.
- `03_NTA_Quarterly_RTPI_Audits_2023-2025/`: 11 Tracsis audit workbooks, Q1 2023–Q4 2025
  (Q2 2024 omitted from FOI 2026-0060 release; listed in FOI 2026-0076 schedule).
- `03_RTPI_Audit_Summary_2023-2025/`: computed summary across the 11 audits.

## Verify the headlines
- **6.49%:** `Record 1 - Route 14 Lost KMs P1-13 2025.xlsx` — actual lost km /
  scheduled km for 2025; compare deductible column for the public figure.
- **Breach counts:** period tables in the dossier vs the workbooks above.
- **Runtime creep:** `Running Times Export...xlsx` — planned vs actual by route/period.
- **Ghost observations:** audit workbooks' Correct/Incorrect/Ghost/No Show counts;
  summary in `03_RTPI_Audit_Summary_2023-2025/`.

## Search
Clone and `git grep -i term`, or GitHub code search for text/Markdown. PDFs/spreadsheets
need local tools (`pdftotext`, LibreOffice/Excel).
