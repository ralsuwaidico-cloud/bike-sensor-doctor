# Decision — Onboarding UI/UX locked; Coach Timeline and Ask approved; Plan is next

**Date:** 29 Nov 2026, 00:20 (Dubai) · **Decided by:** owner · **Recorded by:** Claude · **Status:** in force. UI/UX approval only; no production functionality is authorised.

## 1. Onboarding — complete UI/UX locked

All six outstanding recommendations approved: Activity Library grouped by sport, not technical capability · six-option initial activity selection · every selected activity is a genuine roster activity, not an interest · mobility and recovery activities are ordinary selections · expanded catalogue approved, with the category names **Rowing** and **Pilates & Studio** and yoga under **Mobility & Recovery** · refined Equipment wording approved, with the bookmark explanation moved above the list · Build Your Week lock retained.

Conditions: capability descriptions stay compact and informative; unsupported functionality must not visually dominate the selection; the experience accommodates every selected sport and discipline; the catalogue stays consistent with the approved Endurance and Strength Performance designs and keeps the discipline requirements identified there. No onboarding screen is to be reopened. Health Check stays outside onboarding.

Approved catalogue: Cycling (road, indoor, mountain bike, gravel, commuting) · Running (road, treadmill, trail) · Swimming (pool, open water) · Rowing (indoor, on-water) · Walking & hiking · Strength (gym training, free weights, machines, bodyweight, calisthenics, kettlebell, resistance bands, powerlifting, Olympic weightlifting, functional training) · Pilates & Studio (Pilates, Reformer & Lagree) · Mobility & Recovery (stretching & mobility, yoga, breathing, sauna & cold).

## 2. Coach — Timeline and Ask approved

- Two primary experiences, no new Coach dashboard, no navigation redesign.
- **Timeline:** one consistent, reusable timeline-card system for insights, observations, recommendations, proposed changes, automatically applied actions, approved, declined and postponed decisions, insufficient evidence, save and confirmation states, optional contextual fueling guidance. Each entry shows status, origin, relevant evidence and the available action. No different interface per finding type.
- **Ask:** the conversational interface is retained, with suggested questions, training conversation, supporting evidence, transparent source attribution, offline and unavailable states, and proposals requiring athlete approval. Designed for the intended conversational AI experience; illustrative functionality is clearly distinguished from implemented functionality.
- **Review change** (layout approved 19 Nov) is reused for strength progression, endurance progression, hybrid adjustments, FTP suggestions, session substitutions, schedule changes, training-volume changes and other applicable proposals, with Approve, Decline and Not now. No dedicated screens for Hybrid or FTP suggestions unless the template is genuinely insufficient. Explanations and evidence stay within the card or the review sheet.
- **Daily briefing:** no separate screen. The approved Home Coach card is the daily briefing and primary Coach entry; opening it presents the relevant insight or pending decision in the Timeline. One shared Coach insight or decision across Home, Plan and Coach.
- **Remaining component states**, authorised without another full review and drawn in `docs/design/proposals/review-package-3-coach/COACH_approved_component_states.png`: new athlete with no records; automatically applied changes; saving, saved and not confirmed; Hybrid recommendations; FTP recommendations; supporting evidence and explanations; offline or unavailable assistant; protective actions; optional fueling guidance.
- The post-session Review approved under Training Hub remains the governing reference for that screen.
- Deferred functional requirements: clinical rules, protective actions, AI policies, progression algorithms, privacy, fueling validation, storage.

## 3. Plan — next major review

Continue from Plan v2.0 Direction B (B-series sheets and wireframes); no restart. Present only the strongest existing design, the current working screens, material differences from Direction B, genuinely unfinished components and the recommended final design. Reuse the approved Day page, Coach review architecture and training components. Support every endurance and strength discipline selected in onboarding. **Plan must distinguish the athlete's chosen weekly schedule from the Coach's training recommendations.** Presented 29 Nov: `docs/design/proposals/review-package-7-plan/`.
