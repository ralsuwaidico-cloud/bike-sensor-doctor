# Decision — stop repeating approved UI/UX work; governance records reconciled

**Date:** 28 Nov 2026, 23:00 (Dubai) · **Decided by:** owner · **Recorded by:** Claude · **Status:** in force.

## 1. Rule

An approved design remains approved even if it has not been implemented, its implementation differs from the approved reference, simulator verification is pending, functional testing is incomplete, calculations or integrations are unavailable, or a formal lock entry was not subsequently recorded. Those are separate issues and do not reopen the design. Where a build differs from an approved design, only the differences needing a decision are presented.

## 2. Review procedure from now on

| Situation | Action |
|---|---|
| Approved screen with no changes | Skip |
| Approved screen with implementation differences | Review the differences only |
| Existing design awaiting a decision | Present the best existing version |
| Minor wording change | Present the wording only |
| Completely unfinished screen | Full design review |
| Missing functionality | Functional backlog |
| Missing simulator evidence | Verification, unless needed to settle a specific UI/UX question |

No extensive historical comparison boards for screens whose designs are already approved.

## 3. Reconciled standing of earlier approvals

| Item | Record | Standing |
|---|---|---|
| Navigation v1.2 rev 1.1 | Owner, 15 Nov | Approved. Only the final Train emblem is pending (listed as pending in the 14 Nov Training Hub decision) |
| Training Hub v1.4 | Owner, 14 Nov: "Current Approved — Design Baseline… no further Training Hub redesign round" | Approved visual baseline. Six matters were listed as pending in that decision; five are functional. Unresolved screen: the recovery activity interface (approved as a concept). Build differences: Finish/Save and Review layouts; the extra "More" button |
| Progress compact hero and Evolution Track | Owner, 13 Nov 21:17 | Approved visual baseline. The same decision keeps the v2.3 analytical sections as the design reference. Stage criteria are not approved (functional) |
| Athletic Roster Z2 / Z3 | Owner, 20 Nov 23:04 | Approved visual baseline. Four differences in the build await a decision |
| Build Your Week | Owner, 22 Nov 13:34 | Approved and locked. No design difference found in the current build |
| Equipment presentation | Owner, 22 Nov 14:36 | Approved. The refined wording awaits a decision |
| Athlete Evolution | Owner, 22 Nov 19:47 | Locked |
| Athletic Blueprint; onboarding design phase closed | Owner, 23 Nov 00:12 | Locked; phase closed |
| Home final visual baseline | Owner, 23 Nov 09:40 | Locked |
| Plan Direction B | Owner, 12 Nov | Accepted foundation; continue from it |
| Profile six-section architecture | Owner, 15 Nov | Approved; visual design outstanding |
| Coach + Fueling Design Review v2 | Delivered 15 Nov marked "Pending Owner Review" | See section 4. No record of a separate approval of sheets G1 / G2 was found; the owner named G1 / G2 as the Coach reference on 17 and 18 Nov |

Statements superseded and removed from the tracker: Training Hub, Progress hero and the two onboarding screens shown as "Direction approved" or "Awaiting approval"; the request to confirm which screenshot the Build Your Week layout referred to; "Coach page structure is not G1" (true on 18 Nov, no longer true after commit 1bccb6df of 19 Nov).

## 4. Coach — existing work sorted

**A. Previously approved and retained**

- Coach review layout: Decline and Approve side by side, Not now beneath; no further redesign (owner, 19 Nov 20:06). Built; focused check 21.
- "Not now" postpones everywhere without approving or rejecting; a separate Decline (19 Nov 01:11).
- One shared Coach item feeds Home, Plan and the Coach page; findings never show "Review"; Hybrid and FTP suggestions stay reachable (19 Nov; 16 Nov).
- Timeline and interactive chat both exist; rule-supported questions answered and labelled rules-based; questions needing a model say AI chat is not connected; nothing fabricated (16 Nov 20:37).
- Every entry says who produced it; a rule-made change is never given an AI reason; "Coach" naming; rules-based.
- Home Coach card: the whole card opens the Coach page (Home lock, 23 Nov).
- Progression rule and Coach-preference wording (decision of 15 Nov).
- Fueling scope: general, optional, context-aware tips only; no diary, targets or weight framing (15 Nov).
- Post-session review: three independent optional values, nothing pre-selected; unknown pain is not "no pain" (16 Nov). This screen belongs to Training Hub sheet 06a, not to the Coach.

**B. Previously designed — needs only a final visual decision**

- Timeline (sheet G1, screens 1 and 3) — built to it.
- Ask (sheet G2, screen 6, with the 16 Nov chat decision) — built.
- "Not enough evidence" entries (G1, screen 4) — partly built as findings.
- Offline / assistant-unavailable state (G2, screen 8) — not built.
- Fueling card (G2, screen 10) — not built.
- Protective-action entries (G1, screen 5) — not built.
- Coach planning proposal on Plan (sheet B5).

**C. Genuinely unfinished UI/UX**

- Sheets G1 / G2 were drawn on 15 Nov in a dark style that predates the approved Obsidian screens; the built Coach already uses the current components, so the remaining visual question is consistency of the built page with the approved Home, not a redesign.
- Home's Hybrid suggestion sheet, FTP suggestion sheet and "Why" sheet: existing older sheets, never drawn in the redesign.
- Timeline entry designs for automatically applied small steps with Undo and "See evidence", and for save states — drawn on G1, not confirmed in the current style.
- An empty Coach page for a new athlete: not drawn.
- A daily briefing: no design or decision record was found. The only briefing-like element is the Home Coach card.

**D. Functional — deferred**

Policy engine and automatic small steps; protective allowlist; AI model, provider and privacy decisions; fueling triggers, wording and sports-dietitian review; decision-log retention; offline behaviour; power verification; Athlete Evolution evidence. Decision register M-01 to M-17 of the design review stays as recorded.

References: `product/coach/design-review-v2/` (review, G1, G2, workbook); `product/coach/architecture-v1/` (superseded); `product/plan/visual-v05-B/B5_coach_planning_proposal.png`; board `docs/design/proposals/review-package-3-coach/COACH_existing_design_and_current.png`.
