# Glossary

Plain-language definitions for the jargon in this archive. Findings:
[[Key-Findings]]. Data: [[Data-Guide]].

## The passenger experience

- **Ghost bus:** a bus shown counting down on real-time displays (TFI Live app
  or on-street sign) that disappears without arriving. The TFI Contact Centre
  logs complaints under the category "Ghost Bus/No show bus" — 6,656 cases in
  the year to February 2026.
- **No Show** (audit term): a bus that appeared on real-time information and
  vanished without arriving — the classic ghost bus. Weighted 1.0 (full error)
  in RTPI audits.
- **Ghost** (audit term): a bus that arrived physically but never appeared on
  real-time information. Weighted 0.5 in RTPI audits. Note the audit sense is
  the opposite of the commuter sense.
- **Incorrect** (audit term): real-time information shown but wrong (e.g.
  materially inaccurate prediction). Weighted 1.0.
- **Correct** (audit term): real-time information matched the bus that arrived.

## Systems and bodies

- **NTA:** National Transport Authority — regulates and contracts Dublin bus
  services, owns the FOI records in this archive.
- **TFI:** Transport for Ireland, the NTA's public-transport brand.
- **TFI Live:** the TFI real-time app/website showing predicted arrivals.
- **RTPI:** Real Time Passenger Information — the prediction feed behind TFI
  Live and on-street signs. Dublin Bus's AVL server sends predictions via API;
  the NTA says displays show this data "verbatim".
- **AVL:** Automatic Vehicle Location — the GPS tracking on buses that feeds
  RTPI. "AVL technical issues" have caused days to be excluded from official
  performance reports.
- **DMS:** the data management system NTA staff referenced internally for
  extracting performance data (see dossier Inconsistency 12).
- **Tracsis:** the contractor that carries out quarterly RTPI street audits
  for the NTA.
- **PSO contract:** Public Service Obligation contract under which Dublin Bus
  operates routes (Direct Award) in return for state funding, with
  performance standards and financial deductions.
- **BusConnects:** the NTA's Dublin bus network redesign programme (spine
  routes such as E1, E2, S6, S8).
- **OIC:** Office of the Information Commissioner — reviews FOI decisions
  after internal review.
- **TD:** Teachta Dála, member of Dáil Éireann. Several Dublin Rathdown TDs
  made representations in this campaign.

## Performance measures

- **Lost km:** scheduled kilometres not operated (cancelled trips, curtailed
  trips). The core reliability measure.
- **Actual lost km:** all cancelled kilometres passengers experienced —
  6.49% on Route 14 in 2025.
- **Deductible lost km:** the subset that counts toward contractual penalties
  after exceptions are excused — 4.32% in 2025. This is the figure public
  reports publish.
- **Non-deductible / excused km:** cancellations written off under contract
  exceptions (33.5% of Route 14 cancellations in 2025; 60.3% in P13).
- **MPS:** Minimum Performance Standard. Route 14: deductible lost km ≤ 2.0%.
- **EWT (Excess Wait Time):** for high-frequency routes, the average extra
  time passengers wait beyond the scheduled headway, assuming random arrival
  at stops. Route 14 target: ≤ 1.40 minutes. The random-arrival assumption is
  contested in this archive (dossier Inconsistency 11).
- **Headway:** the scheduled gap between consecutive buses on a route.
- **High-frequency route:** defined inconsistently in NTA documents — every
  12 minutes or better in the Punctuality Report, every 15 minutes or less in
  an FOI decision letter (Inconsistency 13). Measured by EWT rather than
  timetable punctuality.
- **Punctuality:** for low-frequency routes, the share of departures within
  the permitted window (e.g. Route 74 standard 80%, Route 116 standard 70%).
- **Runtime creep:** timetables progressively padded with extra minutes
  (+2% to +16% AM peak, Feb 2023–Feb 2025), lengthening scheduled journeys
  and flattering punctuality metrics while actual journeys still slow.
- **Period (P1–P13):** the thirteen 4-week reporting periods in a PSO
  contract year. "P10 2025" is the tenth such period of 2025.
- **Deduction:** money withheld from the operator's period payment for missing
  performance standards (e.g. 0.2% of Maximum Period Payment per 0.1 min EWT
  breach, per the published Punctuality Report).

## FOI law

- **FOI:** Freedom of Information Act 2014 — the right to request records from
  public bodies such as the NTA.
- **Schedule of records:** the list accompanying an FOI decision, itemising
  each record and whether it was granted, part-granted or refused.
- **Internal review:** the first appeal stage, decided by a more senior
  official; €30 fee (the payment-method barrier in this campaign). OIC review
  follows if still refused.
- **s.15(1)(a):** refusal ground — the record does not exist or cannot be
  found. Used for ghost-bus, AVL-failure and EFT-planning records here.
- **s.30(1)(a):** refusal ground — release could prejudice audits,
  investigations or functions. Used to withhold provisional Route 14 data;
  usage spiked eightfold in early 2026 (FOI 2026-0061).
- **s.36(1)(b):** refusal ground — commercially sensitive information. Used
  for early-departure deduction logs in FOI 2026-0060.
- **EFT:** Electronic Funds Transfer — the payment method the NTA only began
  accepting for internal-review fees on 25 February 2026.
