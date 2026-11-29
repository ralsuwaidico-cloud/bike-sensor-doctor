# Decision — Plan Direction B: final revision scope and approved architecture

**Date:** 29 Nov 2026, 13:45 (Dubai) · **Decided by:** owner · **Recorded by:** Claude · **Status:** architecture approved; final visual compositions subject to ONE final UI/UX review. No functionality, algorithm, calculation, storage, production or TestFlight change is authorised.

The owner states that all 15 Plan UI/UX questionnaire decisions are approved. The questionnaire itself is not in the governance records; the 23 sections of the owner's message of this date are recorded here as those decisions.

**Retained:** Plan title and compact More menu · goal and programme header · Weekly Calendar (default destination) · Recurring Plan · Coach planning recommendations · approved dock · approved Day page · approved Review change · sheets B1–B4 where applicable. Sheet B5 is replaced by Review change.

**Approved architecture, in summary**

- Weekly Calendar hierarchy: header and More · compact goals · selector · week navigation · weekly summary (completed against planned sessions, completed and planned duration; same counting rules as Home and the performance pages; no new score) · seven-day calendar (activity, duration, several workouts, completed / upcoming / missed / rest, conflicts) · expandable full week · one consolidated Coach row · selected-day workouts · Add session. Previous and next weeks, Today, date jump.
- Goals & Program: several goals with primary and supporting priorities; ongoing training without an artificial end date; events, target dates, programmes, phases, milestones, weekly prescription, feasibility; trade-offs explained with priority choices; consequential changes through preview and approval.
- Add session: saved routine · create a workout · quick add from the athlete's roster · ask Coach. Editors adapt to the activity. Scheduling never depends on an engine being implemented.
- Timing: start time optional; several sessions a day; chronological when timed, user order when not; explicit time conflicts distinguished from untimed sessions.
- Routines: one multisport library shared by Plan and Train; search, filters, favourites, recents, create, edit, duplicate, delete, preview, assign to a date or weekday; edits never rewrite completed workouts; change scope shown.
- Recurring Plan (B2): seven weekdays, several workouts, named routines, all disciplines, rest days, optional times, limits, preferences, equipment; kept distinct from dated exceptions; conflicts shown with Fix.
- Availability & preferences: the approved Build Your Week component, with optional time windows and temporary exceptions (date range, travel, reduced time, unavailable days, different equipment, breaks) previewed before applying.
- Personal calendar: optional, read-only availability; managed in Connections; no automatic external changes or two-way synchronisation.
- Missed sessions: Reschedule, Shorten, Replace, Skip, Ask Coach, Leave as missed; one Coach recommendation above when evidence suffices; never silently rescheduled; original and replacement linked and counted once.
- Session sheet: name, activity, date, optional time, duration, status, details, why, source; Start / View workout / View recording and the other actions by state; uses the approved Train entry.
- Move: sheet plus optional drag-and-drop in the full week, same checks; this week, another week, any date, reorder.
- Conflict resolution: plain explanation, effect, alternatives; warnings do not remove control; safety restrictions follow separately approved policies.
- Editing scope: this session only by default; date range; every future recurring session; before-and-after preview for consequential changes.
- Coach in Plan: one row, highest priority, count, expandable; each opens Review change; one shared decision across Home, Plan and Coach; small automatic steps keep their approved limits and are not extended to consequential schedule changes.
- Session source: none for an ordinary recurring session · Added this week · Coach change · Your session · rescheduled and replaced references. Pending proposals never appear as scheduled sessions. Source is not confused with recording capability.
- Plan history: date and time, source, before, after, affected, reason, approval, Undo or the reason it is unavailable; shares decision references with Coach; not a workout history.
- Future weeks: carried forward automatically; optional Plan next week; sources distinguished.
- More: Routines · Availability & preferences · Plan history · Plan next week.

**Delivered for the final review:** `docs/design/proposals/plan-final-revision/` — consolidated PDF and boards A to E (32 mockups, the retained goal screens and the reused approved components), with the interaction inventory, changes from Direction B, reused components, the ten scenarios and the functional requirements.

**After final visual approval:** lock Plan, update the tracker, proceed to Progress from its approved compact hero and Evolution Track. Progress is not restarted.
