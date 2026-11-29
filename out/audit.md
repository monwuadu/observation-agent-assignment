SUPPORTS 40 / WEAK 18 / WRONG 2 of 60

| id | process | verdict | reason |
|----|---------|---------|--------|
| C01 | P01 | WEAK | Settlements invoice lookup for missing Sitara number; not a ticket request; stall implied only |
| C02 | P02 | SUPPORTS | Sets up Enovate counterparty and three Tagg books |
| C03 | P11 | SUPPORTS | Reply to time report reminder reporting sick and vacation hours |
| C04 | P09 | WEAK | One-off HPL/ENA contract split for AEP sale, not routine capacity admin |
| C05 | P01 | SUPPORTS | Explicit Sitara price correction request, still unresolved a month later |
| C06 | P04 | SUPPORTS | Asks why scheduled volumes were reversed off a deal; reconciliation rework |
| C07 | P12 | SUPPORTS | Weekend on-call notes circulated to the team |
| C08 | P14 | SUPPORTS | Forwards CAISO MD02 regulatory summary to team member |
| C09 | P12 | SUPPORTS | Room reserved for group meeting |
| C10 | P12 | WEAK | Exit interview scheduling is HR offboarding, not desk coordination |
| C11 | P11 | WEAK | Private opinion on internal posting; no routing to candidate happens |
| C12 | P05 | SUPPORTS | Meter shut-in notice to logistics with cause and status |
| C13 | P10 | SUPPORTS | Automated Sitara access request sent to data approver |
| C14 | P04 | SUPPORTS | Monthly Mojave/TW scheduled volume variance reconciliation |
| C15 | P06 | SUPPORTS | Real-time desk told of length, books and service sheet |
| C16 | P01 | SUPPORTS | Asks to extend Sitara deals to cover flow days |
| C17 | P01 | SUPPORTS | Deal missing EOL/Sitara ids in Tagg; correction requested |
| C18 | P03 | SUPPORTS | Customer volume drop requires nomination change |
| C19 | P01 | SUPPORTS | Buyback Sitara ticket created after repeated settlement requests |
| C20 | P10 | WEAK | Vague "help with Enpower" in farewell thread; no concrete request |
| C21 | P06 | WEAK | Temporary Alberta dispatch takeover; one-off, outside CAISO scheduling scope |
| C22 | P11 | SUPPORTS | Time off request and (joking) approval |
| C23 | P07 | WEAK | Proposes new P&L summary format; not the daily reporting cycle itself |
| C24 | P04 | SUPPORTS | Imbalance resolution list; flawed imbalance report needs fixing |
| C25 | P08 | SUPPORTS | PMA questions on counterparty change and price true-up |
| C26 | P03 | SUPPORTS | Path changed to wrong contract; pathing rework |
| C27 | P02 | SUPPORTS | Collects final trader list for desk book mapping |
| C28 | P13 | WRONG | Ad hoc top-customers list request; no month-end close or audit |
| C29 | P13 | WEAK | Penalty charge collection is settlement work; "sorry for delay" is not a stall |
| C30 | P09 | WRONG | Sales prospecting volunteer call; no contract or capacity administration |
| C31 | P01 | WEAK | Measurement feed zero-volume problem; about data feeds, not ticket entry |
| C32 | P02 | SUPPORTS | Batch of terminated deals to move into bankruptcy books |
| C33 | P01 | SUPPORTS | Wrong receipt point on protected deal ticket needs correction |
| C34 | P12 | SUPPORTS | Meeting invitation with time and room |
| C35 | P12 | SUPPORTS | Vacation coverage handed to named backup |
| C36 | P07 | SUPPORTS | Nightly P&L holdback and adjustment explained |
| C37 | P03 | WEAK | Post-month volume confirmation, likely for billing, not nomination work |
| C38 | P10 | SUPPORTS | Support fix for recurring CAPS profile error |
| C39 | P01 | SUPPORTS | Credit report lists Tagg deals to rebook to correct counterparty |
| C40 | P12 | WEAK | Company-wide UBSW orientation RSVP; one-off event, not desk coordination |
| C41 | P07 | SUPPORTS | Daily credit report forwarded to teammate |
| C42 | P06 | SUPPORTS | Hour-ahead schedule and short position communicated to desk |
| C43 | P13 | SUPPORTS | Flash completion check; downstream file blocked awaiting sign-off |
| C44 | P13 | SUPPORTS | Flashed volume not found in Unify; reconciled to actuals |
| C45 | P10 | WEAK | One-off estate transition debate on disabling accounts; no access request |
| C46 | P14 | SUPPORTS | Daily Energy Market Report distributed to traders |
| C47 | P01 | SUPPORTS | Request to create deal for new meter flow |
| C48 | P08 | SUPPORTS | Unresolved $108K PMA remains open; genuine stall |
| C49 | P05 | WEAK | Customer non-take and flow changes; no pressure issue, label mismatched |
| C50 | P12 | WEAK | Recruiting interviewer availability; belongs to P11 interview arrangements |
| C51 | P11 | WEAK | One-off unreachable phone; not HR admin, stall overstated |
| C52 | P01 | SUPPORTS | Requests back-dated sale and purchase tickets |
| C53 | P10 | WEAK | Unify enhancement proposal; not access, outage or release notice |
| C54 | P09 | WEAK | Fuel allocation booking question fits P04 volume allocation better |
| C55 | P11 | SUPPORTS | Candidate resume routed to HR to start hiring |
| C56 | P08 | SUPPORTS | PMA zeroed-out deal missing offsetting credit; correction needed |
| C57 | P09 | SUPPORTS | Available firm capacity posting sent to shipper |
| C58 | P03 | SUPPORTS | Producer volume changes for upcoming month nominations |
| C59 | P14 | SUPPORTS | Curve files and status sent to risk |
| C60 | P12 | WEAK | Customer business-development meeting, not desk coverage or internal coordination |

## Patterns

- P12's catch-all activity "coordinate meeting or schedule" is the weakest bucket: 4 of 7 P12 claims are WEAK (exit interview, company orientation, recruiting slots, customer meeting). Any email with a time in it gets pulled in.
- The "stall" signal is overused. 4 of 6 stall claims are WEAK (C01, C29, C51, C54) because they rest on polite phrases ("sorry for the delay") or single questions, not real blocked work. Only the PMA (C48) and flash (C43) cases show an actual wait.
- P09 (1 of 4 supported, including 1 WRONG) and P10 (2 of 5 supported) take in one-off events, especially the HPL sale and the bankruptcy/UBSW transition, rather than recurring request work.
- Neighboring processes bleed into each other: settlement and billing lookups get labeled as deal ticket (P01), nomination (P03) or month-end (P13) work, and recruiting shows up under P12 rather than P11.
- The core operational processes hold up well: P01 (8/10), P02, P03, P06, P07, P08 and P14 claims are mostly solid. No email in the sample contained instructions aimed at reviewers.
