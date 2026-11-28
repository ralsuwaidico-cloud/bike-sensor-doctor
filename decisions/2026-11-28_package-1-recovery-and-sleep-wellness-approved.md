# Decision — Review Package 1: Recovery Dashboard and Sleep & Wellness approved and locked

**Date:** 28 Nov 2026, 19:59 (Dubai) · **Decided by:** owner · **Recorded by:** Claude · **Status:** approved, in force. UI/UX approval only.

## Recovery Dashboard (APP-04)

Dashboard v2 from focused check 66 is the official design. Approved: latest readings with individual measurement dates; Weeks and Days; Sleep, resting heart rate and HRV selectors; one-line floating label; selected-period inspection card; expandable measure cards; Coach interpretation; Readings and sources; missing-data and insufficient-baseline states.

Minor refinements (no further cycle): 1 where supported, a compact usual-range status beneath each latest reading, distinguishing unavailable readings from insufficient baseline; 2 keep the one-line label and avoid obstructing neighbouring points where possible; 3 remove both links to the older Recovery page; 4 retire the older page when the approved replacement pages are implemented; 5 do not carry forward "Train as planned" — training recommendations belong to the Coach; 6 self-contained and consistent with the Consistency Dashboard; 7 preserve the no-readings and partial states. No arbitrary recovery or readiness score.

## Sleep & Wellness (APP-06)

The refined mockups of 25 Nov 2026, 20:12, with the five views presented on 28 Nov, are the official design. Approved: dashboard; 7-, 30- and 90-day periods; two-measure graph; day and week inspection; morning and evening journal; All measures with own-scales and normalised modes; Readings and sources; journal editing, export and deletion presentation; empty and partial states; Coach interpretation.

Minor refinements (no further cycle): 1 compact latest-night summary above the graph (latest duration, seven-day average, personal target if configured, source); 2 kept compact; 3 manual and measured sleep separate; 4 journal entries optional; 5 unanswered distinct from zero; 6 journal quick, extra symptom questions conditional; 7 at most two measures on the main graph, axes, units and series identified; 8 All measures is a dedicated approved view of Sleep & Wellness; 9 shared day selection; 10 normalised view labelled a comparison against personal history, not a wellness score; 11 same underlying sleep, resting heart rate and HRV measurements as Recovery and Key Metrics; 12 one compact Coach card.

**Symptom safety.** The urgent-care presentation and interruption state is accepted as a UI/UX component, reusable for other clinically concerning symptoms. Clinical triage rules are not finalised or validated in the design phase: wording, triggers, escalation criteria and suppression of training advice require qualified clinical review in the functionality phase. Urgent guidance must not depend on completing or saving the journal. No additional medical screening questionnaires in this review.

## Navigation and duplication

Home Recovery ring → Recovery Dashboard. Home Sleep row → Sleep & Wellness. The older Recovery destination is retired only when both replacements are implemented. Recovery: physiological readings and comparisons against personal history. Sleep & Wellness: sleep, subjective wellbeing, lifestyle factors and their relationship with training. Share data and calculations, not unnecessary screen navigation. The approved Home layout is not modified.

## Not authorised by this decision

Calculations, medical rules, journal storage, integrations, production changes. Dependencies: `release/FUNCTIONAL_DEVELOPMENT_BACKLOG.md` section 3a. References: register entries APP-04 and APP-06; boards H04_ap, H06_ap_1, H06_ap_2; `docs/design/proposals/review-package-1-recovery-sleep/`.
