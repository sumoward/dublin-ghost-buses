# AI and This Archive

How AI agents were used in the Route 14 ghost-bus campaign and in building
this repository — what they did, what they did not do, and lessons for other
civic campaigners. The full account is in
[`AI-Lessons-Learned.md`](https://github.com/sumoward/dublin-ghost-buses/blob/main/AI-Lessons-Learned.md)
in the repo root; this page summarises it.

## What AI agents did

- **Collation:** gathered 32 email threads, five FOI case files, decision
  letters, schedules of records, performance workbooks and 11 quarterly RTPI
  audits from Gmail and Google Drive into two structured evidence packs (a
  complete pack and a press/TD starter pack).
- **Cross-referencing:** matched claims across documents — decision-letter
  statements vs schedules of records vs the data actually released — producing
  the dossier's inconsistency analysis (15 documented inconsistencies; see
  [[Key-Findings]] §7).
- **Quantitative summarisation:** computed period-by-period breach counts and
  actual-vs-deductible lost-km gaps from the released workbooks, and
  summarised the 11 RTPI audits ([[Data-Guide]] shows how to recompute).
- **Drafting:** first drafts of letters to TDs, media editors and the
  Information Commissioner, and of the repo README, wiki and guides.
- **Repo construction:** inventory, de-duplication of the two packs, a
  manifest with SHA-256 hashes, a privacy scan before publication, and
  best-practice scaffolding (licence, contributing guide, issue templates).

## What AI did not do — human verification

- AI did **not** independently verify the headline figures against primary
  sources beyond the documents in this archive. The figures are campaign
  findings from FOI data; the raw workbooks are published precisely so anyone
  can recompute them.
- Brian chose the FOI strategy, wrote or approved every external letter,
  decided what to publish, and is responsible for the campaign's claims.
- Privacy and legal-risk calls — what to redact, what to publish — are human
  decisions. The AI scan flags; the human decides. (It flagged, among other
  things, live bundle credentials and personal email addresses in the email
  archive; all were redacted before publication.)

## Lessons for civic campaigners

1. **Ask for records, not answers.** FOI requests specifying datasets,
   periods and formats produce reusable evidence; narrative questions produce
   narrative replies. See [[FOI-Requests]].
2. **Keep everything, structured.** A dated folder per FOI, with decision
   letters and schedules, makes cross-referencing possible months later.
3. **Use AI for collation and inconsistency-spotting, not for truth.** Agents
   are excellent at "these two documents disagree" and weak at knowing which
   is right.
4. **Publish the raw data.** A cloneable repo beats a PDF dossier:
   journalists and researchers can verify, and verification is credibility.
5. **Scan before you publish.** Email archives contain other people's
   addresses, signatures and occasionally credentials. Flag and decide before
   anything goes public — and redact before the first push, because git
   history is public.
6. **Delegate hunches, not specs.** "Please do investigate X" produced better
   agent work than tightly specified tasks — always with a human checking the
   output against sources before it leaves the building.

## A note on honesty

This page exists because the archive asks the NTA for honest reporting, and
holds itself to the same standard. Where a figure rests on a schedule rather
than the underlying record (the 6,656 ghost-bus cases, pending the FOI
2026-0076 bundle), the wiki says so. Where AI drafted text, a human approved
it. Corrections are welcome via repo issues or brian.g.ward@gmail.com.
