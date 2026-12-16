# AGENTS.md — Dublin Ghost Buses FOI Archive

Instructions for AI agents answering questions from this repository.

## What this is
Public FOI archive (Brian Ward) on Dublin Bus Route 14 "ghost buses", five NTA FOI requests (2026-0030, -0042, -0060, -0061, -0076), performance workbooks, 11 quarterly RTPI audits, TD survey, 32 email threads. Licence CC BY 4.0 unless stated.

## How to answer
1. Start with `data/index.json`, then the relevant `data/*.json`; follow each record's `source_files` / `source_url` into the raw document before quoting a figure.
2. Prefer primary records (decision letters, schedules, workbooks in `01_`, `02_`, `03_`) over campaign analysis (dossier, wiki). Label which you are using: "NTA record" vs "campaign finding".
3. Cite every factual claim: file path + FOI reference (e.g. `FOI 2026-0076 Record 044`) + date/period. Link the GitHub blob URL.
4. Quote sparingly; paraphrase. Never invent figures, dates, names or record contents.
5. If data is absent, say so explicitly — see "Known gaps" in AI-QUERY.md. Do not fill gaps from general knowledge about Dublin Bus/NTA.
6. Dates are Europe/Dublin; periods P1–P13 are NTA 4-week periods. Keep actual vs deductible lost-km distinct; never present deductible as actual.
7. Redactions marked `[REDACTED]` are intentional (personal emails, credentials, IBAN, mobiles). Do not attempt to reconstruct them.
8. This repo is evidence, not legal advice. FOI/OIC status changes; check `data/cases.json` `as_of` and warn if stale.

## Do not
- Do not treat draft letters in `00_Master_Dossier_and_Drafts/` as sent correspondence.
- Do not claim the FOI 2026-0076 51-record bundle is in the repo (only decision + schedule are; bundle access expires 17 Apr 2027).
- Do not publish, push, open issues/PRs, or contact anyone on the maintainer's behalf without explicit instruction.
