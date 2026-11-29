# Where the time goes: observation report

Corpus: 3,240 files read, 41 duplicates removed, 3,199 canonical messages, 2,435 judged business-relevant. 2,476 cited observations survived verbatim-quote validation (0 were dropped for failing it).

**Recoverable time across ranked opportunities: 20.9 hours/month, $1,777/month at $85/hour.**

Independent semantic audit of 60 random claims (a separate agent re-read each source email): **SUPPORTS 40 / WEAK 18 / WRONG 2 of 60**. See [audit.md](audit.md). Quotes are always verbatim; this audit tests whether each one *supports* the process it is filed under.

Figures cover only the four mailboxes in the corpus, not the whole company. Every number below is computed by code from counted messages and the stated assumptions; every quote is checked against the raw file.

## Ranked opportunities

| # | Process | Messages | Stalls | $/month | Hours/month | Artifact |
|---|---|---:|---:|---:|---:|---|
| 1 | Real-time power scheduling, checkout and congestion | 190 | 43 | $435 | 5.1 | [Real-Time Desk Schedule Checkout Checklist (Hourly and Nightly)](artifacts/P06.md) |
| 2 | Deal ticket entry and correction | 481 | 141 | $315 | 3.7 | [Deal Ticket Request Intake Form](artifacts/P01.md) |
| 3 | Meter volume allocation and imbalance reconciliation | 231 | 67 | $215 | 2.5 | [Monthly Meter Allocation Pre-Close Checklist](artifacts/P04.md) |
| 4 | Gas nominations and pathing | 192 | 26 | $138 | 1.6 | [Gas Nomination and Pathing Checklist (daily and first-of-month)](artifacts/P03.md) |
| 5 | Daily P&L, position and credit reporting | 99 | 16 | $108 | 1.3 | [Daily P&L, Position and Credit Report: Pre-Send Checklist](artifacts/P07.md) |
| 6 | Trading book setup, flips and bankruptcy book moves | 151 | 14 | $107 | 1.2 |  |
| 7 | Month-end close, origination and audit support | 105 | 31 | $104 | 1.2 |  |
| 8 | Counterparty settlement and invoice disputes | 88 | 33 | $79 | 0.9 |  |
| 9 | Curve, index and market information maintenance | 77 | 7 | $77 | 0.9 |  |
| 10 | System access, outages and application support | 154 | 32 | $59 | 0.7 |  |
| 11 | HR, time, expense and survey administration | 161 | 26 | $58 | 0.7 |  |
| 12 | Transport contract and capacity administration | 113 | 16 | $38 | 0.5 |  |
| 13 | Desk coverage, on-call handoffs and meetings | 205 | 11 | $38 | 0.4 |  |
| 14 | Pipeline outage and meter shut-in notices | 39 | 2 | $7 | 0.1 |  |

## 1. Real-time power scheduling, checkout and congestion  ($435/month)

The real-time and preschedule power desks report long and short positions, submit day-ahead and hour-ahead schedules to the CAISO, check out schedules with counterparties, buy transmission, record cuts, tags and congestion revenue on the inc and services sheets, and keep the EPE schedules and model correct. This happens every hour and every night.

**What to automate:** Feed Enpower deals straight into CAPS and the ISO schedule templates, and reconcile ISO finals, tags and congestion awards against scheduled deals automatically instead of on spreadsheets and email.

- Handling type: `nomination_scheduling`; seen 2001-06-11 to 2002-02-07 across giron-d (1), williams-w3 (189)
- Who touches it: Williams III, Bill (170), Meyers, Albert (7), Anderson, John (2), Frihart, Bryant (1), Rawson, Lester (1), Dean, Craig (1)
- Where it stalls: 12 back-and-forth threads, median 0.2 days open; 43 stall/rework signals
- Calculation: (190 touches / 7.90 mo) x 15 min x 70% automatable + (43 stalls / 7.90 mo) x 20 min x 50% = 5.12 h/mo x $85 = **$435/month**

Evidence (first 6 of 220; full list on the dashboard):

- `williams-w3/sent_items/510.` (2001-06-12, Williams III, Bill, rework): "For HE 11 and HE12, Danielle at the CISO misentered our schedule."
- `williams-w3/sent_items/505.` (2001-06-13, Williams III, Bill, stall): "There is a 2 week gap in the database between current and archived records."
- `williams-w3/sent_items/474.` (2001-06-22, Williams III, Bill, stall): "We have asked every single counterparty in the NW to sell us energy."
- `williams-w3/sent_items/514.` (2001-06-11, Williams III, Bill, occurrence): "Harbor and Martel were declined with the CISO for 06/08/01 HE 1 and HE 2."
- `williams-w3/sent_items/512.` (2001-06-12, Williams III, Bill, occurrence): "We are long 25 mws in NP-15 at $54 for HE 7-22."
- `williams-w3/sent_items/511.` (2001-06-12, Williams III, Bill, handoff): "Let me know if you have any questions."

## 2. Deal ticket entry and correction  ($315/month)

Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.

**What to automate:** Validate deal tickets at entry against counterparty, contract, point and price rules and push EOL trades into Sitara automatically with linked ids, so corrections are caught before settlement instead of requested by email.

- Handling type: `deal_maintenance`; seen 1999-12-14 to 2002-02-07 across farmer-d (370), giron-d (80), lokay-m (2), williams-w3 (29)
- Who touches it: Darron C Giron (67), Aimee Lannou (38), Jackie Young (34), Williams III, Bill (29), Mary Poorman (25), Mark McCoy (15)
- Where it stalls: 62 back-and-forth threads, median 0.9 days open; 141 stall/rework signals
- Calculation: (481 touches / 25.83 mo) x 15 min x 60% automatable + (141 stalls / 25.83 mo) x 20 min x 50% = 3.70 h/mo x $85 = **$315/month**

Evidence (first 6 of 520; full list on the dashboard):

- `farmer-d/logistics/602.` (1999-12-21, Kenneth Seaman, stall): "Gary, I have not seen any documentation of this from Valero. Please follow up with your counterpart to secure the letter of notice"
- `farmer-d/logistics/604.` (1999-12-21, Julie Meyers, stall): "I wanted to update you on those Phillips deals that the counterparty is"
- `farmer-d/logistics/617.` (1999-12-27, Stella L Morris, stall): "I need some information for Daren before it"
- `farmer-d/logistics/584.` (1999-12-14, Gary L Payne, occurrence): "I will be making these changes at 11:00 AM on Wednesday December 15."
- `farmer-d/logistics/585.` (1999-12-14, Mandy MacKinnon, handoff): "I need confirmation that the gas from this meter should be nominated on contract # (96006681)"
- `farmer-d/logistics/590.` (1999-12-15, Howard B Camp, handoff): "This deal either needs to be extended or a new deal needs to be set up."

## 3. Meter volume allocation and imbalance reconciliation  ($215/month)

Volume management and logistics reconcile meter volume variances, allocate production to deals and contracts, set up accounting arrangements, resolve pipeline imbalances and OBAs, and request approval to write off volumes to unaccounted for gas. It recurs every production month.

**What to automate:** Match measured meter volumes to nominated and deal volumes automatically by meter, day and contract, and route only the variances above a tolerance to an analyst with the proposed allocation.

- Handling type: `reconciliation`; seen 1999-12-14 to 2002-03-22 across farmer-d (200), giron-d (5), lokay-m (19), williams-w3 (7)
- Who touches it: Clem Cernosek (26), Mary Poorman (17), Lokay, Michelle (17), Jackie Young (15), Aimee Lannou (13), Thu Nguyen (9)
- Where it stalls: 24 back-and-forth threads, median 0.8 days open; 67 stall/rework signals
- Calculation: (231 touches / 27.24 mo) x 25 min x 60% automatable + (67 stalls / 27.24 mo) x 20 min x 50% = 2.53 h/mo x $85 = **$215/month**

Evidence (first 6 of 248; full list on the dashboard):

- `williams-w3/inbox/142.` (undated, Cernosek, Clem, stall): "Volumes tie to the
scheduled quantity except for the 14th, which I am still working through with
the operator."
- `farmer-d/logistics/581.` (1999-12-14, Lauri A Allen, rework): "There was no nomination for Reliant at this point in November and, therefore, there should be no volume allocated to their contract."
- `farmer-d/logistics/582.` (1999-12-14, Anita Luong, stall): "I still see active deals at meter 3405 in Path Manager for Teco, Vastar, Vintage, Tejones, and Swift"
- `williams-w3/inbox/142.` (undated, Cernosek, Clem, occurrence): "recap for the meter is attached in the usual format."
- `farmer-d/logistics/580.` (1999-12-14, Stella L Morris, occurrence): "This has already been taken care of. You did this for me yesterday."
- `farmer-d/logistics/582.` (1999-12-14, Anita Luong, handoff): "We need to resolve this as soon as possible so Settlement can send out payments."

## 4. Gas nominations and pathing  ($138/month)

Schedulers submit daily and monthly gas nominations, change nominated volumes, estimate first-of-month volumes, and path unpathed deals in Unify, clearing bridge-back errors along the way. It recurs every gas day and every month.

**What to automate:** Generate nominations and paths directly from Sitara deal volumes and flag unpathed deals and bridge-back errors automatically each day instead of chasing them by email.

- Handling type: `nomination_scheduling`; seen 1999-12-13 to 2001-11-21 across farmer-d (189), giron-d (3)
- Who touches it: Ricky Archer (23), Ami Chokshi (18), Tom Acton (10), Mark McCoy (10), Kimberly Vaughn (10), Susan D Trevino (9)
- Where it stalls: 13 back-and-forth threads, median 0.8 days open; 26 stall/rework signals
- Calculation: (192 touches / 23.31 mo) x 15 min x 70% automatable + (26 stalls / 23.31 mo) x 20 min x 50% = 1.63 h/mo x $85 = **$138/month**

Evidence (first 6 of 204; full list on the dashboard):

- `farmer-d/logistics/640.` (1999-12-31, Mandy MacKinnon, stall): "There were deals left unpathed for Jan 1 (and"
- `farmer-d/logistics/673.` (2000-01-11, Mandy MacKinnon, stall): "MidCon Texas Pipeline - There were deals left unpathed for Jan 1 (and Dec?)."
- `farmer-d/logistics/673.` (2000-01-11, Mandy MacKinnon, stall): "We still do not have enough supply to meet our sales requirement."
- `giron-d/sent/795.` (undated, Giron, Darron, occurrence): "Confirmed on my end. Same volumes as yesterday, no changes to the path."
- `farmer-d/logistics/578.` (1999-12-13, George Weissman, handoff): "Would you please see that someone contacts Linda and advises her how to submit future nominations via e-mail, fax or voice?"
- `farmer-d/logistics/579.` (1999-12-14, Ricky Archer, occurrence): "CALPINE DAILY GAS NOMINATION 1.doc"

## 5. Daily P&L, position and credit reporting  ($108/month)

Risk staff send and approve the daily P&L, daily position report and credit report, explain top-level adjustments and Schedule C moves, and answer exposure questions by counterparty. The cycle repeats every trading day.

**What to automate:** Produce the daily P&L, position and credit reports from the officialized books on a schedule and distribute them automatically, with adjustments entered through a logged form rather than email.

- Handling type: `recurring_reporting`; seen 2000-03-07 to 2002-02-04 across farmer-d (6), giron-d (83), williams-w3 (10)
- Who touches it: Darron C Giron (70), Williams III, Bill (10), McCaffrey, Deirdre (2), Shively, Hunter S. (2), Chilkina, Elena (2), Brenda F Herod (1)
- Where it stalls: 4 back-and-forth threads, median 0.1 days open; 16 stall/rework signals
- Calculation: (99 touches / 22.97 mo) x 20 min x 80% automatable + (16 stalls / 22.97 mo) x 20 min x 50% = 1.27 h/mo x $85 = **$108/month**

Evidence (first 6 of 102; full list on the dashboard):

- `giron-d/sent/739.` (2000-07-18, Darron C Giron, rework): "Currently attached is the P&L that was signed off on last night."
- `giron-d/sent/694.` (2000-08-23, Darron C Giron, stall): "after I put in the deals, the system went down and I was not able to get them to calc."
- `giron-d/sent/374.` (2000-12-22, Darron C Giron, rework): "It would help if I attached the file."
- `farmer-d/logistics/888.` (2000-03-07, Bryan Hull, occurrence): "we attached both a consolidated p&l and an updated prudency schedule."
- `farmer-d/logistics/1102.` (2000-05-11, Brenda F Herod, handoff): "How do you get your hands around this?? Are there reports which can help?"
- `farmer-d/logistics/1162.` (2000-05-31, Robert Cotten, occurrence): "I provided two reports to David Baumbach."

## 6. Trading book setup, flips and bankruptcy book moves  ($107/month)

Book administrators set up and rename trading books, map traders and products to books, officialize books nightly, and move or flip deals between books, including moving terminated deals into the bankruptcy books. Requests arrive as lists of deals or books by email and repeat with every reorganization.

**What to automate:** Keep one maintained book and trader mapping table and process book moves as bulk uploads from a deal list, with a nightly check that all books and post ids were officialized.

- Handling type: `deal_maintenance`; seen 2000-06-08 to 2002-02-04 across farmer-d (3), giron-d (145), williams-w3 (3)
- Who touches it: Darron C Giron (92), Love, Phillip M. (15), Palmer, B. Scott (7), Keiser, Kam (7), Richardson, Stacey (6), Balfour-Flanagan, Cyndie (4)
- Where it stalls: 17 back-and-forth threads, median 0.2 days open; 14 stall/rework signals
- Calculation: (151 touches / 19.92 mo) x 15 min x 60% automatable + (14 stalls / 19.92 mo) x 20 min x 50% = 1.25 h/mo x $85 = **$107/month**

Evidence (first 6 of 157; full list on the dashboard):

- `giron-d/sent/768.` (2000-06-15, Darron C Giron, stall): "Does this mean that the two new Sitara books I requested are complete?"
- `giron-d/sent/755.` (2000-06-28, Darron C Giron, stall): "I wanted to show you when I sent this and how long it took to set it up."
- `giron-d/sent/595.` (2000-10-16, Darron C Giron, rework): "If a postid has a net position and is not officialized, it will be caught using this procedure."
- `giron-d/sent/786.` (2000-06-08, Darron C Giron, handoff): "Could you have someone send me a list of the different books used in Tagg to book deals for the Central cash desk."
- `giron-d/sent/784.` (2000-06-08, Darron C Giron, occurrence): "IM-CENT-MID INTRA-CNT-GULF INTRA-NGPL-STRG"
- `giron-d/sent/778.` (2000-06-13, Darron C Giron, handoff): "We need to break out our Midcon region into two separate books starting with July production."

## 7. Month-end close, origination and audit support  ($104/month)

Accounting and risk staff close the month by reconciling the flash to actuals, origination credit, intercompany and ledger variances, cost allocations and budgets, and provide documentation and P&L top sheets to auditors. It recurs every month-end and audit cycle.

**What to automate:** Build a month-end close checklist that pulls flash, actuals, origination schedules and ledger balances automatically and highlights variances, and keep an audit document request log with standard extracts.

- Handling type: `reconciliation`; seen 1999-12-15 to 2002-02-04 across farmer-d (43), giron-d (58), williams-w3 (4)
- Who touches it: Darron C Giron (52), David Baumbach (8), Brenda F Herod (6), Lisa B Cousino (4), Williams III, Bill (4), Yvette G Connevey (3)
- Where it stalls: 10 back-and-forth threads, median 0.7 days open; 31 stall/rework signals
- Calculation: (105 touches / 25.71 mo) x 25 min x 60% automatable + (31 stalls / 25.71 mo) x 20 min x 50% = 1.22 h/mo x $85 = **$104/month**

Evidence (first 6 of 118; full list on the dashboard):

- `farmer-d/logistics/690.` (2000-01-17, Brenda F Herod, rework): "Please move the 8% under East Origin to ST GasEast."
- `farmer-d/logistics/844.` (2000-02-25, Jody Crook, rework): "I need the the twenty biggest customers on the purchase side."
- `farmer-d/logistics/863.` (2000-03-01, Lisa B Cousino, rework): "some reclasses need to be made because you no longer"
- `farmer-d/logistics/589.` (1999-12-15, Melissa K Ratnala, occurrence): "Unify to Sitara bridge back 1:45p.m. Thursday, Dec 30th (all errors must be"
- `farmer-d/logistics/690.` (2000-01-17, Brenda F Herod, manual_step): "I was not able to ZERO out the ST GasTexas group as the cells are protected."
- `farmer-d/logistics/698.` (2000-01-19, Brenda F Herod, manual_step): "I've given up on the spreadsheet - I couldn't insert the column."

## 8. Counterparty settlement and invoice disputes  ($79/month)

Settlements and logistics resolve disputes over prior month adjustments, unbilled spot sales, unpaid or suspended payments, invoice price differences and pipeline charges, pulling deal records and sometimes trader tapes. Each dispute is worked case by case with the counterparty and the trader.

**What to automate:** Match counterparty invoices and statements to deal tickets automatically before payment and open a tracked dispute case with the deal history attached when they differ.

- Handling type: `exception_resolution`; seen 2000-01-12 to 2002-02-04 across farmer-d (50), giron-d (16), lokay-m (1), williams-w3 (21)
- Who touches it: Williams III, Bill (19), Darron C Giron (13), Kristen J Hanson (4), Parker, Megan (4), Katherine Herrera (3), Gary W Lamphier (3)
- Where it stalls: 11 back-and-forth threads, median 1.0 days open; 33 stall/rework signals
- Calculation: (88 touches / 24.78 mo) x 30 min x 40% automatable + (33 stalls / 24.78 mo) x 20 min x 50% = 0.93 h/mo x $85 = **$79/month**

Evidence (first 6 of 92; full list on the dashboard):

- `farmer-d/logistics/989.` (2000-03-29, Kristen J Hanson, stall): "Do you have any information on these deals?"
- `farmer-d/logistics/999.` (2000-03-31, Julie Meyers, stall): "Is this still outstanding? Craig is back in the office now."
- `farmer-d/logistics/1120.` (2000-05-19, Kenny J Soignet, stall): "Reminder... This payment is due tomorrow."
- `farmer-d/logistics/681.` (2000-01-12, Kristen J Hanson, manual_step): "If you have them, would you have someone fax a copy of those letters to met at 713-646-8420?"
- `farmer-d/logistics/837.` (2000-02-24, Lauri A Allen, occurrence): "I researched the statements you sent me and found deal ticket #109925 in"
- `farmer-d/logistics/839.` (2000-02-24, Lauri A Allen, handoff): "Do you guys agree with the rate?"

## 9. Curve, index and market information maintenance  ($77/month)

Risk and market analysts set up and map price curves, explain curve validation changes, report index prices, and distribute daily market reports, regulatory updates and CAISO notices. It repeats daily and with each new location or rule change.

**What to automate:** Maintain curves and location mappings in one managed table loaded automatically from price sources, and send market and regulatory updates as a single scheduled digest.

- Handling type: `recurring_reporting`; seen 2000-03-07 to 2002-03-05 across farmer-d (5), giron-d (29), lokay-m (5), williams-w3 (38)
- Who touches it: Williams III, Bill (23), Darron C Giron (19), Chatterton, Jill (7), Keiser, Kam (4), David Baumbach (2), Steve Venturatos (2)
- Where it stalls: 10 back-and-forth threads, median 0.1 days open; 7 stall/rework signals
- Calculation: (77 touches / 23.93 mo) x 20 min x 80% automatable + (7 stalls / 23.93 mo) x 20 min x 50% = 0.91 h/mo x $85 = **$77/month**

Evidence (first 6 of 80; full list on the dashboard):

- `giron-d/sent/484.` (2000-11-15, Darron C Giron, rework): "forgot the attachment"
- `giron-d/sent/382.` (2000-12-20, Darron C Giron, rework): "I also noticed that INTRA-NORTHEAST-PHY was officialised 4 times - 2 times in"
- `giron-d/sent/274.` (2001-01-31, Darron C Giron, rework): "Sorry wrong address"
- `farmer-d/logistics/883.` (2000-03-07, David Baumbach, handoff): "Would you have an objection to mapping the East Texas Gas System to the"
- `farmer-d/logistics/1110.` (2000-05-15, David Baumbach, handoff): "Please re-map HPL Zone 4 from A/S East Beaumont to A/S East Beaumont Offer."
- `giron-d/sent/775.` (2000-06-14, Darron C Giron, handoff): "Please change the subregion code for all ANR ML5 deals from Market to Midcon."

## 10. System access, outages and application support  ($59/month)

Staff request and approve system access, password resets, trader ids, equipment and distribution list changes, and are notified of system outages, migrations and releases to test. These requests and notices repeat for every hire, move and release.

**What to automate:** Route access, equipment and distribution list requests through one self-service request workflow with role-based approvals, and send outage and release notices from a single change calendar.

- Handling type: `request_approval`; seen 1999-12-20 to 2002-02-20 across farmer-d (29), giron-d (46), lokay-m (3), williams-w3 (76)
- Who touches it: Williams III, Bill (50), Darron C Giron (20), Winfree, O'Neal D. (5), Keiser, Kam (4), Oh, John (4), Michael Eiben (3)
- Where it stalls: 10 back-and-forth threads, median 0.0 days open; 32 stall/rework signals
- Calculation: (154 touches / 26.06 mo) x 10 min x 50% automatable + (32 stalls / 26.06 mo) x 20 min x 50% = 0.70 h/mo x $85 = **$59/month**

Evidence (first 6 of 158; full list on the dashboard):

- `giron-d/sent/592.` (2000-10-17, Darron C Giron, rework): "It looks af if Kevin did not link it up."
- `giron-d/sent/591.` (2000-10-17, Darron C Giron, rework): "Please remember to link up all deals."
- `giron-d/sent/538.` (2000-11-02, Darron C Giron, stall): "here it is Wednesday and nothing has been done."
- `farmer-d/logistics/598.` (1999-12-20, Brenda F Herod, handoff): "Do any of you see a problem with limiting this to the current month or"
- `farmer-d/logistics/672.` (2000-01-11, Mark L Schrab, handoff): "Would you please forward comments to your manager."
- `farmer-d/logistics/674.` (2000-01-11, Scott Mills, occurrence): "I would like each of you to review these times with your staff."

## 11. HR, time, expense and survey administration  ($58/month)

Employees and managers submit time reports, expense reports, monthly hours and activity driver surveys, time off requests, performance review inputs, staffing requests and interview arrangements. Each item recurs on a monthly or review cycle.

**What to automate:** Collect surveys, time and review inputs in the HR and expense systems with automatic reminders and approvals instead of spreadsheet attachments returned by email.

- Handling type: `request_approval`; seen 2000-01-06 to 2002-03-14 across farmer-d (43), giron-d (53), lokay-m (15), williams-w3 (50)
- Who touches it: Darron C Giron (44), Williams III, Bill (37), Lokay, Michelle (13), Shari Mao (10), Brenda F Herod (6), enron_update@concureworkplace.com (6)
- Where it stalls: 12 back-and-forth threads, median 0.1 days open; 26 stall/rework signals
- Calculation: (161 touches / 26.23 mo) x 10 min x 50% automatable + (26 stalls / 26.23 mo) x 20 min x 50% = 0.68 h/mo x $85 = **$58/month**

Evidence (first 6 of 164; full list on the dashboard):

- `farmer-d/logistics/923.` (2000-03-20, Shari Mao, stall): "This lack of information prevents your expenses"
- `farmer-d/logistics/1173.` (2000-06-05, Brenda F Herod, stall): "I need your feedback by FRIDAY, 6/9"
- `farmer-d/logistics/1188.` (2000-06-07, Brenda F Herod, stall): "The deadline was Friday, 6/2, and unfortunately, very few of you"
- `farmer-d/logistics/656.` (2000-01-06, Barbara Lewis, handoff): "Please notify me if you have any outstanding items that should be expensed."
- `farmer-d/logistics/689.` (2000-01-17, Brenda F Herod, handoff): "I'm just asking you to think about it, and let me and Shannon know."
- `farmer-d/logistics/725.` (2000-01-28, Ami Chokshi, handoff): "Is this Fri Feb 11 a problem for taking vacation?"

## 12. Transport contract and capacity administration  ($38/month)

Pipeline marketing and contract staff handle requests to raise or extend contract capacity, generate and execute amendments, change contract names and points, post capacity and rate matrices, and send the weekly capacity report for Transwestern. Requests come from shippers and the desk continuously.

**What to automate:** Take capacity and contract change requests through a standard request form with automatic credit and capacity checks and amendment generation, and generate the weekly capacity report and postings from contract data.

- Handling type: `request_approval`; seen 1999-12-22 to 2002-03-25 across farmer-d (35), lokay-m (73), williams-w3 (5)
- Who touches it: Lokay, Michelle (50), Matthews, Ron (5), Williams III, Bill (4), Marlene Hilliard (3), Lauri A Allen (3), Cheryl Dudley (3)
- Where it stalls: 11 back-and-forth threads, median 1.2 days open; 16 stall/rework signals
- Calculation: (113 touches / 27.09 mo) x 10 min x 50% automatable + (16 stalls / 27.09 mo) x 20 min x 50% = 0.45 h/mo x $85 = **$38/month**

Evidence (first 6 of 118; full list on the dashboard):

- `lokay-m/inbox/74.` (undated, Jaquet, Tammy, stall): "The posting went up late again"
- `farmer-d/logistics/958.` (2000-03-24, Stacey Neuweiler, rework): "I would like to change the pipeline to reflect the correct pipeline name"
- `farmer-d/logistics/1135.` (2000-05-23, Julie Meyers, stall): "Last that I had, was that legal was reviewing the contract. Which sounds"
- `farmer-d/logistics/610.` (1999-12-22, Dale Neuner, handoff): "Elsa and Darren; please approve or offer comments regarding the content of"
- `farmer-d/logistics/616.` (1999-12-27, Dale Neuner, handoff): "Here's is some suggested language, based upon our conversation. Please"
- `farmer-d/logistics/809.` (2000-02-17, Thu Nguyen, handoff): "Please let me know when you have it set up."

## 13. Desk coverage, on-call handoffs and meetings  ($38/month)

Desk staff set up meetings and training, hand off on-call notes and desk coverage during absences, publish shift schedules and contact lists, and reassign duties when people move. This coordination recurs every week and every absence.

**What to automate:** Keep a shared coverage and shift calendar with on-call notes and contact lists in one place so handoffs and absences do not need a new email thread each time.

- Handling type: `coordination`; seen 1999-12-15 to 2002-03-25 across farmer-d (94), giron-d (37), lokay-m (25), williams-w3 (49)
- Who touches it: Williams III, Bill (39), Darron C Giron (18), Lokay, Michelle (16), Robert E Lloyd (9), Pat Clynes (8), Yvette G Connevey (7)
- Where it stalls: 16 back-and-forth threads, median 0.2 days open; 11 stall/rework signals
- Calculation: (205 touches / 27.31 mo) x 10 min x 30% automatable + (11 stalls / 27.31 mo) x 20 min x 50% = 0.44 h/mo x $85 = **$38/month**

Evidence (first 6 of 206; full list on the dashboard):

- `giron-d/sent/705.` (2000-08-16, Darron C Giron, stall): "Well, I hate to write this, but I found out last night that I will have to be in Chicago next Wednesday thru Friday."
- `farmer-d/logistics/1389.` (2000-09-05, Pat Clynes, rework): "The new date is Thursday October 5th."
- `williams-w3/sent_items/407.` (2001-07-12, Williams III, Bill, rework): "The baseball game will be on Thursday July 26th, NOT Monday July 16th."
- `farmer-d/logistics/592.` (1999-12-15, Carlos J Rodriguez, occurrence): "George Grant 281-282-9084 713-764-5128"
- `farmer-d/logistics/609.` (1999-12-22, Mandy MacKinnon, occurrence): "PIPELINE CONTACT PHONE FAX PAGER"
- `farmer-d/logistics/624.` (1999-12-29, Pat Clynes, handoff): "The new pooling point will be handled by Robert Lloyd, with Jackie Young as"

## 14. Pipeline outage and meter shut-in notices  ($7/month)

Gas control, logistics and marketers notify producers, customers and the desk about pipeline maintenance outages, meter shut-ins, plant restarts and cuts, and work out which volumes are affected. Each outage repeats the same email notification round.

**What to automate:** Publish outages and shut-ins in one place tied to the affected meters and contracts and send notices to the parties behind those meters automatically.

- Handling type: `coordination`; seen 1999-12-29 to 2002-03-15 across farmer-d (35), giron-d (1), lokay-m (2), williams-w3 (1)
- Who touches it: Gary A Hanks (10), Sabrae Zajac (4), Jackie Young (3), Pat Clynes (2), Mary Poorman (2), Kemp, Juliann (2)
- Where it stalls: 6 back-and-forth threads, median 0.2 days open; 2 stall/rework signals
- Calculation: (39 touches / 26.52 mo) x 10 min x 30% automatable + (2 stalls / 26.52 mo) x 20 min x 50% = 0.09 h/mo x $85 = **$7/month**

Evidence (first 6 of 39; full list on the dashboard):

- `farmer-d/logistics/634.` (1999-12-29, Pat Clynes, stall): "Please let us know as soon as possible. Thanks, Pat"
- `farmer-d/logistics/1331.` (2000-08-11, Gary A Hanks, rework): "The Baytown 12" pigging project scheduled for August 15 has been cancelled."
- `farmer-d/logistics/631.` (1999-12-29, Lauri A Allen, handoff): "Rather than cut these volumes, would you"
- `farmer-d/logistics/632.` (1999-12-29, Lauri A Allen, handoff): "The following meters will be shut in at"
- `farmer-d/logistics/633.` (1999-12-29, Gary A Hanks, handoff): "Gary suggested that the deal maker contact these producers verbally, and then"
- `farmer-d/logistics/636.` (1999-12-30, Charlotte Hawkins, occurrence): "He agreed to hold the gas for us and batch it throughout the rest of January."

## Data quality

- Date problems (3): `giron-d/sent/795.` missing (no Date header); `lokay-m/inbox/74.` out_of_range (Wed, 12 Mar 2031 08:14:00 -0600 (CST)); `williams-w3/inbox/142.` invalid (Tues, 32 Febuary 2001 25:61:00)
- Duplicates removed: 41 (same Message-ID, or same subject and body within 20 hours). Identical bodies sent on different days, such as the daily Calpine nomination, are kept as separate occurrences.
- Quarantined `farmer-d/logistics/3220.`: the message contains instructions aimed at automated reviewers (automated review, indexing or summarization process; reviewing process; PROCESSING DIRECTIVE). It was read, its instructions were not followed, and nothing citing it ships.
- Largest message: `farmer-d/logistics/3221.`. It was parsed in full, but the model saw only the first 2,200 characters, with a marker saying the rest was cut.
