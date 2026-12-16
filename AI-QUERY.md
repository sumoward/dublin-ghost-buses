# AI-QUERY.md — Querying this archive with an AI

Yes — this archive is designed to be questioned. Three ways, easiest first:

## 1. Point any AI at llms.txt (no setup)
Give your assistant this URL and ask away:
`https://sumoward.github.io/dublin-ghost-buses/llms.txt`
(or the raw repo copy). It links the machine-readable datasets and key docs.
For one-shot full context: `llms-full.txt` (key markdown concatenated).

Example prompts:
- "Using only this archive, why does the campaign say 'ghost bus' is an NTA term? Cite records."
- "What did FOI 2026-0042 refuse, and what did FOI 2026-0076 release four days before its review?"
- "Recompute Route 14's 2025 actual vs deductible lost km from the cited workbook."
- "What is NOT in this repo yet, and what expires 17 April 2027?"

## 2. Static JSON/CSV endpoints (GitHub Pages, no key, CORS-friendly)
Base: `https://sumoward.github.io/dublin-ghost-buses/data/`
- `index.json` — catalogue, schemas, as_of dates
- `cases.json` / `cases.csv` — five FOI cases: subject, dates, outcome, withheld, next step
- `timeline.json` / `timeline.csv` — dated events with source files
- `complaints.json` / `complaints.csv` — complaint aggregates (6,656 headline; survey figures)
- `findings.json` — headline findings, each with source_files + FOI ref
Raw fallback: `https://raw.githubusercontent.com/sumoward/dublin-ghost-buses/main/data/<file>`

These are static files regenerated from the wiki/dossier — not a live API. Check `as_of` in each file.

## 3. Clone + grep / MCP (power users)
`git clone https://github.com/sumoward/dublin-ghost-buses` then `git grep -i ghost`.
Markdown/text is full-text; PDFs/spreadsheets need local tools.
Optional MCP server spec: `mcp/README.md` (read-only tools over data/*.json + repo search).

## Citation rules
Cite: *Brian Ward, Dublin Ghost Buses — NTA / Dublin Bus Route 14 FOI Archive,
github.com/sumoward/dublin-ghost-buses*, plus FOI reference + file path for the
specific record. Distinguish NTA records from campaign findings. Verify figures
against raw workbooks before republication.

## Known gaps (do not hallucinate around these)
- FOI 2026-0076 51-record bundle NOT yet in repo (decision + schedule only); access expires 17 Apr 2027.
- Q2 2024 RTPI audit omitted from FOI 2026-0060 release (listed in 2026-0076 schedule Record 006).
- Q4 2025 EWT and P1 2026 data withheld under s.30(1)(a) in FOI 2026-0030.
- PDFs/XLSX are not full-text indexed on GitHub; JSON summaries are derived, not primary.
