# Cyclift — UI/UX approval tracker and application screen inventory

Updated: 29 Nov 2026, 15:30 (Dubai) · Audit requested by the owner 28 Nov 2026, 11:49 · Level 2 (tracker)

## How to read this

- This is an audit only. No design, functionality, calculation, storage or application code was changed to produce it.
- Evidence: the design register (docs/design/CYCLIFT_APPROVED_SCREENS.md), the recorded owner decisions (decisions/), the 15 Nov baseline register, the Lab feature tracker and the app source at commit 22d7cc15.
- UI/UX status and implementation status are separate columns. 'Approved' never means 'built' or 'works'. Nothing here has been verified on a physical iPhone.
- Only the seven agreed statuses are used. A screen that exists and runs in the app but has never been put in front of the owner is recorded as 'Designed but not reviewed'.
- Counting rule for the percentages: approved = 'Approved and locked' + 'Approved with minor refinements'. Every row of the table counts as one, including components of the locked Home that are listed separately because the owner named them.

## Completion overview

| Area | Approved | Identified | Complete | Approved and locked | Approved with minor refinements | Direction approved | Awaiting approval | Under review | Designed but not reviewed | Not designed |
|---|---|---|---|---|---|---|---|---|---|---|
| Home and its associated screens | 23 | 33 | 70% | 22 | 1 | 0 | 0 | 1 | 6 | 3 |
| Onboarding | 10 | 10 | 100% | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| Plan | 0 | 8 | 0% | 0 | 0 | 5 | 0 | 0 | 3 | 0 |
| Progress | 2 | 12 | 17% | 1 | 1 | 0 | 0 | 0 | 10 | 0 |
| Training Hub | 8 | 8 | 100% | 7 | 1 | 0 | 0 | 0 | 0 | 0 |
| Profile and settings | 0 | 10 | 0% | 0 | 0 | 8 | 0 | 0 | 2 | 0 |
| Overall application UI/UX (inventoried screens) | 43 | 81 | 53% | 40 | 3 | 13 | 0 | 1 | 21 | 3 |

Two judgements behind these figures:

- Corrected on 28 Nov 2026, 23:00 by the owner’s instruction: an approved design stays approved when it is not yet built, when its build differs, when verification is pending, or when no separate lock entry was written. Earlier versions of this tracker wrongly showed Training Hub v1.4 (14 Nov), the Progress compact hero and Evolution Track (13 Nov), the Athletic Roster baseline (20 Nov) and Build Your Week (22 Nov) as not approved.
- The Locked column says ‘Baseline approved’ where the owner approved a design baseline and no separate lock entry exists. Differences between a build and its approved design are listed as implementation differences, not as open design questions.
- Plan (Direction B, the accepted foundation) and Profile (six-section architecture approved) stay ‘Direction approved’: their remaining work is a final visual decision on the existing designs, not a restart.

## Owner's decisions on this audit (28 Nov 2026, 12:38)

- The audit is accepted as the current progress reference. This is the one consolidated master approval tracker; counts are updated after each completed review package.
- Training Hub v1.4 remains the accepted design direction; final visual approval happens in its review package. Its screens are not marked approved on the area-level approval alone.
- Health Check stays outside onboarding and is reviewed separately (Package 11).
- Image compression in the Approved Screens Report PDF is authorised; originals are preserved.
- Previously unidentified screens are recorded here as they are found.

## Review procedure (owner, 28 Nov 2026, 23:00)

Approved screen with no changes: skip. Approved screen with implementation differences: review the differences only. Existing design awaiting a decision: present the best existing version. Minor wording change: present the wording only. Completely unfinished screen: full design review. Missing functionality: functional backlog. Missing simulator evidence: verification, unless needed to settle a specific UI/UX question.

## Review packages, in the owner's order

| # | Package | State |
|---|---|---|
| 1 | Recovery Dashboard (APP-04) and Sleep & Wellness (APP-06) | **COMPLETE — both approved and locked 28 Nov 2026, 19:59.** `docs/design/proposals/review-package-1-recovery-sleep/` |
| 2 | Onboarding closure | **COMPLETE — the whole Onboarding UI/UX is locked (owner, 29 Nov 2026, 00:20).** |
| 3 | Coach | **COMPLETE — Timeline and Ask approved; Review change reused for every proposal type; remaining component states drawn (owner, 29 Nov 2026, 00:20).** `docs/design/proposals/review-package-3-coach/` |
| 4 | Metric detail pages: Resting HR, HRV, FTP, the rest; one reusable template | Not started |
| 5 | Workout and session details: ride record, workout log, planned-session view | Not started |
| 6 | Remaining Home items: Trends interactions, Weekly overview, conditional states, Train emblem | Not started |
| 7 | Plan | **Architecture approved 29 Nov 2026, 13:45. Final Revision delivered for ONE final visual review:** `docs/design/proposals/plan-final-revision/`. Then lock and proceed to Progress. |
| 8 | Progress (purpose and duplication first) | Not started |
| 9 | Training Hub (v1.4 baseline against current screens) | Not started |
| 10 | Profile and settings | Not started |
| 11 | Remaining screens: Health Check, wearable interfaces, others | Not started |

Screens found since the audit: the Sleep & Wellness daily journal (Morning, Evening, concerning-headache state) and the All measures view with its normalised mode. All are part of APP-06 and reviewed with it; they are not counted as separate rows until the owner decides.

## Master table

### Home and its associated screens

| Screen ID | Screen / component | Parent screen | Approved version | UI/UX status | Locked | Implementation status | Remaining UI/UX work |
|---|---|---|---|---|---|---|---|
| APP-01 | Home layout — header, three rings, weekly calendar, Endurance and Strength cards, Sleep row, Coach card, Trends, Key metrics | — | Original Home with the whole-card Coach change; owner 23 Nov 2026 09:40 | Approved and locked | Yes | Working UI in Cyclift Lab (check 55) | None. |
| HOME-A | Profile avatar in the Home header (entry to Profile) | Home | Part of APP-01; avatar-only access decided 14–15 Nov | Approved and locked | Yes | Working UI in Cyclift Lab | None on Home. Its destination is listed under Profile. |
| APP-02 | Consistency Dashboard | Home › Consistency ring | Focused check 61; owner 23 Nov 19:55 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| APP-03 | Training Mix Dashboard | Home › Training Mix ring | Focused check 68; owner 24 Nov 18:29 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| APP-04 | Recovery Dashboard | Home › Recovery ring | Dashboard v2 (check 66) with seven minor refinements; owner 28 Nov 19:59 | Approved and locked | Yes | Working UI in Cyclift Lab (check 66). The approved refinements are not built | None. |
| HOME-B | Weekly training calendar on Home | Home | Part of APP-01 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| APP-05 | Day page (Daily Training Overview) | Home › a calendar day | Focused check 76; owner 25 Nov 19:21 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| HOME-C | Weekly overview (older drill-down page) | Consistency Dashboard › View week; also reused by Plan | None | Designed but not reviewed | No | Working UI (existing page) | Never reviewed. It counts some sessions differently from the approved Consistency Dashboard — decide keep, restyle or retire. |
| HOME-D | Planned-session view ('View workout') | Day page; Endurance and Strength pages | None | Designed but not reviewed | No | Working UI (existing) | Not reviewed. |
| HOME-E | Endurance card on Home | Home | Part of APP-01 | Approved and locked | Yes | Working UI in Cyclift Lab | None. (A card for running-based athletes is a functional backlog item.) |
| APP-09 | Endurance Performance | Home › Endurance card | Option C Revision 1.1; owner 28 Nov 01:27 | Approved and locked | Yes | Design mockup only. The older 'Cycling summary' is still the working page | None. |
| HOME-F | Ride record (one recorded ride) | Endurance Performance; Day page | None | Designed but not reviewed | No | Working UI (existing) | Not reviewed. Known: a contradictory Records card and labels broken mid-word. |
| HOME-G | Strength card on Home | Home | Part of APP-01 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| APP-10 | Strength Performance | Home › Strength card | Revision 1.1 with nine minor refinements; owner 28 Nov 11:47 | Approved and locked | Yes | Design mockup only. The older 'Strength summary' is still the working page | None. Refinements are drawn in the approved boards. |
| HOME-H | Workout log (one strength record) | Strength Performance; Day page | None | Designed but not reviewed | No | Working UI (existing) | Not reviewed. Known: red trend line and pure-black background do not match the approved pages. |
| HOME-I | Sleep row on Home | Home | Part of APP-01 | Approved and locked | Yes | Working UI in Cyclift Lab. It currently opens the older Recovery page | None on Home. |
| APP-06 | Sleep & Wellness — dashboard, journal, All measures, urgent-care component | Home › Sleep row | Refined mockups of 25 Nov with five added views and twelve minor refinements; owner 28 Nov 19:59 | Approved and locked | Yes | Design mockup only | None. |
| HOME-J | Coach card on Home | Home | Part of APP-01 (the one approved change) | Approved and locked | Yes | Working UI in Cyclift Lab (check 55) | None. |
| COA-01 | Coach — Timeline (one reusable timeline-card system) | Home › Coach card | Owner 29 Nov 00:20, on sheets G1 / G2 and the built page | Approved and locked | Yes | Working UI (Lab 46; check 62) | None. |
| COA-02 | Coach — Ask (conversation, sources, offline and unavailable states) | Coach page | Owner 29 Nov 00:20; designed for the intended AI conversation | Approved and locked | Yes | Working UI, rules-based (Lab 46) | None. |
| COA-03 | Coach — Review change and decision outcomes, reused for every proposal type | Coach page; Plan; Home | Layout approved 19 Nov 20:06; reuse for strength, endurance, hybrid, FTP, substitutions, schedule and volume changes, owner 29 Nov 00:20 | Approved and locked | Yes | Working UI for strength proposals (check 21); Hybrid and FTP still use older sheets | None. |
| COA-04 | Coach — remaining component states (new athlete, applied, saving / saved / not confirmed, Hybrid, FTP, evidence, offline, protective, fueling) | Coach page | Authorised 29 Nov 00:20; reference COACH_approved_component_states | Approved and locked | Yes | Design mockups; not built | None. |
| HOME-K | Trends section on Home (Activity and Recovery tabs) | Home | Part of APP-01 (appearance) | Approved and locked | Yes | Working UI in Cyclift Lab | None for the appearance. |
| HOME-L | Trends interactions — tab change, point inspection, information sheet | Home › Trends | None | Designed but not reviewed | No | Working UI (existing) | Not yet captured or reviewed state by state. |
| HOME-M | Key metrics tiles on Home | Home | Part of APP-01; content chosen in APP-08 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| APP-08a | Key Metrics hub (16 metrics, four swipeable rows) | Home › Key metrics | Focused check 81; owner 27 Nov 19:22 | Approved and locked | Yes | Working UI in Cyclift Lab (app code 22d7cc15) | None. |
| APP-08b | Choose four for Home | Key Metrics hub | Focused check 81; owner 27 Nov 19:22 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| APP-07 | Resting Heart Rate page | Key Metrics hub | Proposal presented 25 Nov | Under review | No | Design mockup only. The older page is the working one | Your visual decision, and whether training advice stays on this page. |
| KM-HRV | HRV page | Key Metrics hub | None (next in the order you set) | Not designed | No | Older page only | Design and review. |
| KM-FTP | FTP page | Key Metrics hub | None | Not designed | No | Older page only | Design and review. |
| KM-OTH | Remaining metric detail pages (group — not yet counted one by one) | Key Metrics hub | None | Not designed | No | Not confirmed page by page | Inventory first. One shared metric-page template could be approved once and applied to all. |
| NAV-01 | Bottom navigation and Train control | All main tabs | Navigation v1.2 rev 1.1; owner 15 Nov; kept unchanged by the Home lock | Approved with minor refinements | Yes | Working UI (Lab 32, measured) | Only the final Train emblem choice (pending since 14 Nov). |
| HOME-N | Conditional Home states and sheets — set-up banner, health hold, reschedule, swap, recovery guidance, ride duration | Home | None | Designed but not reviewed | No | Exist in the app; not confirmed which appear on the approved Home | Capture each state, then review. |

### Onboarding

| Screen ID | Screen / component | Parent screen | Approved version | UI/UX status | Locked | Implementation status | Remaining UI/UX work |
|---|---|---|---|---|---|---|---|
| ONB-01 | Welcome | First launch | Owner 20 Nov 16:59; locked 17:01 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| ONB-02 | About You — personal information (name, date of birth, weight, height, units) | Onboarding 1 of 7 | Commit 9dd5a862; owner 20 Nov 22:00 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| ONB-03 | Athletic Roster — sports and activities | Onboarding 2 of 7 | Z2 / Z3 baseline 20 Nov; four differences accepted, owner 29 Nov 00:20 | Approved and locked | Yes | Working UI in Cyclift Lab (check 89) | None. |
| ONB-03a | Activity Library, grouped by sport, expanded catalogue | Athletic Roster | Owner 29 Nov 00:20; catalogue reference S03_ap_catalogue_reference | Approved and locked | Yes | Working UI in Cyclift Lab (check 89); the 12 added activities are not built | None. |
| ONB-04 | Goals — goals, main goal, experience level, training-mix summary | Onboarding 3 of 7 | Commit ac046799; owner 21 Nov 20:50 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| ONB-05 | Build Your Week — availability, sessions, training preferences | Onboarding 4 of 7 | Owner 22 Nov 13:34 (check 39) | Approved and locked | Yes | Working UI in Cyclift Lab (check 89) | None. No design difference found. |
| ONB-05a | Equipment sheet | Build Your Week | Presentation 22 Nov 14:36; refined wording approved 29 Nov 00:20 | Approved and locked | Yes | Working UI in Cyclift Lab (check 89); explanation line not yet moved above the list | None. |
| ONB-06 | Connect Your Devices — Apple Health, Apple Watch, sensors | Onboarding 5 of 7 | Commit a66577ee; owner 22 Nov 17:19 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |
| ONB-07 | Athlete Evolution — declared experience and stage | Onboarding 6 of 7 | Commit 2402aefa; owner 22 Nov 19:47 | Approved and locked | Yes | Working UI in Cyclift Lab | None. (Stage names are provisional labels; assessment is not activated — backlog.) |
| ONB-08 | Athletic Blueprint — plan preview, approval, completion and hand-over to Home | Onboarding 7 of 7 | Commit d2ebe9f8; owner 23 Nov 00:12 | Approved and locked | Yes | Working UI in Cyclift Lab | None. |

### Plan

| Screen ID | Screen / component | Parent screen | Approved version | UI/UX status | Locked | Implementation status | Remaining UI/UX work |
|---|---|---|---|---|---|---|---|
| PLAN-01 | Weekly Calendar (Plan landing) | Plan tab | Direction B, the accepted foundation (12 Nov); sheet B1 | Direction approved | No | Working UI in Lab; compared with B1 only | Continue from B1 as drawn (owner 19 Nov); final visual decision only. |
| PLAN-02 | Recurring Plan | Plan tab | Direction B, the accepted foundation (12 Nov); sheet B2 | Direction approved | No | Working UI in Lab; not compared | Continue from B2; final visual decision only. |
| PLAN-03 | Add a goal sheet | Plan › goal card | Direction B, the accepted foundation (12 Nov); sheet B3 | Direction approved | No | Working UI in Lab; not compared | Review. |
| PLAN-04 | Goal set-up and programme preview | Add a goal | Direction B, the accepted foundation (12 Nov); sheet B4 | Direction approved | No | Working UI in Lab; not compared | Review. |
| PLAN-05 | Coach planning proposal | Plan › Coach row | Direction B, the accepted foundation (12 Nov); sheet B5 | Direction approved | No | Not confirmed as built | Review; align with the Coach page. |
| PLAN-06 | Session editing — move to any day, skip, remove, edit scope | Plan › a session | Wireframe W5 only | Designed but not reviewed | No | Partly existing | Visual design and review. |
| PLAN-07 | Session states — missed with linked replacement, conflicts, linked sessions | Plan › Weekly Calendar | Wireframes W2, W3, W10 only | Designed but not reviewed | No | Partly existing | Visual design and review. |
| PLAN-08 | Secondary Plan screens | Plan | Wireframe W6 only | Designed but not reviewed | No | Partly existing | Inventory, visual design and review. |

### Progress

| Screen ID | Screen / component | Parent screen | Approved version | UI/UX status | Locked | Implementation status | Remaining UI/UX work |
|---|---|---|---|---|---|---|---|
| PROG-01 | Progress landing — compact hero and Evolution Track | Progress tab | Approved visual baseline, owner 13 Nov 21:17 (sheets PH1–PH5) | Approved and locked | Baseline approved | Working UI in Lab | None for the design. |
| PROG-02 | Landing sections (v2.3 analytical sections) | Progress landing | The 13 Nov decision keeps the v2.3 sections as the design reference; landing order approved | Approved with minor refinements | Reference kept | Working UI in Lab on real records (Lab 39) | Review only for duplication with the approved Home analytical pages. |
| PROG-03 | Endurance detail | Progress | Detail sheets only | Designed but not reviewed | No | Working UI | Duplicates approved Endurance Performance. |
| PROG-04 | Strength detail | Progress | Detail sheets only | Designed but not reviewed | No | Working UI | Duplicates approved Strength Performance. |
| PROG-05 | Consistency detail | Progress | Detail sheets only | Designed but not reviewed | No | Working UI | Duplicates the approved Consistency Dashboard. |
| PROG-06 | Zones page | Progress | None | Designed but not reviewed | No | Working UI | Overlaps the intensity section of Endurance Performance. |
| PROG-07 | Analytics page | Progress | None | Designed but not reviewed | No | Working UI | Review. |
| PROG-08 | History list | Progress | None | Designed but not reviewed | No | Working UI | Overlaps the recordings lists on the two Performance pages. |
| PROG-09 | Ride detail | Progress › History | None | Designed but not reviewed | No | Working UI | Same purpose as the ride record. |
| PROG-10 | Session detail | Progress › History | None | Designed but not reviewed | No | Working UI | Same purpose as the workout log. |
| PROG-11 | Evolution details and timeline | Progress › Evolution track | Sheets only | Designed but not reviewed | No | Details page exists; timeline absent | Stage criteria are not approved (backlog); the screen can still be designed. |
| PROG-12 | Progress menu sheet | Progress | None | Designed but not reviewed | No | Working UI | Review. |

### Training Hub

| Screen ID | Screen / component | Parent screen | Approved version | UI/UX status | Locked | Implementation status | Remaining UI/UX work |
|---|---|---|---|---|---|---|---|
| TRN-01 | Compact Train panel | Train control | Training Hub v1.4 design baseline; owner 14 Nov; sheets 06b, 06c | Approved and locked | Baseline approved | Working UI in Lab (Lab 32) | None known. |
| TRN-02 | Full Training Hub | Train panel | Training Hub v1.4 design baseline; owner 14 Nov; sheets 06b, 06c | Approved and locked | Baseline approved | Working UI in Lab | None known. |
| TRN-03 | Strength preparation | Training Hub | Training Hub v1.4 design baseline; owner 14 Nov; sheets 01a, G3 | Approved and locked | Baseline approved | Working UI in Lab (Lab 33) | Implementation difference only: an extra “More” button (kept provisionally, owner 18 Nov). |
| TRN-04 | Strength recorder — sets, supersets, corrections | Training Hub | Training Hub v1.4 design baseline; owner 14 Nov; sheets 04a–04c | Approved and locked | Baseline approved | Working UI; a superset has not been seen on screen | None for the design. Verification outstanding. |
| TRN-05 | Cycling recorder — focus, map, sensors, pause, finish | Training Hub | Training Hub v1.4 design baseline; owner 14 Nov; sheets 05a, 05b | Approved and locked | Baseline approved | Lab shows a labelled simulation; no map in Lab | None for the design. Verification outstanding. |
| TRN-06 | Finish and save | Recorder | Training Hub v1.4 design baseline; owner 14 Nov; sheets 06e, 06f | Approved and locked | Baseline approved | Working, but the layout differs from the sheets | Implementation difference: build to the sheets. No design decision. |
| TRN-07 | Post-session review (Intensity, Performance, Effort) | Finish | Training Hub v1.4 design baseline; owner 14 Nov; sheet 06a; three independent optional values, owner 16 Nov | Approved and locked | Baseline approved | Working, but the layout differs from the sheet | Implementation difference: build to the sheet. No design decision. |
| TRN-08 | Recovery activity interface | Training Hub | Training Hub v1.4 design baseline; owner 14 Nov; sheet 06d, approved as a concept | Approved with minor refinements | Concept approved | Not built | Unresolved screen: the concept needs a final design. |

### Profile and settings

| Screen ID | Screen / component | Parent screen | Approved version | UI/UX status | Locked | Implementation status | Remaining UI/UX work |
|---|---|---|---|---|---|---|---|
| PRO-01 | Profile landing (six sections) | Home › avatar | Six-section architecture approved 15 Nov; visual sheet P02 pending review | Direction approved | No | Working UI in Lab | Visual review. |
| PRO-02 | Athlete profile | Profile | Sheet P03 — pending review | Direction approved | No | Older inner page | Visual review. |
| PRO-03 | Training setup | Profile | Sheet P04 — pending review | Direction approved | No | Older inner page | Visual review. |
| PRO-04 | Performance settings (FTP, heart-rate zones) | Profile | Sheet P05 — pending review | Direction approved | No | Older inner page | Visual review. |
| PRO-05 | Devices and connections | Profile | Sheet P06 — pending review | Direction approved | No | Older inner page | Visual review. |
| PRO-06 | App preferences, themes and accessibility | Profile | Sheets P07, P10 — pending review | Direction approved | No | Older inner page; theme switching works | Visual review. |
| PRO-07 | Data, help and about | Profile | Sheet P08 — pending review | Direction approved | No | Older inner page | Visual review. |
| PRO-08 | Editors (personal, type and experience, goals, week, equipment, preferences, strength programming, FTP, heart rate) | Profile sections | Sheets P09a, P09b — pending review | Direction approved | No | Older editors | Visual review; reuse the approved onboarding components where the content is the same. |
| PRO-09 | Health check | Profile; Home health-hold sheet | None | Designed but not reviewed | No | Working UI (existing) | Not reviewed. It is not part of the approved onboarding. |
| PRO-10 | Pause training | Profile; Home hold sheet | None | Designed but not reviewed | No | Working UI (existing) | Not reviewed. |

## Onboarding — the requested journey against the approved structure

The approved onboarding is Welcome plus seven pages (design phase closed by the owner 23 Nov 2026, 00:12). It was checked against the register, not against the app.

| Requested item | Where it is in the approved structure | Standing |
|---|---|---|
| Personal information | ONB-02 About You | Approved and locked |
| Athlete type | No separate screen in the approved structure. The Athletic Roster (ONB-03) and the main goal (ONB-04) carry it. | Not a missing screen — the earlier 'athlete type' page was superseded by the roster on 15 Nov |
| Athletic Roster and activity selection | ONB-03 and its activity library sheet | Awaiting approval of the built screen |
| Experience level | Asked inside Goals (ONB-04) for cycling and lifting; shown as 'Declared experience' on Athlete Evolution (ONB-07) | Approved and locked. Experience questions for other sports are not asked — backlog; adding them changes locked pages |
| Goals | ONB-04 Goals | Approved and locked |
| Training preferences and weekly availability | ONB-05 Build Your Week | Approved; not recorded as locked |
| Equipment | Equipment sheet inside ONB-05, shown only for relevant activities | Approved; refined wording not seen |
| Health and device connections | ONB-06 Connect Your Devices (Apple Health, Apple Watch, sensors; WHOOP and Garmin 'Coming soon') | Approved and locked |
| Training configuration | No separate screen. Covered by ONB-05 (week) and ONB-07 (stage) | — |
| Plan generation, preview and approval | ONB-08 Athletic Blueprint | Approved and locked |
| Health check | NOT in the approved onboarding. A health check exists in the app, reached from Profile and from Home's health-hold sheet (PRO-09); it has never been reviewed | Owner decision needed: leave it where it is, or add it to onboarding (which would reopen a closed phase) |
| Completion and transition to Home | ONB-08 confirmation state, then Home | Approved and locked |
| Conditional paths | An athlete whose sports cannot be planned yet skips ONB-06 and ONB-07 and finishes without a plan (decided 21 Nov). Date-of-birth sheet, activity library sheet, equipment sheet | Covered by the approved screens; no route yet for such an athlete to set up a plan later — backlog |

## Plan and Progress — duplication with approved Home destinations

| Existing Plan or Progress view | Approved page with the same purpose |
|---|---|
| Progress › Endurance detail, Zones | Endurance Performance (APP-09) |
| Progress › Strength detail | Strength Performance (APP-10) |
| Progress › Consistency detail | Consistency Dashboard (APP-02) |
| Progress › History, Ride detail, Session detail | Recordings lists on the two Performance pages; ride record; workout log |
| Plan › day and week drill-downs | Plan already reuses Home's Day page (APP-05) and the older Weekly overview |

## Screens not yet inventoried

- Apple Watch app screens.
- Cyclift Watch / BikeComputer device screens (hardware workstream, separately gated).
- The remaining Key Metrics detail pages, one by one (grouped above as one row).
- System permission prompts, error, offline and save-failure states across the app.
- Export, import and delete-all-data screens inside Profile.
- Arabic right-to-left versions, and the five other themes, of every approved screen.
- Older production screens the redesign replaces (they stay in production until release is authorised).

## Remaining UI/UX review checklist and recommended sequence

### 1 · Close Home

- [ ] DONE 28 Nov — Recovery Dashboard (APP-04) and Sleep & Wellness (APP-06) approved and locked.
- [ ] Coach card → Coach page, conversation and decision sheets (COA-01 to 03).
- [ ] Key metric pages — decide Resting HR (APP-07), then approve ONE shared metric-page template for HRV, FTP and the rest instead of reviewing each page separately.
- [ ] Nested records in one sitting — ride record, workout log, planned-session view, Weekly overview.
- [ ] Trends interactions, conditional Home states, and the Train emblem.

### 2 · Close Onboarding

- [ ] Athletic Roster (ONB-03 and its library sheet) — visual verdict and the four deviations.
- [ ] Build Your Week and Equipment sheet (ONB-05) — see the refined wording, confirm the reference screenshot, lock.
- [ ] One decision: does the health check stay outside onboarding?

### 3 · Plan

- [ ] Weekly Calendar and Recurring Plan against sheets B1 and B2, then goal sheets, then editing and missed-session states (which need visual design first).

### 4 · Progress

- [ ] First a single decision on what Progress is for now that Endurance Performance, Strength Performance and the Consistency Dashboard are approved — otherwise up to seven Progress screens would be reviewed only to duplicate approved pages. Then the landing, Evolution, and whatever remains.

### 5 · Remaining screens

- [ ] Training Hub — confirm the v1.4 baseline screen by screen (finish/save and review are the two that differ from their sheets).
- [ ] Profile — visual review of sheets P02–P10.
- [ ] Apple Watch and the items not yet inventoried.

### 6 · Master UI/UX reference

- [ ] One consolidated reference of every approved board, built from the design register.

**Awaiting the owner: the final visual review of Plan.**

## References to approved boards and versions

| Area | Where |
|---|---|
| Onboarding 1–8 | docs/design/CYCLIFT_APPROVED_SCREENS.md, screens 1–8; assets S01–S08; sheets product/onboarding/v34/sheets (Z1–Z6) |
| Home, Consistency, Training Mix, Recovery, Day page | Approved Screens Report, screens 9–13 (focused checks 55, 61, 68, 66, 76) |
| Sleep & Wellness, Resting HR | Approved Screens Report, screens 14–15 (mockups) |
| Key Metrics hub and Choose four | Approved Screens Report, screen 16; assets H08_r3_sim_* (check 81) |
| Endurance Performance | Screen 17; assets H09_ap_1 to 5; docs/design/proposals/endurance-performance-v1/Cyclift_Endurance_Performance_Approved_UI_Reference.pdf |
| Strength Performance | Screen 18; assets H10_ap_1 to 5; docs/design/proposals/strength-performance-v1/Cyclift_Strength_Performance_Approved_UI_Reference.pdf; Revision 1.1 PDF and mapping workbook preserved beside it |
| Navigation | product/profile/nav-v12/final (sheets F1–F9); decision 15 Nov |
| Training Hub v1.4 | product/train/v14/sheets (01a–08); decision 14 Nov |
| Plan | product/plan/visual-v05-B and visual-v06-B (B1–B6); wireframes W1–W10; specification v0.6 |
| Progress | product/progress/design-v23-compact (PH1–PH5) and design-v23 (PG1–PG6); decision 13 Nov |
| Profile | product/profile/v20/sheets (P01–P10); decision 15 Nov |
| Coach | product/coach/design-review-v2/mockups (G1, G2) — pending review |

Functional requirements are kept apart from this tracker in `release/FUNCTIONAL_DEVELOPMENT_BACKLOG.md`.
