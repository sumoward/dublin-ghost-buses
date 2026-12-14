# AI Lessons Learned — running an FOI campaign with AI agents

How AI was used in the Route 14 ghost-bus campaign and in building this repo, what
worked, what needed human verification, and lessons for other civic campaigners.

## What AI agents did

- **Collation:** gathered 32 email threads, five FOI case files, decision letters,
  schedules of records, performance workbooks and 11 quarterly RTPI audits from Gmail
  and Google Drive into two structured evidence packs (complete + press/TD starter).
- **Cross-referencing:** matched claims across documents — e.g. decision-letter
  statements vs schedules of records vs the data actually released — producing the
  dossier's inconsistency analysis (15 documented inconsistencies).
- **Quantitative summarisation:** computed period-by-period breach counts and
  actual-vs-deductible lost-km gaps from the released workbooks, and summarised the
  11 RTPI audits.
- **Drafting:** first drafts of letters to TDs, media editors and the Information
  Commissioner, and of this repo's README, wiki and guides.
- **Repo construction:** inventory, de-duplication of the two packs, manifest with
  hashes, PII scan before publication, and best-practice scaffolding.

## What AI did not do (human verification)

- AI did **not** independently verify the headline figures against primary sources
  beyond the documents in this archive. Figures are campaign findings from FOI data;
  the raw workbooks are included precisely so anyone can recompute them.
- Brian chose the FOI strategy, wrote/approved every external letter, decided what
  to publish, and is responsible for the campaign's claims.
- PII and legal-risk calls (what to redact, what to publish) are human decisions;
  the AI scan flags, the human decides.

## Lessons for civic campaigners

1. **Ask for records, not answers.** FOI requests that specify datasets, periods and
   formats produce reusable evidence; narrative questions produce narrative replies.
2. **Keep everything, structured.** A dated folder per FOI with decision letters and
   schedules makes cross-referencing possible months later.
3. **Use AI for collation and inconsistency-spotting, not for truth.** Agents are
   excellent at "these two documents disagree" and weak at knowing which is right.
4. **Publish the raw data.** A cloneable repo beats a PDF dossier: journalists and
   researchers can verify, and verification is credibility.
5. **Scan before you publish.** Email archives contain other people's addresses,
   signatures and occasionally credentials; flag and decide before anything goes public.
6. **Delegate hunches, not specs.** "Please do investigate X" produced better agent
   work than tightly specified tasks — but always with a human checking the output
   against sources before it leaves the building.
