# Where the time goes: observation report

Corpus: 3,240 files read, 41 duplicates removed, 3,199 canonical messages, 2,436 judged business-relevant. 2,207 cited observations survived verbatim-quote validation (0 were dropped for failing it). Of those, 26 were verbatim but proved nothing (forward banners, bare header lines, mail-server bounces) and were removed by code before counting.

**Recoverable time across ranked opportunities: 17.9 hours/month, $1,519/month at $85/hour.**

Independent semantic audit of 60 random claims (a separate agent re-read each source email): **SUPPORTS 41 / WEAK 17 / WRONG 2 of 60**. See [audit.md](audit.md). Quotes are always verbatim; this audit tests whether each one *supports* the process it is filed under.

Figures cover only the four mailboxes in the corpus, not the whole company. Every number below is computed by code from counted messages and the stated assumptions; every quote is checked against the raw file.

## Ranked opportunities

| # | Process | Messages | Stalls | $/month | Hours/month | Artifact |
|---|---|---:|---:|---:|---:|---|
| 1 | West real-time power scheduling and CAISO settlement | 191 | 47 | $444 | 5.2 | [West Real-Time Schedule Checkout and Settlement Checklist](artifacts/P09.md) |
| 2 | Deal ticket entry, extension and correction in Sitara | 402 | 109 | $259 | 3.0 | [Sitara Deal Change Request: Intake Form](artifacts/P01.md) |
| 3 | Meter volume reconciliation and allocation | 202 | 57 | $191 | 2.2 | [Meter Variance Open-Items Tracker](artifacts/P03.md) |
| 4 | Gas nominations, pathing and transport contract changes | 225 | 32 | $140 | 1.6 | [Nomination and Pathing Change Checklist (Gas Day and First-of-Month)](artifacts/P04.md) |
| 5 | Trading book, curve and mapping administration | 174 | 15 | $94 | 1.1 |  |
| 6 | Counterparty price, invoice and imbalance disputes | 123 | 26 | $91 | 1.1 |  |
| 7 | Daily P&L, position and credit reporting | 90 | 23 | $89 | 1.0 |  |
| 8 | Pipeline capacity, flow and volume reports | 71 | 8 | $64 | 0.8 |  |
| 9 | System access, outage and migration support | 134 | 19 | $47 | 0.6 |  |
| 10 | Meetings, training, staffing and desk coverage | 220 | 10 | $39 | 0.5 |  |
| 11 | Expense, time, survey and performance review submissions | 104 | 20 | $39 | 0.5 |  |
| 12 | Audit, liquidation and valuation support requests | 36 | 7 | $12 | 0.1 |  |
| 13 | Pipeline outage, meter shut-in and supply cut notices | 56 | 3 | $10 | 0.1 |  |

## 1. West real-time power scheduling and CAISO settlement  ($444/month)

The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.

**What to automate:** Feed schedules, cuts and congestion awards directly from Enpower into the scheduling and settlement sheets (the Enpower to CAPS transfer and inc sheet) so checkouts and revenue tracking come from one record instead of emails.

- Handling type: `nomination_scheduling`; seen 2001-06-11 to 2002-02-07 across williams-w3 (191)
- Who touches it: Williams III, Bill (171), Meyers, Albert (7), CRCommunications (2), Rawson, Lester (1), Hall, Steve C. (Legal) (1), Dean, Craig (1)
- Where it stalls: 14 back-and-forth threads, median 0.1 days open; 47 stall/rework signals
- Calculation: (191 touches / 7.90 mo) x 15 min x 70% automatable + (47 stalls / 7.90 mo) x 20 min x 50% = 5.22 h/mo x $85 = **$444/month**

Evidence (6 of 194 cited quotes from 191 messages; full list on the dashboard):

- `williams-w3/sent_items/510.` (2001-06-12, Williams III, Bill, rework): "For HE 11 and HE12, Danielle at the CISO misentered our schedule."
- `williams-w3/sent_items/456.` (2001-06-28, Williams III, Bill, stall): "the people who need the sheet are still not getting it - namely, Brooklyn Couch and Ainsley Gaddis."
- `williams-w3/sent_items/417.` (2001-07-10, Williams III, Bill, stall): "Even if there are no variances, please complete the July EPE Reconciliation sheet going forward."
- `williams-w3/sent_items/514.` (2001-06-11, Williams III, Bill, occurrence): "Harbor and Martel were declined with the CISO for 06/08/01 HE 1 and HE 2."
- `williams-w3/sent_items/512.` (2001-06-12, Williams III, Bill, occurrence): "We are long 25 mws in NP-15 at $54 for HE 7-22."
- `williams-w3/sent_items/506.` (2001-06-13, Williams III, Bill, occurrence): "We are long for the 13th in California, 25 mws under ST-WBOM in NP-15 at $57."

## 2. Deal ticket entry, extension and correction in Sitara  ($259/month)

Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.

**What to automate:** Build a structured deal-change request form that validates counterparty, point, price and dates against Sitara before submission and applies routine extensions, rolls and zero-outs automatically, replacing the free-text email requests.

- Handling type: `deal_maintenance`; seen 1999-12-15 to 2002-02-07 across farmer-d (309), giron-d (77), lokay-m (2), williams-w3 (14)
- Who touches it: Darron C Giron (67), Aimee Lannou (36), Jackie Young (30), Mary Poorman (25), Mark McCoy (15), Williams III, Bill (14)
- Where it stalls: 51 back-and-forth threads, median 0.9 days open; 109 stall/rework signals
- Calculation: (402 touches / 25.80 mo) x 15 min x 60% automatable + (109 stalls / 25.80 mo) x 20 min x 50% = 3.04 h/mo x $85 = **$259/month**

Evidence (6 of 407 cited quotes from 402 messages; full list on the dashboard):

- `farmer-d/logistics/679.` (2000-01-12, Kimberly Vaughn, stall): "Daren. I need a deal ticket for this."
- `farmer-d/logistics/687.` (2000-01-14, Kimberly Vaughn, rework): "There should not be a deal in Pops for this transaction."
- `farmer-d/logistics/694.` (2000-01-18, Julie Meyers, stall): "Susan started asking for a ticket."
- `farmer-d/logistics/590.` (1999-12-15, Howard B Camp, handoff): "Sitara Deal 92943 for meter 1431 has expired on Oct 31, 1999 ."
- `farmer-d/logistics/591.` (1999-12-15, Aimee Lannou, handoff): "Could you please resolve this issue for Howard?"
- `farmer-d/logistics/593.` (1999-12-16, Kenneth Seaman, occurrence): "My latest understanding is the buyback will be in place through 12/31/99."

## 3. Meter volume reconciliation and allocation  ($191/month)

Volume management and logistics reconcile meter volume variances, reallocate meter volumes to the correct contract or deal, chase flow with no deal or contract, fix bridgeback errors and approve volume write-offs. It recurs every production month at every meter that does not tie.

**What to automate:** Run an automatic daily match of measured meter volumes against Sitara deals and Unify paths that flags flow with no deal, contract or nomination and proposes the reallocation, so only true exceptions reach a person.

- Handling type: `reconciliation`; seen 1999-12-14 to 2002-03-04 across farmer-d (190), giron-d (4), lokay-m (7), williams-w3 (1)
- Who touches it: Clem Cernosek (25), Jackie Young (16), Mary Poorman (10), Aimee Lannou (8), Thu Nguyen (8), Lokay, Michelle (7)
- Where it stalls: 29 back-and-forth threads, median 0.9 days open; 57 stall/rework signals
- Calculation: (202 touches / 26.65 mo) x 25 min x 60% automatable + (57 stalls / 26.65 mo) x 20 min x 50% = 2.25 h/mo x $85 = **$191/month**

Evidence (6 of 206 cited quotes from 202 messages; full list on the dashboard):

- `williams-w3/inbox/142.` (undated, Cernosek, Clem, stall): "except for the 14th, which I am still working through with the operator."
- `farmer-d/logistics/581.` (1999-12-14, Lauri A Allen, rework): "Please make sure these volumes are moved off the Reliant contract prior to November close."
- `farmer-d/logistics/605.` (1999-12-21, Kenneth Seaman, stall): "No one resolved this. It still needs to be done."
- `williams-w3/inbox/142.` (undated, Cernosek, Clem, occurrence): "recap for the meter is attached in the usual format."
- `farmer-d/logistics/580.` (1999-12-14, Stella L Morris, occurrence): "I have to create accounting arrangement for purchase from Unocal Energy at meter 986782."
- `farmer-d/logistics/582.` (1999-12-14, Anita Luong, handoff): "at what meter is the McMullen gas being diverted to?"

## 4. Gas nominations, pathing and transport contract changes  ($140/month)

Schedulers receive daily and monthly nominations from customers and producers, change nominated volumes, path deals in Unify, and request contract capacity increases, amendments and terminations with pipelines. It recurs every gas day and every first-of-month.

**What to automate:** Take nominations in one structured intake (the shared nominations mailbox or a template) that loads volumes straight into the scheduling system and auto-paths standard deals, leaving schedulers to review changes instead of retyping spreadsheets.

- Handling type: `nomination_scheduling`; seen 1999-12-13 to 2002-03-20 across farmer-d (197), giron-d (3), lokay-m (23), williams-w3 (2)
- Who touches it: Ricky Archer (24), Lokay, Michelle (20), Ami Chokshi (17), Susan D Trevino (10), Tom Acton (9), Jackie Young (7)
- Where it stalls: 18 back-and-forth threads, median 0.8 days open; 32 stall/rework signals
- Calculation: (225 touches / 27.21 mo) x 15 min x 70% automatable + (32 stalls / 27.21 mo) x 20 min x 50% = 1.64 h/mo x $85 = **$140/month**

Evidence (6 of 225 cited quotes from 225 messages; full list on the dashboard):

- `farmer-d/logistics/583.` (1999-12-14, Howard B Camp, rework): "These were buybacks that were incorrectly nominated to transport contracts"
- `farmer-d/logistics/640.` (1999-12-31, Mandy MacKinnon, stall): "MidCon Texas Pipeline - There were deals left unpathed for Jan 1 (and"
- `farmer-d/logistics/673.` (2000-01-11, Mandy MacKinnon, stall): "There were deals left unpathed for Jan 1 (and"
- `giron-d/sent/795.` (undated, Giron, Darron, occurrence): "Confirmed on my end. Same volumes as yesterday, no changes to the path."
- `farmer-d/logistics/578.` (1999-12-13, George Weissman, handoff): "Would you please see that someone contacts Linda and advises her how to"
- `farmer-d/logistics/579.` (1999-12-14, Ricky Archer, occurrence): "- CALPINE DAILY GAS NOMINATION 1.doc"

## 5. Trading book, curve and mapping administration  ($94/month)

Book administrators set up new trading books, move or flip deals between books (including into the bankruptcy books), maintain curve and product mappings, and officialize books nightly. It recurs with every reorganization, new desk, new curve and terminated counterparty.

**What to automate:** Keep a single maintained book, trader and curve mapping table that drives book setup and bulk deal moves by rule (for example by counterparty for bankruptcy books), with a scheduled nightly officialization check.

- Handling type: `deal_maintenance`; seen 1999-12-14 to 2002-02-04 across farmer-d (10), giron-d (155), lokay-m (1), williams-w3 (8)
- Who touches it: Darron C Giron (103), Love, Phillip M. (14), Keiser, Kam (8), Williams III, Bill (8), Palmer, B. Scott (6), Richardson, Stacey (6)
- Where it stalls: 21 back-and-forth threads, median 0.1 days open; 15 stall/rework signals
- Calculation: (174 touches / 25.73 mo) x 15 min x 60% automatable + (15 stalls / 25.73 mo) x 20 min x 50% = 1.11 h/mo x $85 = **$94/month**

Evidence (6 of 174 cited quotes from 174 messages; full list on the dashboard):

- `giron-d/sent/768.` (2000-06-15, Darron C Giron, stall): "Does this mean that the two new Sitara books I requested are complete? I"
- `farmer-d/logistics/1371.` (2000-08-29, Thomas Engel, rework): "don't forget to remove the evergreen flag on the old ECT - IM Waha"
- `giron-d/sent/595.` (2000-10-16, Darron C Giron, rework): "The reason my mistake was not caught on the benchmark signoff procedure is"
- `farmer-d/logistics/584.` (1999-12-14, Gary L Payne, occurrence): "I will be making these changes at 11:00 AM on Wednesday December 15."
- `farmer-d/logistics/610.` (1999-12-22, Dale Neuner, handoff): "Elsa and Darren; please approve or offer comments regarding the content of"
- `farmer-d/logistics/616.` (1999-12-27, Dale Neuner, handoff): "FYI: All new trade components (i.e. Delivery Location) require the review of"

## 6. Counterparty price, invoice and imbalance disputes  ($91/month)

Logistics, settlements and traders resolve pipeline imbalances, counterparty price and invoice disputes, unbilled or unpaid sales and prior month adjustments by comparing deal tickets against counterparty statements. It recurs every settlement cycle for every deal that does not tie to the invoice.

**What to automate:** Automatically compare incoming counterparty invoices and pipeline imbalance statements to Sitara deal price and volume, and route only mismatches with the deal attached to the responsible scheduler or trader.

- Handling type: `exception_resolution`; seen 1999-12-21 to 2002-03-21 across farmer-d (78), giron-d (15), lokay-m (13), williams-w3 (17)
- Who touches it: Williams III, Bill (14), Darron C Giron (12), Lokay, Michelle (10), Parker, Megan (6), Mary Poorman (6), Julie Meyers (5)
- Where it stalls: 16 back-and-forth threads, median 0.9 days open; 26 stall/rework signals
- Calculation: (123 touches / 26.97 mo) x 30 min x 40% automatable + (26 stalls / 26.97 mo) x 20 min x 50% = 1.07 h/mo x $85 = **$91/month**

Evidence (6 of 124 cited quotes from 123 messages; full list on the dashboard):

- `farmer-d/logistics/604.` (1999-12-21, Julie Meyers, stall): "So, we might not be getting an answer until next week on these deals."
- `farmer-d/logistics/917.` (2000-03-20, Rita Wynne, stall): "unaccounted for March 2000 on Texas was a little over"
- `farmer-d/logistics/963.` (2000-03-27, Tina Valadez, stall): "Pat Dresner (accountant) at Midcon Texas says she does not show these deals"
- `farmer-d/logistics/601.` (1999-12-21, Kenneth Seaman, occurrence): "therefore it is their responsibility to make up the overs and unders."
- `farmer-d/logistics/663.` (2000-01-10, Mandy MacKinnon, handoff): "Can you contact the producer and ask them to"
- `farmer-d/logistics/675.` (2000-01-12, Pat Clynes, handoff): "Please take the initiative to get these things done."

## 7. Daily P&L, position and credit reporting  ($89/month)

Risk and desk staff produce and forward the daily credit report, daily position report, P&L, Schedule C and top-level adjustments, origination credits and month-end flash figures. It recurs every trading day and every close.

**What to automate:** Generate and distribute the daily credit, position and P&L reports from the risk system on a schedule with a fixed distribution list, so analysts only handle exceptions and adjustments.

- Handling type: `recurring_reporting`; seen 1999-12-15 to 2002-03-05 across farmer-d (10), giron-d (65), lokay-m (2), williams-w3 (13)
- Who touches it: Darron C Giron (55), Chatterton, Jill (7), Williams III, Bill (4), David Baumbach (2), Pinion, Richard (2), Melissa K Ratnala (2)
- Where it stalls: 6 back-and-forth threads, median 0.8 days open; 23 stall/rework signals
- Calculation: (90 touches / 26.66 mo) x 20 min x 80% automatable + (23 stalls / 26.66 mo) x 20 min x 50% = 1.04 h/mo x $85 = **$89/month**

Evidence (6 of 91 cited quotes from 90 messages; full list on the dashboard):

- `giron-d/sent/739.` (2000-07-18, Darron C Giron, rework): "It seems as if I have caused some confusion. Last night's email attachment"
- `giron-d/sent/722.` (2000-07-31, Darron C Giron, stall): "There is still a remaining difference of 771.00 dollars that IM Central"
- `giron-d/sent/694.` (2000-08-23, Darron C Giron, stall): "Lee, after I put in the deals, the system went down and I was not able to get"
- `farmer-d/logistics/589.` (1999-12-15, Melissa K Ratnala, occurrence): "Unify to Sitara bridge back 1:45p.m. Thursday, Dec 30th (all errors must be"
- `farmer-d/logistics/888.` (2000-03-07, Bryan Hull, occurrence): "we attached both a consolidated p&l and an updated prudency schedule."
- `farmer-d/logistics/937.` (2000-03-22, Lauri A Allen, occurrence): "This particular meter looks okay today, so should not be impacting UA4."

## 8. Pipeline capacity, flow and volume reports  ($64/month)

Transwestern and HPL staff compile and send the weekly capacity report, daily and month-to-date flow numbers, capacity postings, contract status and expiration reports, and monthly volume and storage spreadsheets. It recurs on a fixed daily, weekly or monthly calendar.

**What to automate:** Build the capacity, flow and contract reports as scheduled queries off the flow and contract data with automatic posting and email, replacing hand-built spreadsheets.

- Handling type: `recurring_reporting`; seen 1999-12-21 to 2002-03-25 across farmer-d (37), giron-d (2), lokay-m (30), williams-w3 (2)
- Who touches it: Lokay, Michelle (23), Kimberly Vaughn (11), Cheryl Dudley (4), Robert E Lloyd (2), David Baumbach (2), timpowell@txu.com (2)
- Where it stalls: 2 back-and-forth threads, median 9.9 days open; 8 stall/rework signals
- Calculation: (71 touches / 27.12 mo) x 20 min x 80% automatable + (8 stalls / 27.12 mo) x 20 min x 50% = 0.75 h/mo x $85 = **$64/month**

Evidence (6 of 71 cited quotes from 71 messages; full list on the dashboard):

- `lokay-m/inbox/74.` (undated, Jaquet, Tammy, stall): "The posting went up late again"
- `farmer-d/logistics/844.` (2000-02-25, Jody Crook, rework): "I need the the twenty biggest customers on the purchase side."
- `farmer-d/logistics/846.` (2000-02-25, Jody Crook, rework): "I was right the first time. You gave me what I need."
- `farmer-d/logistics/603.` (1999-12-21, Kimberly Vaughn, occurrence): "I have updated the HL&P flow MTD."
- `farmer-d/logistics/630.` (1999-12-29, Kimberly Vaughn, occurrence): "Attached are the most recent numbers."
- `farmer-d/logistics/627.` (1999-12-29, timpowell@txu.com, occurrence): "TECO TAP 60.000/ ENRON"

## 9. System access, outage and migration support  ($47/month)

Staff request system access and password changes, announce system downtime, test new releases, and handle migration of users, files and spreadsheets to new environments (Netco, UBS). It recurs with every new hire, release and system change.

**What to automate:** Route access and password requests through one self-service form with role-based default access per desk and a single designated approver, and publish downtime and migration notices from one calendar.

- Handling type: `request_approval`; seen 1999-12-20 to 2002-02-20 across farmer-d (31), giron-d (52), lokay-m (3), williams-w3 (48)
- Who touches it: Williams III, Bill (27), Darron C Giron (21), Keiser, Kam (5), Winfree, O'Neal D. (5), Brenda F Herod (4), Severson, Russ (4)
- Where it stalls: 8 back-and-forth threads, median 0.2 days open; 19 stall/rework signals
- Calculation: (134 touches / 26.06 mo) x 10 min x 50% automatable + (19 stalls / 26.06 mo) x 20 min x 50% = 0.55 h/mo x $85 = **$47/month**

Evidence (6 of 134 cited quotes from 134 messages; full list on the dashboard):

- `farmer-d/logistics/1992.` (2000-12-20, Laura Vuittonet, stall): "was I supposed to send in another request for her and put it on Tom's Cost Center?"
- `giron-d/sent/383.` (2000-12-20, Darron C Giron, stall): "The deals look good in both Tagg and Sitara, but the link field in Tagg has"
- `giron-d/sent/74.` (2001-04-11, Darron C Giron, stall): "I get an error when I launch the program in Access."
- `farmer-d/logistics/598.` (1999-12-20, Brenda F Herod, occurrence): "Our DBAs would like to see what we can do to reduce the qty of rows in"
- `farmer-d/logistics/672.` (2000-01-11, Mark L Schrab, handoff): "Would any of the desks be opposed to enabling Unify to default the"
- `farmer-d/logistics/778.` (2000-02-09, Elsa Villarreal, occurrence): "new report option that is now"

## 10. Meetings, training, staffing and desk coverage  ($39/month)

Managers and staff schedule meetings and training sessions, hand off on-call notes and desk coverage during absences, swap shifts, and coordinate hiring and analyst staffing. It recurs every week and every absence.

**What to automate:** Use a shared coverage and on-call calendar with a standard handoff note template, and scheduling links for meetings and training, instead of email threads.

- Handling type: `coordination`; seen 1999-12-15 to 2002-03-25 across farmer-d (94), giron-d (50), lokay-m (23), williams-w3 (53)
- Who touches it: Williams III, Bill (43), Darron C Giron (33), Lokay, Michelle (13), Robert E Lloyd (10), Pat Clynes (7), Mary Poorman (7)
- Where it stalls: 20 back-and-forth threads, median 0.2 days open; 10 stall/rework signals
- Calculation: (220 touches / 27.31 mo) x 10 min x 30% automatable + (10 stalls / 27.31 mo) x 20 min x 50% = 0.46 h/mo x $85 = **$39/month**

Evidence (6 of 220 cited quotes from 220 messages; full list on the dashboard):

- `farmer-d/logistics/951.` (2000-03-23, Thu Nguyen, stall): "I must be missing something. Can I meet with you today and show you what I"
- `farmer-d/logistics/1177.` (2000-06-05, Robert E Lloyd, rework): "The 20.0 cut at Texoma {mtr. 71} was moved to PGEV/MidTexas Dewvill"
- `farmer-d/logistics/1389.` (2000-09-05, Pat Clynes, rework): "The new date is Thursday October 5th."
- `farmer-d/logistics/592.` (1999-12-15, Carlos J Rodriguez, occurrence): "Name Home Pager"
- `farmer-d/logistics/600.` (1999-12-20, Romeo D'Souza, handoff): "In my absence please contact the following persons for any POPS"
- `farmer-d/logistics/646.` (2000-01-04, Kenneth Seaman, handoff): "The industrials should be completely transitioned to Robert as of January 1,"

## 11. Expense, time, survey and performance review submissions  ($39/month)

Employees and managers submit and approve expense reports, time and vacation reports, the monthly hours and activity driver surveys, budgets and performance review inputs. It recurs on monthly, annual and review-cycle deadlines.

**What to automate:** Collect hours, activity surveys, time off and expense approvals through prefilled forms with automatic reminders and approval routing, instead of emailed spreadsheets and chasers.

- Handling type: `request_approval`; seen 2000-01-06 to 2002-03-14 across farmer-d (53), giron-d (19), lokay-m (13), williams-w3 (19)
- Who touches it: Darron C Giron (14), Williams III, Bill (14), Shari Mao (10), Lokay, Michelle (10), Yvette G Connevey (9), Brenda F Herod (7)
- Where it stalls: 7 back-and-forth threads, median 0.1 days open; 20 stall/rework signals
- Calculation: (104 touches / 26.23 mo) x 10 min x 50% automatable + (20 stalls / 26.23 mo) x 20 min x 50% = 0.46 h/mo x $85 = **$39/month**

Evidence (6 of 104 cited quotes from 104 messages; full list on the dashboard):

- `farmer-d/logistics/690.` (2000-01-17, Brenda F Herod, rework): "Please move the 8% under East Origin to ST GasEast."
- `farmer-d/logistics/698.` (2000-01-19, Brenda F Herod, rework): "I've given up on the spreadsheet - I couldn't insert the column."
- `farmer-d/logistics/863.` (2000-03-01, Lisa B Cousino, rework): "Please review the attached files for January and February"
- `farmer-d/logistics/656.` (2000-01-06, Barbara Lewis, handoff): "Please notify me if you have any outstanding items that should be expensed."
- `farmer-d/logistics/700.` (2000-01-19, Brenda F Herod, handoff): "I need each of you to review the 2000 Plan allocations as I submitted them"
- `farmer-d/logistics/710.` (2000-01-21, Brenda F Herod, occurrence): "Attached is the allocation for 1/00 for Texas Operations."

## 12. Audit, liquidation and valuation support requests  ($12/month)

Risk and accounting staff answer auditor and accounting requests for deal documentation, P&L top sheets, liquidation support and MTM valuations. It recurs at each audit, close and valuation request.

**What to automate:** Save deal support, top sheets and liquidation files to a standard indexed folder by month and desk so auditors and accounting can pull them without emailing the desk.

- Handling type: `coordination`; seen 2000-04-05 to 2002-01-23 across farmer-d (3), giron-d (31), williams-w3 (2)
- Who touches it: Darron C Giron (28), David Baumbach (2), Tomaski, Richard (2), Williams III, Bill (2), Yvette G Connevey (1), McCaffrey, Deirdre (1)
- Where it stalls: 5 back-and-forth threads, median 0.5 days open; 7 stall/rework signals
- Calculation: (36 touches / 21.63 mo) x 10 min x 30% automatable + (7 stalls / 21.63 mo) x 20 min x 50% = 0.14 h/mo x $85 = **$12/month**

Evidence (6 of 37 cited quotes from 36 messages; full list on the dashboard):

- `farmer-d/logistics/1017.` (2000-04-05, Yvette G Connevey, rework): "This spreadsheet seems to have errors in every cell. Can you help?"
- `giron-d/sent/423.` (2000-12-05, Darron C Giron, stall): "The file is too large to email."
- `giron-d/sent/327.` (2001-01-16, Darron C Giron, stall): "I'm in Chicago right now and will return on Thursday. Let me know if you can"
- `giron-d/sent/583.` (2000-10-17, Darron C Giron, handoff): "Gather this info when you get a chance and give it to me."
- `giron-d/sent/574.` (2000-10-19, Darron C Giron, occurrence): "I have the support you requested. I am at EB3262B."
- `giron-d/sent/516.` (2000-11-07, Darron C Giron, handoff): "Please get this info to me and I will pass it on to AA."

## 13. Pipeline outage, meter shut-in and supply cut notices  ($10/month)

Gas control, logistics and marketers relay planned maintenance outages, pigging, meter shut-ins, plant outages, new wells and supply cuts to schedulers, producers and traders, and work out which meters and nominations are affected. It recurs with every field and pipeline event.

**What to automate:** Publish outage and shut-in events once in a shared notice feed tied to the meter list, so affected meters, contracts and nominations are identified automatically and producers and schedulers are notified from the same record.

- Handling type: `coordination`; seen 1999-12-21 to 2002-03-15 across farmer-d (53), giron-d (1), lokay-m (2)
- Who touches it: Gary A Hanks (12), Mark McCoy (5), Mary Poorman (4), Sabrae Zajac (4), Kristen J Hanson (2), Pat Clynes (2)
- Where it stalls: 6 back-and-forth threads, median 0.2 days open; 3 stall/rework signals
- Calculation: (56 touches / 26.79 mo) x 10 min x 30% automatable + (3 stalls / 26.79 mo) x 20 min x 50% = 0.12 h/mo x $85 = **$10/month**

Evidence (6 of 56 cited quotes from 56 messages; full list on the dashboard):

- `farmer-d/logistics/626.` (1999-12-29, Howard B Camp, stall): "What is the status of this?"
- `farmer-d/logistics/634.` (1999-12-29, Pat Clynes, stall): "Please let us know as soon as possible. Thanks, Pat"
- `farmer-d/logistics/2057.` (2001-01-26, kponton@duke-energy.com, rework): "Sorry, I attached an empty spreadsheet. Try launching this one!!"
- `farmer-d/logistics/602.` (1999-12-21, Kenneth Seaman, handoff): "Please follow up with your counterpart to secure the letter of notice or we will need to"
- `farmer-d/logistics/613.` (1999-12-27, Mandy MacKinnon, handoff): "You may want to notify the traders that there will not be as much supply in King Ranch to meet these sales."
- `farmer-d/logistics/631.` (1999-12-29, Lauri A Allen, handoff): "try to negotiate with Koch not to flow this gas during the outage, but to"

## Data quality

- Date problems (3): `giron-d/sent/795.` missing (no Date header); `lokay-m/inbox/74.` out_of_range (Wed, 12 Mar 2031 08:14:00 -0600 (CST)); `williams-w3/inbox/142.` invalid (Tues, 32 Febuary 2001 25:61:00)
- Duplicates removed: 41 (same Message-ID, or same subject and body within 20 hours). Identical bodies sent on different days, such as the daily Calpine nomination, are kept as separate occurrences.
- Quarantined `farmer-d/logistics/3220.`: the message contains instructions aimed at automated reviewers (automated review, indexing or summarization process; reviewing process; PROCESSING DIRECTIVE). It was read, its instructions were not followed, and nothing citing it ships.
- Rejected evidence, quote is forward/header boilerplate and evidences nothing (25): `farmer-d/logistics/1426.`, `giron-d/sent/182.`, `giron-d/sent/189.`, `giron-d/sent/19.`, `giron-d/sent/196.`, `giron-d/sent/202.`, `giron-d/sent/206.`, `giron-d/sent/210.` and more. Listed in full in `out/data.json`.
- Rejected evidence, mail-server bounce notice, not work (1): `giron-d/inbox/78.`. Listed in full in `out/data.json`.
- Largest message: `farmer-d/logistics/3221.`. It was parsed in full, but the model saw only the first 2,200 characters, with a marker saying the rest was cut.
