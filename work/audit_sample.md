# Semantic audit sample (seed 2026, 60 of 2069 shipped claims)

## C01
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: review swap profile with counterparty | signal: handoff
message: corpus/farmer-d/logistics/197.
quote: "Darren, Thanks for your patience. Call me when you have the time to go over this."

## C02
process: P07 Daily P&L, position and credit reporting
process description: Risk and desk staff produce and forward the daily credit report, daily position report, P&L, Schedule C and top-level adjustments, origination credits and month-end flash figures. It recurs every trading day and every close.
activity: distribute daily credit report | signal: handoff
message: corpus/giron-d/sent/264.
quote: "Forwarded by Darron C Giron/HOU/ECT on"

## C03
process: P10 System access, outage and migration support
process description: Staff request system access and password changes, announce system downtime, test new releases, and handle migration of users, files and spreadsheets to new environments (Netco, UBS). It recurs with every new hire, release and system change.
activity: announce system maintenance outage | signal: occurrence
message: corpus/williams-w3/sent_items/83.
quote: "Please note Enpower will be shut down for maintenence during the coming Thanksgiving weekend."

## C04
process: P03 Meter volume reconciliation and allocation
process description: Volume management and logistics reconcile meter volume variances, reallocate meter volumes to the correct contract or deal, chase flow with no deal or contract, fix bridgeback errors and approve volume write-offs. It recurs every production month at every meter that does not tie.
activity: reconcile meter volume variance | signal: handoff
message: corpus/farmer-d/logistics/1540.
quote: "please check against your numbers ASAP"

## C05
process: P04 Gas nominations, pathing and transport contract changes
process description: Schedulers receive daily and monthly nominations from customers and producers, change nominated volumes, path deals in Unify, and request contract capacity increases, amendments and terminations with pipelines. It recurs every gas day and every first-of-month.
activity: send nomination changes spreadsheet | signal: occurrence
message: corpus/farmer-d/logistics/816.
quote: "(See attached file: HPL-Feb.xls)"

## C06
process: P10 System access, outage and migration support
process description: Staff request system access and password changes, announce system downtime, test new releases, and handle migration of users, files and spreadsheets to new environments (Netco, UBS). It recurs with every new hire, release and system change.
activity: request system access | signal: occurrence
message: corpus/williams-w3/inbox/19.
quote: "It is in the best interest of the Estate to keep these accounts active until the Estate has a solid alternative plan established!"

## C07
process: P09 West real-time power scheduling and CAISO settlement
process description: The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.
activity: call in real-time schedule changes | signal: occurrence
message: corpus/williams-w3/sent_items/487.
quote: "These schedule changes must be called in. Just a reminder."

## C08
process: P10 System access, outage and migration support
process description: Staff request system access and password changes, announce system downtime, test new releases, and handle migration of users, files and spreadsheets to new environments (Netco, UBS). It recurs with every new hire, release and system change.
activity: announce system downtime | signal: occurrence
message: corpus/williams-w3/sent_items/160.
quote: "Enpower will be down from 5 AM to 7 AM."

## C09
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: create or extend deal ticket | signal: handoff
message: corpus/farmer-d/logistics/896.
quote: "Can you please check into whether or not the below deals for the above meters"

## C10
process: P04 Gas nominations, pathing and transport contract changes
process description: Schedulers receive daily and monthly nominations from customers and producers, change nominated volumes, path deals in Unify, and request contract capacity increases, amendments and terminations with pipelines. It recurs every gas day and every first-of-month.
activity: correct scheduling discrepancies in system | signal: rework
message: corpus/farmer-d/logistics/1008.
quote: "It is very important that King Ranch is accurately scheduled in the"

## C11
process: P03 Meter volume reconciliation and allocation
process description: Volume management and logistics reconcile meter volume variances, reallocate meter volumes to the correct contract or deal, chase flow with no deal or contract, fix bridgeback errors and approve volume write-offs. It recurs every production month at every meter that does not tie.
activity: send accumulated volume spreadsheet | signal: handoff
message: corpus/farmer-d/logistics/1426.
quote: "To: "'Silver Breaux HPL'" <SBreaux@enron.com>"

## C12
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: request deal ticket correction | signal: handoff
message: corpus/farmer-d/logistics/173.
quote: "this deal is in for 5322 and I confirmed 5323, do you mind if I up it one giant decatherm."

## C13
process: P10 System access, outage and migration support
process description: Staff request system access and password changes, announce system downtime, test new releases, and handle migration of users, files and spreadsheets to new environments (Netco, UBS). It recurs with every new hire, release and system change.
activity: update spreadsheet links after book change | signal: manual_step
message: corpus/giron-d/inbox/50.
quote: "you may need to edit your Copy Physical Macro in your P&L's"

## C14
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: request deal ticket price correction | signal: occurrence
message: corpus/farmer-d/logistics/1519.
quote: "Hesco is showing a price of $2.85 for tne 29 & 30"

## C15
process: P09 West real-time power scheduling and CAISO settlement
process description: The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.
activity: reconcile dispatch quantity discrepancy with iso | signal: rework
message: corpus/williams-w3/sent_items/234.
quote: "It still is in the master file at 87.92."

## C16
process: P04 Gas nominations, pathing and transport contract changes
process description: Schedulers receive daily and monthly nominations from customers and producers, change nominated volumes, path deals in Unify, and request contract capacity increases, amendments and terminations with pipelines. It recurs every gas day and every first-of-month.
activity: estimate monthly nomination volumes | signal: occurrence
message: corpus/farmer-d/logistics/1053.
quote: "These are my estimates. The volumes for April at T-ville and Colorado RS are"

## C17
process: P11 Meetings, training, staffing and desk coverage
process description: Managers and staff schedule meetings and training sessions, hand off on-call notes and desk coverage during absences, swap shifts, and coordinate hiring and analyst staffing. It recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/williams-w3/sent_items/484.
quote: "There will be a Real-Time Group Meeting on July 9th at 4:30."

## C18
process: P11 Meetings, training, staffing and desk coverage
process description: Managers and staff schedule meetings and training sessions, hand off on-call notes and desk coverage during absences, swap shifts, and coordinate hiring and analyst staffing. It recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/giron-d/sent/239.
quote: "I will be able to interview at either time."

## C19
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: create or extend deal ticket | signal: handoff
message: corpus/farmer-d/logistics/755.
quote: "Can you please extend the deal thru 2-1-00 to cover this small volume?"

## C20
process: P11 Meetings, training, staffing and desk coverage
process description: Managers and staff schedule meetings and training sessions, hand off on-call notes and desk coverage during absences, swap shifts, and coordinate hiring and analyst staffing. It recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/lokay-m/sent_items/136.
quote: "Let's get together to discuss the above storage project, benefits, risks, and basic strategy for TW."

## C21
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: create or extend deal ticket | signal: stall
message: corpus/farmer-d/logistics/95.
quote: "I have not heard back from Mike Olsen on this. Can you extend this deal for me?"

## C22
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: request deal ticket correction | signal: occurrence
message: corpus/giron-d/sent/508.
quote: "Could you please change its price to 4.417791 (S#27239)?"

## C23
process: P02 Trading book, curve and mapping administration
process description: Book administrators set up new trading books, move or flip deals between books (including into the bankruptcy books), maintain curve and product mappings, and officialize books nightly. It recurs with every reorganization, new desk, new curve and terminated counterparty.
activity: add new curves to system | signal: handoff
message: corpus/giron-d/sent/573.
quote: "I have added two curves in Publ Names: WY/WELLHEAD and WY/MKTZONE."

## C24
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: update deal volumes or amounts in system | signal: handoff
message: corpus/giron-d/sent/762.
quote: "Can you update for transport? Sitara #131389 (North Shore) and #131405"

## C25
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: create or extend deal ticket | signal: handoff
message: corpus/farmer-d/logistics/1404.
quote: "Daren - can you get a deal set up for meter 6879 for Sept. 00? There is flow"

## C26
process: P13 Audit, liquidation and valuation support requests
process description: Risk and accounting staff answer auditor and accounting requests for deal documentation, P&L top sheets, liquidation support and MTM valuations. It recurs at each audit, close and valuation request.
activity: send deal valuation files to colleague | signal: stall
message: corpus/giron-d/sent/423.
quote: "The file is too large to email."

## C27
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: create or extend deal ticket | signal: handoff
message: corpus/farmer-d/logistics/148.
quote: "I need deal ticket 745546 extended on both ends."

## C28
process: P07 Daily P&L, position and credit reporting
process description: Risk and desk staff produce and forward the daily credit report, daily position report, P&L, Schedule C and top-level adjustments, origination credits and month-end flash figures. It recurs every trading day and every close.
activity: send financial deal position file | signal: stall
message: corpus/giron-d/inbox/78.
quote: "Here is the file. It contains only financial trades in the active NG-PRICE book."

## C29
process: P02 Trading book, curve and mapping administration
process description: Book administrators set up new trading books, move or flip deals between books (including into the bankruptcy books), maintain curve and product mappings, and officialize books nightly. It recurs with every reorganization, new desk, new curve and terminated counterparty.
activity: move deals between books | signal: handoff
message: corpus/giron-d/inbox/55.
quote: "Here are a few more stragglers to move into the bankruptcy books:"

## C30
process: P10 System access, outage and migration support
process description: Staff request system access and password changes, announce system downtime, test new releases, and handle migration of users, files and spreadsheets to new environments (Netco, UBS). It recurs with every new hire, release and system change.
activity: approve scheduled system outage | signal: handoff
message: corpus/williams-w3/sent_items/29.
quote: "Real-Time is on board and is comfortable with this...any questions from settlements?"

## C31
process: P11 Meetings, training, staffing and desk coverage
process description: Managers and staff schedule meetings and training sessions, hand off on-call notes and desk coverage during absences, swap shifts, and coordinate hiring and analyst staffing. It recurs every week and every absence.
activity: enroll in training class | signal: occurrence
message: corpus/farmer-d/logistics/2053.
quote: "Stacey Neuweiler is enrolled in Communicating Effectively"

## C32
process: P07 Daily P&L, position and credit reporting
process description: Risk and desk staff produce and forward the daily credit report, daily position report, P&L, Schedule C and top-level adjustments, origination credits and month-end flash figures. It recurs every trading day and every close.
activity: adjust schedule c amount | signal: occurrence
message: corpus/giron-d/sent/200.
quote: "We are taking $100M to Schedule C tonight."

## C33
process: P05 Pipeline outage, meter shut-in and supply cut notices
process description: Gas control, logistics and marketers relay planned maintenance outages, pigging, meter shut-ins, plant outages, new wells and supply cuts to schedulers, producers and traders, and work out which meters and nominations are affected. It recurs with every field and pipeline event.
activity: report plant outage affecting flow | signal: occurrence
message: corpus/farmer-d/logistics/1128.
quote: "The MTBE plant went down about 1 a.m. on Saturday morning, May 20, as a"

## C34
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: create or extend deal ticket | signal: handoff
message: corpus/giron-d/sent/676.
quote: "Do you have a ticket for the above referenced deal? I am trying to find"

## C35
process: P06 Counterparty price, invoice and imbalance disputes
process description: Logistics, settlements and traders resolve pipeline imbalances, counterparty price and invoice disputes, unbilled or unpaid sales and prior month adjustments by comparing deal tickets against counterparty statements. It recurs every settlement cycle for every deal that does not tie to the invoice.
activity: locate deal for counterparty invoice | signal: stall
message: corpus/giron-d/sent/630.
quote: "Trying to wrap up as much as I can before my last day on Friday. Have you"

## C36
process: P09 West real-time power scheduling and CAISO settlement
process description: The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.
activity: report short position to desk | signal: handoff
message: corpus/williams-w3/sent_items/310.
quote: "We are short 25 mws in SP15 at $43 for Tuesday."

## C37
process: P11 Meetings, training, staffing and desk coverage
process description: Managers and staff schedule meetings and training sessions, hand off on-call notes and desk coverage during absences, swap shifts, and coordinate hiring and analyst staffing. It recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/williams-w3/inbox/27.
quote: "Please let me know if you will not be able to attend this session."

## C38
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: create or extend deal ticket | signal: stall
message: corpus/farmer-d/logistics/1485.
quote: "Daren - What is the status of meter 6387?"

## C39
process: P04 Gas nominations, pathing and transport contract changes
process description: Schedulers receive daily and monthly nominations from customers and producers, change nominated volumes, path deals in Unify, and request contract capacity increases, amendments and terminations with pipelines. It recurs every gas day and every first-of-month.
activity: request contract name change | signal: handoff
message: corpus/lokay-m/sent_items/149.
quote: "Can we update the name from BURLINGTON RESOURCES TRADING, INC. to BURLINGTON RESOURCES Gathering, INC."

## C40
process: P09 West real-time power scheduling and CAISO settlement
process description: The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.
activity: announce trading procedure changes to group | signal: occurrence
message: corpus/williams-w3/sent_items/65.
quote: "we can only purchase up to 100 mws from APS transmission."

## C41
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: create or extend deal ticket | signal: occurrence
message: corpus/farmer-d/logistics/191.
quote: "We unpathed the gathering agreement and brokered the HPL purchase to the TU tickets"

## C42
process: P10 System access, outage and migration support
process description: Staff request system access and password changes, announce system downtime, test new releases, and handle migration of users, files and spreadsheets to new environments (Netco, UBS). It recurs with every new hire, release and system change.
activity: confirm trader system setup | signal: stall
message: corpus/williams-w3/inbox/56.
quote: "If you're receiving this email its because we're still waiting on a response from you."

## C43
process: P09 West real-time power scheduling and CAISO settlement
process description: The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.
activity: communicate trading procedure with affiliate | signal: handoff
message: corpus/williams-w3/sent_items/488.
quote: "Going forward we will be transacting with Enron Canada Corp on an over-the-counter basis."

## C44
process: P08 Pipeline capacity, flow and volume reports
process description: Transwestern and HPL staff compile and send the weekly capacity report, daily and month-to-date flow numbers, capacity postings, contract status and expiration reports, and monthly volume and storage spreadsheets. It recurs on a fixed daily, weekly or monthly calendar.
activity: send weekly capacity report | signal: occurrence
message: corpus/lokay-m/sent_items/146.
quote: "Transwestern's average deliveries to California were 989 MMBtu/d (91%), with San Juan lateral throughput at 877 MMBtu/d."

## C45
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: request deal ticket correction | signal: rework
message: corpus/farmer-d/logistics/985.
quote: "separating the Carthage meter to a new ticket."

## C46
process: P10 System access, outage and migration support
process description: Staff request system access and password changes, announce system downtime, test new releases, and handle migration of users, files and spreadsheets to new environments (Netco, UBS). It recurs with every new hire, release and system change.
activity: request system access | signal: handoff
message: corpus/williams-w3/inbox/17.
quote: "What do we need to do to make sure these accounts stay active past Sunday?"

## C47
process: P09 West real-time power scheduling and CAISO settlement
process description: The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.
activity: notify iso of generator outage | signal: occurrence
message: corpus/williams-w3/sent_items/409.
quote: "We will continue our practice of notifying the CAISO as soon as possible regarding outages."

## C48
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: request deal ticket correction | signal: handoff
message: corpus/farmer-d/logistics/113.
quote: "I needed the demand charge for April entered on supply deal 229758."

## C49
process: P08 Pipeline capacity, flow and volume reports
process description: Transwestern and HPL staff compile and send the weekly capacity report, daily and month-to-date flow numbers, capacity postings, contract status and expiration reports, and monthly volume and storage spreadsheets. It recurs on a fixed daily, weekly or monthly calendar.
activity: report daily actual flow volumes | signal: occurrence
message: corpus/farmer-d/logistics/821.
quote: "I have updated the flow volumes for HL&P"

## C50
process: P11 Meetings, training, staffing and desk coverage
process description: Managers and staff schedule meetings and training sessions, hand off on-call notes and desk coverage during absences, swap shifts, and coordinate hiring and analyst staffing. It recurs every week and every absence.
activity: hand off on-call notes | signal: handoff
message: corpus/farmer-d/logistics/2007.
quote: "Here is the weekend calls"

## C51
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: add comments to flexible product tickets | signal: handoff
message: corpus/farmer-d/logistics/1248.
quote: "I stressed to the Sitara/EOL folks the importance of adding comments"

## C52
process: P10 System access, outage and migration support
process description: Staff request system access and password changes, announce system downtime, test new releases, and handle migration of users, files and spreadsheets to new environments (Netco, UBS). It recurs with every new hire, release and system change.
activity: communicate data scrape url change | signal: handoff
message: corpus/williams-w3/inbox/80.
quote: "Click on current.asp to have the page automatically refresh."

## C53
process: P09 West real-time power scheduling and CAISO settlement
process description: The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.
activity: verify counterparty schedules in real time | signal: manual_step
message: corpus/williams-w3/sent_items/36.
quote: "Lets keep checking TNP schedules real-time to minimize inadverdant on this sale."

## C54
process: P11 Meetings, training, staffing and desk coverage
process description: Managers and staff schedule meetings and training sessions, hand off on-call notes and desk coverage during absences, swap shifts, and coordinate hiring and analyst staffing. It recurs every week and every absence.
activity: coordinate meeting or schedule | signal: handoff
message: corpus/farmer-d/logistics/2059.
quote: "Heather will be calling each of up to set up a time to discuss your review"

## C55
process: P06 Counterparty price, invoice and imbalance disputes
process description: Logistics, settlements and traders resolve pipeline imbalances, counterparty price and invoice disputes, unbilled or unpaid sales and prior month adjustments by comparing deal tickets against counterparty statements. It recurs every settlement cycle for every deal that does not tie to the invoice.
activity: resolve prior month adjustment dispute | signal: stall
message: corpus/williams-w3/sent_items/424.
quote: "I am still having a problem with the WBOM $108,000 as you are aware."

## C56
process: P11 Meetings, training, staffing and desk coverage
process description: Managers and staff schedule meetings and training sessions, hand off on-call notes and desk coverage during absences, swap shifts, and coordinate hiring and analyst staffing. It recurs every week and every absence.
activity: coordinate meeting or schedule | signal: occurrence
message: corpus/farmer-d/logistics/842.
quote: "Please hold Thursday, March 9th 11:30 - 5:00 pm as Tentative for the Follow"

## C57
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: request deal ticket correction | signal: occurrence
message: corpus/farmer-d/logistics/1980.
quote: "I am updating deal ticket 503046, the HPL sale to El Paso Merchant to move all 10M of the sale to Meter 3500 effective today's gas day."

## C58
process: P09 West real-time power scheduling and CAISO settlement
process description: The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.
activity: coordinate weekend scheduling coverage | signal: handoff
message: corpus/williams-w3/sent_items/288.
quote: "Beginning tomorrow, August 25th, we will be scheduling for California on Saturday and Sunday."

## C59
process: P09 West real-time power scheduling and CAISO settlement
process description: The real-time and short-term West power desks preschedule and tag energy, report short and long positions, enter Enpower deals, check out schedules with counterparties and the CAISO, and reconcile congestion and ancillary service revenue with settlements. It recurs every hour and every shift.
activity: report actual generator output to bpa | signal: rework
message: corpus/williams-w3/sent_items/356.
quote: "We must call Grays Harbor and Frontier at the top of EVERY hour."

## C60
process: P01 Deal ticket entry, extension and correction in Sitara
process description: Logistics and risk staff ask each other to create, extend, reprice, rebook, kill or zero out deal tickets in Sitara so that volumes, prices and counterparties match what actually flowed or was agreed. It recurs daily because tickets set up wrong or expiring keep volumes from pulling through.
activity: consolidate deal tickets to match contract | signal: rework
message: corpus/farmer-d/logistics/948.
quote: "I combined the tickets for the Southern Union plants at Port Arthur and"
