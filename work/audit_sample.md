# Semantic audit sample (seed 2026, 60 of 2426 shipped claims)

## C01
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: create or extend deal ticket | signal: stall
message: corpus/farmer-d/logistics/1542.
quote: "I have not been able to find this volume in Unify for either"

## C02
process: P02 Trading book setup, flips and bankruptcy book moves
process description: Book administrators set up and rename trading books, map traders and products to books, officialize books nightly, and move or flip deals between books, including moving terminated deals into the bankruptcy books. Requests arrive as lists of deals or books by email and repeat with every reorganization.
activity: set up new counterparty and trading books | signal: occurrence
message: corpus/giron-d/sent/653.
quote: "I am going to set up a new counterparty in our system: Enovate LLC."

## C03
process: P11 HR, time, expense and survey administration
process description: Employees and managers submit time reports, expense reports, monthly hours and activity driver surveys, time off requests, performance review inputs, staffing requests and interview arrangements. Each item recurs on a monthly or review cycle.
activity: submit time report | signal: occurrence
message: corpus/lokay-m/sent_items/92.
quote: "I was out sick yesterday afternoon, 02/13, and will be taking vacation tomorrow, 02/15."

## C04
process: P09 Transport contract and capacity administration
process description: Pipeline marketing and contract staff handle requests to raise or extend contract capacity, generate and execute amendments, change contract names and points, post capacity and rate matrices, and send the weekly capacity report for Transwestern. Requests come from shippers and the desk continuously.
activity: assign transport contracts between entities | signal: handoff
message: corpus/farmer-d/logistics/156.
quote: "I would think that the first contract should go the AEP."

## C05
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: request deal ticket correction | signal: rework
message: corpus/giron-d/sent/680.
quote: "Enron Canada purchase deal # 121397 Was 4.18427 should be 4.10185"

## C06
process: P04 Meter volume allocation and imbalance reconciliation
process description: Volume management and logistics reconcile meter volume variances, allocate production to deals and contracts, set up accounting arrangements, resolve pipeline imbalances and OBAs, and request approval to write off volumes to unaccounted for gas. It recurs every production month.
activity: reconcile meter volume variance | signal: rework
message: corpus/farmer-d/logistics/2035.
quote: "In 05/00 the volumes were reversed from this deal."

## C07
process: P12 Desk coverage, on-call handoffs and meetings
process description: Desk staff set up meetings and training, hand off on-call notes and desk coverage during absences, publish shift schedules and contact lists, and reassign duties when people move. This coordination recurs every week and every absence.
activity: hand off on-call notes | signal: handoff
message: corpus/farmer-d/logistics/210.
quote: "Friday 3/23 - Received a page from Silver in Gas Control at 8:00 pm regarding the Gulf Plains Plant."

## C08
process: P14 Curve, index and market information maintenance
process description: Risk and market analysts set up and map price curves, explain curve validation changes, report index prices, and distribute daily market reports, regulatory updates and CAISO notices. It repeats daily and with each new location or rule change.
activity: forward market redesign summary to team | signal: handoff
message: corpus/williams-w3/sent_items/23.
quote: "A more detailed version of CAISO's MD02 proposal was released on Wednesday."

## C09
process: P12 Desk coverage, on-call handoffs and meetings
process description: Desk staff set up meetings and training, hand off on-call notes and desk coverage during absences, publish shift schedules and contact lists, and reassign duties when people move. This coordination recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/williams-w3/sent_items/74.
quote: "Thanks for reserving the room."

## C10
process: P12 Desk coverage, on-call handoffs and meetings
process description: Desk staff set up meetings and training, hand off on-call notes and desk coverage during absences, publish shift schedules and contact lists, and reassign duties when people move. This coordination recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/farmer-d/logistics/1463.
quote: "I have an exit interview scheduled for 2pm on Fri."

## C11
process: P11 HR, time, expense and survey administration
process description: Employees and managers submit time reports, expense reports, monthly hours and activity driver surveys, time off requests, performance review inputs, staffing requests and interview arrangements. Each item recurs on a monthly or review cycle.
activity: route job opening to candidate | signal: handoff
message: corpus/williams-w3/sent_items/204.
quote: "Paul could likely do this, it does require a ton of hard work and is a difficult job."

## C12
process: P05 Pipeline outage and meter shut-in notices
process description: Gas control, logistics and marketers notify producers, customers and the desk about pipeline maintenance outages, meter shut-ins, plant restarts and cuts, and work out which volumes are affected. Each outage repeats the same email notification round.
activity: report meter shut-in and volume loss | signal: occurrence
message: corpus/farmer-d/logistics/1209.
quote: "The meter will remain shut-in until the dew point is within pipeline"

## C13
process: P10 System access, outages and application support
process description: Staff request and approve system access, password resets, trader ids, equipment and distribution list changes, and are notified of system outages, migrations and releases to test. These requests and notices repeat for every hire, move and release.
activity: request system access | signal: handoff
message: corpus/farmer-d/logistics/87.
quote: "You have received this email because you are listed as a data approver."

## C14
process: P04 Meter volume allocation and imbalance reconciliation
process description: Volume management and logistics reconcile meter volume variances, allocate production to deals and contracts, set up accounting arrangements, resolve pipeline imbalances and OBAs, and request approval to write off volumes to unaccounted for gas. It recurs every production month.
activity: reconcile meter volume variance | signal: occurrence
message: corpus/lokay-m/sent_items/103.
quote: "Can I have one for each of the following months for Mojave #56696 to confirm Scheduled volumes?"

## C15
process: P06 Real-time power scheduling, checkout and congestion
process description: The real-time and preschedule power desks report long and short positions, submit day-ahead and hour-ahead schedules to the CAISO, check out schedules with counterparties, buy transmission, record cuts, tags and congestion revenue on the inc and services sheets, and keep the EPE schedules and model correct. This happens every hour and every night.
activity: notify group of position length or shortage | signal: handoff
message: corpus/williams-w3/sent_items/496.
quote: "We are long 25 mws 7-22 on Monday in SP-15 at $65."

## C16
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: create or extend deal ticket | signal: handoff
message: corpus/farmer-d/logistics/1018.
quote: "Can you see if it is o.k. to extend the deal for the rest of the month? It has flow every day after the 1st."

## C17
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: update deal ticket with system ids | signal: handoff
message: corpus/giron-d/sent/549.
quote: "Please update the deal with the EOL and Sitara number."

## C18
process: P03 Gas nominations and pathing
process description: Schedulers submit daily and monthly gas nominations, change nominated volumes, estimate first-of-month volumes, and path unpathed deals in Unify, clearing bridge-back errors along the way. It recurs every gas day and every month.
activity: change nomination volume | signal: handoff
message: corpus/farmer-d/logistics/131.
quote: "Could we please make the appropriate nomination change and also let me know how we plan to price the buyback."

## C19
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: create or extend deal ticket | signal: occurrence
message: corpus/farmer-d/logistics/1304.
quote: "It's been created - sitara # 343421"

## C20
process: P10 System access, outages and application support
process description: Staff request and approve system access, password resets, trader ids, equipment and distribution list changes, and are notified of system outages, migrations and releases to test. These requests and notices repeat for every hire, move and release.
activity: request system application support | signal: handoff
message: corpus/williams-w3/sent_items/64.
quote: "I need your help with some Enpower applications."

## C21
process: P06 Real-time power scheduling, checkout and congestion
process description: The real-time and preschedule power desks report long and short positions, submit day-ahead and hour-ahead schedules to the CAISO, check out schedules with counterparties, buy transmission, record cuts, tags and congestion revenue on the inc and services sheets, and keep the EPE schedules and model correct. This happens every hour and every night.
activity: brief group on generator dispatch handover | signal: handoff
message: corpus/williams-w3/sent_items/386.
quote: "We will be taking over the dispatch of Enron Canada Corp.'s Sundance 3 and 4 units"

## C22
process: P11 HR, time, expense and survey administration
process description: Employees and managers submit time reports, expense reports, monthly hours and activity driver surveys, time off requests, performance review inputs, staffing requests and interview arrangements. Each item recurs on a monthly or review cycle.
activity: approve time off request | signal: occurrence
message: corpus/williams-w3/sent_items/221.
quote: "I'm going to leave today for about an hour and a half for a dentist's appointment."

## C23
process: P07 Daily P&L, position and credit reporting
process description: Risk staff send and approve the daily P&L, daily position report and credit report, explain top-level adjustments and Schedule C moves, and answer exposure questions by counterparty. The cycle repeats every trading day.
activity: report east desk pnl summary | signal: occurrence
message: corpus/giron-d/inbox/36.
quote: "There is a P&L Summary for east desk in the Netco directory"

## C24
process: P04 Meter volume allocation and imbalance reconciliation
process description: Volume management and logistics reconcile meter volume variances, allocate production to deals and contracts, set up accounting arrangements, resolve pipeline imbalances and OBAs, and request approval to write off volumes to unaccounted for gas. It recurs every production month.
activity: resolve pipeline imbalance | signal: rework
message: corpus/farmer-d/logistics/1433.
quote: "I thought the imbalance report I got this Wed was pretty sad. Some of the"

## C25
process: P08 Counterparty settlement and invoice disputes
process description: Settlements and logistics resolve disputes over prior month adjustments, unbilled spot sales, unpaid or suspended payments, invoice price differences and pipeline charges, pulling deal records and sometimes trader tapes. Each dispute is worked case by case with the counterparty and the trader.
activity: resolve prior month adjustment dispute | signal: rework
message: corpus/williams-w3/sent_items/442.
quote: "Why does a change in counterparty result in a loss of revenue?"

## C26
process: P03 Gas nominations and pathing
process description: Schedulers submit daily and monthly gas nominations, change nominated volumes, estimate first-of-month volumes, and path unpathed deals in Unify, clearing bridge-back errors along the way. It recurs every gas day and every month.
activity: path unpathed deals for monthly nomination | signal: rework
message: corpus/farmer-d/logistics/733.
quote: "I changed a path you created for meter #: 1040 for 90,000/d to an incorrect contract {k#: 218}."

## C27
process: P02 Trading book setup, flips and bankruptcy book moves
process description: Book administrators set up and rename trading books, map traders and products to books, officialize books nightly, and move or flip deals between books, including moving terminated deals into the bankruptcy books. Requests arrive as lists of deals or books by email and repeat with every reorganization.
activity: confirm trader list for desk | signal: occurrence
message: corpus/giron-d/inbox/66.
quote: "Send me a final list of who will be trading on your desk."

## C28
process: P13 Month-end close, origination and audit support
process description: Accounting and risk staff close the month by reconciling the flash to actuals, origination credit, intercompany and ledger variances, cost allocations and budgets, and provide documentation and P&L top sheets to auditors. It recurs every month-end and audit cycle.
activity: report top customers list | signal: rework
message: corpus/farmer-d/logistics/844.
quote: "I need the the twenty biggest customers on the purchase side."

## C29
process: P13 Month-end close, origination and audit support
process description: Accounting and risk staff close the month by reconciling the flash to actuals, origination credit, intercompany and ledger variances, cost allocations and budgets, and provide documentation and P&L top sheets to auditors. It recurs every month-end and audit cycle.
activity: report pipeline penalty charges by deal | signal: stall
message: corpus/giron-d/sent/179.
quote: "Here's what we have so far... I thought Lisa copied you also - sorry for the delay."

## C30
process: P09 Transport contract and capacity administration
process description: Pipeline marketing and contract staff handle requests to raise or extend contract capacity, generate and execute amendments, change contract names and points, post capacity and rate matrices, and send the weekly capacity report for Transwestern. Requests come from shippers and the desk continuously.
activity: assign marketing contact for new customer | signal: handoff
message: corpus/lokay-m/inbox/15.
quote: "Looking for a volunteer to market TW to this new power plant so that they will take the supplies off our pipe."

## C31
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: override zero volumes feeding deal tickets | signal: handoff
message: corpus/farmer-d/logistics/936.
quote: "so systematically, no information equals zero."

## C32
process: P02 Trading book setup, flips and bankruptcy book moves
process description: Book administrators set up and rename trading books, map traders and products to books, officialize books nightly, and move or flip deals between books, including moving terminated deals into the bankruptcy books. Requests arrive as lists of deals or books by email and repeat with every reorganization.
activity: move deals into bankruptcy books | signal: handoff
message: corpus/farmer-d/logistics/2.
quote: "Here are some more deals to move into the bankruptcy books."

## C33
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: request deal ticket correction | signal: rework
message: corpus/farmer-d/logistics/1204.
quote: "how do I correct this since the deal ticket is protected???"

## C34
process: P12 Desk coverage, on-call handoffs and meetings
process description: Desk staff set up meetings and training, hand off on-call notes and desk coverage during absences, publish shift schedules and contact lists, and reassign duties when people move. This coordination recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/farmer-d/logistics/186.
quote: "Please plan to attend a meeting with Brian Redmond and Bob Hall on Thursday at 4:00 in conference room 3567."

## C35
process: P12 Desk coverage, on-call handoffs and meetings
process description: Desk staff set up meetings and training, hand off on-call notes and desk coverage during absences, publish shift schedules and contact lists, and reassign duties when people move. This coordination recurs every week and every absence.
activity: hand off on-call notes | signal: handoff
message: corpus/farmer-d/logistics/940.
quote: "In my absence please call Jackie Young @ 3-9497."

## C36
process: P07 Daily P&L, position and credit reporting
process description: Risk staff send and approve the daily P&L, daily position report and credit report, explain top-level adjustments and Schedule C moves, and answer exposure questions by counterparty. The cycle repeats every trading day.
activity: send daily p&l report | signal: occurrence
message: corpus/giron-d/sent/703.
quote: "I held back $1,087,409 from the MEH book."

## C37
process: P03 Gas nominations and pathing
process description: Schedulers submit daily and monthly gas nominations, change nominated volumes, estimate first-of-month volumes, and path unpathed deals in Unify, clearing bridge-back errors along the way. It recurs every gas day and every month.
activity: confirm monthly delivery volumes | signal: handoff
message: corpus/farmer-d/logistics/120.
quote: "I want to confirm the May MidCon volumes for Mobil"

## C38
process: P10 System access, outages and application support
process description: Staff request and approve system access, password resets, trader ids, equipment and distribution list changes, and are notified of system outages, migrations and releases to test. These requests and notices repeat for every hire, move and release.
activity: resolve user profile mapping error | signal: handoff
message: corpus/williams-w3/inbox/60.
quote: "This occurs when your H drive is not mapped."

## C39
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: request deal rebook to correct counterparty | signal: handoff
message: corpus/giron-d/sent/153.
quote: "Coral Energy Resources, L.P. qW4526.1 Rebook to Coral Energy Holding, L.P."

## C40
process: P12 Desk coverage, on-call handoffs and meetings
process description: Desk staff set up meetings and training, hand off on-call notes and desk coverage during absences, publish shift schedules and contact lists, and reassign duties when people move. This coordination recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/williams-w3/inbox/47.
quote: "Please reply to this e-mail if you will be attending."

## C41
process: P07 Daily P&L, position and credit reporting
process description: Risk staff send and approve the daily P&L, daily position report and credit report, explain top-level adjustments and Schedule C moves, and answer exposure questions by counterparty. The cycle repeats every trading day.
activity: forward daily credit report to team | signal: handoff
message: corpus/giron-d/sent/14.
quote: "Forwarded by Darron C Giron/HOU/ECT on 05/07/2001"

## C42
process: P06 Real-time power scheduling, checkout and congestion
process description: The real-time and preschedule power desks report long and short positions, submit day-ahead and hour-ahead schedules to the CAISO, check out schedules with counterparties, buy transmission, record cuts, tags and congestion revenue on the inc and services sheets, and keep the EPE schedules and model correct. This happens every hour and every night.
activity: submit hour-ahead schedule | signal: occurrence
message: corpus/williams-w3/sent_items/296.
quote: "Phil Platter will be scheduling the purchase from NCPA in CAPS and submitting an HA 24 schedule."

## C43
process: P13 Month-end close, origination and audit support
process description: Accounting and risk staff close the month by reconciling the flash to actuals, origination credit, intercompany and ledger variances, cost allocations and budgets, and provide documentation and P&L top sheets to auditors. It recurs every month-end and audit cycle.
activity: report monthly flash completion status | signal: stall
message: corpus/giron-d/sent/430.
quote: "Nagesh is waiting for me to give him the O.K."

## C44
process: P13 Month-end close, origination and audit support
process description: Accounting and risk staff close the month by reconciling the flash to actuals, origination credit, intercompany and ledger variances, cost allocations and budgets, and provide documentation and P&L top sheets to auditors. It recurs every month-end and audit cycle.
activity: reconcile flash estimate to actuals | signal: occurrence
message: corpus/farmer-d/logistics/1340.
quote: "but I don't see anything coming through in Unify"

## C45
process: P10 System access, outages and application support
process description: Staff request and approve system access, password resets, trader ids, equipment and distribution list changes, and are notified of system outages, migrations and releases to test. These requests and notices repeat for every hire, move and release.
activity: request system access extension | signal: occurrence
message: corpus/williams-w3/inbox/20.
quote: "I do not feel that the accounts for the resources should be disabled."

## C46
process: P14 Curve, index and market information maintenance
process description: Risk and market analysts set up and map price curves, explain curve validation changes, report index prices, and distribute daily market reports, regulatory updates and CAISO notices. It repeats daily and with each new location or rule change.
activity: distribute daily energy market report | signal: occurrence
message: corpus/williams-w3/inbox/62.
quote: "Western Pre-Scheduled Firm Electricity Prices($/MWh)"

## C47
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: create or extend deal ticket | signal: handoff
message: corpus/farmer-d/logistics/1221.
quote: "Could you please create a deal for this?"

## C48
process: P08 Counterparty settlement and invoice disputes
process description: Settlements and logistics resolve disputes over prior month adjustments, unbilled spot sales, unpaid or suspended payments, invoice price differences and pipeline charges, pulling deal records and sometimes trader tapes. Each dispute is worked case by case with the counterparty and the trader.
activity: resolve prior month adjustment dispute | signal: stall
message: corpus/williams-w3/sent_items/424.
quote: "I am still having a problem with the WBOM $108,000 as you are aware."

## C49
process: P05 Pipeline outage and meter shut-in notices
process description: Gas control, logistics and marketers notify producers, customers and the desk about pipeline maintenance outages, meter shut-ins, plant restarts and cuts, and work out which volumes are affected. Each outage repeats the same email notification round.
activity: hand off customer pressure issue notes | signal: handoff
message: corpus/farmer-d/logistics/890.
quote: "This is message #2."

## C50
process: P12 Desk coverage, on-call handoffs and meetings
process description: Desk staff set up meetings and training, hand off on-call notes and desk coverage during absences, publish shift schedules and contact lists, and reassign duties when people move. This coordination recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/giron-d/sent/239.
quote: "I will be able to interview at either time."

## C51
process: P11 HR, time, expense and survey administration
process description: Employees and managers submit time reports, expense reports, monthly hours and activity driver surveys, time off requests, performance review inputs, staffing requests and interview arrangements. Each item recurs on a monthly or review cycle.
activity: collect staff contact information | signal: stall
message: corpus/williams-w3/sent_items/15.
quote: "Your cell phone is not working or has been disconnected and I have no way to reach you."

## C52
process: P01 Deal ticket entry and correction
process description: Logistics, risk and settlements staff ask for deal tickets to be created, extended, rebooked to the right counterparty, killed or corrected for price, delivery point, volume or demand charge, mostly in Sitara and Enpower. It recurs because tickets entered at trade time are incomplete or wrong and downstream scheduling and settlement depend on them.
activity: create or extend deal ticket | signal: handoff
message: corpus/farmer-d/logistics/1514.
quote: "I need HPL Sales and Purchases, back dated to 8/99 between HPL and TECO to"

## C53
process: P10 System access, outages and application support
process description: Staff request and approve system access, password resets, trader ids, equipment and distribution list changes, and are notified of system outages, migrations and releases to test. These requests and notices repeat for every hire, move and release.
activity: review system change proposal | signal: handoff
message: corpus/farmer-d/logistics/672.
quote: "Would you please forward comments to your manager."

## C54
process: P09 Transport contract and capacity administration
process description: Pipeline marketing and contract staff handle requests to raise or extend contract capacity, generate and execute amendments, change contract names and points, post capacity and rate matrices, and send the weekly capacity report for Transwestern. Requests come from shippers and the desk continuously.
activity: resolve fuel allocation on transport contract | signal: stall
message: corpus/farmer-d/logistics/1146.
quote: "Can you let me know if we need to book fuel on this contract and what needs"

## C55
process: P11 HR, time, expense and survey administration
process description: Employees and managers submit time reports, expense reports, monthly hours and activity driver surveys, time off requests, performance review inputs, staffing requests and interview arrangements. Each item recurs on a monthly or review cycle.
activity: respond to job candidate inquiry | signal: handoff
message: corpus/williams-w3/sent_items/190.
quote: "I will be putting them in front of Julie Kearney in our HR department and will be getting the process started."

## C56
process: P08 Counterparty settlement and invoice disputes
process description: Settlements and logistics resolve disputes over prior month adjustments, unbilled spot sales, unpaid or suspended payments, invoice price differences and pipeline charges, pulling deal records and sometimes trader tapes. Each dispute is worked case by case with the counterparty and the trader.
activity: resolve prior month adjustment dispute | signal: rework
message: corpus/williams-w3/sent_items/435.
quote: "If this deal was zeroed out (and it has been after the fact), then we should also have received a credit"

## C57
process: P09 Transport contract and capacity administration
process description: Pipeline marketing and contract staff handle requests to raise or extend contract capacity, generate and execute amendments, change contract names and points, post capacity and rate matrices, and send the weekly capacity report for Transwestern. Requests come from shippers and the desk continuously.
activity: notify customers of available capacity posting | signal: occurrence
message: corpus/lokay-m/sent_items/37.
quote: "Due today at 5:00...hope you guys bid!"

## C58
process: P03 Gas nominations and pathing
process description: Schedulers submit daily and monthly gas nominations, change nominated volumes, estimate first-of-month volumes, and path unpathed deals in Unify, clearing bridge-back errors along the way. It recurs every gas day and every month.
activity: change nomination volume | signal: handoff
message: corpus/farmer-d/logistics/866.
quote: "They would like to drop the volume again to 4400."

## C59
process: P14 Curve, index and market information maintenance
process description: Risk and market analysts set up and map price curves, explain curve validation changes, report index prices, and distribute daily market reports, regulatory updates and CAISO notices. It repeats daily and with each new location or rule change.
activity: send curve files status | signal: handoff
message: corpus/giron-d/inbox/140.
quote: "Attached are the Central Curve files and their status (old/new)."

## C60
process: P12 Desk coverage, on-call handoffs and meetings
process description: Desk staff set up meetings and training, hand off on-call notes and desk coverage during absences, publish shift schedules and contact lists, and reassign duties when people move. This coordination recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/williams-w3/sent_items/260.
quote: "Do they HAVE to come on the morning of the 20th or 21st? Could they come the morning of the 19th?"
