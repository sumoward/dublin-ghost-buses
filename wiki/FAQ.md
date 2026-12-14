# FAQ

For journalists, TDs, researchers and commuters. Start with [[Home]] and
[[Key-Findings]]; verify with [[Data-Guide]].

## About the archive

**Is this official?**
No. It is a citizen-compiled archive of FOI-released records and campaign
documents, put together by Brian Ward. The NTA and Dublin Bus are not
affiliated and have not endorsed it. Where the archive quotes them, it quotes
their own decision letters, reports and correspondence, included in full.

**Why publish raw data instead of just a report?**
Because verification is credibility. A PDF dossier asks to be believed; a
cloneable repo with the workbooks, decision letters and correspondence lets
any journalist or researcher recompute the figures and check the quotes.
That is the point of the exercise.

**Are the figures verified?**
They are campaign findings computed from the FOI-released data, which is
included so you can recompute them ([[Data-Guide]] shows how). AI agents
helped collate and cross-reference but did not independently verify figures
against primary sources beyond this archive — see [[AI-and-This-Archive]].
One figure, the 6,656 ghost-bus cases, currently rests on the FOI 2026-0076
schedule and decision letter; the underlying log is in the pending 51-record
bundle and is flagged as such wherever cited.

**What is redacted, and why?**
Personal email addresses, staff mobile numbers, a payment IBAN and the FOI
bundle credentials, marked `[REDACTED]` including in PDF/spreadsheet text
layers. Officials acting in public roles are named as in the records, and
their work contact details remain as part of the public correspondence
record. No documents were withheld.

**I am named in a document and want a correction.**
Open an issue on the repo or email brian.g.ward@gmail.com. Factual corrections
with sources are welcome and will be credited; privacy concerns from private
individuals will be reviewed promptly. See `SECURITY.md` in the repo.

## Using the material

**Can I reuse this?**
Yes — CC BY 4.0 for the compilation (dossier, wiki, summaries). FOI-released
records remain their creators' copyright; reuse of public-sector information
is encouraged with attribution and the FOI reference.

**How do I cite it?**
Brian Ward, *Dublin Ghost Buses — NTA / Dublin Bus Route 14 FOI Archive*,
github.com/sumoward/dublin-ghost-buses, plus the FOI reference for the
specific record (e.g. "FOI 2026-0030 Record 1").

**I'm a journalist on deadline. What do I read first?**
The dossier executive summary (`00_Master_Dossier_and_Drafts/`), then
[[Key-Findings]]. The three most citable numbers: 6,656 ghost-bus complaints
in a year; 6.49% of Route 14 km cancelled in 2025 vs a 2.0% cap (4.32%
published); timetables padded up to +16% while journeys slowed. Verify each
against the workbook named beside it before publishing, and put the findings
to the NTA and Dublin Bus for response.

**I'm a TD or researcher. Where are the parliamentary hooks?**
[[Timeline]] for the chronology, [[FOI-Requests]] for decision-by-decision
detail, dossier §2 for the 15 documented inconsistencies and §5 for suggested
questions (publish actual vs deductible lost km; TFI Live scheduled-default
removal date; runtime-creep assessment). The *Left Waiting* survey's 58
actions are in `04_TD_Survey_and_Original_Google_Docs/`.

**Can I search inside the PDFs and spreadsheets?**
Not via GitHub search — clone the repo and use local tools (`pdftotext`,
LibreOffice, Python). [[Data-Guide]] has the recipes.

## The issues

**Is a "ghost bus" a real, measured thing?**
Yes, under two names. Tracsis audits classify **No Show** (on RTPI, never
arrived) and **Ghost** (arrived, never on RTPI) every quarter, and the TFI
Contact Centre logs "Ghost Bus/No show bus" complaints — 6,656 in the year to
February 2026. See [[Glossary]].

**Why do official reports look better than passengers' experience?**
Three documented reasons: public reports publish only *deductible* lost km,
excusing a third of cancellations (60% in the worst period); timetables have
been padded (runtime creep), flattering punctuality; and the EWT metric
assumes passengers arrive randomly rather than using TFI Live — an assumption
the NTA holds no records to support. Detail: [[Key-Findings]] §§2–4.

**What does the campaign want?**
Honest reporting and a reliable service: publish actual lost km alongside
deductible; fix TFI Live so buses that aren't tracking don't count down as if
they were; assess and explain runtime creep; and meet the contractual
standards Route 14 has breached in 30 of 33 periods.

**How can I help, or run my own FOI campaign?**
Share the repo, cite the records, ask your TDs the dossier §5 questions.
For your own requests: ask for datasets, periods and formats, not narrative
answers; keep everything structured; expect internal reviews. Method and
lessons: [[FOI-Requests]] and [[AI-and-This-Archive]].
