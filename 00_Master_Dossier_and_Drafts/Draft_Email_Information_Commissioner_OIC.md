Dear Office of the Information Commissioner,

I am writing to raise serious, documented concerns regarding the National Transport Authority's (NTA) handling of five related Freedom of Information (FOI) requests submitted by me between January and March 2026 concerning Dublin Bus Route 14, TFI Live real-time passenger information ("ghost buses"), and network performance:

- **FOI 2026-0030** (submitted 21 Jan 2026; Initial Decision 19 Feb 2026 by Breandán Meskell; Internal Review 12 Mar 2026 by [NTA Official])
- **FOI 2026-0042** (submitted 21 Jan 2026; Initial Decision 4 Feb 2026 by [NTA Official]; Internal Review 21 Apr 2026 by Philip L'Estrange)
- **FOI 2026-0060** (submitted 23 Feb 2026; Decision 23 Apr 2026 by [NTA Official])
- **FOI 2026-0061** (submitted 23 Feb 2026; Decision 13 Mar 2026 by [NTA Official])
- **FOI 2026-0076** (created 26 Mar 2026 from my 19 Mar 2026 correspondence; Decision 17 Apr 2026 by [NTA Official])

I am submitting this correspondence to request that the Commissioner examine these systemic practices and procedures under **Section 44 of the Freedom of Information Act 2014**, particularly concerning the NTA's compliance with **Section 11(2)** (duty to give reasonable assistance), **Section 15(1)(a)** (claims that records do not exist), **Section 30(1)(a)** (functions and negotiations of FOI bodies), and **Section 36(1)(b)** (commercially sensitive information). I also note that, because several of these cross-request contradictions only became fully clear when collating all five FOI responses and their underlying Excel datasets together, I would welcome your guidance on whether reasonable grounds exist under **Section 22(4)(b)** for a late review of any individual decisions, or whether the matter is best addressed through your oversight powers.

Below is a summary of the specific, verifiable inconsistencies documented in the NTA's own decision letters, schedules of records, released spreadsheets, and internal emails.

---

### 1. "Ghost Buses" & TFI Live: Semantic Refusals, Internal Contradictions, and Failure to Assist (Section 11(2) & Section 15(1)(a))

- **Initial Refusal & Terminology Denial (`FOI 2026-0042`, 4 Feb 2026):** My request sought records discussing defects and "ghost bus" occurrences in TFI Live and metrics assessing TFI Live accuracy on Route 14. Decision-maker [NTA Official] refused Parts 2 and 3 in full under Section 15(1)(a), asserting that *"ghost bus" is a term used in the media and not a technical term used by NTA*, that zero relevant records existed, and that there was *"nothing wrong with how the TFI Live app is working"*.
- **Direct Contradiction by NTA's Own Director:** In internal NTA emails accidentally released to me inside `FOI 2026-0030` (dated 26 Jan 2026), Director **[NTA Official]** explicitly stated in relation to my request: *"Item two will [have records]."*
- **Direct Contradiction by NTA's Own Audits & CRM Database (`FOI 2026-0060` & `FOI 2026-0076`):**
  - Every single quarterly RTPI accuracy audit spreadsheet commissioned by the NTA from Tracsis (`3743-IRE` through `3964-IRE`, released in `FOI 2026-0060` and `FOI 2026-0076`) literally uses **`Ghost`** and **`No Show`** as official column headers and error-weighting categories (weighting `Ghost = 0.5`, `No Show = 1.0`).
  - On 17 April 2026 (`FOI 2026-0076`, Schedule Record `044`), [NTA Official] himself released a TFI Contact Centre report showing **6,656 customer cases** logged between 1 March 2025 and 23 February 2026 under the exact category **"Ghost Bus/No show bus"**, alongside TFI Live Change Requests (`change_request_1`, `change_request_2`, `TISS Apps Change Requests`) and two technical specification documents authored/reviewed by [NTA Official] (`NTA-NGAVL-TFI Live DB Scheduled Trips v00b` and `v02 Bhi`) specifically addressing the removal of misleading "scheduled" trip defaults from TFI Live.
- **Affirming a Non-Existence Refusal Four Days After Releasing the Records (`FOI 2026-0042` Internal Review, 21 Apr 2026):** Four days *after* [NTA Official] had already released those TFI Live change requests, scheduled-trip specs, and 6,656 ghost-bus cases in `FOI 2026-0076`, Internal Reviewer Philip L'Estrange formally **affirmed** the Section 15(1)(a) refusal on `FOI 2026-0042` by applying a hyper-literal reading of the phrase *"within the TFI Live app"*, explaining away Mr Higgins's 26 January comment as having "inadvertently" missed those words, while simultaneously admitting NTA *does* hold defect/ghost-bus and RTPI records and offering them *"outside of the formal FOI process"*. Rather than providing reasonable assistance under Section 11(2) at the outset, the NTA relied on narrow semantics to force multiple rounds of requests and appeal fees.

---

### 2. Contradictory Claims on RTPI Accuracy Measurement & Silent Omission of Q2 2024 Data (`FOI 2026-0042`, `2026-0060`, `2026-0076`)

- **The "Verbatim Feed" Paradox:** In `FOI 2026-0042` (4 Feb 2026), [NTA Official] explained that Dublin Bus's AVL server pushes predicted arrival times via API to **both** the TFI Live app and on-street RTPI signs, *"which just displays this data verbatim, i.e. without modification"*. Yet in both `FOI 2026-0042` and `FOI 2026-0076`, the NTA insisted it *"does not measure"* TFI Live RTPI accuracy—while simultaneously commissioning quarterly Tracsis audits of that exact verbatim feed (14,459 observations across 11 released quarters, including 646 observations on Route 14 and 134 at Broadford Road, Stop 2848).
- **Silent Omission of an Existing Record Between Two FOI Schedules Six Days Apart:** On 17 April 2026 (`FOI 2026-0076` Schedule of Records), [NTA Official] listed **12** quarterly RTPI Excel workbooks covering Q1 2023–Q4 2025, explicitly including **Record `006`: `/2024/3844-IRE RTPI Dublin Bus Data Q2 2024 Final.xlsx`**. Just six days later, on 23 April 2026 (`FOI 2026-0060`), [NTA Official] purported to grant my request for 2023–2025 RTPI accuracy data in full but released only **11** files—**silently omitting Q2 2024** without listing it on the Schedule or issuing any refusal. Notably, all six subsequent workbooks (Q3 2024–Q4 2025) contain a copy-pasted `Tracsis Comments` sheet from 9–18 April 2024 confirming that the Q2 2024 audit took place (and documenting 11 disputed Ghost/Incorrect observations where Tracsis produced CCTV screenshots refuting operator claims).

---

### 3. Direct Self-Contradiction Within a Single Decision Letter: Non-Existent vs. Commercially Sensitive (`FOI 2026-0060`, 23 Apr 2026)

Within the same decision letter issued by [NTA Official] on 23 April 2026:
- **Page 5 (Part 3):** Refused Route 14 early departure counts under **Section 15(1)(a)**, stating: *"The number of early departures on high frequency routes are not recorded."*
- **Pages 6–7 (Part 3[a]):** Refused *"The specific 'Deduction' logs associated with these early departures"* NOT as non-existent under Section 15(1)(a), but under **Section 36(1)(b) (Commercially Sensitive Information)**, stating that *"certain records in connection with part 3 [a]... contain commercially sensitive information"* whose disclosure could cause material financial impact to Dublin Bus.

Records of deduction logs associated with early departures cannot simultaneously fail to exist (Part 3) and exist as commercially sensitive records (Part 3[a]). Furthermore, the NTA's own Punctuality Report PDF attached to the same decision (p. 1) publishes the contractual deduction formulas (0.2% of Maximum Period Payment per 0.1 min EWT breach; 0.2% per 1% Low-Frequency breach), and [NTA Official]'s decision six days earlier (`FOI 2026-0076`, p. 3) stated that *"Details of performance deductions can be found"* on the NTA's website.

---

### 4. Claims of "Zero Records" on AVL Failures & Operator Compliance Contradicted by NTA's Own Published Reports and Schedule (`FOI 2026-0076`, 17 Apr 2026)

- **AVL Failures (`FOI 2026-0076`, Part 2):** [NTA Official] refused all records regarding AVL synchronisation or cancellation-signal failures under **Section 15(1)(a)**, stating no records were found after searches and consultation with the Transport Services Group. However, the NTA's own published Dublin Bus Reliability and Punctuality Reports (also provided in `FOI 2026-0060`) explicitly record at least **five separate dates excluded from KPI calculations *"due to AVL technical issues"***: **18 & 19 January 2024**, **20 April 2024**, **22 April 2024**, and **13 April 2025**. Because exclusions must be submitted by Dublin Bus and formally approved by the NTA, records of AVL technical failures clearly exist. (These exclusions also contradict [NTA Official]'s statement in `FOI 2026-0060`, p. 7, that EWT exclusions occur strictly on a network-wide basis for abnormal external events outside operator control.)
- **Operator Compliance (`FOI 2026-0076`, Part 4 vs. Schedule of Records):** Page 3 of the decision letter states that searches found *"no records of communications with Dublin Bus or other operators regarding their failure to 'cancel the bus off the system'"*. Yet page 3 of the attached Schedule of Records for the exact same FOI, under **`[4] Operator Compliance`**, lists **Record `042`: `Issue log relevant to request (Excel)`**.

---

### 5. Inconsistent & Expanding Use of Section 30(1)(a) to Block Provisional Performance Data (`FOI 2026-0030` & `FOI 2026-0061`)

- **Refusal Ground Contradicted by NTA's Own Actions:** In `FOI 2026-0030` (19 Feb 2026), Breandán Meskell withheld Q4 2025 (P10–P13) and P1 2026 Route 14 Lost KM and EWT data under **Section 30(1)(a)**, treating a routine quarterly contract-review meeting as a statutory "audit/investigation", claiming release would expose confidential *"strategies and methodologies"* (despite linking to public methodology pages in the same letter) and cause a *"detrimental impact on public transport services"*.
- **Released Prior to the Quarterly Meeting & Disclosed Voluntarily by Dublin Bus:** On 12 March 2026, Internal Reviewer [NTA Official] released Q4 2025 Lost KMs (`P10–P13`) **before the Q4 2025 quarterly meeting had even taken place**—undermining the claim that waiting for the meeting was necessary (while continuing to withhold Q4 2025 EWT and P1 2026 figures, and mistakenly writing *"status of Lost KMs is not finalised"* when justifying withholding EWT). Shortly thereafter, Dublin Bus freely disclosed P1 2026 Route 14 Lost KM (97.6% operated / 2.4% lost) and January 2026 EWT compliance directly to local TDs (28 & 30 April 2026)—confirming the data was not sensitive. (Notably, the withheld Q4 2025 figures proved to be Route 14's worst quarter of 2025, with **7.05%–9.32% Actual Lost KMs**.)
- **8-Fold Spike in Section 30(1)(a) Invocations (`FOI 2026-0061`, 13 Mar 2026):** Data released under `FOI 2026-0061` revealed the NTA invoked Section 30(1)(a) only **5 times across 598 FOI requests between 2023 and 2025 (0.84%)** (0 in 2023, 4 in 2024, 1 in 2025), before usage jumped **8-fold to 3 of 43 decided requests (7.0%)** in early 2026.

---

### 6. Procedural & Administrative Handling Concerns (`FOI 2026-0030` & `FOI 2026-0061`)

- **Internal DMS Capability Contradiction & Accidental Disclosure (`FOI 2026-0030`):** In the internal emails inadvertently included with my 19 February 2026 decision (sent under draft filename `FOI2026-0030BrianGWard_ND Suggestions.docx`, with the Route 14 spreadsheet tab mislabelled `Route 15`), NTA officer [NTA Official] noted on 26 January 2026 that *"Diarmuid's team could pull out data for part (1) easily enough from DMS"*, yet peak time-band data was refused on the basis that only aggregate period reports were held—even though the NTA later extracted half-hourly AM peak runtimes (`07:00`–`09:30`) for `FOI 2026-0060`.
- **Internal Review Payment Barriers:** Initial decisions on `FOI 2026-0030` and `FOI 2026-0042` stipulated that the €30 Internal Review fee could only be paid via physical bank draft or postal order. Within 48 hours of my initial email to your Office and submission of `FOI 2026-0061` (23 Feb 2026), the NTA amended its FOI template on **25 February 2026** to accept EFT—while claiming no records existed of EFT planning, omitting the IBAN from letters, and issuing a payment reference too long for Irish online banking fields.

---

### Supporting Documentation & Request

I have collated all five FOI decision letters, schedules of records, leaked internal emails, and supporting NTA datasets in full and can forward any or all of them immediately upon request.

Given the recurring pattern of overly restrictive interpretations, contradictory claims regarding record existence across concurrent requests, inconsistent application of Sections 15(1)(a), 30(1)(a), and 36(1)(b), and apparent failure to comply with Section 11(2)'s duty to assist, I would be grateful if the Office of the Information Commissioner could:

1. Consider these matters under the Commissioner's **Section 44** oversight powers regarding the NTA's FOI practices and procedures; and
2. Advise whether any element of these decisions remains open to formal review or further action by your Office.

Thank you for your time and assistance.

Yours sincerely,

**Brian G. Ward**
Email: [REDACTED_EMAIL]
