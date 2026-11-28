# Cyclift — design approval register: the single source both files are generated from.
# docs/design/CYCLIFT_APPROVED_SCREENS.md and .pdf are written by build.py from this data.
# Rule (owner, 20 Nov 2026): add or revise an entry ONLY on an explicit owner approval; never alter an earlier
# decision — a revision is appended to `history` and the earlier one is kept as superseded.
# Status words are never interchangeable: approved / implemented / compiled / simulator-verified / physically verified.

UPDATED = "28 Nov 2026, 23:45 (Dubai)"

# Approved product direction (owner, 21 Nov 2026): five separate facts per sport. Change a cell only when the thing works.
CAPABILITY = [
    ("Road cycling", "Yes", "Yes", "Yes — existing rules-based planner", "Yes — cycling recorder", "No — rules-based Coach only"),
    ("Indoor, mountain, gravel, commuting cycling", "Yes", "Yes", "As general cycling only", "As a cycling ride", "No"),
    ("Gym strength", "Yes", "Yes", "Yes — existing rules-based planner", "Yes — strength recorder", "No — rules-based Coach only"),
    ("Free weights, machines", "Yes", "Yes", "As gym training only", "As gym training", "No"),
    ("Bodyweight, calisthenics", "Yes", "Yes", "No", "No", "No"),
    ("Running (road, trail, treadmill)", "Yes", "Yes", "No", "No", "No"),
    ("Swimming (pool, open water)", "Yes", "Yes", "No", "No", "No"),
    ("Walking, hiking", "Yes", "Yes", "No", "No", "No"),
    ("Mobility, stretching, recovery", "Yes", "Yes", "No", "No", "No"),
]

# Cross-screen integration requirements decided by the owner. They are REQUIREMENTS, not implemented features, and are
# taken up when their screen is reached in the sequential review — not before.
INTEGRATION = [
    ("INT-01", "Home", "21 Nov 2026, 20:50", "Home's training categories and icons reflect the athlete's actual sports. A runner must not see Cycling as their main Endurance card.", "NOT IMPLEMENTED — for the Home review"),
    ("INT-02", "Train", "21 Nov 2026, 20:50", "Train's primary shortcuts are sport-aware. Other activities stay accessible, without presenting cycling as every athlete's default.", "NOT IMPLEMENTED — for the Training Hub review"),
    ("INT-03", "Plan", "21 Nov 2026, 20:50", "Plan's 'Add a goal' flow respects the athlete's roster, with truthful handling when personalized planning is not yet available.", "NOT IMPLEMENTED — for the Plan review"),
    ("INT-05", "Blueprint", "21 Nov 2026, 22:22", "The Blueprint shows the athlete's selected week, including sessions that are not yet prescribed.", "IMPLEMENTED (91574cf5) and simulator-verified in Cyclift Lab (check 50, run 45062192865) — awaiting the Screen 8 visual approval"),
    ("INT-06", "Home and Plan", "21 Nov 2026, 22:22", "Home and Plan must not lose or misrepresent the athlete's selected week.", "NOT IMPLEMENTED — for the Home and Plan reviews"),
    ("INT-07", "Goals", "21 Nov 2026, 22:22", "The Goals summary distinguishes a provisional planner mix from the athlete's confirmed schedule.", "NOT IMPLEMENTED — needs the owner's authorization to touch approved Screen 4"),
    ("INT-08", "Icons (all screens)", "21 Nov 2026, 22:22", "Distinctive mobility, yoga and recovery icons — a later visual refinement. Until then the existing sport icon system is reused.", "LATER REFINEMENT"),
    ("EQ-01", "Equipment catalogue — strength", "22 Nov 2026, 14:36", "Barbell, dumbbells, kettlebell, bench, cable machine, weight machines (grouped), resistance bands, pull-up bar, trap bar: used by the existing strength planner to choose exercises. Squat rack, dip bars, gymnastic rings, weighted vest: stored only.", "IMPLEMENTED — planner support only for the nine items it already knew"),
    ("EQ-02", "Equipment catalogue — cycling, running, swimming, mobility and recovery", "22 Nov 2026, 14:36", "Provisional, incomplete lists for recording what an athlete has. They change no generated training and are not exercise-planning support.", "PROVISIONAL — STORAGE ONLY; lists to be reviewed"),
    ("EQ-03", "Equipment catalogue — individual machines", "22 Nov 2026, 14:36", "Individual machine types (leg press and others) to be representable later, alongside the grouped 'Weight machines' item, which is kept for compatibility.", "NOT IMPLEMENTED — structure prepared, no individual types listed"),
    ("INT-09", "Blueprint", "22 Nov 2026, 17:19", "The Blueprint contains obsolete FTP and Plan changes links pointing back to Screen 6, which no longer holds either. To be corrected during the Blueprint review: FTP belongs in Performance Settings; Coach plan-change preferences belong in Profile › App Preferences › Coach. The Blueprint is not to be changed before that review.", "IMPLEMENTED (91574cf5): both cells removed; simulator-verified in Cyclift Lab (check 50, run 45062192865) — awaiting the Screen 8 visual approval"),
    ("INT-04", "Goals (all screens)", "21 Nov 2026, 20:50", "Existing working goal names and planner mappings are retained. Goals are not renamed solely for cosmetic reasons.", "IN FORCE — current behaviour"),
]

PHASE = [
    "ONBOARDING UI/UX DESIGN PHASE CLOSED by the owner on 23 Nov 2026 (00:12). Screens 1–8 below are the permanent record. Future development uses this "
    "report as the visual and workflow source of truth. No approved onboarding screen is redesigned without the owner's explicit approval, and no screen "
    "is silently changed to resolve an outstanding verification issue.",
    "An approved interface is never proof that an unfinished feature works. For every screen the report keeps three things apart: the approved design, "
    "what is implemented, and what has been verified.",
    "Screen 3 (Athletic Roster): the Z2 / Z3 design and the multisport requirements are approved and recorded; its implemented screenshot has NOT received "
    "a separate explicit visual sign-off, and is not marked visually verified.",
    "Everything recorded as verified was verified in the iOS Simulator (iPhone 15 Pro, Obsidian), almost all of it in Cyclift Lab. Nothing has been "
    "verified on a physical iPhone. Nothing here is in a TestFlight build.",
]

# (step, screen, what the athlete does and sees, what it needs from earlier steps, what it hands on / where it leads)
WORKFLOW = [
    ("1", "Welcome (ONB-01)", "Black-hole hero, headline and a circular control held for three seconds; a ring fills, releasing early resets it, a tap does nothing. "
     "VoiceOver and Switch Control activate without the hold. The screen dissolves into About You.",
     "First launch of a new athlete. Shown once.", "The athlete continues without an account; page 1 opens."),
    ("2", "About You (ONB-02) · page 1 of 7", "First name, date of birth (typed day / month / year in a compact sheet with Cancel and Done), weight, height, and a compact "
     "'Units: Metric' selector. All four are required; Continue stays disabled and the page names what is missing or invalid.",
     "Nothing.", "Name, date of birth, weight and height in the athlete record; units converted for display only. Back and Continue keep the answers; they survive reopening."),
    ("3", "Athletic Roster (ONB-03) · page 2", "Sports and activities are chosen from an extensible catalogue with a searchable library; any number, any as the main sport; "
     "a balance setting when cycling and strength are both main. Each activity states truthfully what Cyclift plans and records for it.",
     "Nothing.", "The roster: it decides the goals offered (page 3), the activities offered in the day editor (page 4), the identity line and the sport line-up (page 7)."),
    ("4", "Goals (ONB-04) · page 3", "Compact goal cards grouped by the athlete's sports; several goals, exactly one main goal (star); cycling and strength experience "
     "asked only where the planner needs it; a summary card for the main goal with a training-mix bar counted from the real planner, or a truthful no-plan summary.",
     "The roster.", "Goals, main goal and experience levels. Whether a plan is possible is decided here and on page 4: a planned sport in the roster with a goal its planner knows."),
    ("5", "Build Your Week (ONB-05) · page 4", "Seven rest days to start. Tapping a day opens its editor: activities from the roster, up to two sessions a day, each with its own "
     "length, confirmed per day; Rest in the editor header; icon-only tiles; weekly total, counts and by-sport line. Equipment (Gym, Home, Bodyweight, Custom, each "
     "with its own checklist sheet) appears only with a strength session and is then required. Continue needs at least one confirmed session.",
     "The roster (activities offered); goals (whether a plan is possible).", "The athlete's declared week — stored whole, whatever the sport — and the equipment environment and selections. "
     "The planner is given only the sessions it can plan. An athlete with nothing plannable goes straight to page 7."),
    ("6", "Connect Your Devices (ONB-06) · page 5", "Five rows with truthful statuses: Apple Health, Apple Watch, WHOOP, Garmin, Bluetooth devices. Actions appear only where they "
     "work; in Cyclift Lab nothing connects and no permission is requested. Everything is optional.",
     "Shown only when a plan is possible.", "Nothing is required. FTP and Plan changes are not asked here (Performance Settings; Profile › App preferences › Coach). A new athlete keeps explicit approval of plan changes."),
    ("7", "Athlete Evolution (ONB-07) · page 6", "Neutral orbital form and 'Starting stage not yet assessed'. G0–G5 can be tapped to preview each stage's form, provisional name and "
     "description ('Previewing G3'). Declared experience and measured evidence are listed by sport. Button: 'See my blueprint'.",
     "The roster and experience levels (declared lines); recorded sessions (evidence). Shown only when a plan is possible.",
     "Nothing is stored. Previewing never changes or saves a stage. No stage is calculated: the assessment policy is not activated."),
    ("8", "Athletic Blueprint (ONB-08) · page 7", "Name, identity and experience; the sport line-up; the main goal; YOUR TRAINING WEEK exactly as confirmed, with whole-week totals; "
     "COACH'S TRAINING PROPOSAL with the planner's guidance for what it plans and a truthful line for sessions it does not — or 'No training plan is created'; "
     "declared goals and equipment. Tapping a part opens its page, whose button returns to the Blueprint. Button: 'Approve my blueprint', or 'Create my profile' without a plan.",
     "Every earlier answer; a dry run of the existing planner on exactly the inputs approval will save.",
     "Nothing is committed before approval. Approval is ONE write of the profile, the declared week and — where possible — the plan the existing planner generates; "
     "sessions it cannot plan stay as selected preferences; nothing is fabricated or substituted."),
    ("9", "Confirmation (ONB-08, after approval)", "Shown only after the stored file has been read back and holds the result: 'Approved and saved' with 'Plan version 1 · approved', or "
     "'Saved. Your profile and training week are saved. No training plan was created.' The page can no longer be edited. Button: 'Open Home'. A failed write shows "
     "'Not saved', rolls everything back and offers the approval again; an unconfirmed one shows 'Save not confirmed' with 'Check again'.",
     "A confirmed save.", "Open Home opens the app. After a relaunch an approved athlete opens Home directly; an athlete whose save failed is still in onboarding with every answer kept."),
]

WORKFLOW_RULES = [
    "Navigation: the rail at the top shows the seven pages; a finished page can be reopened from it; Back returns one page. From the Blueprint, an edited page offers "
    "'Back to blueprint' in place of Continue. Pages 5 and 6 are not offered to an athlete without a plan.",
    "Persistence: answers are kept through Back and Continue and after closing and reopening the app, including the roster, goals, the chosen week with each day's own "
    "lengths, the equipment environment and each environment's own selections.",
    "Cancellation: leaving a day editor without Confirm changes nothing; Cancel in the date sheet stores nothing; closing the equipment sheet keeps what was ticked; "
    "leaving onboarding before approval creates no plan.",
    "Validation: About You names the missing or invalid field; Build Your Week needs one confirmed session, and an equipment environment when strength is scheduled; "
    "the Goals page needs a goal.",
    "Truthfulness: no plan, session, measurement, connection or stage is shown that does not exist. Sports without a planner are selectable, schedulable and saved, "
    "and are described as saved with plans coming soon.",
    "One layout language: Obsidian, compact one-screen pages at standard text size on the iPhone 15 Pro (larger accessibility sizes may scroll), the three provenance "
    "marks — declared by you, Coach's proposal (rules-based), measured evidence — and one sport icon system.",
]

# (item, state, where it is tracked) — tracked separately; none of these blocks the design register, and none is implied to work by an approved screen
OUTSTANDING = [
    ("Planning and recording for additional sports", "NOT BUILT. Running, swimming, walking and hiking, mobility and recovery, bodyweight and calisthenics are selectable, schedulable and saved only. "
     "Discipline-specific cycling is planned as general cycling.", "Approved product direction table above; Screen 3."),
    ("Multisport recording for Training Mix", "NOT BUILT — tracked separately from the approved Training Mix design (owner, 24 Nov 2026, 18:29), which it must not delay or reverse. Needed before a type can show time for these activities: a recorder or import, and planned sessions, for running, swimming, bodyweight and calisthenics, mobility, walking and hiking; a colour and graph segment for each further training type; a classification decision for walking and hiking.", "Screen 11 (APP-03)."),
    ("Training-load method", "NOT DEFINED — tracked separately. Training Mix shows recorded time and completed sessions only. No training load is shown and none is compared across sports. An approved load method per sport, and a separately approved way to compare sports, are required before any load figure appears. No formula has been invented.", "Screen 11 (APP-03)."),
    ("WHOOP and Garmin integrations", "NOT BUILT. Shown as 'Coming soon' with no action.", "Screen 6."),
    ("Cyclift Watch and BikeComputer", "IN DEVELOPMENT, separately gated. Not shown in onboarding. Hardware and firmware unverified.", "Hardware workstream."),
    ("Athlete Evolution assessment and verification policy", "NOT ACTIVATED. Proposed policy specification with six items awaiting approval; verification thresholds and any lowering policy separately gated.",
     "product/evolution/STARTING_STAGE_POLICY_SPECIFICATION.md; Screen 7."),
    ("Missing experience questions", "NOT ASKED for running, swimming, walking and hiking, mobility and recovery, bodyweight strength; no training-history questions. Adding them changes locked pages and needs approval.",
     "Policy specification, Part B."),
    ("Production integration and compatibility", "NOT DONE. The redesign runs in Cyclift Lab and in the main app only under a development setting. The redesigned main app was last run on an earlier commit "
     "(Screen 6, a02fc5e5); Screens 7 and 8 have not been run there. Screen 8 changed one line of the shared app shell.", "Screens 6–8; release plan."),
    ("Accessibility", "NOT VERIFIED on the final screens: larger text sizes, VoiceOver labels and order, High Contrast.", "Each screen's remaining work."),
    ("Other themes", "NOT VERIFIED: Arctic, Ocean, Forest, Sandstone, High Contrast have no reviewed screenshots of the final screens.", "Each screen's remaining work."),
    ("Physical-device testing", "NONE. Hold gesture and haptics, keyboard and date sheet, permissions for Apple Health, Apple Watch and Bluetooth pairing.", "Each screen's remaining work."),
    ("Full Lab regression", "NOT RUN on the final onboarding commit. Each screen was verified by focused checks only.", "CI policy; release gates."),
    ("Build 216 downgrade / data-loss risk", "OPEN — a release blocker until resolved. Build 216 is the protected production baseline.", "E1 readiness package; risk register."),
    ("Persistence changes made during onboarding work", "ADDITIVE fields only (roster, chosen week, equipment environment and selections, a plan-changes marker). Approval is now one write with rollback. "
     "Compatibility with older builds and export / import not re-assessed for release.", "Screens 3, 5, 6, 8; E1 requirements."),
    ("Screen-level follow-ups", "Welcome hold intermittently not opening page 1 right after a cold launch (cause unproven); Blueprint 'Save not confirmed' state not exercised; no route yet for an athlete "
     "without a plan to set one up later; where BMI is shown; goal lists for sports without a planner are provisional.", "Screens 1, 2, 4, 8."),
    ("Release", "NOT AUTHORIZED. No TestFlight upload, production merge, firmware change, external AI activation or athlete-data transmission without explicit approval.", "Master instructions."),
]

SCREENS = [
    dict(
        number=1, id="ONB-01", name="Welcome",
        location="Onboarding · first screen, shown before page 1 (About you). Shown once to a new athlete.",
        approved_on="20 Nov 2026, 16:59 (visual design and final wording); locked 17:01",
        status="APPROVED AND LOCKED — do not modify without the owner's approval",
        reference="No earlier design sheet existed for a welcome screen. The canonical design is the owner's written "
                  "\"Screen 1 final decision\" (20 Nov 2026) as shown in the simulator screenshot he approved, with the "
                  "final wording he then set.",
        wording=[("Headline", "Your evolution starts here."),
                 ("Supporting text", "Your goals. Your training. A better you, every day."),
                 ("Circular control", "Hold to begin"),
                 ("Helper", "Hold for 3 seconds")],
        design=["Black-hole / orbital hero in the upper-middle of the screen: a still image made by the drawing routine "
                "of the approved Progress design sheets (baseline form, one image per theme). Static.",
                "Order, top to bottom: hero · headline · supporting text · circular hold control. Centred, generous spacing.",
                "Press and hold the circular control for three seconds; a progress ring fills around it; the control "
                "responds subtly to touch; releasing early resets the ring; a tap does nothing.",
                "Subtle haptics: light when the hold begins, success when it completes.",
                "On completion the welcome screen dissolves (fade with a slight scale and blur), then About you appears.",
                "Accessible alternative: VoiceOver / Switch Control activation starts onboarding without the sustained hold.",
                "No Cyclift icon, no app-name heading, no technical legend, no explanatory paragraph."],
        mandatory=["Completing the hold must do what the earlier \"Get started\" button did: the athlete continues "
                   "without an account (guest state set) and onboarding page 1 opens. Dependency: the onboarding entry "
                   "in OnboardingV34.swift.",
                   "Lab controls (badge, Theme, Scenario, Restore) are not part of this screen and must not appear in the main app."],
        rejected=["The earlier welcome: Cyclift icon and name, the \"Seven short pages…\" paragraph, the three-mark legend "
                  "(Declared by you / Coach's proposal / Measured evidence), the \"About two minutes…\" line, and a tap "
                  "\"Get started\" button.",
                  "The flat Progress placeholder as the finished hero (allowed only as a fallback if an image is missing).",
                  "Flashy, cinematic or game-like transitions; continuous animation is optional and not required."],
        commits="Screen and interaction 08b4bfbf · hero image 7da39754 · final wording 58cec7b5 (branch ios/lab). Not in any TestFlight build.",
        stages=[("Approved design", "YES", "Owner, 20 Nov 2026 16:59; locked 17:01."),
                ("Implemented in code", "YES", "Commits above."),
                ("Compiled", "YES", "Fast check 24 (run 44740474661) built the Lab app at commit c67e1883."),
                ("Simulator-verified", "YES — with limits", "iPhone 15 Pro simulator, Obsidian. Fast check 24: the four approved "
                 "strings exact; tap and a 1-second hold do nothing; ring reported empty after early release; a finger drifting "
                 "about 10 pt still completes; About you opens; seven pages run to an approved plan. Main app (iOS run 307, "
                 "commit 3b326a3d, earlier wording, a different simulator size): no Lab strip, holding starts onboarding."),
                ("Physically verified on iPhone", "NO", "Nothing on this screen has been checked on a real iPhone.")],
        visual_verification="Owner approved the simulator screenshot (fast check 23) and set the final wording; the final-wording "
                            "screenshot (fast check 24) is the image in this book. Obsidian only.",
        functional_verification="Simulator only, as listed under Simulator-verified.",
        remaining=["Real iPhone: VoiceOver / Switch Control activation, the haptics, and how the dissolve looks and feels.",
                   "Other five themes and the largest text size have no screenshot with the hero image.",
                   "Main-app evidence predates the final wording (the wording change itself was verified in Lab).",
                   "Observation from fast check 25, cause not proven: a hold begun the instant the app launched did not open "
                   "page 1; with a two-second wait it did. To be checked on a real iPhone.",
                   "Open choices left to the owner: richer hero form; subtle hero motion."],
        images=[("S01_welcome_approved_sim_c67e1883.png",
                 "APPROVED DESIGN — as implemented. iPhone 15 Pro simulator, Obsidian, commit c67e1883 (fast check 24). "
                 "The yellow badge and Theme / Scenario / Restore controls are Cyclift Lab controls, not part of the screen.")],
        history=[("20 Nov 2026, 15:12", "Direction approved: black-hole hero, three-second hold, dissolve. Wording then: "
                  "\"Start your journey to a better lifestyle\" / \"See where you fit in the athletic world, and build a "
                  "routine around your life.\" / \"Hold to start\".", "SUPERSEDED (wording only)"),
                 ("20 Nov 2026, 15:28", "Hero must be the original black-hole artwork, not the flat placeholder; static image acceptable.", "IN FORCE"),
                 ("20 Nov 2026, 16:59", "Visual design approved with the final wording recorded above.", "IN FORCE"),
                 ("20 Nov 2026, 17:01", "Approved and locked as the canonical Screen 1.", "IN FORCE")],
    ),
    dict(
        number=2, id="ONB-02", name="About You",
        location="Onboarding · page 1 of 7, directly after Welcome. The same measurements are editable later in Profile › Personal details.",
        approved_on="20 Nov 2026, 17:09 (design); revised 18:24; implementation approved exactly as shown 22:00 (02_about_you_revision.png, commit 9dd5a862)",
        status="APPROVED AND LOCKED — visually approved and functionally verified on the iPhone 15 Pro simulator. No further visual changes without the owner's approval",
        reference="Canonical design: the implementation screenshots the owner approved on 20 Nov 2026 at 22:00 (board 02_about_you_revision.png, "
                  "iPhone 15 Pro simulator, Obsidian, commit 9dd5a862). Origin: onboarding v3.3 design sheet Y1, page 1 (15 Nov 2026), with the "
                  "owner's modifications of 17:09 and 18:24.",
        wording=[("Page title", "About you"),
                 ("Fields", "First name · Date of birth · Weight · Height"),
                 ("Units selector", "Units: Metric ▾ (choices: Metric, Imperial)"),
                 ("Button", "Continue"),
                 ("Removed", "Every \"optional\" label; the line \"Only your name is needed. Nothing is estimated from blanks — a missing weight stays unknown.\"; redundant technical descriptions.")],
        design=["Keep the clean, minimal v3.3 layout: large editable first name, simple Date of birth, Weight and Height rows, "
                "minimal typography and separators, clear Continue button, existing step navigation.",
                "MODIFICATION — a fourth row, Height (not on the v3.3 sheet).",
                "MODIFICATION — units: the full-width Metric / Imperial control is replaced by a compact, discreet native-style "
                "selector near the Weight and Height rows, presented as \"Units: Metric ▾\"; tapping it offers Metric or Imperial. "
                "Changing units converts the displayed values without changing the underlying measurements.",
                "MODIFICATION — date of birth: the compact date-entry sheet with direct day, month and year entry, Cancel and Done; "
                "no full-screen scrolling wheel.",
                "MODIFICATION — the bottom explanatory paragraph and all \"optional\" labels are removed.",
                "When information is missing or invalid, the page gives a clear indication of what must be corrected."],
        mandatory=["All four fields are mandatory for a new athlete: first name, date of birth, weight, height. Continue is "
                   "disabled until all four hold valid values.",
                   "First name not blank. Date of birth valid and not in the future. Weight and height positive and within "
                   "validated ranges. Nothing is filled in automatically and no assumed values are used.",
                   "The four values are kept in the authoritative athlete model and persist after reopening; Back and Continue "
                   "preserve what was entered; Metric / Imperial conversion is accurate.",
                   "BMI = weight in kilograms ÷ (height in metres)², only from actual valid measurements; descriptive only — not "
                   "body-fat, never a basis for automatic training-load decisions.",
                   "Existing athletes upgrading from an older version: no record is erased and no unsafe migration is forced "
                   "because height was missing. Existing data is handled separately from the new-athlete requirement.",
                   "Measurements stay editable later through Profile."],
        rejected=["Build 6's large boxed input cards.",
                  "The full-screen scrolling date-of-birth wheel.",
                  "The full-width Metric / Imperial segmented control (unnecessarily large).",
                  "Optional date of birth, weight or height for a new athlete (superseded 18:24).",
                  "Estimating or silently filling missing measurements."],
        commits="891d80aa (18:24 revision) on top of 848f015f (height, date sheet, BMI rule); checked at 9dd5a862 (branch ios/lab). Not in any TestFlight build.",
        stages=[("Approved design", "YES", "Owner: design 17:09, requirements 18:24, implementation as shown 22:00 (20 Nov 2026)."),
                ("Implemented in code", "YES", "Commit 891d80aa. BMI is calculated but not displayed on any screen."),
                ("Compiled", "YES", "Fast check 27 (run 44754061376) built the Lab app at commit 9dd5a862."),
                ("Simulator-verified", "YES — visual and functional", "Owner approved the screenshots at 22:00. iPhone 15 Pro simulator, Obsidian, fast check 27 (run 44754061376): Continue disabled on "
                 "an empty page and with one, two or three of the four fields; the page names what is missing; an impossible height (17 cm) is named and "
                 "blocks Continue; all four valid values enable it; no 'optional' label and no old paragraph; date typed as day/month/year with no wheel; "
                 "31 April, 29 February 1999 and a 2090 birthday each rejected with their reason, Cancel stores nothing, 29 February 2000 accepted and "
                 "shown; the units menu offers Metric and Imperial and is under 200 pt wide; Imperial shows 154 lb and 5 ft 9 in, Metric shows the "
                 "unchanged 70 and 175 again; Back and Continue keep the answers; all four present and the page complete after closing and reopening; "
                 "the seven-page journey still reaches an approved plan. Lab app only."),
                ("Physically verified on iPhone", "NO", "Nothing on this screen has been checked on a real iPhone.")],
        visual_verification="APPROVED by the owner on 20 Nov 2026, 22:00, exactly as shown in 02_about_you_revision.png (commit 9dd5a862). Obsidian, iPhone 15 Pro simulator only.",
        functional_verification="VERIFIED on the iPhone 15 Pro simulator (Lab app): fast check 27, as listed. Logic tests (19): BMI arithmetic, no BMI "
                                "without two valid measurements, the four-field rule and its wording, weight and height limits in both unit systems, "
                                "leap years, future dates, older records without a height still readable and not rejected.",
        remaining=["OUTSTANDING — redesigned main app: this screen has not been run there since the change (the main-app check was updated to enter the new required fields but not run).",
                   "OUTSTANDING — accessibility: largest text sizes, VoiceOver labels and order, High Contrast and the other four themes are unchecked for this screen.",
                   "OUTSTANDING — physical iPhone: nothing on this screen has been checked on a real device (keyboard, date sheet, units menu).",
                   "OUTSTANDING — regression: the full Lab run and two other updated checks have not been run since the change.",
                   "Where BMI should be shown — it is calculated but appears nowhere; owner decision needed.",
                   "Limits in the approved implementation, for the record: height 120–230 cm; age 13–100; weight 30–200 kg.",
                   "Profile › Personal details still uses the date wheel (left for the Profile review); its new Height row has not been seen on the simulator.",
                   "Open observation: a hold on Welcome begun the instant the app launched did not open this page (cause not proven; see Screen 1)."],
        images=[("S02_approved_about_sim_9dd5a862.png",
                 "APPROVED DESIGN — as implemented. All four fields complete, Metric. iPhone 15 Pro simulator, Obsidian, commit 9dd5a862 (fast check 27). "
                 "The yellow badge and Theme / Scenario / Restore controls are Cyclift Lab controls, not part of the screen."),
                ("S02_approved_about-empty_sim_9dd5a862.png", "APPROVED DESIGN. Empty page: Continue disabled, the line names what is missing."),
                ("S02_approved_dob-sheet_sim_9dd5a862.png", "APPROVED DESIGN. Date of birth typed as day, month and year."),
                ("S02_approved_units-menu_sim_9dd5a862.png", "APPROVED DESIGN. The compact units menu open."),
                ("S02_approved_about-imperial_sim_9dd5a862.png", "APPROVED DESIGN. Imperial: the same measurements shown in pounds and feet / inches."),
                ("S02_about_you_reference_v33_Y1_page1.png", "ORIGIN ONLY — NOT THE CANONICAL DESIGN. Onboarding v3.3 sheet Y1, page 1, from which the approved screen was developed.")],
        history=[("20 Nov 2026, 17:09", "Approved: the v3.3 reference layout with height, the compact date-of-birth entry, unit handling "
                  "and the BMI rule. First name mandatory; date of birth, weight and height optional initially.", "SUPERSEDED IN PART (optional fields)"),
                 ("20 Nov 2026, 18:24", "Revised and approved: all four fields mandatory with Continue disabled until valid and a clear "
                  "indication of what to correct; compact \"Units: Metric ▾\" selector; \"optional\" labels and the bottom paragraph "
                  "removed; date sheet preserved; existing athletes not forced through a migration.", "IN FORCE"),
                 ("20 Nov 2026, 19:05", "Record only (no new decision): the 18:24 revision was implemented and passed its simulator check; visual verdict pending.", "NOTE"),
                 ("20 Nov 2026, 22:00", "Approved exactly as shown in 02_about_you_revision.png, commit 9dd5a862: visually approved and functionally verified "
                  "on the iPhone 15 Pro simulator. All four fields stay mandatory; compact units selector, direct date entry, validation and persistence "
                  "preserved. No further visual changes without the owner's approval.", "IN FORCE")],
    ),
    dict(
        number=3, id="ONB-03", name="Athletic Roster",
        location="Onboarding · page 2 of 7, after About You. Opens the activity library as a sheet (\"Browse all activities\").",
        approved_on="20 Nov 2026, 23:04 (visual baseline Z2 / Z3; multisport product requirement)",
        status="APPROVED DESIGN AND REQUIREMENTS — implemented; owner's visual verification pending. NOT functionally complete",
        reference="Onboarding v3.4 design sheets Z2 (the page) and Z3 (the activity library), selected as the page 2 baseline on 15 Nov 2026 "
                  "and approved as the Screen 3 visual baseline on 20 Nov 2026. The sheets are illustrative drawings; they predate the "
                  "multisport requirement, so their example activities and capability groupings are not binding.",
        wording=[("Page title", "What do you train? (as on sheet Z2)"),
                 ("Library title", "All activities (as on sheet Z3)"),
                 ("Capability wording", "Must state truthfully what Cyclift can plan and record for each activity. An unsupported activity is never called \"planned and recorded\"."),
                 ("Note", "Individual strings were not approved one by one; they follow the sheets unless the multisport requirement changes them.")],
        design=["Use the Z2 / Z3 visual structure: clean sport list, compact selection controls, searchable activity library, clear distinction "
                "between main and additional activities, sport-specific options where relevant, simple Continue action.",
                "No complex configuration controls on this screen; the initial roster is fast and easy to complete.",
                "PRODUCT REQUIREMENT — Cyclift is a multi-sport athletic platform, not a cycling-and-strength application with a list of other interests.",
                "Multiple sports and activities can be selected, with no arbitrary two-sport limit.",
                "Variants and disciplines within each sport, for example: Cycling — road, indoor, mountain, gravel, commuting; Strength — gym, free "
                "weights, machines, bodyweight, calisthenics; Running — road, treadmill, trail; Swimming — pool, open water; Walking and hiking; "
                "Mobility, stretching and recovery; other activities through an extensible activity catalogue. Variants are not treated as "
                "interchangeable when their training requirements differ.",
                "Athlete identity derives from the activities actually selected (Cycling + Strength → Cycling/Strength hybrid; Running + Strength → "
                "Running/Strength hybrid; Cycling + Running + Swimming → Multisport/endurance athlete; Running only → Runner; multiple activities → "
                "Multisport athlete). No athlete is forced into Cycling, Strength or Cycling + Strength.",
                "The athlete can choose a main sport or training priority without losing additional activities."],
        mandatory=["Three separate concepts in the model: selected activities (what the athlete practises), supported recording (what Cyclift can "
                   "measure or log), supported planning (what Cyclift can schedule and prescribe).",
                   "An activity the planner or recorder does not support is retained as a selection where technically safe, with the limitation "
                   "clearly disclosed; no training plans or measurements are manufactured for it.",
                   "Retained: sport selection and removal; main sport or priority selection; additional activities; hybrid balance where relevant; "
                   "activity search and categories; persistence in the authoritative athlete model; supported cycling and strength planning and recording.",
                   "Working features are not broken and existing athlete records are not silently altered. Any model change is additive and backward-compatible.",
                   "CURRENTLY SUPPORTED (existing engines): cycling and gym strength planning and recording.",
                   "SEPARATE IMPLEMENTATION REQUIREMENTS — NOT COMPLETED FEATURES: sport-specific planning and recording for running, swimming, "
                   "walking and hiking, mobility and recovery, bodyweight and calisthenics, and discipline-specific cycling. No fake functionality; "
                   "no new training engines are to be started during the screen review."],
        rejected=["Builds 6 and 7's page and library presentation as the visual baseline (the Z2 / Z3 structure was chosen).",
                  "Treating Cyclift as a cycling-and-strength application with other sports as mere interests.",
                  "An arbitrary two-sport limit; forcing every athlete into Cycling, Strength or Cycling + Strength.",
                  "Calling an unsupported activity \"planned and recorded\"."],
        commits="43027d27 (catalogue, selection, identity, storage, Z2 / Z3 presentation), support sentence shortened in 1a414ccb; checked at 39a398f1 (branch ios/lab). Not in any TestFlight build.",
        stages=[("Approved design", "YES", "Owner, 20 Nov 2026 23:04: Z2 / Z3 visual baseline and the multisport requirement."),
                ("Implemented in code", "YES — selection only", "Catalogue of 20 activities in six sports; any number selectable; any can be main; identity derived from the "
                 "selection; planning and recording support stated per activity; one additive stored field. No new planner or recorder was built."),
                ("Compiled", "YES", "Fast check 30 (run 44808739059) built the Lab app at commit 39a398f1."),
                ("Simulator-verified", "FUNCTION: PARTLY. VISUAL: NOT YET", "iPhone 15 Pro simulator, Obsidian. Roster check PASSED in fast checks 28 and 30 (run 44808739059, commit 39a398f1): six sports offered with none "
                 "preselected; running says it is not planned or recorded and is never called planned and recorded; Runner identity; a runner-only roster "
                 "cannot continue and says why; adding sports removes none; identities Running/Strength hybrid and Multisport athlete; balance control with "
                 "cycling and strength; library search and categories; six activities selected at once; any activity made main without losing others; removal; "
                 "roster kept after Back and Continue and after closing and reopening. The seven-page journey FAILED once in fast check 28 on an expectation written for the old identity text "
                 "(\"Road cycling + Gym training\"); with that expectation corrected it PASSED in fast check 29 (run 44805193425, commit 170f90e2)."),
                ("Physically verified on iPhone", "NO", "Nothing on this screen has been checked on a real iPhone.")],
        visual_verification="PENDING. Implementation screenshots sent to the owner; no verdict yet. Known visual points: the sentence above Continue was cut off with "
                            "many activities (shortened in 1a414ccb; reads in full in fast check 30); capability lines wrap to two rows; with six starter rows the Browse row sits at the fold.",
        functional_verification="PARTLY, simulator only (fast check 28). Logic tests: 15 for the roster (578 in all passing): catalogue, truthful capability, unlimited "
                                "selection, any activity main, identity examples, training type from plannable activities only, additive storage, older records unchanged.",
        remaining=['STANDING CORRECTED 28 Nov 2026, 23:00: sheets Z2 / Z3 are the APPROVED VISUAL BASELINE (20 Nov 23:04) and are not under review. Only the four differences in the build and the extended catalogue await a decision — board S03_S05_outstanding_differences.png.',
                 "REVIEW PACKAGE 2 (28 Nov 2026) — RECOMMENDED, awaiting the owner: approve the current screen (check 89) as final and accept the four deviations; extend the catalogue by twelve activities in two new groups (Rowing; Pilates & studio) plus additions to Strength and Mobility & recovery — drawn as a mockup, not built; shorten the capability line in 'Also training'. The page scrolls with five or more activities.",
                 "Owner's visual verdict on the implementation.",
                   "DECIDED 21 Nov 2026 (00:46 / 00:49) and implemented at 9834cb7f: an athlete whose roster has nothing Cyclift can plan (for example a runner) now "
                   "continues and finishes onboarding without a plan (see Screen 4). The earlier 'cannot continue' behaviour and its check are SUPERSEDED. Capability wording now "
                   "reads 'In your roster · plans coming soon'. Roster check last passed in focused check 32 (run 44819311147, commit 75335114).",
                   "Deviations from the sheets, for the owner to accept or reject: the library groups by sport (sheet Z3 groups by capability); the empty page offers one "
                   "activity per sport (sheet Z2 lists cycling and gym only); page 7's \"Interests\" label now reads \"In your roster · not planned yet\"; the "
                   "\"Recovery interests\" row of sheet Z2 is not built (recovery activities are ordinary selections).",
                   "ENGINEERING FINDING — supported through configuration today: every cycling discipline (one cycling planner and recorder); gym, free weights, machines "
                   "(one strength planner and recorder).",
                   "ENGINEERING FINDING — needs a real new training engine, NOT built: running, swimming, walking and hiking, mobility and recovery, bodyweight and "
                   "calisthenics; and discipline-specific cycling (indoor, mountain, gravel, commuting are planned as general cycling).",
                   "Not checked: redesigned main app, full Lab regression, large text, other themes, real iPhone. Profile's older \"Other sports\" list still shows only the "
                   "earlier closed list (kept in step with the roster; its redesign belongs to the Profile review).",
                   "An older build does not see the newer selections (it reads the earlier sports list, which still receives every activity it can name)."],
        images=[('S03_S05_outstanding_differences.png', 'THE ONLY ONBOARDING DIFFERENCES STILL NEEDING A DECISION (28 Nov 2026): four Athletic Roster differences from Z2 / Z3, the extended catalogue (mockup), the Equipment wording; Build Your Week shown as unchanged.'),
                 ('S03_S05_p2_6_design_history.png', 'REVIEW PACKAGE 2 — earlier design sheets as drawn: Y2, Z1, Y4 and the Screen 5 comparison board of 21 Nov.'),
                 ('S03_p2_1_roster_empty.png', "REVIEW PACKAGE 2 (28 Nov 2026) — FOR THE OWNER'S DECISION. Athletic Roster, nothing selected: sheet Z2, Build 6, Build 7, first multisport build, current (check 89)."),
                 ('S03_p2_2_roster_selected.png', 'REVIEW PACKAGE 2 — Athletic Roster with activities selected: sheet Z2, Build 7, multisport build, current (check 89).'),
                 ('S03_p2_3_library.png', 'REVIEW PACKAGE 2 — Activity Library: sheet Z3, Builds 6 and 7, first multisport build, current (check 89), and a PROPOSED DESIGN MOCKUP of the extended catalogue (12 activities added; not implemented, not approved).'),
                 ("S03_roster_Z2_two_sports.png", "APPROVED VISUAL BASELINE. Sheet Z2, two main sports with the balance control (actual sheet image; activities shown are illustrative)."),
                ("S03_roster_Z2_empty.png", "APPROVED VISUAL BASELINE. Sheet Z2, nothing selected yet."),
                ("S03_roster_Z3_library.png", "APPROVED VISUAL BASELINE. Sheet Z3, the activity library."),
                ("S03_impl_roster-empty_sim_e32920dc.png", "IMPLEMENTATION — NOT YET VISUALLY VERIFIED BY THE OWNER. Nothing selected. iPhone 15 Pro simulator, Obsidian, commit e32920dc (fast check 28)."),
                ("S03_impl_roster-runner_sim_e32920dc.png", "IMPLEMENTATION — NOT YET VISUALLY VERIFIED. Runner only, same run."),
                ("S03_impl_library_sim_e32920dc.png", "IMPLEMENTATION — NOT YET VISUALLY VERIFIED. The activity library, same run."),
                ("S03_impl_roster-multisport_sim_39a398f1.png", "IMPLEMENTATION — NOT YET VISUALLY VERIFIED. Five activities with trail running as the main sport, commit 39a398f1 (fast check 30).")],
        history=[("15 Nov 2026", "Onboarding v3.4 Athletic Roster selected as the page 2 design baseline (sheets Z1–Z6).", "IN FORCE (visual)"),
                 ("20 Nov 2026, 23:04", "Z2 / Z3 approved as the Screen 3 visual baseline. Product requirement changed: multi-sport, extensible athletic "
                  "roster; identity from selected activities; selection, recording and planning kept as separate concepts; no fake support.", "IN FORCE"),
                 ('28 Nov 2026, 20:12', "Review Package 2 (Onboarding closure) presented for the owner's decision: every recovered version, the approved reference, the current simulator screens of focused check 89 (run 46163083106, commit 178967e7, three checks passed), recommendations. No design or code changed.", "PRESENTED — awaiting the owner's decision"),
                 ('28 Nov 2026, 23:00', "'Stop Repeating Approved UI/UX Work': an approved design stays approved when unbuilt, built differently, unverified or without a separate lock entry; only differences needing a decision are presented. Onboarding is not reviewed again: one board of outstanding differences replaces the six-board package.", 'IN FORCE')],
    ),
    dict(
        number=4, id="ONB-04", name="Goals",
        location="Onboarding · page 3 of 7, after the Athletic Roster.",
        approved_on="21 Nov 2026, 00:30 (design direction); summary card with training mix required 13:38; approved exactly as shown 20:50 (run34_s4.png, commit ac046799)",
        status="APPROVED AND LOCKED — visually approved and simulator-verified on the iPhone 15 Pro. Do not modify without the owner's authorization",
        reference="Canonical design: the implementation screenshot the owner approved on 21 Nov 2026 at 20:50 (run34_s4.png, iPhone 15 Pro simulator, Obsidian, commit ac046799). Origin: the Build 6 implementation of this page (TestFlight build 6, commit 9b9d3a68; simulator screenshot from Lab run 44), chosen by the owner "
                  "over the v3.3 sheet Y3 and the Build 7 rebuild, WITH MANDATORY ADJUSTMENTS. The screenshot shows a visible defect of Build 6 "
                  "(text overlapping the lower cards) that the adjustments remove; it is the reference for the card design, not for the layout.",
        wording=[("Page title", "What are you aiming for? (as in Build 6)"),
                 ("Main-goal explanation", "Heading in the form \"MUSCLE · MAIN GOAL\", then a compact explanation of the selected main goal, e.g. \"Build muscle through progressive strength training, with an emphasis on appropriate working sets and recovery.\" (owner's example)"),
                 ("As approved", "Heading \"MUSCLE · MAIN GOAL\" with the planner's own rule for the goal (e.g. \"8–12 reps, more working sets per muscle each week. Measured by weekly working sets and top sets.\"); legend: Easy riding · Hard riding · Strength · Rest; athlete without a plan: \"Your running goals are saved. Personalized running plans are coming soon. You can finish setting up without a training plan.\""),
                 ("Goal names", "The existing working goal names and planner mappings are retained (owner, 21 Nov 20:50): cycling — Endurance, Power, Climbing, Sprint, Event; strength — Strength, Muscle, Stamina, Maintain; general — Fitness. Goals are not renamed for cosmetic reasons."),
                 ("Note", "Other strings were not approved one by one; they are approved as shown in the screenshot.")],
        design=["Build 6 goal-card design: compact icon-based cards; two columns where appropriate; clear sport categories; distinct selected states; "
                "main-goal star indicator; existing Obsidian design language. Keep the visual character; reduce unnecessary height and spacing.",
                "At the standard iPhone 15 Pro display size all essential content fits on one screen without vertical scrolling. Text is not reduced "
                "until hard to read; nothing overlaps, is clipped, or hides behind the footer; Continue stays visible at the bottom.",
                "Larger accessibility text sizes scroll instead of clipping.",
                "The balance question (Cycling / Balanced / Strength) is NOT asked again; Screen 3 collected it and the stored preference is used.",
                "The page adapts to the athlete's roster: cycling goals for a cycling athlete, strength goals for a strength athlete, both for a "
                "cycling/strength athlete, running goals for a runner, swimming goals for a swimmer, the relevant goals for a multisport athlete. "
                "Cycling and strength goals are not shown to every athlete.",
                "Goals the existing planner supports are distinguished from goals that can be saved but cannot yet generate a sport-specific plan.",
                "Multiple goals are allowed; exactly one is the main goal, marked by the star. Changing the main goal is intuitive and deletes no other goal.",
                "A compact explanation of the selected main goal sits at the bottom of the content, immediately above Continue, and changes with the main goal.",
                "REVISION 21 Nov 13:38 — the bottom section is the main-goal SUMMARY CARD (visual basis: the Build 6 card): heading, concise explanation of the goal "
                "and how it influences training, segmented training-mix bar, and the legend for each segment, in a tinted card directly above Continue.",
                "The legend size is approved as shown and stays unchanged (owner, 20:50).",
                "The mix may be identical for two main goals (e.g. Muscle and Endurance) when the authoritative planner proposes the same session distribution. "
                "Values are never invented to create a visual difference.",
                "The runner-only version — the same card with the truthful no-plan summary and no bar — is accepted."],
        mandatory=["Preserved: goal selection; multiple goals; main-goal selection; relevant experience levels; existing goal storage; planner integration; "
                   "accurate training explanations; Back and Continue behaviour. Selections persist after Back and after reopening the app.",
                   "Cycling and lifting experience is kept where the current planner needs it; athletes of other sports are not asked irrelevant "
                   "cycling or strength experience. No experience field the planner needs is removed without saying how it will be collected.",
                   "No workout prescriptions are invented for unsupported sports; no unsupported training calculations; no promise of programme "
                   "capabilities the app does not have.",
                   "No change to the production app; existing athlete records are not overwritten.",
                   "The training-mix bar reflects the athlete's selected sports and the ACTUAL proposed training distribution: it is counted from the week the real "
                   "planner proposes for the athlete's answers (sessions by kind, then free days). No hardcoded cycling/strength segments, no invented values. "
                   "Dependency: the planner dry run used by the Blueprint.",
                   "An athlete with no supported training plan gets a truthful summary and NO mix chart."],
        rejected=["The v3.3 sheet Y3 layout and the Build 7 rebuild of this page as the card design.",
                  "Asking the Cycling / Balanced / Strength preference again on this page.",
                  "Showing cycling and strength goals to every athlete regardless of roster.",
                  "Inventing prescriptions or plans for sports Cyclift does not support.",
                  "The two-line explanation without the card, bar and legend (rejected 21 Nov 13:38).",
                  "Build 6's own bar values — a fixed table of shares per goal — as the source of the bar (conflicts with the no-invented-values rule).",
                  "Renaming existing goals for cosmetic reasons."],
        commits="Summary card and mix: ba77dcd9; checked and approved at ac046799 (branch ios/lab). Earlier Goals work: 23ec4893, 31ea6914, 606651c2. Not in any TestFlight build.",
        stages=[("Approved design", "YES", "Owner, 21 Nov 2026 20:50: exactly as shown in run34_s4.png, commit ac046799. Direction 00:30; summary card required 13:38."),
                ("Implemented in code", "YES", "Commit ba77dcd9 (card and planner-derived mix) on the earlier Goals implementation; includes the profile-only outcome "
                 "(owner decisions of 21 Nov 00:46 and 00:49)."),
                ("Compiled", "YES", "Lab app built in focused check 34 (run 44890889110) at commit ac046799. Main-app build not run on this commit."),
                ("Simulator-verified", "YES — visual and functional", "Owner approved the screenshot at 20:50. iPhone 15 Pro simulator, Obsidian, Lab app. Focused check 34 "
                 "(run 44890889110, commit ac046799), 2 of 2 passed: all goal cards, level menus, the summary card and Continue on one screen without scrolling, "
                 "nothing under the card; roster-dependent groups; heading and explanation follow the main goal; the bar is inside the card, names riding and strength "
                 "for the cycling/strength athlete and no sport not chosen; several goals kept when the main goal changes; Back and reopening keep selections and "
                 "level; no bar for the runner; the runner completes onboarding without a plan and Home, Plan and Train show no cycling plan, goal or session, also "
                 "after reopening. On earlier commits only: mixed roster planned only from a chosen goal (check 33, run 44826330301, 9834cb7f); larger-text scrolling "
                 "(check 31, run 44813599677, 23ec4893 — before the card was added). Check 32 (run 44819311147) had FAILED on a leftover cycling week for the "
                 "runner; corrected in 606651c2."),
                ("Physically verified on iPhone", "NO", "Nothing on this screen has been checked on a real iPhone.")],
        visual_verification="APPROVED by the owner on 21 Nov 2026, 20:50, exactly as shown in run34_s4.png (commit ac046799). Obsidian, iPhone 15 Pro simulator only.",
        functional_verification="VERIFIED on the iPhone 15 Pro simulator (Lab app): focused check 34, as listed. Logic tests for goals, the profile-only outcome and the mix counting pass.",
        remaining=["OUTSTANDING — larger text sizes: scrolling has not been checked since the summary card was added.",
                   "OUTSTANDING — other five themes: no screenshot of this screen.",
                   "OUTSTANDING — redesigned main app: this screen has not been run there.",
                   "OUTSTANDING — physical iPhone: nothing checked on a real device; VoiceOver unchecked.",
                   "OUTSTANDING — regression: the full Lab run and the full logic suite have not been run on ac046799.",
                   "Goal lists for sports without a planner (running, swimming, walking, mobility and recovery, bodyweight) remain PROVISIONAL until the owner reviews them.",
                   "No route yet for an athlete without a plan to set one up later.",
                   "Cross-screen integration requirements decided with this approval are recorded in their own section of this register."],
        images=[("S04_approved_goals_sim_ac046799.png",
                 "APPROVED DESIGN — as implemented (run34_s4.png). iPhone 15 Pro simulator, Obsidian, commit ac046799 (check 34). Left: cycling and strength, Muscle as "
                 "main goal. Middle: the same athlete, Endurance as main goal. Right: runner-only, Pace as main goal. The yellow badge and Theme / Scenario / Restore "
                 "controls are Cyclift Lab controls, not part of the screen."),
                ("S04_goals_impl_sim_9834cb7f.png",
                 "SUPERSEDED — NOT APPROVED (two-line explanation without the summary card; rejected 13:38). Simulator, iPhone 15 Pro, Obsidian, commit 9834cb7f (check 33). Left: cycling/strength athlete. Middle: "
                 "runner-only athlete. Right: a different main goal selected."),
                ("S04_no_plan_home_plan_train_sim_9834cb7f.png",
                 "NOT PART OF THIS APPROVAL — record only. The runner after 'Create my profile': Home, Plan and Train without a training plan (commit 9834cb7f)."),
                ("S04_goals_build6_reference_9b9d3a68.png",
                 "ORIGIN ONLY — NOT THE CANONICAL DESIGN. Build 6 (commit 9b9d3a68), simulator screenshot. Approved WITH MANDATORY ADJUSTMENTS not shown: compact height, "
                 "everything on one screen, no overlap, roster-dependent categories, main-goal explanation above Continue.")],
        history=[("21 Nov 2026, 00:30", "Build 6 goal-card design chosen with mandatory adjustments: one screen without scrolling, no repeated balance question, "
                  "goals follow the roster, planned and saved-only goals distinguished, multiple goals with exactly one main goal, main-goal explanation above "
                  "Continue, experience only where the planner needs it.", "IN FORCE"),
                 ("21 Nov 2026, 00:46 / 00:49", "Every athlete completes onboarding; athletes whose sports cannot be planned yet get a profile-only outcome with no "
                  "fabricated plan and no automatic cycling or strength goal. Goal categories for new sports remain provisional. Screen 4 stays visually unverified "
                  "until the owner reviews the screenshots.", "IN FORCE"),
                 ("21 Nov 2026, 03:10", "Record only (no decision): implementation with a two-line explanation above Continue sent for review (check 33, commit 9834cb7f).", "NOTE"),
                 ("21 Nov 2026, 13:38", "Not approved as sent: the bottom section must be the main-goal summary card — heading, concise explanation, segmented "
                  "training-mix bar and legend — with the mix reflecting the athlete's sports and the actual proposed distribution; truthful summary without a chart "
                  "when there is no plan.", "IN FORCE"),
                 ("21 Nov 2026, 20:50", "Approved exactly as shown in run34_s4.png, commit ac046799: Build 6-style goal cards, selected states, main-goal summary card, "
                  "goal-specific explanation, planner-derived mix bar, legend and compact one-screen layout are the approved visual baseline. Legend size unchanged. The "
                  "mix may be identical between goals when the planner proposes the same distribution. The runner-only no-plan version is accepted. Existing goal names "
                  "and planner mappings are retained. Screens 1–4 are not to be modified without further authorization.", "IN FORCE")],
    ),
    dict(
        number=5, id="ONB-05", name="Build Your Week",
        location="Onboarding · page 4 of 7, after Goals. Every athlete builds their week here, including athletes whose sports have no planner yet.",
        approved_on="21 Nov 2026, 21:18 (direction); calendar and scheduling layout 22 Nov 13:34; Equipment presentation 22 Nov 14:36",
        status="VISUAL DESIGN APPROVED (calendar and scheduling: run39_s5.png, 8dbbd54a; Equipment: run41_s5_equipment.png, e5f4819a) — functional and copy refinements of 22 Nov 14:36 IMPLEMENTED AND SIMULATOR-VERIFIED (48466cec); the refined sheet wording has not itself been visually reviewed by the owner",
        reference="The layout the owner chose from the Screen 5 comparison board (05_build_your_week.png): compact seven-day calendar, day editor, weekly totals, "
                  "equipment selector and Continue — WITH REQUIRED CHANGES. The owner's own screenshot was not received with the decision; the layout is taken "
                  "to be the current-implementation column of the board, whose elements match the decision's list. To be confirmed at visual review. Origin: "
                  "onboarding v3.3 sheet Y4.",
        wording=[("Page title", "Build your week"),
                 ("Note", "No individual strings were approved. Unnecessary technical text and large explanatory areas are to be removed.")],
        design=["Preserve the compact seven-day calendar, day editor, weekly totals, equipment selector and Continue button.",
                "All essential content on one screen on the iPhone 15 Pro at standard text size, with readable typography; larger accessibility sizes scroll.",
                "No large empty explanatory areas; no unnecessary technical text.",
                "START WITH SEVEN REST DAYS: on first entry Monday to Sunday all show Rest; no session is preselected or inserted; the athlete decides.",
                "Tapping a day opens its activity editor. The athlete selects a sport, session type and duration, then CONFIRMS the day; only then does the day "
                "change from Rest. Any day can return to Rest.",
                "The day editor uses the roster saved on Screen 3 — never hardcoded Cycling and Gym. Appropriate, consistently styled native icons per sport "
                "(bicycle, dumbbell, runner, swimmer, walking figure, mountain/hiker, stretching and yoga figures); no random emoji.",
                "The calendar shows each day's selected activity and its duration.",
                "Weekly summary: total duration, number of sessions, training days, rest days, sport breakdown where space permits; updated immediately on every edit.",
                "Equipment selector retained, shown only when relevant to the selected activities (strength); never required of a runner-only or swimmer-only athlete."],
        mandatory=["FINAL CONDITIONS 22 Nov 14:36 — (1) the Gym preset is a suggested starting selection, not a guarantee that every machine exists; easy to review and "
                   "modify. (2) If any strength session is scheduled, a Gym, Home, Bodyweight or Custom selection is required before Continue; never imposed on "
                   "athletes without relevant strength sessions. (3) The prominent exercise-count message is replaced by 'We'll choose exercises based on the "
                   "equipment you have.'; exact counts may stay as secondary information. (4) Concise, user-friendly equipment wording; saved-but-not-yet-used items "
                   "disclosed accurately without repetitive technical labels. (5) The grouped 'Weight machines' item is kept for compatibility, with room for "
                   "individual machine types later. (6) The multisport equipment lists are retained as PROVISIONAL and incomplete — not exercise-planning support.",
                   "EQUIPMENT REVISION 22 Nov 13:34 — the Equipment control has four choices: Gym | Home | Bodyweight | Custom. 'Not sure' is not an equipment "
                   "environment. These are training environments or presets, not limits on what an athlete can own.",
                   "EQUIPMENT REVISION — an Edit equipment action opens a compact bottom sheet with a checklist of individual tick boxes. Each environment has its own "
                   "editable selection. Initial lists — Gym: barbell, dumbbells, bench, cable machine, squat rack, leg press, kettlebell, resistance bands. Home: "
                   "dumbbells, resistance bands, kettlebell, bench, pull-up bar, exercise mat, barbell. Bodyweight: no equipment required by default; pull-up bar, dip "
                   "bars, resistance bands, gymnastic rings, weighted vest, exercise mat, dumbbells. Custom: searchable full catalogue. The lists are examples, not "
                   "mutually exclusive rules; equipment is never silently removed because it belongs to another category.",
                   "EQUIPMENT REVISION — selecting an environment loads its saved choices; switching never deletes other selections; every choice is editable; "
                   "selections persist after Back, Continue and restart; a gym is not assumed to have every piece of equipment; the effect on eligible exercises is "
                   "shown where the existing planner can calculate it accurately.",
                   "EQUIPMENT REVISION — an extensible canonical catalogue for all sports, sport-relevant equipment where helpful, no equipment selection required for "
                   "activities that need none. Equipment is not represented as available unless the athlete selected it or an explicitly confirmed preset provides "
                   "it. No breaking change to athlete records. Choices that cannot yet influence a planner are stored accurately without pretending they affect training.",
                   "EQUIPMENT REVISION — the approved Screen 5 layout and its no-scrolling behaviour are preserved; the checklist lives in a separate bottom sheet (which "
                   "may scroll); the calendar, session editor and Continue are not shrunk.",
                   "REFINEMENT 22 Nov 01:03 — calendar tiles show ONLY the weekday and the activity icon(s): no duration numbers; a rest day shows a moon and a small "
                   "'Rest' label; two sessions show two small icons; the selected-day outline stays. Durations stay editable in the day editor, which shows activity "
                   "names and minutes. The weekly total and the compact sessions / training days / rest days summary stay beneath the calendar. Equipment stays "
                   "conditional on relevant activities. Rest is a consistent, easy-to-find action in the editor. Unconfirmed day edits are clearly told apart from "
                   "the confirmed week, without a large explanatory card.",
                   "STRICT HEIGHT (22 Nov 01:03) — on the iPhone 15 Pro at standard text size everything fits without scrolling INCLUDING the expanded editor with two "
                   "sessions, the weekly summary, relevant equipment and Continue; not by hiding required functionality, overlapping controls or unreadable text; "
                   "tighter spacing and compact controls instead. Equipment is never silently hidden. Larger accessibility sizes may scroll.",
                   "Continue stays disabled until at least one valid training day is configured.",
                   "New-user rule only: an existing athlete's saved schedule is preserved when editing or resuming; choices are not reset on return.",
                   "An activity per training day; each session's duration set independently — a duration on one day never silently changes another day; up to two "
                   "sessions on one day; a session can be changed or removed; choices persist through Back, Continue and reopening.",
                   "Feasibility warnings stay accurate.",
                   "DECIDED 21 Nov 22:22 — Continue depends only on at least one valid configured training session. A cycling-and-strength athlete is NOT required to "
                   "schedule both sports; a roster activity need not appear in every week. The older both-sports rule is not applied, with safe handling: the planner "
                   "plans exactly the sessions given.",
                   "DECIDED 22:22 — the selected activity variant IS the session type on this screen; workout prescription stays the planner's responsibility.",
                   "DECIDED 22:22 — any combination of two selected activities on a day, two of the same sport included; both stored separately; adding a second never "
                   "replaces the first. The planner's constraints are kept separately: it is given only sessions it can genuinely handle, and nothing is fabricated or "
                   "silently discarded.",
                   "DECIDED 22:22 — editable starting durations: 60 minutes for cycling, 30 minutes for other activities. Starting values, not prescriptions.",
                   "DECIDED 22:22 — the existing sport icon system is reused for now.",
                   "INTEGRATION RULE (22:22) — the calendar is the athlete's DECLARED TRAINING PREFERENCES, not a generated Coach plan. Any roster activity on any day. "
                   "The planner consumes only what it can handle and never changes or discards the declared schedule; a week that cannot be fully planned keeps the "
                   "chosen schedule with a truthful profile-only or partially planned outcome.",
                   "The page is the athlete's chosen availability and preferred activities, kept distinct from a generated training programme, and passed to the "
                   "planner as authoritative input.",
                   "No training prescription is fabricated for a sport without a planning engine, and cycling or strength is never substituted for it. Continue still "
                   "works for valid days of such sports, using the profile-only outcome where necessary.",
                   "Scope: Screen 5 and the minimum shared-model changes for athlete-selected activities and per-day durations. Screens 1–4 unchanged."],
        rejected=["A pre-filled Coach's proposed week on first entry.",
                  "Hardcoded Cycling and Gym as the only day choices.",
                  "One ride length and one strength length applied to the whole week.",
                  "Large explanatory panels and technical wording.",
                  "Requiring an equipment choice from athletes with no strength training."],
        commits="Calendar and scheduling: 8dbbd54a. Equipment presentation: e5f4819a. Final conditions: 48466cec (branch ios/lab). Not in any TestFlight build.",
        stages=[("Approved design", "YES", "Owner: direction 21 Nov 2026 21:18; calendar, day editor and summary approved 22 Nov 13:34 (run39_s5.png, 8dbbd54a); Equipment presentation approved 22 Nov 14:36 (run41_s5_equipment.png, e5f4819a) with final conditions."),
                ("Implemented in code", "YES", "Commit 83ed8066, including the decisions of 22:22. Additive stored field for the chosen week; older records unchanged."),
                ("Compiled", "YES", "Lab app built in focused check 37 (run 44935585991). Main-app build not run on this commit."),
                ("Simulator-verified", "YES — visual (approved 22 Nov 13:34 and 14:36) and functional, Cyclift Lab (Obsidian, iPhone 15 Pro); final state: check 42", "First round — focused check 37, run 44935585991, commit 83ed8066, 4 of 4 passed: seven "
                 "rest days for a new athlete; Continue disabled until a confirmed session, enabled by one session for a cycling-and-strength athlete; only roster "
                 "activities offered, each with its icon; a day changes only on Confirm; a session removed on its own row; two sessions on a day with independent "
                 "lengths, the same activity twice included, no third; different lengths on different days; a day back to Rest; totals, counts and by-sport breakdown "
                 "follow each change; equipment only with a strength session, not for a runner; everything above the Continue area with the editor closed and with two "
                 "sessions open; Back, Continue and reopening keep the week; a runner continues to a profile-only Blueprint; a mixed roster is planned only for the "
                 "ride chosen; the seven-page journey reaches an approved plan with sessions only on chosen days. Logic: 600 tests, 0 failures. Earlier: check 35 "
                 "(run 44930790358) FAILED on an empty total reading '0 h' and the equipment row under Continue with two sessions open — both corrected. Checks 35 "
                 "and 36 also failed once each at launch (Welcome hold did not open page 1; cause unproven; passed in 37)."),
                ("Simulator-verified — refinement of 22 Nov", "FUNCTIONAL YES (Lab, Obsidian, iPhone 15 Pro) — VISUAL PENDING", "Focused check 39, run 44952043241, "
                 "commit 8dbbd54a, Build your week check passed: no minutes on the calendar tiles; Rest in the editor header; 'Confirmed' / 'Not confirmed yet' tag; "
                 "the calendar and summary show the confirmed week during an edit and an unconfirmed edit is not saved; with a two-session day OPEN the calendar, "
                 "editor, Confirm, summary, warning note, all four equipment choices and Continue are on one screen with no overlap and the title visible; plus all "
                 "scheduling and persistence checks of check 37. Check 38 (run 44949793574, f2591ad2): runner and seven-page journeys passed; this check FAILED — "
                 "the day name could not be found by its identifier (cause not established; day name and tag made separate elements). Runner and seven-page "
                 "journeys were not re-run on 8dbbd54a."),
                ("Simulator-verified — Equipment revision", "FUNCTIONAL YES (Lab, Obsidian, iPhone 15 Pro) — VISUAL PENDING", "Focused check 41, run 45011571192, "
                 "commit e5f4819a, equipment check passed: Gym | Home | Bodyweight | Custom shown, no 'Not sure'; compact Edit control; no equipment question before a "
                 "strength session; Bodyweight opens its own list with nothing ticked; ticking and unticking work; dumbbells and resistance bands raise the count of "
                 "exercises the planner can offer and a stored-only item does not; Gym shows its eight preset items ticked and does not include a trap bar; removing "
                 "the barbell lowers the count; switching environments erases nothing; Custom searches the catalogue and holds a squat rack and a pull buoy "
                 "together; all kept after Continue and Back and after closing and reopening. Check 40 (run 45008788939, 0281b566): Build your week (one-screen fit "
                 "with the new row) and the seven-page journey PASSED; the equipment check FAILED — the sheet's own identifier hid its children's; corrected. Those "
                 "two were not re-run on e5f4819a (one accessibility line changed). Logic: 603 tests, 0 failures."),
                ("Simulator-verified — final conditions of 22 Nov 14:36", "YES — functional (Lab, Obsidian, iPhone 15 Pro)", "Focused check 42, run 45013559824, commit "
                 "48466cec, 3 of 3 passed: a strength athlete cannot continue without an equipment environment and the page says what is needed; Continue enables once "
                 "one is chosen; a runner without strength sessions is never asked and continues; environment and all edited selections are kept after Continue, "
                 "Back and reopening; the calendar, the expanded two-session editor, the summary, the Equipment row with its four choices and Continue are on one "
                 "screen; the sheet leads with 'We'll choose exercises based on the equipment you have.' with the count as a secondary line; the Gym list is "
                 "presented as a suggested starting list; saved-only items are disclosed once; ticking dumbbells and bands raises the planner's own count and a "
                 "saved-only item does not. Logic: 604 tests, 0 failures, including that no barbell-only exercise is offered without a barbell."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification="APPROVED by the owner: calendar, day editor and weekly summary on 22 Nov 2026 13:34 (commit 8dbbd54a); Equipment presentation on 22 Nov 14:36 (commit e5f4819a). The sheet wording refined afterwards (48466cec) has not itself been visually reviewed. Obsidian, iPhone 15 Pro simulator only.",
        functional_verification="Lab simulator: passed at 83ed8066 (see stages). Not verified: larger text on this commit, other themes, redesigned main app, full Lab regression, physical iPhone.",
        remaining=["STANDING CORRECTED 28 Nov 2026, 23:00: Build Your Week is APPROVED AND LOCKED on the owner's approval of 22 Nov 13:34; no design difference was found in the current build (check 89). The Equipment presentation is approved (22 Nov 14:36); only its refined wording awaits a decision.",
                 "REVIEW PACKAGE 2 (28 Nov 2026) — RECOMMENDED, awaiting the owner: lock the current screen (check 89); approve the refined Equipment wording; move the line that explains the bookmark mark ('Saved to your profile. Not used to choose exercises yet.') above the list, where it is visible without scrolling. The 'which screenshot' question is settled by the 22 Nov 13:34 approval, which names run39_s5.png.",
                 "Owner's visual verdict on the screenshots (sent 21 Nov).",
                   "OUTSTANDING — larger text sizes, the other five themes, VoiceOver, the redesigned main app, the full Lab regression and a physical iPhone. The "
                   "seven-page journey, the mixed-roster check and the large-text check were not re-run on 48466cec.",
                   "For the owner's confirmation: 'Leg press' is offered as 'Weight machines (leg press and others)' — the planner has one name for all machines; "
                   "default ticks (Gym: its eight listed items; Home: the existing five-item home kit; Bodyweight and Custom: none); Gym no longer assumes a trap bar or "
                   "pull-up bar; before an environment is chosen none is selected and Continue is not blocked; the cycling, running, swimming and mobility items are "
                   "a provisional initial list; items the planner does not use are stored and labelled as not used to choose training yet.",
                   "The '2 sessions' count was removed from the editor header to make room for the tag and Rest. A roster with more activities than one chip row "
                   "wraps and may then need scrolling (checked with three activities).",
                   "Confirm with the owner which screenshot the chosen layout refers to (not received with the decision).",
                   "After approval: Screen 6, three-column comparison."],
        images=[('S05_p2_4_week.png', "REVIEW PACKAGE 2 (28 Nov 2026) — FOR THE OWNER'S DECISION. Build Your Week: check 37 (superseded), check 39 (approved), current (check 89)."),
                 ('S05_p2_5_equipment.png', 'REVIEW PACKAGE 2 — Equipment row and sheet: approved presentation (check 41), refined wording (check 42), current (check 89).'),
                 ("S05_final_conditions_sim_48466cec.png",
                 "AS IMPLEMENTED AFTER THE FINAL CONDITIONS — record of the verified state (the approved screenshots follow). iPhone 15 Pro simulator, Obsidian, commit "
                 "48466cec (check 42). Left: Equipment row. Middle: Bodyweight checklist with the refined wording. Right: expanded two-session editor with summary, "
                 "Equipment and Continue on one screen."),
                ("S05_equipment_sim_e5f4819a.png",
                 "APPROVED DESIGN (Equipment presentation, 22 Nov 2026 14:36) — as implemented; the sheet's wording is then refined per the final conditions. iPhone 15 Pro simulator, Obsidian, commit e5f4819a (check 41). Left: Screen 5 with Gym | Home | Bodyweight | "
                 "Custom and the compact Edit control. Right: the Bodyweight checklist with dumbbells and resistance bands ticked."),
                ("S05_week_refined_sim_8dbbd54a.png",
                 "APPROVED 22 Nov 2026 13:34 FOR THE CALENDAR, DAY EDITOR AND WEEKLY SUMMARY (the Equipment row shown, with 'Not sure', is NOT approved and is being revised). iPhone 15 Pro simulator, Obsidian, commit 8dbbd54a (check 39). Left: multisport week, editor closed. "
                 "Right: a two-session day with the editor expanded, equipment visible."),
                ("S05_week_impl_sim_83ed8066.png",
                 "SUPERSEDED — NOT APPROVED (minutes on the tiles; equipment hidden during an edit — refinement requested 22 Nov 01:03). iPhone 15 Pro simulator, Obsidian, commit 83ed8066 (check 37). Left to right: all seven days at Rest; a "
                 "running-only week; a multisport week with different durations and two-session days; the day editor with two sessions open."),
                ("S05_week_comparison_board_75335114.png",
                 "COMPARISON BOARD — NOT AN APPROVED SCREENSHOT. Left two: design sheet Y4 (drawings). Middle: Build 6 (commit 9b9d3a68). Right two: the implementation "
                 "BEFORE the required changes (commit 75335114, check 32) — it still shows a pre-filled proposed week and week-wide lengths, both now rejected.")],
        history=[("21 Nov 2026, 21:18", "Layout chosen with required changes: seven rest days on first entry; roster-based day editor with confirmation; independent "
                  "durations; up to two sessions a day; fuller weekly summary; equipment only when relevant; truthful handling of sports without a planner; one screen "
                  "at standard text size.", "IN FORCE"),
                 ("21 Nov 2026, 22:22", "Five decisions: no both-sports requirement; activity variant is the session type; any two activities a day including the same "
                  "sport, stored separately; starting durations 60 / 30 minutes accepted; existing icons reused. Integration rule: the calendar is declared "
                  "preferences, not a Coach plan. Screen 5 stays design direction approved — final visual approval pending.", "IN FORCE"),
                 ("22 Nov 2026, 00:10", "Record only (no decision): implementation sent for review (check 37, commit 83ed8066) with minutes on the calendar tiles and "
                  "the equipment choice stepping aside during an edit.", "NOTE"),
                 ("22 Nov 2026, 01:03", "Not approved as sent. Refinement: icon-only calendar tiles; Rest easy to find in the editor; unconfirmed edits distinguished; "
                  "strict one-screen fit including the expanded two-session editor with equipment visible. Screens 1–4 untouched; Screen 6 waits.", "IN FORCE"),
                 ("22 Nov 2026, 13:34", "APPROVED: the calendar, day editor and weekly summary layout of run39_s5.png, commit 8dbbd54a. Equipment section to be revised "
                  "before complete visual approval: Gym | Home | Bodyweight | Custom, per-environment editable checklists in a bottom sheet, extensible multisport "
                  "catalogue, truthful planner integration.", "IN FORCE"),
                 ("22 Nov 2026, 14:36", "APPROVED: the Equipment presentation of run41_s5_equipment.png, commit e5f4819a — four environments, compact row and Edit "
                  "action, separate checklist sheet, individual items, independent selections per environment, effect on eligible exercises where the planner "
                  "supports it, no checklist permanently expanded on the page. With six final conditions (see Mandatory functionality).", "IN FORCE"),
                 ('28 Nov 2026, 20:12', "Review Package 2 (Onboarding closure) presented for the owner's decision: every recovered version, the approved reference, the current simulator screens of focused check 89 (run 46163083106, commit 178967e7, three checks passed), recommendations. No design or code changed.", "PRESENTED — awaiting the owner's decision"),
                 ('28 Nov 2026, 23:00', "'Stop Repeating Approved UI/UX Work': an approved design stays approved when unbuilt, built differently, unverified or without a separate lock entry; only differences needing a decision are presented. Onboarding is not reviewed again: one board of outstanding differences replaces the six-board package.", 'IN FORCE')],
    ),
    dict(
        number=6, id="ONB-06", name="Connect Your Devices",
        location="Onboarding · page 5 of 7, after Build Your Week. Not shown to an athlete who finishes without a plan.",
        approved_on="22 Nov 2026, 15:55 (direction); 16:34 (layout, with refinements); approved and locked 17:19",
        status="APPROVED AND LOCKED (22 Nov 2026, 17:19; fast-onb-5-connect-your-devices.png, commit a66577ee) — visually approved; functionally verified in the iPhone 15 Pro Lab simulator. Do not change without the owner's approval",
        reference="Canonical design: the implementation screenshot the owner approved on 22 Nov 2026 at 17:19 (fast-onb-5-connect-your-devices.png, iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit a66577ee). Origin: onboarding v3.3 design sheet Y1, page 5 (the LEFT column of the Screen 6 comparison board) — the compact connection-row design — WITH MODIFICATIONS. "
                  "The sheet is an illustrative drawing; its title, its rows and its FTP block are changed by the decision.",
        wording=[("Page title", "Connect your devices (\"and calibrate\" removed — calibration is no longer part of this page)"),
                 ("Integrations, in order", "Apple Health · Apple Watch · WHOOP · Garmin · Bluetooth devices"),
                 ("Statuses", "Connected · Not connected · Coming soon (integration not available). Connect or Manage only where functional."),
                 ("Subtitles (22 Nov 16:34)", "Apple Health — Connect your health and activity data · Apple Watch — Connect your Apple Watch · WHOOP — Connect your WHOOP · Garmin — Connect your Garmin · Bluetooth devices — Connect your sensors and devices"),
                 ("Line above Continue (22 Nov 16:34)", "Connect now or set up your devices later in Profile."),
                 ("Plan changes", "REMOVED from onboarding on 22 Nov 16:34 (was: Always ask me · Auto-apply reductions). The setting stays in Profile › App preferences › Coach.")],
        design=["Compact connection rows as on the reference: clear names and icons, status labels, Connect or Manage where functional, minimal row separators, "
                "fixed Continue, Obsidian design language.",
                "The whole page visible on the iPhone 15 Pro at standard text size without scrolling: all five rows, the Plan changes preference and Continue. "
                "Compact spacing, not unreadably small text. Larger accessibility sizes may scroll.",
                "No large device cards (Build 6).",
                "Cyclift BikeComputer removed from THIS page only; its functionality and settings are preserved elsewhere.",
                "No separate cycling-sensors row: supported cycling and heart-rate sensors belong under Bluetooth devices.",
                "FTP selector and wattage entry removed from onboarding."],
        mandatory=["REFINEMENT 22 Nov 16:34 — all five connections kept, in order, with the owner's subtitles; icons, compact rows, statuses and visual design kept; "
                   "integrations are not removed for being under development.",
                   "REFINEMENT 22 Nov 16:34 — the entire Plan changes section is removed from onboarding (both options and the paragraph about approval and "
                   "reductions). Stored preferences are not deleted and the Coach safety rules are not weakened. New athletes keep the safe default of explicit "
                   "approval before changes. The preference stays accessible and editable in Profile.",
                   "REFINEMENT 22 Nov 16:34 — above Continue only: 'Connect now or set up your devices later in Profile.' The freed space is not filled. Continue "
                   "stays enabled with no connection.",
                   "iPHONE-FIRST (22 Nov 16:34) — Cyclift works as a complete iPhone-first app while the Cyclift Watch and BikeComputer are in development. The "
                   "architecture for Apple Health, Apple Watch, WHOOP, Garmin and Bluetooth sensors is preserved. No device or service is said to supply data its "
                   "integration cannot retrieve. No fake connections; no simulated data outside the isolated Lab.",
                   "All connections optional; onboarding completes with no device connected.",
                   "Truthful statuses only. No decorative Connect button that cannot start a real connection.",
                   "Permissions are requested only when the athlete explicitly chooses to connect that service.",
                   "Bluetooth: access to device pairing where supported, without suggesting every Bluetooth device is compatible.",
                   "Cyclift Lab stays fully isolated from real HealthKit, Bluetooth and external accounts: the five rows in unavailable / demo states; no scanning, "
                   "pairing, sign-in or permission prompt.",
                   "Redesigned main app: the actual existing connection services where implemented. WHOOP and Garmin are not claimed to work unless an integration "
                   "is implemented and verified.",
                   "FTP is preserved in the authoritative athlete settings and the Performance Settings workflow; stored FTP is not deleted; the cycling planner can "
                   "still use it; when FTP is unknown the planner invents no measured FTP.",
                   "(15:55, SUPERSEDED IN PART at 16:34) Plan changes was to be retained on this page; it is now removed from onboarding. Still in force: explicit "
                   "approval is the default for NEW athletes; increases always need explicit approval; production Coach behaviour and stored preferences are not "
                   "changed without a migration and verification plan."],
        rejected=["Build 6's large device cards.",
                  "The title 'Connect and calibrate'.",
                  "The Cyclift BikeComputer row and the separate bike-sensors row on this page.",
                  "Asking for FTP in onboarding.",
                  "Buttons that look like actions but connect nothing; claiming WHOOP or Garmin connectivity."],
        commits="First implementation a02fc5e5; refinement a66577ee (branch ios/lab). Not in any TestFlight build.",
        stages=[("Approved design", "YES", "Owner, 22 Nov 2026 17:19: approved and locked exactly as shown, commit a66577ee."),
                ("Implemented in code", "YES", "Commit a02fc5e5. One additive stored marker for the Plan changes starting point; the app-wide default is unchanged."),
                ("Compiled", "YES", "Lab app built in focused check 43 (run 45020206508)."),
                ("Simulator-verified", "YES — Cyclift Lab, visual and functional (final state: check 45, below). Main app: previous commit only", "First implementation — focused check 43, run 45020206508, commit a02fc5e5: "
                 "the Connect your devices check PASSED — new title; the five integrations in order; Apple Health, Apple Watch and Bluetooth devices read 'Not "
                 "available in Lab', WHOOP and Garmin 'Coming soon'; no Connect, Manage or Pair button in Lab; no BikeComputer row, bike-sensors row, FTP or "
                 "'calibrate'; 'Always ask me' selected for a new athlete; all rows, the preference and Continue on one screen below the title; Continue works with "
                 "nothing connected; the preference is kept after Continue and Back and after reopening, and is not reset. In the same run the seven-page journey "
                 "FAILED on page 1 (the typed name 'Sam' arrived as 'Sa' — About You, before this screen); re-run requested. Logic: 607 tests, 0 failures, "
                 "including a stored FTP left untouched and a new athlete's FTP staying Unknown. Main app (real services): run 45022440091 requested, not yet reported."),
                ("Simulator-verified — refinement of 22 Nov 16:34", "YES — visual and functional, Cyclift Lab (Obsidian, iPhone 15 Pro)", "Focused check 45, "
                 "run 45023216295, commit a66577ee, 2 of 2 passed. Connect your devices: the five rows in order with the owner's subtitles and the same statuses; no "
                 "Plan changes section and no wording about approval or reductions; the line 'Connect now or set up your devices later in Profile.'; one screen; "
                 "Continue enabled with nothing connected; no system permission prompt; Back returns to the page. Seven-page journey: reaches an approved plan, and "
                 "the Blueprint shows 'Always ask me' for a new athlete who was never asked."),
                ("Simulator-verified — redesigned main app", "YES for the previous commit a02fc5e5 (same rows, earlier subtitles; Plan changes still on the page)", "iOS "
                 "run 308 (GitHub run 45022440091), 7 of 7 passed: in the main app the five rows exist; Apple Health, Apple Watch and Bluetooth devices show the "
                 "app's real service state, with Manage for Apple Watch, Pair for Bluetooth and an Apple Health action where Health exists; WHOOP and Garmin read "
                 "'Coming soon' with no button; FTP is not asked; Continue works with nothing connected; the new athlete reaches an approved plan; the main app "
                 "without the redesign setting keeps the existing interface. Not re-run on a66577ee."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification="APPROVED by the owner on 22 Nov 2026, 17:19, exactly as shown (commit a66577ee). Obsidian, iPhone 15 Pro simulator, Cyclift Lab only.",
        functional_verification="Lab simulator: passed at a02fc5e5 (see stages). Main app, larger text, other themes, VoiceOver and a physical iPhone: not verified.",
        remaining=["PENDING — redesigned main app on the exact latest commit (a66577ee): last verified on a02fc5e5 (iOS run 308), before the subtitles changed and Plan "
                   "changes was removed.",
                   "PENDING — real-device permissions: whether the main app shows any permission prompt on this page without Connect being pressed; the Apple Health "
                   "request, Apple Watch and Bluetooth pairing on a physical iPhone.",
                   "PENDING — accessibility: larger text sizes, VoiceOver.",
                   "PENDING — the other five themes.",
                   "Not checked on screen in this round: the Profile › Coach switch (unchanged). A full Lab regression has not been run on this commit.",
                   "FOLLOW-UP (INT-09): the Blueprint's obsolete FTP and Plan changes links back to this screen, to be corrected in the Blueprint review."],
        images=[("S06_connect_refined_sim_a66577ee.png",
                 "APPROVED DESIGN — as implemented. iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit a66577ee (check 45): the owner's subtitles, no "
                 "Plan changes, the one line above Continue."),
                ("S06_connect_impl_sim_a02fc5e5.png",
                 "LAYOUT APPROVED 22 Nov 2026 16:34; its subtitles, Plan changes section and bottom paragraph are then changed. iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit a02fc5e5 (check 43)."),
                ("S06_connect_comparison_board_0281b566.png",
                 "COMPARISON BOARD — NOT AN APPROVED SCREENSHOT. Left: design sheet Y1, page 5 (the chosen visual reference, before the modifications). Middle: Build 6 "
                 "(commit 9b9d3a68). Right: the implementation BEFORE the decision (commit 0281b566) — with the old title, BikeComputer and bike-sensor rows and FTP, "
                 "all now removed.")],
        history=[("22 Nov 2026, 15:55", "Sheet Y1 page 5 chosen as the visual reference with modifications: title 'Connect your devices'; five integrations in a fixed "
                  "order; BikeComputer and the bike-sensors row removed from this page; FTP removed from onboarding and preserved elsewhere; truthful statuses and "
                  "functional actions only; Lab isolation; 'Always ask me' as a new athlete's default; one screen at standard text size.", "IN FORCE — Plan changes on this page superseded 16:34"),
                 ("22 Nov 2026, 16:34", "Overall layout of fast-onb-5-connect-your-devices.png (a02fc5e5) APPROVED, with changes: the owner's five subtitles; the Plan "
                  "changes section removed from onboarding (it belongs to Profile › App preferences › Coach); only one short line above Continue; iPhone-first device "
                  "strategy recorded.", "IN FORCE"),
                 ("22 Nov 2026, 17:19", "Approved and locked exactly as shown in fast-onb-5-connect-your-devices.png, commit a66577ee. Main-app verification on the "
                  "latest commit, real-device permissions, accessibility and other themes recorded as pending.", "IN FORCE")],
    ),
    dict(
        number=7, id="ONB-07", name="Athlete Evolution",
        location="Onboarding · page 6 of 7, after Connect Your Devices. Not shown to an athlete who finishes without a plan.",
        approved_on="22 Nov 2026, 17:33 (design direction); 18:47 (layout and interaction); approved and locked 19:47 (run48_s7.png, commit 2402aefa). Not approval of stage-assessment activation.",
        status="APPROVED AND LOCKED (22 Nov 2026, 19:47; run48_s7.png, commit 2402aefa) — visually approved and simulator-verified. Automatic stage classification: NOT ACTIVATED. Main-app, accessibility, other-theme and physical-device verification: PENDING. Do not change without the owner's approval",
        reference="Canonical design: the implementation screenshot the owner approved on 22 Nov 2026 at 19:47 (run48_s7.png, iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit 2402aefa). Origin: design sheet v3.3 Y5, the LEFT design (page 6, Athlete Evolution), chosen by the owner on 22 Nov 2026 at 17:33 with substantial interactive "
                  "improvements described in his written direction. The sheet is an illustrative drawing.",
        wording=[("Page title", "Athlete Evolution"),
                 ("Stage names — PROVISIONAL working labels", "G0 Origin · G1 Foundation · G2 Development · G3 Performance · G4 Refinement · G5 Mastery"),
                 ("Athlete's status until an assessment method is approved", "Starting stage not yet assessed"),
                 ("Label for an estimated stage (not in use yet)", "Estimated · based on your answers"),
                 ("Label for a previewed stage (owner, 22 Nov 18:47)", "Previewing G3 (the stage's code). Replaces the proposed 'Exploring · not your stage'."),
                 ("Button", "See my blueprint"),
                 ("Stage descriptions", "PROPOSED one-line descriptions, written for review; not approved and not assessment criteria.")],
        design=["Preserve the LEFT layout: black-hole / orbital hero · title · six-stage rail G0–G5 · Declared experience · Measured evidence · the athlete's stage "
                "summary · 'See my blueprint'.",
                "The complete screen fits the iPhone 15 Pro without scrolling at standard text size.",
                "G0–G5 are individually selectable. Tapping a stage changes the black-hole visual to that stage's design, shows its name and a short description, and "
                "highlights it on the rail.",
                "Each stage has a visually distinct orbital appearance, more developed and refined through the progression; one coherent design family.",
                "Three statuses that must never be confused: Estimated (from answers), Verified (approved criteria and recorded evidence), Exploring (being viewed).",
                "Multisport: the athlete's actual sports and experience from the Athletic Roster; not hardcoded to cycling and strength."],
        mandatory=["REFINEMENT 22 Nov 18:47 — the six orbital designs are kept as the visual direction; the hero is moderately enlarged and the difference between "
                   "consecutive stages made easier to recognize; the default unassessed state has a neutral orbital appearance distinct from G0; a previewed "
                   "stage carries a concise label such as 'Previewing G3'; the complete iPhone 15 Pro screen still fits without scrolling at standard text size.",
                   "ASSESSMENT (22 Nov 18:47) — the owner's eleven decisions form the PROPOSED policy specification "
                   "(product/evolution/STARTING_STAGE_POLICY_SPECIFICATION.md). Automatic stage calculation is NOT enabled. No scientifically validated thresholds "
                   "are to be invented. The stage-assessment discussion is not reopened in the screen review.",
                   "Stage selection never modifies the athlete's actual status. A user tapping G5 must not become G5. Exploration is presentation-only.",
                   "Until the assessment method is approved, the athlete's actual status is 'Starting stage not yet assessed', with all six stages explorable.",
                   "Do not invent the G0–G5 assessment thresholds. A transparent, sport-aware classification method, with explicit assumptions and examples, is "
                   "submitted separately for approval before any automatic stage assignment is enabled.",
                   "G3 must not be assigned solely because an athlete chooses Intermediate.",
                   "No invented measurements for sports without recording integrations.",
                   "Reuse existing approved black-hole artwork and stage assets; where distinct stage assets do not exist, a PROPOSED visual set is created for "
                   "approval and is not described as already approved.",
                   "Production stage logic, training prescriptions and athlete records are not changed. Existing onboarding answers, recorded evidence and current "
                   "stage data are preserved.",
                   "Screens 1–6 are not changed."],
        rejected=["Simply showing G0 or 'None' rather than (eventually) an estimated starting stage.",
                  "Assigning a stage from a tap, or from a declared level alone.",
                  "A page hardcoded to cycling and strength; six unrelated stage illustrations."],
        commits="Implementation of the direction: c9e194c9, build fix 22756626; refinement of 18:47: 2402aefa (branch ios/lab). Not in any TestFlight build.",
        stages=[("Approved design", "YES", "Owner, 22 Nov 2026 19:47: approved and locked exactly as shown in run48_s7.png, commit 2402aefa. Layout and interaction 18:47; direction 17:33."),
                ("Implemented in code", "YES", "Final state 2402aefa. First implementation c9e194c9: explorable rail (a view state that is not stored), provisional names and proposed "
                 "descriptions, a proposed set of stage images (six stages × six themes, drawn by the same routine as the approved Welcome artwork), roster-based "
                 "declared and evidence lines, status 'Starting stage not yet assessed'. No assessment is calculated."),
                ("Compiled", "YES", "Lab app built in focused check 47 (run 45029975902) at commit 22756626. Check 46 (run 45028993447, c9e194c9) FAILED TO BUILD: one "
                 "line on the new page was written in a form the compiler rejects; corrected in 22756626. Main-app build not run."),
                ("Simulator-verified", "YES — visual and functional, Cyclift Lab (Obsidian, iPhone 15 Pro); final state: check 48", "Focused check 47, run 45029975902, code commit 22756626, 2 of 2 "
                 "passed. Athlete Evolution, for a cycling, strength and running athlete: title, headline, description, the six stages, Declared, Measured, Your stage "
                 "and 'See my blueprint' on one screen, in the default state and with each stage selected; default status 'Starting stage not yet assessed' with no "
                 "'Estimated' or 'Verified' label and no stage highlighted; the three declared lines from the roster; nothing recorded, and running said not to be "
                 "recorded yet; each of G0–G5 shows its own name and its own description, is the only stage highlighted, and is labelled 'Exploring · not your "
                 "stage', with the status unchanged; tapping the highlighted stage clears it; G5 explored is not kept after Back, is not shown on the Blueprint "
                 "after Continue, and nothing is highlighted or assigned after closing and reopening the app. Seven-page journey: reaches an approved plan. The "
                 "change of the black-hole image itself is confirmed by the screenshots, not by an automated assertion."),
                ("Simulator-verified — refinement of 22 Nov 18:47", "YES — visual and functional, Cyclift Lab (Obsidian, iPhone 15 Pro)", "Focused check 48, "
                 "run 45034834520, code commit 2402aefa, 1 of 1 passed: with the larger hero, the page still fits one screen in the default state and with each "
                 "of G0–G5 previewed; the label reads 'Previewing G0' … 'Previewing G5'; status 'Starting stage not yet assessed' throughout; previewing G5 is "
                 "not kept after Back, not shown on the Blueprint after Continue, and nothing is highlighted or assigned after closing and reopening. The "
                 "neutral default form and the stage images are confirmed by the screenshots. The seven-page journey was not re-run on this commit (last passed "
                 "on 22756626). The small line under the status was removed to make room for the larger hero."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification="APPROVED by the owner on 22 Nov 2026, 19:47, exactly as shown in run48_s7.png (commit 2402aefa): the LEFT Y5-inspired layout; the neutral unassessed illustration; six distinct G0–G5 designs; interactive stage exploration; stage names and descriptions as PROVISIONAL labels; 'Previewing G0' to 'Previewing G5'; separate declared, measured and athlete-stage sections; 'See my blueprint'; one screen on the iPhone 15 Pro. Obsidian, simulator, Cyclift Lab only. Earlier: PRESENTED (run47_s7.png: default, G0, G3, G5) — awaiting the owner's decision. The stage visual set and descriptions are proposals.",
        functional_verification="Logic: 33 focused tests pass at c9e194c9 (status is not assessed; six stages with the working names; declared and evidence lines follow the roster). Simulator: check 47, as listed.",
        remaining=["NOT ACTIVATED — automatic stage classification. Estimated and verified stage calculations stay off until the remaining policy decisions are "
                   "explicitly approved. Exploring a stage never changes or saves the athlete's actual stage.",
                   "PENDING — redesigned main app; accessibility (larger text, VoiceOver); the other five themes on the simulator; a physical iPhone.",
                   "Stage names and descriptions are approved as PROVISIONAL labels only.",
                   "PENDING — assessment-policy activation: product/evolution/STARTING_STAGE_POLICY_SPECIFICATION.md (owner's decisions, plus proposed missing "
                   "questions, operational definitions and worked examples awaiting approval). Verification thresholds and any lowering policy are separately gated.",
                   "Experience is asked only for cycling and strength today; other sports read 'experience not asked yet'. Asking it would change an approved screen.",
                   "Not verified: redesigned main app, larger text, other themes, VoiceOver, physical iPhone.",
                   "For the owner's view: the default state shows the same image as G0; the hero is drawn at a modest size to keep everything on one screen."],
        images=[("S07_evolution_refined_sim_2402aefa.png",
                 "APPROVED DESIGN — as implemented (run48_s7.png). iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit 2402aefa (check 48). Left to "
                 "right: default (neutral, not assessed); G0, G3 and G5 previewed."),
                ("S07_stage_visual_set_v2_obsidian.png",
                 "APPROVED STAGE VISUAL SET. Neutral (not assessed), then G0 to G5, Obsidian."),
                ("S07_evolution_impl_sim_22756626.png",
                 "SUPERSEDED BY THE REFINEMENT (layout and interaction approved from this version, 18:47). IMPLEMENTATION — NOT YET APPROVED. iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit 22756626 (check 47). Left to right: default state; G0 "
                 "selected; G3 selected; G5 selected. The yellow badge and Theme / Scenario / Restore controls are Cyclift Lab controls."),
                ("S07_stage_visual_set_proposed_obsidian.png",
                 "FIRST STAGE VISUAL SET — kept as the visual direction (18:47), then refined. G0 to G5, Obsidian, drawn by the routine of the approved black-hole artwork with more rings, streaks "
                 "and reach at each stage."),
                ("S07_evolution_comparison_board_a66577ee.png",
                 "COMPARISON BOARD — NOT AN APPROVED SCREENSHOT. Left: design sheet Y5 (the chosen direction). Middle: Build 6. Right: the implementation BEFORE the "
                 "decision (commit a66577ee).")],
        history=[("22 Nov 2026, 19:47", "Approved and locked exactly as shown in run48_s7.png, commit 2402aefa. Assessment policy remains separate and inactive. "
                  "Main-app, accessibility, other-theme and physical-device verification recorded as pending.", "IN FORCE"),
                 ("22 Nov 2026, 18:47", "Layout and interactive G0–G5 progression APPROVED. Refinement: larger hero, clearer differences between consecutive stages, a "
                  "neutral unassessed form distinct from G0, the label 'Previewing G3', one screen preserved. Eleven assessment decisions given as the proposed "
                  "policy specification; calculation stays off. After the updated visual is approved, the review proceeds to the next onboarding screen.", "IN FORCE"),
                 ("22 Nov 2026, 17:33", "LEFT v3.3 Y5 design chosen as the direction, with selectable stages G0–G5, distinct stage visuals in one family, three "
                  "separate statuses (estimated, verified, exploring), multisport declared experience, 'Starting stage not yet assessed' until a method is approved, "
                  "and a separately submitted assessment proposal. Not final approval.", "IN FORCE — direction only")],
    ),
    dict(
        number=8, id="ONB-08", name="Athletic Blueprint",
        location="Onboarding · page 7 of 7, the last page: reached from Athlete Evolution, or directly from Build Your Week by an athlete who finishes without a plan.",
        approved_on="22 Nov 2026, 22:51 (combined design direction); approved and locked 23 Nov 2026, 00:12 with the close of the onboarding design phase (canonical screenshot run50_s8.png, commit d2ebe9f8).",
        status="APPROVED AND LOCKED (23 Nov 2026, 00:12) — the combined layout and workflow. Corrected implementation simulator-verified in Cyclift Lab (check 50, 4 of 4). Do not change without the owner's approval",
        reference="Canonical screenshot: run50_s8.png (iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit d2ebe9f8, check 50). Origin: a combination chosen by the owner on 22 Nov 2026 at 22:51: design sheet v3.3 Y5, drawing B1 (the LEFT reference) as the visual foundation and drawing "
                  "B3 for the confirmation state, with the useful functionality of the current implementation (editing, navigation, approval). The sheets are "
                  "illustrative drawings; obsolete data and controls on them are not reproduced.",
        wording=[("Section A", "YOUR TRAINING WEEK — the athlete's chosen schedule. Never labelled 'Coach's proposal'."),
                 ("Section B", "COACH'S TRAINING PROPOSAL — the existing planner's actual guidance, below the schedule."),
                 ("Button — generated plan", "Approve my blueprint"),
                 ("Button — no plan available", "Create my profile"),
                 ("Button — after saving", "Open Home"),
                 ("Other strings", "Not approved one by one; to be judged on the implementation screenshots.")],
        design=["KEY CORRECTION — the weekly schedule is chosen by the athlete; the Coach's proposal is the training guidance applied within that schedule.",
                "Visual foundation Y5 / B1: compact, premium one-screen composition; name and identity at the top; sport icons with primary and additional activities; "
                "main goal clearly identified; seven-day weekly strip; concise training explanation; the athlete's declared details; final approval button.",
                "YOUR TRAINING WEEK: the exact schedule confirmed on Screen 5 — all selected activities including running, swimming and other sports; activity icons "
                "and Rest days; two icons when a day has two sessions; no minutes inside the weekday tiles; weekly training time and session count shown separately; "
                "tapping the section opens Screen 5.",
                "COACH'S TRAINING PROPOSAL: the planner's actual recommendations where available — emphasis, session types, intensity or recovery guidance, what is "
                "adjusted for goal and experience. For activities without planning support, the chosen schedule is preserved with a concise, truthful status, not "
                "replaced by Rest.",
                "Declared details, concise: selected sports; main and additional goals; sport-specific experience where known; equipment environment and items where "
                "relevant; training priority where applicable; measured evidence only if genuinely available.",
                "The complete Blueprint fits the iPhone 15 Pro at standard text size without scrolling; larger accessibility sizes may scroll. A multisport athlete "
                "with many activities gets a concise summary with a clear way to inspect everything.",
                "Post-approval: the Y5 / B3 direction — clearly confirms the blueprint was approved and saved, offers Open Home."],
        mandatory=["No hardcoded cycling or strength explanations for every athlete. No claim of sport-specific workouts the current planning engine cannot produce.",
                   "The Coach's proposal never silently overrides the athlete's chosen days, activities or durations.",
                   "FTP and Plan changes cells are removed from this screen (FTP: Performance Settings; Coach approval preferences: Profile › App preferences › Coach). "
                   "No link opens the wrong page.",
                   "No Evolution stage is assigned: the assessment policy is not activated.",
                   "Before approval: nothing is committed as a generated plan; the athlete can return to any earlier screen; the preview reflects the latest confirmed "
                   "answers; the chosen schedule survives returning to earlier pages.",
                   "On approval: the athlete profile and declared training week are saved; only the plan the existing planner can safely generate is applied; "
                   "activities without planning support are preserved as selected training preferences; nothing is fabricated and no sport is substituted.",
                   "An athlete with no generated plan uses the existing profile-only completion path with truthful wording.",
                   "Success is shown only after storage confirms the result — never when saving failed or is uncertain. For profile-only completion the confirmation "
                   "says the profile and schedule were saved without claiming a training plan.",
                   "Existing editing, navigation and approval functionality is preserved. Screens 1–7 are not altered. Home and other app screens wait for this "
                   "screen's visual approval."],
        rejected=["Labelling the athlete's selected week 'Coach's proposal'.",
                  "FTP and Plan changes on this screen; links that open the wrong page.",
                  "Replacing days of sports without planning support with Rest.",
                  "Reproducing obsolete data or controls because they appear on the reference sheet."],
        commits="Implementation of the direction: 91574cf5; three visual corrections d2ebe9f8 (branch ios/lab). Not in any TestFlight build.",
        stages=[("Approved design", "YES", "Owner, 23 Nov 2026 00:12: the combined layout and workflow locked with the close of the onboarding design phase. Direction 22 Nov 22:51."),
                ("Implemented in code", "YES", "Commit 91574cf5, corrections d2ebe9f8: one layout for every athlete; 'Your training week' from the confirmed "
                 "schedule (icon-only tiles, whole-week totals); 'Coach's training proposal' with the planner's guidance for what it plans and one truthful line for "
                 "sessions it does not; FTP, Plan changes and the 'interest' wording removed; measured evidence only when something is recorded; approval as one "
                 "durable write with a read-back check; confirmation state with Open Home; failed and unconfirmed saves shown as such."),
                ("Compiled", "YES", "Lab app built in focused checks 49 and 50. Main-app build not run."),
                ("Simulator-verified", "YES — visual and functional, Cyclift Lab (Obsidian, iPhone 15 Pro)", "Focused check 50, run 45062192865, code commit d2ebe9f8, 4 of 4 "
                 "passed. CYCLING/STRENGTH: 'Your training week' shows the four chosen sessions and '3 h · 4 sessions'; the week is not labelled the Coach's proposal; "
                 "guidance names the main goal and '2 lifts … 30 min each', then the first session; goals and equipment declared; no FTP, Plan changes, 'interest' "
                 "wording or stage; everything on one screen; the week edited from the Blueprint (a Saturday ride added) and the Blueprint follows ('4 h · 5 "
                 "sessions'); approval shows 'Approved and saved', 'Plan version 1 · approved' and Open Home, cannot be edited, and Open Home reaches Home and Plan "
                 "with the chosen days. MULTISPORT (cycling, gym, running): all three sports in the line-up; Tuesday shows both its ride and its run; Thursday's run "
                 "is kept, not Rest; '3 h 30 min · 5 sessions'; guidance only for the ride and the one lift; 'Running: kept in your week as you chose it…'; one "
                 "screen; a save made to fail shows 'Not saved', no Open Home, and after reopening the athlete is still in onboarding with the whole week intact; a "
                 "real approval then confirms, Home opens, the approval survives reopening, and Plan has no session on the running day and only the ride on Tuesday. "
                 "RUNNER ONLY: sport, goals and the chosen week ('1 h 45 min · 3 sessions') shown; 'No training plan is created'; no guidance, no equipment; one "
                 "screen; 'Create my profile' shows 'Saved. Your profile and training week are saved. No training plan was created.' with no approved mark; Home, "
                 "Plan and Train show no plan. RUNNING + CYCLING: no plan without a cycling goal; with one, the running day stays as chosen, the main goal stays "
                 "Pace with 'Coach plan follows Endurance', and no strength guidance appears. Check 49 (run 45058524408, 91574cf5): the first two PASSED; the runner "
                 "and running + cycling checks FAILED on one assertion each that looked for the letters 'lift', which the Lab badge 'CYCLIFT LAB' contains — an "
                 "error in the check, corrected to look for the strength-guidance wording. Logic: 616 tests, 0 failures at 91574cf5."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification="LOCKED by the owner on 23 Nov 2026 (00:12), who directed that the corrected implementation be marked visually verified once check 50's final result was obtained; check 50 passed 4 of 4 (run 45062192865, d2ebe9f8). The canonical screenshot run50_s8.png differs from the first preview (run49_s8.png) only by the three corrections reported with it: the running icon reads 'Running', the approved mark sits on its own line, and '· Saved' is removed from the week title. Obsidian, simulator, Cyclift Lab only.",
        functional_verification="Logic: 38 focused tests pass at 91574cf5 (whole-week totals; truthful status for unplanned sessions; guidance only for what is planned in the chosen week; outcome wording; the whole declared week is stored). Simulator: check 50, as listed.",
        remaining=["The 'Save not confirmed' state (Check again) has not been exercised on the simulator.",
                   "PENDING — owner's final visual approval.",
                   "Not verified: redesigned main app (its check was updated for Open Home but not run; one line of the shared app shell changed), larger "
                   "text, other themes, VoiceOver, physical iPhone, full Lab regression.",
                   "For the owner's view: the main goal shown is the athlete's own (a runner who also cycles keeps 'Pace', with 'Coach plan follows Endurance'); "
                   "experience and training priority are in the header rather than in cells; a long sport line-up scrolls sideways; a repeated short sport name "
                   "is replaced by the sport's name ('Running').",
                   "No route yet for an athlete without a plan to set one up later (recorded earlier)."],
        images=[("S08_blueprint_impl_sim_d2ebe9f8.png",
                 "APPROVED DESIGN — as implemented (run50_s8.png). iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit d2ebe9f8 (check 50). Left to right: cycling/strength "
                 "before approval; multisport with all chosen activities; runner-only without a generated plan; after approval."),
                ("S08_blueprint_comparison_board_22756626.png",
                 "COMPARISON BOARD — NOT AN APPROVED SCREENSHOT. Left: design sheet Y5, drawings B1 and B3 (the visual foundation). Middle: Build 6. Right: the "
                 "implementation BEFORE the decision (commit 22756626; runner at 48466cec) — with the week labelled 'Coach's proposal', FTP and Plan changes, all now changed.")],
        history=[("23 Nov 2026, 00:12", "Combined layout and workflow LOCKED with the close of the onboarding UI/UX design phase. The corrected implementation to be "
                  "marked visually verified on the final result of check 50 (obtained: 4 of 4 passed).", "IN FORCE"),
                 ("22 Nov 2026, 22:51", "Combined design decision: Y5 / B1 as the visual foundation with the current implementation's working functionality; the "
                  "athlete's week ('Your training week') separated from the 'Coach's training proposal'; FTP and Plan changes removed; one screen; Y5 / B3 "
                  "confirmation only after a confirmed save; profile-only path kept with truthful wording.", "IN FORCE — direction only")],
    ),
    dict(
        number=9, id="APP-01", name="Main App — Home",
        location="Main app · the Home tab of the dock (first screen after onboarding). The avatar opens Profile; the Coach card opens the Coach page.",
        approved_on="23 Nov 2026, 09:40 — FINAL DESIGN DECISION: the original (BEFORE) Home, with one approved interaction change.",
        status="ORIGINAL (BEFORE) DESIGN SELECTED AS THE FINAL VISUAL BASELINE (23 Nov 2026, 09:40), with one approved interaction change: the entire Coach card opens Coach and the separate 'Coach page' link is removed. Implementation SIMULATOR-VERIFIED in Cyclift Lab (check 55, 2 of 2). No further visual refinement without the owner's approval.",
        reference="Canonical design: Home_BEFORE_FULL.png — the complete Home as captured in check 54 (commit ef0dd8bc, iPhone 15 Pro simulator, Obsidian, Cyclift "
                  "Lab, demonstration athlete), i.e. Home v2.3 as it was before the refinement, chosen by the owner on 23 Nov 2026 at 09:40 after reviewing the "
                  "before / after screenshots. One change to it: the Coach card (see below).",
        wording=[("Content", "As shown in Home_BEFORE_FULL.png. No new buttons, cards or information."),
                 ("Removed", "The separate 'Coach page ›' link below the Coach card.")],
        design=["The original appearance exactly as in Home_BEFORE_FULL.png: header typography and spacing; ring dimensions and styling; weekly calendar layout; "
                "Endurance and Strength card styling; Sleep row; Trends section and chart presentation; Key metrics; section spacing and overall hierarchy.",
                "The approved dock and Train ball unchanged.",
                "COACH CARD — the only approved modification: the separate link is removed; the ENTIRE card is tappable (background, text and chevron) and opens "
                "the existing Coach screen; the same recommendation, decision status and source information; the original card appearance, with the "
                "recommendation readable without inappropriate truncation; appropriate accessibility labelling and a complete tappable area."],
        mandatory=["Home content, calculations, data, chart interactions, navigation elsewhere, Coach rules, persistence and the approved dock are not altered. "
                   "Onboarding and every other screen are untouched.",
                   "No further visual refinements without the owner's approval.",
                   "Standing decisions of 12 Nov 2026 still apply (three indicators, no recovery score, text-only Coach preview, key metrics as rows)."],
        rejected=["The refinement of 23 Nov 2026 (08:57) as implemented — Option A typography and the six hierarchy directions — after the owner compared it with the "
                  "original: REVERTED in full. Its screenshots are kept as superseded design history.",
                  "Option B (Premium Minimal) typography; the 11-pt dock-label experiment.",
                  "A recovery percentage on Home while no validated score exists (standing since 12 Nov 2026)."],
        commits="Final baseline with the Coach card change: a181a59f (branch ios/lab) — the Home files are as at 1d6d2a07 plus that one change; the review switch is deleted. Superseded: typography review 8805acb5, refinement 2e4fe538. Not in any TestFlight build.",
        stages=[("Approved design", "YES", "Owner, 23 Nov 2026 09:40: the original (BEFORE) design as the final visual baseline, with the Coach card change."),
                ("Implemented in code", "YES", "Commit a181a59f: refinement reverted in full; the Coach card opens the Coach page for every kind "
                 "of item; no separate link; the finding is no longer cut to two lines."),
                ("Compiled", "YES", "Lab app built in focused check 55 (run 45119432121). Main-app build not run."),
                ("Simulator-verified", "YES — visual baseline and functional, Cyclift Lab (Obsidian, iPhone 15 Pro)", "Focused check 55, run 45119432121, commit 7fb2bc51 "
                 "(code a181a59f), 2 of 2 passed. Every Home section and control present; no 'Coach page' link or text; the Coach card is announced as Coach with "
                 "'Needs your decision' and its full finding, 353 × 104 pt; tapping it on its text, on its background and on its chevron each opens the Coach page, "
                 "closing returns to Home each time and the card says the same afterwards; the second Trends view can be chosen and touching the graph inspects a "
                 "day; the first day, Consistency, Recovery, Endurance, Strength, Sleep and a Key metrics row each present their page at the first tap and return; "
                 "the avatar opens Profile. Picture comparison with Home_BEFORE_FULL.png (check 54, same athlete and date): from the header to the Sleep row the two "
                 "are pixel-identical; below the Coach card the pages match except small differences in 35 pixel rows whose cause was not identified (the joined "
                 "captures carry scroll-indicator marks)."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification="Baseline chosen by the owner from Home_BEFORE_FULL.png (check 54). The restored implementation matches it (check 55, as listed); the Coach card with its change is shown in the close-up.",
        functional_verification="Lab simulator: check 55, as listed.",
        remaining=[                   "CONSEQUENCE OF THE COACH CHANGE, for the record: before, some Coach items opened their own destination straight from the card (a hybrid-coach "
                   "suggestion or the FTP suggestion opened its sheet; a gap or plan-revision finding opened Plan; an insight started the strength session; the "
                   "rating prompt opened the rating sheet). Now every item opens the Coach page. Hybrid and FTP suggestions can still be reviewed and decided "
                   "there; findings, insights and the rating prompt appear there as notes without a direct action.",
                   "INT-01 (open): activity cards and week icons are drawn per category, not per roster activity.",
                   "Not verified: redesigned main app, larger text, other themes, VoiceOver, physical iPhone, full Lab regression."],
        images=[("H01_home_final_full_a181a59f.png",
                 "APPROVED DESIGN — as implemented. The complete Home, header to dock: iPhone 15 Pro simulator, Obsidian, Cyclift Lab, check 55 (code a181a59f), "
                 "demonstration athlete. The yellow badge and Theme / Scenario / Restore controls are Cyclift Lab controls."),
                ("H01_home_final_coach_closeup_a181a59f.png",
                 "APPROVED INTERACTION CHANGE. Left: before (text cut off, separate link). Right: now — the whole card opens Coach, the finding in full, no link."),
                ("H01_home_refinement_before_after_ef0dd8bc.png",
                 "Left: APPROVED VISUAL BASELINE (BEFORE, Home_BEFORE_FULL.png) — except the 'Coach page' link shown under the Coach card, which is removed. "
                 "Right: SUPERSEDED — the refinement, not selected (design history only). Complete pages, check 54 (commit ef0dd8bc), same athlete and date."),
                ("H01_home_three_versions_full_1d6d2a07.png",
                 "COMPARISON BOARD — NOT AN APPROVED SCREENSHOT. Complete pages before the refinement. Left: Home v2.2 UI Lab prototype (reference, never approved). "
                 "Middle: the earlier Home (Lab run 19, a4de9d30). Right: Home v2.3 as it was (check 52, 1d6d2a07).")],
        history=[("23 Nov 2026, 09:40", "FINAL DESIGN DECISION after reviewing check 54: the BEFORE design is the final Home visual baseline; the refinement is "
                  "reverted; one approved interaction change — the entire Coach card opens Coach and the separate Coach page link is removed.", "IN FORCE"),
                 ("23 Nov 2026, 08:57", "Implementation brief: Option A typography and six visual hierarchy directions, strict functional preservation, before / after "
                  "full-page screenshots, focused verification. Implemented (2e4fe538) and presented (check 54).", "SUPERSEDED 09:40 — not selected"),
                 ("23 Nov 2026, 07:41", "Home content accepted as the current baseline; typography review requested (options A and B, capture only).", "NOTE"),
                 ("12 Nov 2026", "Standing decisions for Home v2.1–v2.3: three indicators (Consistency, Training Mix, Recovery without a percentage); compact header; "
                  "compact Endurance and Strength cards; sleep bar; text-only Coach preview; one trends chart; key metrics as rows. v2.3 never formally approved.", "IN FORCE")],
    ),
    dict(
        number=10, id="APP-02", name="Home › Consistency Dashboard",
        location="Main app · Home › the Consistency ring. Replaces the Weekly overview page as the ring's destination; the Weekly overview and Day pages remain as its drill-downs.",
        approved_on="23 Nov 2026, 19:55 — APPROVED AND LOCKED as the canonical visual and interaction reference (focused check 61, commit 3b6162cc). Direction 11:59; refinements 14:04.",
        status="APPROVED AND LOCKED (23 Nov 2026, 19:55) — the canonical visual and interaction reference for the Home-circle dashboards; focused simulator verification passed (check 61, 2 of 2, Cyclift Lab). "
               "Its screenshots, calculation, navigation, tooltip behaviour and interaction map are preserved here. Do not change without the owner's approval. "
               "Three calculation differences remain tracked for a separate product decision; the locked definition is unchanged meanwhile.",
        reference="Canonical design: the five implementation screenshots of focused check 61 (iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit 3b6162cc, 'Consistency history' demonstration athlete), approved by the owner on 23 Nov 2026 at 19:55. "
                  "Origin: the owner's written directions of 11:59 (page order, graph rules, colour bands, data-integrity rules) and 14:04 (refinements). No drawing exists.",
        wording=[("Title", "Consistency"),
                 ("Period line", "This week · 23–29 Nov / Week of 16–22 Nov"),
                 ("Summary (no headline percentage)", "<period> · In progress / <d> of <p> planned sessions completed / Missed <n> · Skipped <n> · To come <n>"),
                 ("Floating label at the chosen point", "80% · 16 Nov / 50% · Thu / In progress · 0% / Rest day · Fri / Skipped · Wed / Nothing planned · Sun / Upcoming · Sat / No plan · 23 Nov"),
                 ("Graph", "Weeks | Days · Last 8 weeks · legend: 80–100% · 50–79% · 0–49% · In progress"),
                 ("Statuses without a figure", "Rest day · Skipped · Nothing planned · Upcoming · No planned sessions · Before your plan"),
                 ("Inspection actions", "View week · View <weekday>"),
                 ("Coach card label (one card only)", "COACH · FROM YOUR RECORDS (fixed sentences built from the counts; not written by an AI model)"),
                 ("Sports", "Consistency by sport · <d> / <p> sessions · Not tracked yet · In your roster · plans coming soon · No planned sessions"),
                 ("Details", "Session details · Open weekly overview / Open <weekday>")],
        design=["REFINEMENTS 23 Nov 2026, 14:04 — (1) no large percentage in the header: period, completed / planned and the summary counts stay, compactly; the graph is the page's primary element. (2) The chosen point carries a compact floating label with its percentage and period, immediately above it; below or beside it when there is no room or another point is in the way; always inside the chart; a truthful status instead of a number where there is no figure. (3) The inspection card below the graph is kept. (4) ONE Coach card, below the inspection area, following the chosen week or day; the second card under the sports is removed. (5) Sport rows and drill-downs unchanged.",
                "Order: compact summary · interactive graph with Weeks / Days · inspection card (only when a point is chosen) · the one Coach card · Consistency by sport · Session details (closed by default).",
                "Graph: eight weeks ending with the current one, or Monday–Sunday of the chosen week; 0–100% axis; points joined by a thin line; the current week joined by a dotted line and drawn as a hollow ring marked 'now'.",
                "Bands are shown by colour AND shape AND words: green circle 80–100%, blue diamond 50–79%, red triangle 0–49%. Initial visual bands only — not a performance classification or coaching threshold.",
                "A period without a figure is drawn as a quiet mark on the baseline (moon = rest day, dash = nothing planned), never as 0%.",
                "Sport rows: icon, name, completed / planned, percentage with its band mark, horizontal bar; an untracked sport shows a dashed empty bar and 'Not tracked yet'.",
                "Obsidian tokens and existing type scale; the approved dock and Train control are untouched."],
        mandatory=["ONE DEFINITION (the Home ring's own): consistency = completed eligible planned sessions ÷ eligible planned sessions.",
                   "Eligible = a planned ride or strength session that is not skipped. Completed = recorded, imported or marked done; one recording completes at most one planned session.",
                   "Skipped sessions are left out of both numbers and counted separately. Missed = an eligible session whose day has passed without completion; today and later days are never missed. A started session is still planned, not completed.",
                   "A moved session is counted on the day it now has; the plan keeps no record of a move, so there is NO separate rescheduled count.",
                   "Recordings outside the plan are listed and never counted. Planned sessions of another kind (mobility, other activity) are listed as 'not counted'.",
                   "No eligible planned session = no percentage: never 0% for a rest day, a later day, a week without a plan, an athlete without a plan, or a roster sport Cyclift does not track.",
                   "The current week is marked In progress and carries no colour band.",
                   "No streak is shown: no well-defined existing streak calculation exists.",
                   "Sport rows follow the Athletic Roster. Every cycling activity shares the one 'Cycling' row and every gym activity the one 'Strength' row, because the plan stores rides and strength sessions without the roster activity (the catalogue's existing mapping). Running, swimming and other activities keep their own row and say 'Not tracked yet'.",
                   "The one Coach card is fixed sentences from the counts of the chosen week — or of the chosen day in Days view. No cause (fatigue, recovery, motivation) is ever stated; no external AI is used. A chosen sport shows its facts in its own expandable area, not in another Coach card.",
                   "CALCULATION (owner, 14:04): the current dashboard definition is retained for this visual iteration; no existing rule is changed. The three differences below need a separate product decision before any wider reconciliation.",
                   "INTERACTION MAP — Home ring → Consistency Dashboard. Back → Home. Weeks/Days switch. Graph point → floating label at the point and inspection card below the graph (another point replaces both; the same point clears both; horizontal drag moves them). "
                   "View week → existing Weekly overview for that week. View <weekday> → existing Day page. Sport row → opens its sessions in place. Session row → the recorded ride or strength session, or the planned session's own page. "
                   "Session details → the period's sessions, then Open weekly overview / Open <weekday>.",
                   "NESTED SCREENS STILL TO REVIEW: Weekly overview (now a drill-down), Day page, planned-session page, recorded ride details, recorded strength details.",
                   "The dashboard reads records only; it writes nothing and changes no stored history."],
        rejected=["The previous Weekly overview (main-app run 245) and the current Weekly overview (check 57) as the Consistency destination — both rejected by the owner on 23 Nov 2026, 11:59. The page remains in the app as a drill-down."],
        commits="Refinements: f56560fc, label corrections 6fe979f0 and 3b6162cc. First implementation: b6c91def (branch ios/lab). Not in any TestFlight build. Production (build 216 interface) is not changed: only the redesigned Home's ring is re-pointed.",
        stages=[("Approved design", "YES", "Owner, 23 Nov 2026 19:55: approved and locked from focused check 61 (3b6162cc). Refinements 14:04; direction 11:59."),
                ("Implemented in code", "YES", "Commit 3b6162cc on b6c91def: header without the large percentage; floating label; one Coach card following the chosen week or day; calculation untouched."),
                ("Compiled", "YES — Cyclift Lab", "Check 61 (run 45166124073, commit 0dd189d8). The redesigned main-app target has not been built at this commit."),
                ("Simulator-verified — refinements of 23 Nov 14:04 (the approved state)", "YES — visual and functional, Cyclift Lab (Obsidian, iPhone 15 Pro)",
                 "Focused check 61, run 45166124073, commit 0dd189d8 (code 3b6162cc), 2 of 2 passed. No headline percentage and no percentage in the header; the dashboard still states the Home ring's count; nothing is selected at first. "
                 "Every one of the eight week points and seven day points shows a floating label that is wholly inside the chart, inside the plotted area (clear of the Weeks / Days control and the legend) and at its point: 100, 60, 40, 80, 100, 60, 80% and 'In progress' for the weeks; 100%, 100%, 'Skipped', 50%, 'Rest day', 100%, 'Nothing planned' for the days — never a figure where none exists. "
                 "Another point replaces label and card; the same point clears both. The inspection card keeps its counts, session states and View week / View Thursday, which open the existing pages and return. "
                 "The one Coach card follows the chosen week (its count changes) and the chosen day ('1 of 2 … Thursday … Missed'); there is no second card, also after a sport is selected. Sport rows, their counts, 'Not tracked yet', drill-down, opening a recorded ride, Session details, and the unchanged Home ring all as before. "
                 "No-plan athlete: no percentage anywhere; the label reads 'No plan'. "
                 "Earlier rounds: check 59 (run 45153624925, a1b5cb03) FAILED — Sunday's long label left the chart (a measured width never reached the layout); corrected in 6fe979f0. Check 60 (run 45161269978, 7a2f8dd3) passed 2 of 2, but its screenshot showed the 16 Nov label over the neighbouring point, which no assertion tests; corrected in 3b6162cc and confirmed by the check 61 screenshot. "
                 "Home: its final-baseline check passed in check 59 on f56560fc (Home files unchanged since). Logic: 8 consistency tests pass, including label wording and placement; full suite 624 tests, 0 failures, 12 skipped (older tests that skip themselves here), run at f56560fc. "
                 "That the label does not cover another point is tested by the placement rule's logic tests and seen in the screenshots, not asserted on the simulator. NOT exercised: dragging across the graph, larger text, other themes, VoiceOver, the redesigned main app."),
                ("Simulator-verified", "FUNCTIONAL — first implementation (superseded by the refinements below)",
                 "Focused check 58, run 45136727856, commit 6014a9d9 (code b6c91def), 4 of 4 passed. Demonstration athlete: the dashboard states the Home ring's own count; all eight week points answer with 100, 60, 40, 80, 100, 60, 80% and the current week; "
                 "another point replaces the inspection and the same point closes it; View week opens the Weekly overview for that week and returns; Days: Thursday 50% (1 of 2, Completed + Missed), a rest day and a skipped-only day show no percentage, an unplanned ride is listed and not counted; View Thursday opens the Day page and returns; "
                 "Cycling 2 of 3, Strength 2 of 2, running and swimming 'Not tracked yet' with no percentage; a sport's sessions open and a recorded ride opens its record; Session details opens; Home ring unchanged afterwards. "
                 "No-plan athlete: no percentage in the summary, in any week or any day; running 'Not tracked yet'. Home: the final-baseline check and the Home-controls check passed; the first Home frame is pixel-identical to check 55 apart from the clock. "
                 "Logic: 6 new tests pass; full logic suite 622 tests, 0 failures, 12 skipped (older tests that skip themselves in this environment or on a Monday). NOT exercised: dragging across the graph, larger text, other themes, VoiceOver, the redesigned main app."),
                ("Physically verified on iPhone", "NO", "Not run on a physical iPhone.")],
        visual_verification="APPROVED by the owner on 23 Nov 2026, 19:55, from the check 61 screenshots (commit 3b6162cc). Obsidian, iPhone 15 Pro simulator, Cyclift Lab only.",
        functional_verification="Lab simulator: check 61, as listed.",
        remaining=["TRACKED FOR A SEPARATE PRODUCT DECISION (owner, 14:04) — the three calculation differences that follow. The dashboard's definition is unchanged meanwhile.",
                   "OWNER DECISION 1 — mobility / other planned sessions: the Home ring (and this dashboard) count only rides and strength sessions; the Weekly overview also counts planned mobility and 'other activity' sessions. The two can disagree when such a session is planned.",
                   "OWNER DECISION 2 — a skipped ride with a ride recorded that day: the Home ring (and this dashboard) leave it out of both numbers and list the ride as outside the plan; the Weekly overview counts it as planned and done (read from the code, not exercised).",
                   "OWNER DECISION 3 — Progress › Training consistency measures something else (weeks with at least one session, last 14 weeks, participation) under a similar name. Not merged; naming and relationship to be decided.",
                   "Rescheduled sessions cannot be shown separately: the plan does not record moves.",
                   "Visual items for review: the no-plan graph is an empty grid with baseline marks; untracked sport rows wrap to three lines.",
                   "The history check takes 13 to 19 minutes on its own; it should be split before it is used routinely.",
                   "Not verified: drag inspection, larger text, other themes, VoiceOver, physical iPhone, the redesigned main-app target."],
        images=[("H02_r2_consistency_1-weeks-selected.png", "APPROVED DESIGN — as implemented. Weeks, last week selected with its floating label (80%). Complete page. iPhone 15 Pro simulator, Obsidian, Cyclift Lab, check 61 (code 3b6162cc), 'Consistency history' demonstration athlete (synthetic data)."),
                ("H02_r2_consistency_2-days-thursday.png", "APPROVED DESIGN — as implemented. Days, Thursday selected (50%), complete page."),
                ("H02_r2_consistency_3-none-selected.png", "APPROVED DESIGN — as implemented. Nothing selected: this week, in progress."),
                ("H02_r2_consistency_4-sport-selected.png", "APPROVED DESIGN — as implemented. Cycling selected with its sessions; one Coach card only."),
                ("H02_r2_consistency_5-noplan.png", "APPROVED DESIGN — as implemented. Athlete with goals saved and no plan."),
                ("H02_consistency_full_b6c91def.png", "SUPERSEDED BY THE REFINEMENTS (direction accepted from this version, 14:04). Complete page, this week in progress, nothing inspected. iPhone 15 Pro simulator, Obsidian, Cyclift Lab, check 58, 'Consistency history' demonstration athlete (synthetic data)."),
                ("H02_consistency_weeks_inspected.png", "SUPERSEDED BY THE REFINEMENTS. Weeks, last week inspected (80%), complete page."),
                ("H02_consistency_days_inspected.png", "SUPERSEDED BY THE REFINEMENTS. Days, Thursday inspected (two planned, one completed, 50%), complete page."),
                ("H02_consistency_sport_selected.png", "SUPERSEDED BY THE REFINEMENTS. Cycling selected with its sessions, and the sport summary."),
                ("H02_consistency_noplan.png", "SUPERSEDED BY THE REFINEMENTS. Athlete with goals saved and no plan: no percentage anywhere."),
                ("H02_weekly_overview_rejected.png", "REJECTED as the Consistency destination (23 Nov 2026, 11:59): the Weekly overview, check 57. Kept as design history; the page remains a drill-down.")],
        history=[("23 Nov 2026, 19:55", "APPROVED AND LOCKED: the Consistency Dashboard from focused check 61 (3b6162cc) is the canonical visual and interaction reference. Training Mix and Recovery are to be built on its design system.", "IN FORCE"),
                 ("23 Nov 2026, 14:04", "Visual direction of check 58 (b6c91def) ACCEPTED with final corrections: remove the large header percentage; floating percentage label at the chosen point; keep the inspection card; one Coach card that follows the chosen day or week; sport rows preserved; calculation rules unchanged, with the three differences tracked for a separate product decision. Final implementation verification and visual sign-off pending.", "IN FORCE"),
                 ("23 Nov 2026, 11:59", "Both Weekly overview designs rejected as the Consistency destination. NEW DESIGN DIRECTION approved: Consistency Dashboard (summary, interactive Weeks / Days graph with inspection, two summaries from the records, consistency by sport, expandable session details), one shared calculation, truthful empty states. Final UI approval pending screenshots. Home and its ring unchanged.", "IN FORCE"),
                 ("23 Nov 2026, 10:50", "Home interactive review begun, item 1 of 17: the Consistency circle. Comparison of the Weekly overview presented (check 57).", "NOTE")],
    ),
    dict(
        number=11, id="APP-03", name="Home › Training Mix Dashboard",
        location="Main app · Home › the Training Mix circle (the second circle). The Weekly overview and Day pages are its drill-downs.",
        approved_on="24 Nov 2026, 18:29 — APPROVED AND LOCKED exactly as presented in focused check 68 (code commit fea2b8c7). Product purpose set 24 Nov 2026, 15:18. Earlier: 24 Nov 2026, 10:22 — visually approved with minor corrections (the two-sport version). Shared design direction 23 Nov 2026, 19:55.",
        status="APPROVED AND LOCKED (owner, 24 Nov 2026, 18:29) — the multisport Training Mix Dashboard exactly as presented in focused check 68, code commit fea2b8c7. No further visual changes without the owner's approval. Missing recording support for running, swimming or other activities does not delay or reverse this approved design; those requirements are tracked separately. The approval is of the UI/UX design and is not proof that unfinished features work. WHAT WAS APPROVED: the page reads as a personalised, multisport training-management dashboard: training types, a Training balance card, a Training types / Individual sports switch and a Coach note that compares with the athlete's stated priorities. Simulator-verified in Cyclift Lab (check 68). The graph, interaction model and visual language are kept. EARLIER STATE, superseded as the current version: visually approved with minor corrections (24 Nov 2026, 10:22). Both corrections are implemented and their targeted verification PASSED (check 66) — presented for final sign-off; not yet signed off. "
               "Corrections: a shorter Coach note that interprets and does not repeat the graph's figures; verification that the planned-time line stands at each period's actual planned sessions (found correct, not changed). Not to be redesigned.",
        reference="CANONICAL DESIGN: the five implementation screenshots of focused check 68 (iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit 413b7490, code fea2b8c7, synthetic athletes), approved by the owner on 24 Nov 2026 at 18:29. Origin: the approved Consistency Dashboard (APP-02, check 61) as the design system, with the owner's written direction of 23 Nov 2026, 19:55 for content. No drawing exists. "
                  "",
        wording=[("Title", "Training Mix"),
                 ("NEW 24 Nov 15:18 — Training balance card", "Training balance / By time: Endurance 71% · Strength 29% / Sessions completed: Endurance 3 · Strength 2 / Your stated priority: Endurance-led | Balanced | Strength-led — or Your main sport: <sport> / Not recorded yet: <sports> / Time and sessions are not training load. Load is not compared across sports."),
                 ("NEW — view switch", "Training types | Individual sports (opens on Training types). In Training types the graph key, floating label, summary and inspection card say Endurance; in Individual sports they say Cycling."),
                 ("NEW — Training by type", "Endurance · Strength · Mobility · Not placed in a type / <n>% of recorded time · <k> sessions · <time> planned / 'Not recorded yet' / opened: 'In your roster: … ' and '<sports> are not recorded yet, so this is not all of your endurance training.'"),
                 ("NEW — Coach note, compared with the stated priority", "'Endurance made up most of your recorded training in this week. By time, that is in line with the endurance-led priority you stated.' / 'You stated a strength-led priority; by time, the week leaned to endurance.' / 'By time, that is close to the balanced priority you stated.' / 'Road running is not recorded, so this cannot be compared with your priorities.' / 'All of your recorded training in this week was strength.'"),
                 ("Summary (no standalone ratio)", "<period> · In progress / <total> recorded / Cycling <time> (<n>%) · Strength <time> (<n>%) / Planned <time>"),
                 ("Graph", "Weeks | Days · Recorded time · legend: Cycling · Strength · Planned"),
                 ("Floating label", "4 h 52 min · 16 Nov / Cycling 71% · Strength 29% — or 'No recorded training · Fri', 'Nothing recorded yet · 23 Nov', 'Upcoming · Sat'"),
                 ("Inspection", "<period> — <total> recorded / Cycling · <time> recorded · <time> planned / Strength · … / sessions / View week · View <weekday>"),
                 ("Coach card label (one card only)", "COACH · FROM YOUR RECORDS"),
                 ("Coach note (24 Nov 2026) — short, no figures", "'Cycling made up most of your recorded training in this week. That is less than was planned.' / 'about what was planned' (within five minutes) / 'more than was planned' / 'The week is still in progress.' / 'On Thursday you recorded strength only. Planned and not recorded: Endurance.'"),
                 ("Sports", "Training by sport · <n>% of recorded time · <time> planned · Not recorded yet · In your roster · recording coming soon"),
                 ("Details", "Session details · Open weekly overview / Open <weekday>")],
        design=["ADDED 24 Nov 2026, 15:18, APPROVED 18:29: a compact Training balance card under the summary — one thin bar of the recorded-time share in the type colours, then short label–value lines. A second selector, Training types | Individual sports, sits under Weeks | Days in the graph card. The graph key names only what the graph draws. Everything else is as before.",
                "Same structure, margins, cards, typography, selector, floating label, inspection card, single Coach card, row style and expandable details as the approved Consistency Dashboard.",
                "Graph: stacked bars of recorded time per period — cycling below, strength above — with a short line at the planned total; eight weeks, or Monday–Sunday of the chosen week; scale in hours.",
                "Sport colours tell the sports apart (cycling blue, strength amber); unavailable data is neutral. NO adherence bands: Training Mix is a distribution, not a score.",
                "The floating label sits in the clear strip above the chosen bar, so it never covers a bar.",
                "Sport rows: icon, name, recorded time, share of recorded time, planned time, a bar of the share in the sport's colour; a sport that cannot be recorded shows a dashed empty bar and 'Not recorded yet'."],
        mandatory=["TRAINING TYPES (owner, 24 Nov 2026, 15:18). An activity is placed only where its purpose is plain. ENDURANCE: every cycling, running and swimming discipline. STRENGTH: gym training, free weights, machines, bodyweight, calisthenics. MOBILITY: stretching & mobility. NOT PLACED IN A TYPE: walking and hiking — either can be endurance training or easy movement, and the roster does not say which. NOT TRAINING: breathing, sauna & cold are recovery practices, named apart and never counted. Recovery measurements (sleep, resting heart rate, HRV) play no part in this page.",
                   "WHAT CAN BE MEASURED TODAY: rides (road, indoor, mountain bike, gravel, commuting) and strength sessions (gym training, free weights, machines). So today Endurance holds cycling time only and Strength holds gym time only. NOT YET MEASURABLE: running, swimming, bodyweight / calisthenics as their own activity, mobility, walking, hiking — each is named 'Not recorded yet'; a type none of whose activities can be recorded shows no figure, never 0%.",
                   "STILL REQUIRED FOR FULL MULTISPORT SUPPORT: a recorder or import and planned sessions for each of those activities; a separate colour and graph segment per additional type; a decision on how walking and hiking are classified (a per-athlete purpose); and, if load is ever to be compared, an approved training-load method per sport. None of this is built or promised here.",
                   "TIME, SESSIONS AND LOAD ARE KEPT APART. The page shows recorded time and completed sessions side by side. It shows NO training load and compares no load across sports: the app has no formula that makes an hour of riding comparable with an hour of lifting, and none was invented. A share of time is never called balanced or optimal.",
                   "STATED PRIORITY: the Endurance-led / Balanced / Strength-led choice is shown and compared only for an athlete with both cycling and strength (the one case where the app asks for it); every other athlete sees their main sport instead. The Coach note compares by recorded time only, names no ideal ratio and changes no plan; when part of the roster cannot be recorded it says the comparison cannot be made. 'Close to balanced' is a wording rule (the two shares within ten points), not a target.",
                   "ONE DEFINITION (the Home circle's own, TrainingLedger): recorded minutes by sport beside planned minutes.",
                   "Cycling = durations of recorded and imported rides, plus minutes the athlete typed for a planned ride marked done. Strength = minutes of strength sessions (logged, quick-logged, imported), plus typed minutes of a planned session marked done. A session without a duration adds none; nothing is estimated.",
                   "Planned minutes = the planned, not skipped, rides and strength sessions of the period.",
                   "Overlapping recordings: each counts in full for its own sport; the app has no rule for recordings that overlap in time.",
                   "LIMITATION OF THE HOME CIRCLE, documented not changed: the circle and this dashboard cover cycling and strength only, because those are the only sports Cyclift records. Every other roster sport keeps its own row saying 'Not recorded yet' — never 0%, never folded into cycling or strength. An athlete who only runs sees no cycling or strength analysis. "
                   "PROPOSAL for when another sport gains a recorder: it gets its own colour, its own stacked segment and its own row with no change to the existing minutes; the Home circle's two-ring drawing would then need its own decision.",
                   "The one Coach card is fixed sentences from the recorded minutes of the chosen week, or of the chosen day in Days view. No balance is judged, no overtraining or recovery is inferred, no cause is stated.",
                   "INTERACTION MAP — Home circle → Training Mix. Back → Home. Weeks/Days switch. Bar → floating label and inspection card (another bar replaces both; the same bar clears both; horizontal drag moves them). "
                   "View week → existing Weekly overview. View <weekday> → existing Day page. Sport row → its sessions in place. Session row → the recorded ride or strength session, or the planned session's page. Session details → the period's sessions, then Open weekly overview / Open <weekday>.",
                   "The dashboard reads records only; it writes nothing."],
        rejected=["The Weekly overview as the Training Mix destination (it was the circle's destination until 23 Nov 2026; both Weekly overview designs were rejected as a dashboard on 23 Nov, 11:59)."],
        commits="Multisport purpose (24 Nov 15:18): e001a350, fea2b8c7. Earlier corrections: b993d9c7, ad00ea20. First implementation becbfdc8 (models, shared kit, screen, Lab fixtures); af9a2443 on top (Recovery-only adjustments in the shared chart frame). Branch ios/lab. Not in any TestFlight build. Production (build 216 interface) is not changed.",
        stages=[("Approved design", "YES", "Owner, 24 Nov 2026 18:29: approved and locked exactly as presented in focused check 68, code commit fea2b8c7."),
                ("Simulator-verified — multisport version (the approved state)", "YES — visual and functional, Cyclift Lab (Obsidian, iPhone 15 Pro)",
                 "Focused check 68, run 45391434970, commit 413b7490 (code fea2b8c7), 3 of 3 passed (check 67, run 45384588700, commit 48ffd02d, also 3 of 3 before the graph key was corrected). "
                 "HISTORY ATHLETE (cycling, strength, running, swimming; balanced): balance card 'Endurance 71% · Strength 29%', 'Endurance 3 · Strength 2' sessions, 'Balanced', 'Not recorded yet: Road running, Pool swimming'; Endurance row 3 h 28 min and, opened, names its activities and says running and swimming are not recorded; Coach note says the comparison cannot be made. Switching to Individual sports renames the label and card to Cycling and shows the four sport rows; all earlier week, day, planned-line and drill-down checks passed again. "
                 "CYCLING AND STRENGTH, endurance-led: 'Your stated priority: Endurance-led', nothing called unrecorded, Coach note 'in line with the endurance-led priority you stated'. "
                 "RUNNING AND STRENGTH: 1 h 24 min, 'Strength 100%', main sport Road running, Endurance row 'Not recorded yet' with no figure, no cycling row or key, Coach note says running is not recorded. "
                 "ENDURANCE ONLY: 3 h 28 min, 'Endurance 100%', no strength row, line or key, main sport Road cycling. "
                 "NO RECORDINGS (new runner): 'No recorded training', balance card without a figure, no graph key, Endurance 'Not recorded yet'. "
                 "Logic: 7 dashboard tests pass on e001a350; fast logic run 45391435389 on 413b7490 succeeded. A full Lab run and a main-app build that started by mistake on 413b7490 were cancelled — NOT run. "
                 "NOT exercised: Mobility and 'Not placed in a type' rows on screen (logic-tested only), strength-led and balanced comparison sentences on screen (logic-tested only), drag across the graph, larger text, other themes, VoiceOver, the redesigned main app."),
                ("Implemented in code", "YES", "Commit fea2b8c7 (on e001a350, ad00ea20, becbfdc8)."),
                ("Compiled", "YES — Cyclift Lab", "Checks 62 and 64. The redesigned main-app target has not been built at these commits."),
                ("Simulator-verified — corrections of 24 Nov 10:22", "YES — Cyclift Lab (Obsidian, iPhone 15 Pro); final sign-off pending",
                 "Focused check 66, run 45345940287, commit 20356cfd (code ad00ea20), 2 of 2 passed; the whole Training Mix check re-ran on this commit. "
                 "COACH NOTE: last week reads 'Cycling made up most of your recorded training in this week. That is less than was planned.' — it follows the chosen week and contains no digit; Thursday reads 'On Thursday you recorded strength only. Planned and not recorded: Endurance.' With nothing recorded: 'Nothing is recorded yet this week.' (check 65). "
                 "PLANNED-TIME LINE: each column states the planned time its line is drawn at. Weeks: 5 h 20 min for each of the six five-session weeks and 5 h 5 min for last week (its Wednesday ride was skipped and Thursday held a 45-minute ride). Days of last week: 1 h, 40 min, nothing (skipped), 1 h 25 min (two sessions), nothing, 2 h, nothing. The calculation was found correct and was not changed; a logic test adds that the days add up to the week and a week without a plan has no line. "
                 "Everything verified in check 62 passed again. Earlier: check 65 (run 45340821126, 87201f9c) FAILED on this check for a reason in the check itself — its scroll began on the chosen graph column, which the simulator took as a press and cleared the selection; the check now scrolls from the page edge. Whether a real finger can do the same is NOT established. "
                 "Logic: 5 dashboard tests pass; full suite 628 tests, 0 failures, 5 skipped at b993d9c7 (not re-run on ad00ea20, whose own tests pass)."),
                ("Simulator-verified — first implementation", "FUNCTIONAL — superseded by the corrections above",
                 "Focused check 62, run 45213385881 (second attempt; the first got no runner), commit 50c6af1e (code becbfdc8): the Training Mix check PASSED. 'Consistency history' athlete: no ratio in the header; all eight week bars show a floating label inside the chart at their column, each earlier week with its recorded time and distribution; last week reads 4 h 52 min, 'Cycling 71% · Strength 29%', planned 5 h 5 min, cycling 3 h 28 min recorded of 3 h 45 min planned, strength 1 h 24 min of 1 h 20 min; the Coach card follows the chosen week; the same bar clears the selection; View week opens the Weekly overview and returns. "
                 "Days: 58 min, 42 min, no recorded training, 42 min, no recorded training, 1 h 55 min, 35 min, each with its distribution; Thursday shows strength 42 min recorded and the planned 45 min ride with nothing recorded, and the Coach card says so; View Thursday opens the Day page and returns. "
                 "Sport rows: cycling 3 h 28 min, strength 1 h 24 min, running and swimming 'Not recorded yet' with no figure; cycling expands to its sessions; a recorded ride opens its record; Session details opens; the Home circle reads the same afterwards. "
                 "Focused check 64, run 45227865589, commit d90e2f86 (code af9a2443), 3 of 3 passed, including the athlete with nothing recorded: 'No recorded training', no distribution or plan line, no cycling or strength row, running 'Not recorded yet', label 'Nothing recorded yet', Coach card says so. "
                 "The full Training Mix check was NOT re-run on af9a2443 (that commit changed only the Recovery graph's inset and scale). Home: its final-baseline check passed in check 62. Logic: 4 dashboard tests pass, including that the week's minutes equal the Home circle's; full suite 628 tests, 0 failures, 12 skipped, at becbfdc8. "
                 "NOT exercised: drag across the graph, larger text, other themes, VoiceOver, the redesigned main app."),
                ("Physically verified on iPhone", "NO", "Not run on a physical iPhone.")],
        visual_verification="APPROVED by the owner on 24 Nov 2026, 18:29, from the check 68 screenshots (code fea2b8c7). Obsidian, iPhone 15 Pro simulator, Cyclift Lab only. Earlier two-sport version: visually approved with minor corrections on 24 Nov 2026, 10:22 (check 62 screenshots). The corrected Coach note is shown in the before / after board; final sign-off pending.",
        functional_verification="Lab simulator: check 68, as listed (check 66 for the earlier version).",
        remaining=["OUTSTANDING IMPLEMENTATION — the redesigned main-app target has not been built or run at this commit; the full Lab regression and the full logic suite have not been run on fea2b8c7.",
                   "OUTSTANDING VERIFICATION — not seen on a simulator screen (logic-tested only): the Mobility and 'Not placed in a type' rows; the strength-led and balanced comparison sentences. Not exercised: drag across the graph, larger text, VoiceOver, the other five themes.",
                   "OUTSTANDING REAL-DEVICE VERIFICATION — nothing on this page has been run on a physical iPhone, and it has not been seen with a real athlete's records.",
                   "FUTURE MULTISPORT REQUIREMENTS, TRACKED SEPARATELY (see 'Outstanding development requirements'): recording and planning for running, swimming, bodyweight and calisthenics, mobility, walking and hiking; a colour and graph segment per further type; a classification decision for walking and hiking; an approved training-load method per sport before any load is shown or compared. None of these delays or reverses the approved design.",
                   "The demonstration runner has NO running time, because the app cannot record running; nothing was invented for the screenshot.",
                   "A cyclist who also runs or swims sees an Endurance figure that is cycling only; the page says so in the balance card and inside the Endurance row, not on the closed row itself.",
                   "The Home circle is unchanged and still says Cycling / Strength.",
                   "OPEN OBSERVATION (all three dashboards): in a check, a vertical scroll that began on a graph column was taken as a press and cleared the selection. Not established for a real finger; nothing changed for it.",
                   "The 'multisport athlete' screenshot is the same demonstration athlete as the others (cycling, strength, running, swimming): only cycling and strength can hold recorded time today.",
                   "Planned mobility / other-activity sessions are not part of the mix (the Home circle does not count them either) — the same open product decision as Consistency.",
                   "Day totals are whole minutes per day; a week's total can differ from the sum of its days by a minute or two of rounding.",
                   "Not verified: drag inspection, larger text, other themes, VoiceOver, physical iPhone, the redesigned main-app target."],
        images=[("H03_r3_mix-hybrid.png", "APPROVED DESIGN — as implemented. Cycling-and-strength hybrid athlete, endurance-led, last week selected. Complete page, iPhone 15 Pro simulator, Obsidian, Cyclift Lab, check 68, synthetic data."),
                ("H03_r3_mix-run-strength.png", "APPROVED DESIGN — as implemented. Running-and-strength athlete: strength recorded, running not recordable (check 68)."),
                ("H03_r3_mix-endurance-only.png", "APPROVED DESIGN — as implemented. Endurance-only athlete (road and gravel cycling) (check 68)."),
                ("H03_r3_mix-types-vs-sports.png", "APPROVED DESIGN — as implemented. Training types beside Individual sports, same athlete and week (cycling, strength, running, swimming) (check 68)."),
                ("H03_r3_mix-no-records.png", "APPROVED DESIGN — as implemented. Athlete with no recordings (new runner) (check 68)."),
                ("H03_r2_mix_before_after.png", "SUPERSEDED BY THE MULTISPORT VERSION (design history). The Coach note before (check 62) and after (check 66), Weeks and Days; graph and planned-time line unchanged."),
                ("H03_r2_mix-1-weeks-selected.png", "SUPERSEDED BY THE MULTISPORT VERSION. Complete page, Weeks, last week selected (check 66)."),
                ("H03_r2_mix-2-days-selected.png", "SUPERSEDED IN WORDING ONLY — Days view, Thursday selected (check 66); the Days view is unchanged except that it now says Endurance in Training types."),
                ("H03_r2_mix-3-sport-expanded.png", "SUPERSEDED BY THE MULTISPORT VERSION. Complete page, Cycling expanded (check 66)."),
                ("H03_mix-1-weeks-selected.png", "VISUALLY APPROVED 24 Nov 2026 with the Coach note to be shortened (check 62). Weeks, last week selected. Complete page. iPhone 15 Pro simulator, Obsidian, Cyclift Lab, check 62, 'Consistency history' demonstration athlete (synthetic data; a multisport roster)."),
                ("H03_mix-2-days-selected.png", "SENT FOR REVIEW — NOT APPROVED. Days, Thursday selected."),
                ("H03_mix-3-sport-expanded.png", "SENT FOR REVIEW — NOT APPROVED. Cycling expanded with its sessions; running and swimming 'Not recorded yet'."),
                ("H03_mix-5-no-records.png", "SENT FOR REVIEW — NOT APPROVED. Athlete with nothing recorded (check 64)."),
                ("H03_H04_three_dashboards_board.png", "COMPARISON BOARD. Consistency (approved), Training Mix and Recovery (not yet approved) side by side.")],
        history=[("24 Nov 2026, 18:29", "APPROVED AND LOCKED: the multisport Training Mix Dashboard exactly as presented in focused check 68, code commit fea2b8c7. No further visual changes without the owner's approval. Missing support for running, swimming or other activities is not to delay or reverse the approved design; future multisport recording and training-load requirements are tracked separately. Recovery keeps its refined implementation unchanged; its final visual approval remains separate.", "IN FORCE"),
                 ("24 Nov 2026, 15:18", "Before approving, the owner asked for the product purpose to be improved: a personalised, multisport training-management dashboard instead of cycling-versus-strength statistics — training categories, a compact Training balance indicator comparable with the stated preference, a Training types / Individual sports switch, duration / sessions / load kept distinct with no invented formulas, truthful missing-recording states, Coach insights compared with declared priorities. Graph, interaction model and visual language kept. Training Mix remains pending final visual approval; Consistency and Recovery not to be changed. Implemented e001a350 + fea2b8c7; verified check 68.", "IN FORCE"),
                 ("24 Nov 2026, 10:22", "VISUALLY APPROVED with minor corrections: shorten the Coach note into a concise interpretation that keeps real data and follows the chosen period; verify that the planned-duration reference changes with each day's or week's actual planned sessions, fixing it only if wrong. No redesign. Targeted verification outstanding.", "IN FORCE"),
                 ("23 Nov 2026, 19:55", "Shared design direction approved: Training Mix built on the approved Consistency Dashboard design system — compact summary, Weeks / Days, stacked duration graph with a floating label, inspection card, one Coach card, breakdown by sport, expandable details; a distribution measure with sport colours and no adherence bands. Implementation and final visual sign-off pending.", "IN FORCE")],
    ),
    dict(
        number=12, id="APP-04", name="Home › Recovery Dashboard — UI/UX APPROVED AND LOCKED",
        location="Main app · Home › the Recovery circle (the third circle). The existing Recovery page stays as its detail view; the Sleep row and Key metrics rows on Home still open that page directly.",
        approved_on='28 Nov 2026, 19:59 — UI/UX APPROVED AND LOCKED: Dashboard v2 of focused check 66, with seven minor refinements needing no further approval cycle. Direction accepted 24 Nov 2026, 10:22; shared design direction 23 Nov 2026, 19:55.',
        status='UI/UX APPROVED AND LOCKED (owner, 28 Nov 2026, 19:59) — Dashboard v2 from focused check 66 is the official Recovery Dashboard design: latest readings with individual dates; Weeks and Days; Sleep, Resting HR and HRV selectors; one-line floating label; selected-period inspection card; expandable measure cards; Coach interpretation; Readings and sources; missing-data and insufficient-baseline states. BUILT in Cyclift Lab as approved, EXCEPT the approved refinements, which are NOT built: usual-range status beneath each latest reading, and removal of the two links to the older Recovery page (reference drawing H04_ap). No recovery or readiness score. Not to be reopened unless a material UI/UX conflict is identified.',
        reference="The approved Consistency Dashboard (APP-02, check 61) as the design system, with the owner's written direction of 23 Nov 2026, 19:55 for content. No drawing exists. None is approved yet.",
        wording=[("Title", "Recovery"),
                 ("Summary (24 Nov 2026)", "Latest readings / Sleep · Resting HR · HRV, each with its latest value AND the day it was taken ('Tue 24 Nov'), or 'No reading' — or 'No recovery measurements'. No chosen week is named in the header."),
                 ("Graph", "Weeks | Days · Sleep | Resting HR | HRV · '<metric> · weekly average, in <unit> · last 8 weeks' · legend: Reading · No reading"),
                 ("Floating label (24 Nov 2026) — one line", "Avg 7 h 26 min · 16 Nov — a day: 7 h 48 min · Sun — or 'No reading · Thu', 'Upcoming · Sat'. The source, the time and the number of readings are in the inspection card."),
                 ("Inspection", "<period> — average <value> / one line per indicator with value, count or time, and source, or '— no reading' / View recovery details"),
                 ("Coach card label (one card only)", "COACH · FROM YOUR RECORDS"),
                 ("Rows (24 Nov 2026)", "Recovery measures · latest value · 'Inside / Below / Above your usual range · 6.5–8.1 h from 25 nights' — or 'No usual range yet · 5 of the 7 earlier readings needed' · source, time and freshness · 'Not connected' · 'No reading in the last 14 days'"),
                 ("Details", "Readings and sources · '<n> readings stored · source: … · latest is fresh' · 'Cyclift estimates none of them, and it calculates no recovery score.'")],
        design=["Same structure, margins, cards, typography, selectors, floating label, inspection card, single Coach card, row style and expandable details as the approved Consistency Dashboard.",
                "Graph: ONE metric at a time, chosen with a second selector, each on its own scale and unit (hours, bpm, ms) — never a shared axis. Points joined by a thin line; a period without a reading leaves a gap and a quiet baseline mark.",
                "One neutral colour for readings: no green / red judgement and no bands.",
                "Rows are adapted, not sport bars: instead of a progress bar, a strip of the last 14 days shows on which days a reading exists.",
                "A metric with no data shows a written empty state in the graph."],
        mandatory=["OWNER'S FINAL UI/UX APPROVAL (28 Nov 2026, 19:59) — seven minor refinements: 1 where supported, a compact usual-range status directly beneath each latest reading, clearly distinguishing unavailable readings and insufficient baseline data. 2 Keep the one-line floating label and prevent unnecessary obstruction of neighbouring graph points where possible. 3 Remove both links to the older Recovery page. 4 Retire the older Recovery page when the approved replacement pages are implemented (only when BOTH Recovery and Sleep & Wellness are implemented). 5 Do not carry forward the older 'Train as planned' statement — training recommendations belong to the Coach. 6 Keep Recovery self-contained and consistent with the approved Consistency Dashboard. 7 Preserve the no-readings and partial-measurement states. No arbitrary recovery or readiness score. NAVIGATION: Home Recovery ring → Recovery Dashboard; Home Sleep row → Sleep & Wellness. PURPOSE: Recovery is physiological readings and comparisons against personal history.",
                 "THERE IS NO RECOVERY SCORE. Nothing is combined, weighted or turned into a percentage. No validated score exists in the app, and none is to be created until a scoring method is separately approved.",
                   "Indicators: sleep, resting heart rate and heart-rate variability — the three Home already uses. Weight is also read from Apple Health but is not treated as a recovery indicator here.",
                   "Data: the app's existing readings log — one reading per indicator per day, read from Apple Health, each stored with the source Apple Health names and the time of the sample, kept for 90 days. Cyclift estimates none of them.",
                   "A day's point is that day's reading. A week's point is the plain average of the readings recorded in that week, always shown with how many there were. A day or week without a reading has none — never zero.",
                   "BASELINE AUDIT (24 Nov 2026). 'Your usual range' is the existing Recovery page's personal baseline, reused unchanged: the athlete's own readings of that indicator in the 28 days before the day of the latest reading (the latest itself excluded); it exists only with AT LEAST 7 such readings; the range is the middle half of those readings (first to third quartile) widened by half its width, with a small minimum width per indicator. The latest reading is then inside, below or above it. "
                   "The words 'your usual range' are shown ONLY when that baseline exists, always with the range and the number of readings it rests on. Without it the row says 'No usual range yet' and how many of the 7 readings exist; no range is invented. Limits, stated not changed: seven readings is a small sample; the comparison is with the latest reading even when that reading is old (its date and freshness are shown beside it); the rule is a product rule, not a validated clinical range.",
                   "HEADER (24 Nov 2026): the header holds only the LATEST reading of each indicator, each dated; it does not change with the chosen week. Averages and the chosen period are in the graph caption and the inspection card.",
                   "FLOATING LABEL (24 Nov 2026): one line, placed by the approved Consistency rule (above the point; otherwise below; otherwise beside), with one label's height kept clear above and below the scale. Where that rule would give up and use the top of the chart — a closely packed zigzag line — the label stays at its point, above or below, leaning left or right, where it covers the fewest neighbouring points; it never covers its own point or leaves the chart.",
                   "The one Coach card is fixed sentences about the chosen metric for the chosen week, or the chosen day in Days view: the average and how many readings, and whether it is higher or lower than the week before when both weeks hold at least three readings; otherwise it says there is not enough data. No readiness, no diagnosis, no cause.",
                   "A source is never called connected when it is not: an indicator that is off says 'Not connected'; one that is on with nothing stored says so.",
                   "In Cyclift Lab the readings are synthetic and their source reads 'Demo data'. Lab reads nothing from Apple Health.",
                   "INTERACTION MAP — Home circle → Recovery. Back → Home. Weeks/Days switch. Metric switch. Point → floating label and inspection card (another point replaces both; the same point clears both; horizontal drag moves them). "
                   "View recovery details → the existing Recovery page. Measure row → its recent readings in place, then Open recovery details → the existing Recovery page. Readings and sources → what is stored and from where.",
                   "NESTED SCREEN STILL TO REVIEW: the existing Recovery page (also opened from Home's Sleep row and Key metrics rows — items 7 and 12–14 of the Home review)."],
        rejected=["A recovery percentage or readiness score (standing since 12 Nov 2026; restated 23 Nov 2026, 19:55).", "Several metrics on one shared axis."],
        commits="Corrections: b993d9c7, ad00ea20. First implementation becbfdc8 (models, shared kit, screen, Lab fixtures); 441b4f01 and af9a2443 (tighter sleep scale, less empty room above the line). Branch ios/lab. Not in any TestFlight build. Production (build 216 interface) is not changed.",
        stages=[('Approved design', 'YES — UI/UX approved and locked', 'Owner, 28 Nov 2026, 19:59: Dashboard v2 (check 66) with seven minor refinements.'),
                ("Implemented in code", "YES — awaiting review", "Commit af9a2443."),
                ("Compiled", "YES — Cyclift Lab", "Check 64 (run 45227865589, commit d90e2f86). The redesigned main-app target has not been built at this commit."),
                ("Simulator-verified — corrections of 24 Nov 10:22", "FUNCTIONAL YES — Cyclift Lab (Obsidian, iPhone 15 Pro); approval pending",
                 "Focused check 66, run 45345940287, commit 20356cfd (code ad00ea20), 2 of 2 passed; the whole Recovery check re-ran on this commit. "
                 "HEADER: each of the three latest readings carries its day; no chosen week is named; choosing a week does not change the header; how many readings an average rests on is in the card. "
                 "LABELS: every sleep week (8) and day (7), every resting-HR week (8) and four HRV weeks have a one-line label that is inside the chart, at its column, and placed above, below or beside its point — none at the top of the chart. The card names the source and time of a day's reading. "
                 "USUAL RANGE: all three rows state 'your usual range' with the range and the number of readings it rests on. In check 65 (run 45340821126, code b993d9c7) the one-source athlete with six sleep readings showed 'No usual range yet' and never 'your usual range'; that check and the no-data check passed there and were not re-run on ad00ea20. "
                 "Everything verified in check 64 passed again. Earlier: check 65 FAILED on this check — the label of one HRV week was placed at the top of the chart because the Consistency rule found no free place in a zigzag line; the shared rule now keeps the label at its point, with a logic test. "
                 "Logic: 5 dashboard tests pass (no range is stated for two earlier readings; the label stays at its point); full suite 628 tests, 0 failures, 5 skipped at b993d9c7 (not re-run on ad00ea20, whose own tests pass). "
                 "NOT exercised: drag across the graph, larger text, other themes, VoiceOver, the redesigned main app, real Apple Health readings."),
                ("Simulator-verified — first implementation", "FUNCTIONAL — superseded by the corrections above",
                 "Focused check 64, run 45227865589, commit d90e2f86 (code af9a2443), 3 of 3 passed. 'Consistency history' athlete with eight weeks of demo readings: the header shows each latest reading with its unit and no percentage; every one of the eight week points shows 'Avg …' with 'n of 7 nights' in a floating label inside the chart at its point; the Coach card follows the chosen week; the same point clears the selection. "
                 "Days: each day shows its value with 'Demo data' and the time, or 'No reading' with no value; the Coach card and the inspection card follow the chosen day and name the source. Resting HR is drawn and labelled in bpm and HRV in ms, each on its own scale, and the Coach card follows the chosen metric. View recovery details opens the existing Recovery page and returns. "
                 "Rows show the latest reading, usual range and source with no score; the sleep row expands to its recent readings with their source and opens the existing Recovery page; Readings and sources names the source and states that no score is calculated; the Home circle reads the same afterwards and shows no percentage. "
                 "ONE SOURCE ONLY (sleep, ten days): sleep has its readings; a week before they begin says 'No reading'; resting HR and HRV say 'No reading' in the header, HRV's graph says 'No HRV readings yet', its row says 'Not connected'. "
                 "NO MEASUREMENTS: 'No recovery measurements', a written empty graph, the Coach card says there is nothing to describe, all three rows 'Not connected' with no figure. "
                 "Earlier: in check 62 (code becbfdc8) the one-source check passed; the main Recovery check FAILED on an error in the check itself — it pressed an already chosen day again, which clears it as approved, then read the week's text; the check was corrected with its reason; the no-data check failed before reaching either dashboard (onboarding did not leave the Welcome screen at launch — the known intermittent issue, cause unproven). Check 63 was cancelled before it started: its commit did not compile (a half-applied edit), corrected in af9a2443. "
                 "Logic: 4 dashboard tests pass (no reading is ever zero; each metric on its own scale; no percentage; truthful summaries). Full suite 628 tests, 0 failures, 12 skipped, at becbfdc8 — NOT re-run after the scale change, whose focused tests pass. "
                 "NOT exercised: drag across the graph, larger text, other themes, VoiceOver, the redesigned main app, and real Apple Health readings on a device."),
                ("Physically verified on iPhone", "NO", "Not run on a physical iPhone. Real Apple Health readings have not been seen in this dashboard.")],
        visual_verification='APPROVED by the owner on 28 Nov 2026, 19:59 from the simulator screenshots of focused checks 65 and 66 (Review Package 1). The refinements are drawn as a reference and are not built, so no simulator screenshot of them exists.',
        functional_verification="Lab simulator: check 66, as listed.",
        remaining=['APPROVED REFINEMENTS NOT YET BUILT: usual-range status beneath each latest reading; removal of the two links to the older page; label obstruction handling. Implementation has not been requested (UI approval does not authorise it). The no-readings state has not been re-captured since check 64.',
                 "REVIEW PACKAGE 1 (28 Nov 2026) — RECOMMENDED, awaiting the owner: approve dashboard v2 (check 66) as final with the one-line floating label; remove the two links to the older Recovery page and retire that page (its 'Today — Train as planned' line would then be shown nowhere — the owner's decision). No drawing of a Recovery page was ever made; no picture of the Home v2 prototype's recovery sheet was found.", "Owner's final approval of the refinements.",
                   "For the owner's decision: the floating label is now one line (value and day or week); the source, the time and the number of readings moved to the inspection card directly below. In a closely packed zigzag line the label, kept at its point, can cover a neighbouring point.",
                   "The Lab one-source athlete now has six sleep readings (was ten) so that the 'No usual range yet' state can be seen.",
                   "All data is read from Apple Health; there is no separate 'device-measured' or 'estimated' kind to distinguish. WHOOP and Garmin are not integrated.",
                   "Readings older than 90 days are not kept by the app.",
                   "Not verified: drag inspection, larger text, other themes, VoiceOver, physical iPhone, real Health data, the redesigned main-app target."],
        images=[('H04_ap_recovery_approved.png', 'APPROVED AND LOCKED (28 Nov 2026). Simulator screenshots of focused checks 65 and 66, and — last column — a DRAWN REFERENCE of the approved refinements, which are not built.'),
                 ('H04_p1_1_versions.png', "REVIEW PACKAGE 1 (28 Nov 2026) — FOR THE OWNER'S DECISION, NOT APPROVED. Every Recovery version as complete pages: the older Recovery page (check 88), dashboard v1 (check 64, direction accepted), dashboard v2 (check 66, recommended)."),
                ('H04_p1_2_corrections_label.png', 'REVIEW PACKAGE 1 — first screens before and after, the two-line and one-line floating label, the one-source state, the no-readings state.'),
                ('H04_H06_p1_together.png', 'REVIEW PACKAGE 1 — Home, Recovery Dashboard, Sleep & Wellness (mockup) and the older Recovery page side by side.'),
                ("H04_r2_recovery_before_after.png", "REFINEMENTS FOR APPROVAL — NOT YET APPROVED. Complete pages before (check 64) and after (check 66), Weeks and Days. The two were captured a day apart, so the demo readings shown for a given day differ."),
                ("H04_r2_recovery_baseline_states.png", "REFINEMENTS FOR APPROVAL. Left: 'your usual range' with the readings it rests on. Right: six sleep readings — 'No usual range yet' (check 65)."),
                ("H04_r2_rec-1-weeks.png", "AS REFINED — complete page, Weeks (check 66)."),
                ("H04_r2_rec-2-days-selected.png", "AS REFINED — complete page, Days (check 66)."),
                ("H04_r2_rec-3-metric-expanded.png", "AS REFINED — complete page, sleep row expanded (check 66)."),
                ("H04_r2_rec-4-partial.png", "AS REFINED — complete page, one source, too few readings for a usual range (check 65)."),
                ("H04_rec-1-weeks.png", "SUPERSEDED BY THE REFINEMENTS (direction accepted from this version, 24 Nov). Weeks, sleep, last week selected. Complete page. iPhone 15 Pro simulator, Obsidian, Cyclift Lab, check 64, demonstration athlete with synthetic readings ('Demo data')."),
                ("H04_rec-2-days-selected.png", "SENT FOR REVIEW — NOT APPROVED. Days, a day selected."),
                ("H04_rec-3-metric-expanded.png", "SENT FOR REVIEW — NOT APPROVED. Sleep row expanded with its recent readings."),
                ("H04_rec-4-partial.png", "SENT FOR REVIEW — NOT APPROVED. Readings from one source for one metric only."),
                ("H04_rec-5-no-readings.png", "SENT FOR REVIEW — NOT APPROVED. No recovery measurements.")],
        history=[('28 Nov 2026, 19:59', "'Package 1 — Final UI/UX Approval': Dashboard v2 from focused check 66 approved as the official Recovery Dashboard design and locked, with seven minor refinements; no further review cycle. Older Recovery page to be retired only when both replacement interfaces are implemented; 'Train as planned' not carried forward. No calculations, medical rules, storage, integrations or production changes at this stage.", 'IN FORCE — recorded'),
                 ('28 Nov 2026, 12:38', "'Remaining UI/UX Review Workflow': the audit is accepted as the progress reference; every remaining screen is reviewed by the standard comparison method (approved reference, all earlier versions, current working screen, recommended existing version, necessary refinements; historical designs recovered, never recreated; no new alternatives unless existing ones are materially inadequate); eleven review packages in a fixed order; Package 1 is Recovery Dashboard and Sleep & Wellness, presented together. Stop after the boards and recommendations.", "IN FORCE — Package 1 presented, awaiting the owner's selection"),
                 ("24 Nov 2026, 10:22", "Design direction ACCEPTED; final approval pending corrections: label the date of the latest readings in the header and keep averages and the chosen period in the inspection card; audit the personal baseline behind 'Inside your usual range' and show it only when a real, sufficiently supported baseline exists; anchor the floating labels to the chosen point by the approved Consistency placement rules. No redesign.", "IN FORCE"),
                 ("23 Nov 2026, 19:55", "Shared design direction approved: Recovery built on the approved Consistency Dashboard design system — compact summary of available observations, Weeks / Days, one selectable metric on its own scale with a floating label, inspection card, one Coach card, recovery measure rows, expandable sources; no synthetic recovery score, no diagnosis. Implementation and final visual sign-off pending.", "IN FORCE")],
    ),
    dict(
        number=13, id="APP-05", name="Home › Daily Training Overview (Day page)",
        location="Main app · Home › any day of the weekly calendar (item 4 of the Home review). The same page is opened by the Trends graph, the Weekly overview, and 'View <weekday>' in the Consistency and Training Mix dashboards.",
        approved_on="25 Nov 2026, 19:21 — APPROVED AND LOCKED: the Day Page Performance Comparison from check 76, commit 3128c381, as the current UI/UX and workflow baseline. Workflow approved 25 Nov 01:41; table requested 11:26; first requested 24 Nov 22:42.",
        status="APPROVED AND LOCKED (owner, 25 Nov 2026, 19:21) — the Day Page Performance Comparison exactly as in focused check 76, commit 3128c381 (code 26259d1d), is the current UI/UX and workflow baseline. Not to be modified without the owner's authorization. The approval is of the design and workflow as simulator-verified in Cyclift Lab; wider regression, accessibility, main-app integration and physical-iPhone verification remain OUTSTANDING and the approval is not evidence of them.",
        reference="CANONICAL DESIGN: the implementation screenshots of focused check 76 (iPhone 15 Pro simulator, Obsidian, Cyclift Lab, commit 3128c381, code 26259d1d, synthetic athletes), approved by the owner on 25 Nov 2026 at 19:21. Origin: the owner's written requirements of 24 Nov (22:42, 23:51) and 25 Nov (01:41, 11:26). No drawing exists.",
        wording=[("Step headings, in order", "1 Current workout · 2 Previous comparable workout · 3 Performance changes · 4 Coach's explanation · 5 Daily health metrics"),
                 ("1", "Planned <prescription> / Recorded <recording> — or 'Not done yet', 'Not recorded — missed', 'Not recorded — skipped', 'Not planned — recorded outside the plan'"),
                 ("2", "<date> · <session> / its measured values / why it was chosen ('Most recent recorded endurance session', 'Most recent full body session with 3 of these exercises', 'Most recent ride of similar length (within a quarter)') — or 'No earlier comparable ride is recorded.'"),
                 ("3", "<measure> · change / 'Planned … · Previous … · Now …' · strength: '1 up · 1 down · 1 unchanged', 'Exercise by exercise', each exercise opening to Sets, Reps, Top load, Volume · cycling: Duration, Distance, Average power, Average heart rate, Average cadence, 'Time in zones — Shown as recorded; not judged'"),
                 ("4", "FROM YOUR RECORDS · NOT WRITTEN BY AN AI MODEL, then fixed sentences built from the figures, e.g. 'Compared with Mon 16 Nov: average power was 6 W higher and average heart rate was 2 bpm higher. More power for no more heart rate, or the same power for less, is the favourable direction.'"),
                 ("5", "Sleep · Resting heart rate · HRV · Soreness, each with its value, source and time, or 'No reading this day' / 'Not connected' / 'Not yet' / 'Not answered in a session review' · 'Steps, Water and Energy are not collected by Cyclift yet. No health score is calculated.'"),
                 ("Buttons", "Start (today) · Results · Move · 'View workout' for a session of a later day"),
                 ("Empty days", "Rest day · Free day ('Nothing is scheduled for this day. It is not a rest day of your recurring week.') · Before this plan started · No plan yet"),
                 ("Recurring week", "Shown only where it differs: 'Your recurring Wednesday has strength · 20 min; this week's plan differs.'")],
        design=["One card per session, in a fixed numbered order; the day's health card below all sessions. Dashboard cards, type and colours of the approved Home-circle dashboards.",
                "Detail is behind disclosures: exercises, time in zones and the history graph open on request.",
                "A change is shown by colour AND a symbol AND words: green ↗, red ↘, grey = (unchanged) or – (not comparable).",
                "The history graph appears only with at least three comparable recorded sessions; a point shows its date and measurement and leads to its session."],
        mandatory=["GREEN / RED RULES (audited 24 Nov 2026, 23:51). Like for like, or neutral. STRENGTH EXERCISE: the same exercise and the same number of completed sets; green = higher top load with reps not lower, or the same load with more reps; red = lower top load with reps not higher, or fewer reps at the same load; neutral = a different number of sets, load and reps moving in opposite directions, a load the coach lowered for a return after a break, or a reported effort two or more points higher for a 'better' result (lower for a 'worse' one). SESSION VOLUME: coloured only when every shared exercise was itself comparable and none moved the other way. CYCLING: only between two rides of the same planned session type, within a quarter in length, with reported effort within one point where both were reviewed; green = more average power with heart rate not higher, or less heart rate at no less power; red = the reverse; power or heart rate missing in either ride = neutral. Sets, duration, distance, cadence and time in zones are never judged. 'Unchanged' = within 2 W, 2 bpm, 0.5 kg of volume. The margins (two effort points, a quarter in length, the tolerances) were set by the implementer and await the owner's confirmation.",
                   "These are display rules. They are not training-load, fitness or physiological conclusions, and the page states none.",
                   "PREVIOUS COMPARABLE WORKOUT. Strength: the most recent earlier detailed session of the same focus that holds at least one of the exercises, else the most recent with any of them. Cycling: the most recent earlier ride that completed a planned session of the same type; for an unplanned ride, the most recent ride of similar length — shown, never coloured.",
                   "AVAILABLE TODAY (model audit): strength sets, reps, load per set → top load and volume; cycling duration, distance, average and normalized power, average and max heart rate, average cadence, seconds in seven zones, each only when the recording measured it; sleep, resting heart rate and HRV, one reading per day from Apple Health; soreness only as an answer in a session review.",
                   "MISSING BACKEND DEPENDENCIES: steps, water and daily energy are not collected anywhere; soreness is not a daily reading; running, swimming and every other roster activity has no recording, so no comparison component exists for them — the page says so and shows nothing in their place.",
                   "PRESERVED: Start, Results, Move and the session's own page (with Move to today and Skip) use the same actions as before; real records, session history and the approved Home are untouched. The page reads records only and never changes the plan.",
                   "'VIEW WORKOUT' (owner, 23:51): a planned session of a later day cannot be started today, so its button reads 'View workout' and opens the session's page. Applied on this page and on the Weekly overview rows, in the redesigned app only.",
                   "INTERNAL MESSAGES (owner, 23:51): the stored 'Migration v2 …' notes are no longer shown to the athlete in the redesigned app (the planned-session page and two places on the strength log page). The notes remain stored for diagnosis. Other screens have not been audited for technical text.",
                   "REST DAY / FREE DAY: an unscheduled day today or later that is not a rest day of the recurring week is titled 'Free day'. The earlier 'Your week' line, which showed the recurring setup beside a different actual plan, is replaced by a note shown only where the two differ.",
                   "Lab demonstration data: the 'Day · comparisons' athlete has synthetic loads that change between sessions and rides with power and cadence; 'Day · first sessions' has nothing recorded before this week."],
        rejected=[],
        commits="Proposed revision: 04496774, d7b94de8, 6f563bb9 (app code); check corrections d69f723e. Branch ios/lab. Not in any TestFlight build. Production (build 216 interface) is not changed.",
        stages=[("Approved design", "YES", "Owner, 25 Nov 2026 19:21: approved and locked from check 76, commit 3128c381."),
                ("Implemented in code", "YES — redesigned app only", "Code 26259d1d."),
                ("Compiled", "YES — Cyclift Lab", "Checks 70 and 72. The redesigned main-app target has not been built at this commit."),
                ("Simulator-verified", "YES — functional, Cyclift Lab (Obsidian, iPhone 15 Pro); visual review pending",
                 "Focused check 73, run 45483471654, commit a24410f8 (app code 6f563bb9, unchanged since check 72), 1 of 1 PASSED — every requirement listed below, including Results, and View workout opening the session page with Move to today and Skip and no migration text. The screenshots presented to the owner are those of check 72, taken from the same app code. Focused check 72, run 45475407197, commit f56124d2 (code 6f563bb9): the check FAILED on two of its own expectations while the app behaved as intended in its screenshots — it compared the Results button's spoken label ('View results') with the visible word, and looked for 'Move to today' by an exact button name it does not carry. Both expectations were corrected with their reasons (d69f723e); check 73 re-ran the same app code and passed. Every other requirement of check 72 passed: planned and recorded kept apart; the previous comparable session named with its date; completed strength counted '1 up · 1 down · 1 unchanged' with squat favourable, row unchanged and bench press unfavourable, each exercise opening to sets, reps, load and volume; planned strength with nothing recorded, no result counted and the button 'View workout'; the completed ride with average power favourable, heart rate unchanged, cadence and duration never judged, zones and the history graph behind disclosures, a history point showing its date and measurement and leading to its session; the unplanned ride never coloured, its note saying heart rate was not measured; two activities on one day as two cards, the missed ride described as missed; the first-ever session with no previous record and no history graph; a rest day with its stored readings; a day without readings saying so; Free day and Rest day told apart; no migration text on the session page. "
                 "Earlier: check 70 (run 45464421192, commit b5957e28, code 04496774) passed 1 of 1 before the corrections; its screenshots showed two wrong statements (a note saying neither power nor heart rate was measured when power was; a missed ride described as 'not done yet'), both corrected. Check 71 was cancelled by the workflow when check 72 was queued — not evidence. "
                 "Logic: 5 Day-page tests pass on 6f563bb9, including the like-for-like rules. NOT run: the full logic suite, the full Lab regression, the dashboards' own checks on this commit, the redesigned main app. NOT exercised: larger text, other themes, VoiceOver, drag on the history graph, the Weekly overview's 'View workout' button, a session in progress, the no-plan and before-plan days."),
                ("Simulator-verified — presentation refinement of 25 Nov 01:41", "YES — functional, Cyclift Lab (Obsidian, iPhone 15 Pro); visual decision pending",
                 "Focused check 75, run 45501314750, commit 212425a8 (code eb266168), 1 of 1 passed. The card leads with the key results: strength — one line per exercise (squat favourable, row unchanged, bench press unfavourable) and volume, which reads 'Not comparable' in grey when exercises moved in opposite directions; cycling — average power and average heart rate as previous → now, a difference within tolerance reading 'Similar (+2 bpm)'. Details and History are closed by default and, opened, still give exercise by exercise (each opening to sets, reps, top load and volume), every other figure, time in zones, the full reasoning, and the history graph whose points show date and measurement and lead to their session. The previous-session link opens that record and returns; Results, View workout, Move and the session page work as before. One short sentence under 'Coach's explanation · from your records'. Health is one row of three readings with missing ones marked. A planned session shows 'Shown once this session is recorded.' and no result. "
                 "Earlier: check 74 (run 45494403118, commit 702f09c8, code ea69eb24) FAILED on one point — for a ride outside the plan the sentence read 'it was a different kind of ride', loose wording, and the check expected a different sentence; the wording was corrected to 'they were not the same planned session' and the expectation corrected with its reason. Logic: 6 Day-page tests pass on eb266168. The comparison rules are unchanged since check 73. NOT run: full logic suite, full Lab regression, redesigned main app. NOT exercised: larger text, other themes, VoiceOver."),
                ("Simulator-verified — comparison table (the approved state)", "YES — visual and functional, Cyclift Lab (Obsidian, iPhone 15 Pro)",
                 "Focused check 76, run 45568710322, commit 3128c381 (code 26259d1d), 1 of 1 passed. STRENGTH (Tue 17 Nov): rows Goblet squat 24 kg → 25 kg +1 kg (favourable), Dumbbell row 16 kg → 16 kg Same (unchanged), Dumbbell bench press 20 kg → 18 kg −2 kg (unfavourable); the selector shows Reps with 'reps', Sets with 'sets' (the same number of sets is unchanged, never an improvement) and Volume in kg, where the bench press row is unfavourable and the 'All shared exercises' total is NOT judged because exercises moved in opposite directions. CYCLING (Mon 23 Nov): rows Power, Heart rate, Duration, Distance, Cadence, each with previous, current, change and its unit; power favourable, heart rate unchanged within tolerance, duration, distance and cadence never judged; the ride outside the plan is entirely grey. UPCOMING: the third column is headed 'Planned', no change is stated and none is judged. Both tables lie within the screen width. Details, time in zones, the reasoning, the history graph and its points, the previous-session link, Results, View workout and the session page all still work. The check no longer assumes which weekday it runs on. Logic: unchanged since check 75 (6 Day-page tests). NOT run: full logic suite, full Lab regression, redesigned main app. NOT exercised: larger text, other themes, VoiceOver."),
                ("Physically verified on iPhone", "NO", "Not run on a physical iPhone, and not seen with a real athlete's records.")],
        visual_verification="APPROVED by the owner on 25 Nov 2026, 19:21, from the check 76 screenshots (commit 3128c381). Obsidian, iPhone 15 Pro simulator, Cyclift Lab only.",
        functional_verification="Lab simulator: check 73 passed 1 of 1 on app code 6f563bb9, as listed.",
        remaining=["OUTSTANDING — wider regression: the full Lab regression and the full logic suite have not been run on this code; the dashboards' own checks were not re-run on it.",
                   "OUTSTANDING — accessibility: larger text sizes, VoiceOver order and labels, High Contrast and the other four themes.",
                   "OUTSTANDING — main-app integration: the redesigned main-app target has not been built or run with this page; production keeps its earlier Day page.",
                   "OUTSTANDING — physical iPhone: nothing on this page has been run on a device or seen with a real athlete's records.",
                   "TABLE SPECIFICATION (approved): four columns that always fit the card — the name takes the remaining width; Previous, Current and Change are fixed and right-aligned; rows divided by hairlines; header in small grey type. Strength: a four-part selector (Top load · Reps · Sets · Volume, opening on Top load) above the table; one row per exercise; on Volume a last row 'All shared exercises'. Cycling: rows Power, Heart rate, Duration, Distance, Cadence. Every value with its unit; 'Same' for no change; a dash where nothing can be stated. Before a session is recorded the third column is headed 'Planned'. Change is green with ↗ or red with ↘ only where the comparison rules establish it; otherwise grey with = (unchanged) or – (not judged).",
                   "INTERACTIONS (approved): calendar day or 'View <weekday>' → this page; title row → the recorded workout or the session's page; action button → Start (today), Results, Move, or 'View workout' for a later day; previous-workout row → that record; selector → the table's measure; Details → each exercise in full (opening to sets, reps, top load, volume), other figures, time in zones and the reasoning; History → graph, point → date and value, link → that session. The page reads records only.",
                   "RECORD — FINAL VISUAL APPROVAL PENDING — the comparison table (owner, 25 Nov 2026, 11:26): strength as exercises × Previous / Current / Change with a selector Top load · Reps · Sets · Volume; cycling as measures × the same columns (Power, Heart rate, Duration, Distance, Cadence); every value with its unit; green only for a demonstrable improvement, red for a demonstrable decline, grey for unchanged, unknown or inconclusive; current and previous workout above, Coach's explanation directly below; history, details, previous-session links, health and all actions kept; no sideways scrolling on the iPhone 15 Pro. Measurement data and comparison rules unchanged. Implemented in code 26259d1d; awaiting the owner's visual review.",
                   "For the owner's view: on an upcoming workout the third column is headed 'Planned' and holds the prescription; grey rows still show their raw difference (for example '– +5 min'); the before and after screenshots were taken on different days, so the demo health readings differ.",
                   "RECORD — VISUAL REFINEMENT PENDING (owner, 25 Nov 2026, 01:41), presentation only: the five sections kept in order; the important results first; exercise comparisons and history collapsed by default; green and red only where established, neutral otherwise; a shorter Coach explanation without technical wording; compact health metrics with missing data identified; every drill-down, history, previous-session link, Results and session action preserved; the visual simplicity of the approved Home. Implemented in code eb266168 and presented with before / after screenshots; awaiting the owner's visual decision.",
                   "Owner's confirmation of the comparison margins (effort, ride length, tolerances).",
                   "The 'Start' wording for later days is changed only in the redesigned app's Day page and Weekly overview rows; Plan and the production app keep theirs.",
                   "Sport-specific comparison components for running, swimming and other activities: not built — they need recording or import first.",
                   "Steps, water, daily energy and a daily soreness entry: not collected.",
                   "Icons are still cycling or strength only (INT-01).",
                   "The page is long for a day with two sessions; nothing is hidden, detail is behind disclosures."],
        images=[("H05_r3_table-strength.png", "APPROVED DESIGN — as implemented (the AFTER columns; the BEFORE column is the superseded version). Completed strength day with an improved, an unchanged and a declined exercise: before (check 75), the table on Top load, the table on Volume (check 76). Complete pages, iPhone 15 Pro simulator, Obsidian, Cyclift Lab, synthetic data."),
                ("H05_r3_table-cycling.png", "APPROVED DESIGN — as implemented (the AFTER columns; the BEFORE column is the superseded version). Completed cycling day: before and after; the second ride is outside the plan and entirely grey."),
                ("H05_r3_table-upcoming.png", "APPROVED DESIGN — as implemented (the AFTER columns; the BEFORE column is the superseded version). Upcoming workout: before and after."),
                ("H05_r2_before-after-strength.png", "SUPERSEDED BY THE COMPARISON TABLE (design history). Completed strength day: before (check 72), after in its default view, and after with Details opened (check 75). Complete pages, iPhone 15 Pro simulator, Obsidian, Cyclift Lab, synthetic data."),
                ("H05_r2_before-after-cycling.png", "SUPERSEDED BY THE COMPARISON TABLE (design history). Completed cycling day: before, after in its default view, and after with Details and History opened."),
                ("H05_r2_before-after-upcoming.png", "SUPERSEDED BY THE COMPARISON TABLE (design history). Upcoming workout: before and after."),
                ("H05_day-1-strength-done.png", "FIRST PRESENTATION — workflow approved from this version (25 Nov 01:41); visual design superseded by the refinement. Completed strength workout with a favourable, an unfavourable and an unchanged exercise; the first exercise opened. Complete page, iPhone 15 Pro simulator, Obsidian, Cyclift Lab, check 72 (code 6f563bb9), synthetic data."),
                ("H05_day-2-planned-strength.png", "FIRST PRESENTATION — workflow approved from this version (25 Nov 01:41); visual design superseded by the refinement. Planned strength workout before completion, button 'View workout'."),
                ("H05_day-3-cycling.png", "FIRST PRESENTATION — workflow approved from this version (25 Nov 01:41); visual design superseded by the refinement. Completed cycling workout beside a comparable ride, zones and history opened; an unplanned ride below it, never coloured."),
                ("H05_day-4-two-activities.png", "FIRST PRESENTATION — workflow approved from this version (25 Nov 01:41); visual design superseded by the refinement. Two different activities on one day: strength done, the ride missed."),
                ("H05_day-5-first-ever.png", "FIRST PRESENTATION — workflow approved from this version (25 Nov 01:41); visual design superseded by the refinement. First-ever workout: no previous record."),
                ("H05_day-6-rest-health.png", "FIRST PRESENTATION — workflow approved from this version (25 Nov 01:41); visual design superseded by the refinement. A rest day with its recorded health readings."),
                ("H05_day-7-no-health.png", "FIRST PRESENTATION — workflow approved from this version (25 Nov 01:41); visual design superseded by the refinement. A day with no health data available."),
                ("H05_before-after.png", "BEFORE (the current Day page, check 69) and AFTER (proposed, check 72), the same day."),
                ("H05_controls.png", "WORKING CONTROLS. Results opening the recorded ride; 'View workout' opening the session's page with Move to today and Skip and no migration text; a free day.")],
        history=[("25 Nov 2026, 19:21", "APPROVED AND LOCKED: the Day Page Performance Comparison from check 76, commit 3128c381, as the current UI/UX and workflow baseline. Wider regression, accessibility, main-app integration and physical-iPhone verification stay listed as outstanding. Not to be modified without authorization. Next screen: Home → Sleep.", "IN FORCE"),
                 ("25 Nov 2026, 11:26", "Performance comparison to become a clean, compact table rather than stacked lines, within the approved workflow: strength — exercises as rows, Previous / Current / Change as columns, a selector for Top load, Reps, Sets and Volume, each with its unit; cycling — the same matrix with Power, Heart rate, Duration, Distance and Cadence, adapted to the athlete's sport; green demonstrably positive, red demonstrably negative, grey unchanged, unknown or inconclusive; current and previous workout above, Coach explanation immediately below; history, details, links, health and all functionality kept; compact on the iPhone 15 Pro with no sideways scrolling; measurement data, comparison rules and approved screens unchanged. Final visual approval pending the owner's review.", "IN FORCE"),
                 ("25 Nov 2026, 01:41", "WORKFLOW AND UNDERLYING FUNCTIONALITY APPROVED: the Day page's five sections in their order. FINAL VISUAL DESIGN NOT YET APPROVED. Presentation-only refinement requested: prioritise the important results; collapse detailed exercise comparisons and history by default; evidence-based green and red with neutral where unreliable; a shorter Coach explanation with no internal technical wording; compact health metrics with missing data clearly identified; all drill-downs, interactive history, previous-session links, Results and session actions preserved; the visual simplicity of the approved Home. Before / after full-page screenshots for a completed strength day, a completed cycling day and an upcoming workout. No change to approved screens or production.", "IN FORCE — workflow approved; visual refinement pending"),
                 ("24 Nov 2026, 23:51", "Three points before presentation: 'View workout' instead of Start wherever Start does not begin recording; no athlete-visible migration, debugging or internal technical messages (diagnostics kept internally); green and red only where improvement or decline can be established for a comparable workout type, exercise, reps, sets and available effort, otherwise neutral. Hierarchy Current workout → Previous comparable workout → Performance changes → Coach explanation → Daily health metrics to be immediately clear. No full regression, no production change. The Day page stays unapproved until the owner's visual review.", "IN FORCE — implemented, awaiting review"),
                 ("24 Nov 2026, 22:42", "Proposed Daily Training Overview requested: performance comparison as the main feature of each session, in the order current workout, previous comparable workout, performance comparison, Coach's analysis, daily health metrics; green / red / neutral never by direction alone; strength exercise by exercise; cycling duration, power, heart rate, cadence and zones; truthful empty states for sports without recording; planned, actual and previous kept separate; an expandable history graph; existing controls preserved; the 'Your week' contradictions fixed; rest day and free day told apart; Start on a future session verified. To be recorded as a proposed revision and not marked approved.", "IN FORCE — implemented, awaiting review"),
                 ("24 Nov 2026, 18:29", "Home review moved to item 4: the weekly calendar and day-selection interactions. Complete destination screens, previous implementation, references and a functional audit presented (check 69) before any code change.", "NOTE")],
    ),
    dict(
        number=14, id="APP-06", name="Home › Sleep & Wellness — UI/UX APPROVED AND LOCKED · NOT IMPLEMENTED",
        location="Main app · Home › the Sleep row (item 7 of the Home review). Today that row opens the existing Recovery page.",
        approved_on='28 Nov 2026, 19:59 — UI/UX APPROVED AND LOCKED: the refined mockups of 25 Nov 2026, 20:12, including the five views presented on 28 Nov, with twelve minor refinements needing no further approval cycle. Direction approved 25 Nov 2026, 20:11.',
        status='UI/UX APPROVED AND LOCKED (owner, 28 Nov 2026, 19:59) — main dashboard; 7-, 30- and 90-day periods; two-measure comparison graph; selected-day and selected-week inspection; morning and evening journal; All measures expanded view with own-scales and normalised modes; Readings and sources; journal editing, export and deletion presentation; empty and partially completed states; one Coach card; the urgent-care presentation as a reusable UI component. NOT IMPLEMENTED: every image is a design mockup with illustrative data. Journal storage, calculations, medical rules and integrations are NOT approved and sit in the functional backlog. Not to be reopened unless a material UI/UX conflict is identified.',
        reference="The owner's written design direction of 25 Nov 2026 (19:21). No earlier Sleep & Wellness design sheet was found. Interaction reference: the approved Consistency and Recovery dashboards.",
        wording=[("Objective", "Help athletes understand how sleep, recovery, training, energy, headaches, stress and daily habits relate over time: a short daily health journal, interactive trends and evidence-based Coach observations. Not only a sleep-duration screen."),
                 ("A · Graph (top)", "7 / 30 / 90 days. Sleep duration, energy, headache severity, mental stress, muscle soreness; plus resting heart rate, HRV, training duration / load, water and caffeine where available. Filters to show or hide measures. A selected point shows date, value, unit and the day's other measures; a compact inspection card beneath the graph follows the selection. Different units are never misleadingly plotted on one scale: suitable axes, an explicitly labelled normalised view, or one measure at a time with optional overlays."),
                 ("B · Journal", "Morning and Evening entries. Last night's sleep (hours and minutes); energy, headache severity, mental stress, muscle soreness (sliders 0–10); water (litres); caffeine (milligrams); waking tiredness (woke up tired / became tired later); headache location (forehead / temples / behind eyes / back of head / other) and timing (morning / afternoon / evening) only when a headache is reported. To consider: bedtime, wake time, sleep interruptions, sleep quality, training intensity. Short; unanswered is never zero."),
                 ("C · Sources", "Connected services where actually available and permitted: sleep duration and timing, resting heart rate, HRV, steps and activity, recorded workouts and training duration. Manual entries are never shown as device-measured. Every value has a source and time, reachable without crowding the default view. No fabricated data outside identified Lab scenarios."),
                 ("D · Coach", "One compact card in the approved dashboard style. Associations as hypotheses to investigate — shorter sleep with low energy; headaches after poor sleep; more training with more soreness; higher stress with disrupted sleep; late caffeine with changed sleep timing or duration; persistent morning tiredness despite adequate sleep. Only when the athlete's own data supports the statement; otherwise it says more observations are needed. No causation, no diagnosis, never presented as AI-generated."),
                 ("E · Training", "Connected to the athlete record and workout history; training days, rest days and durations can be inspected beside symptoms; sport-extensible without inventing recording. Journal entries never change training automatically; any Coach-proposed adjustment follows the existing approval and safety policy."),
                 ("F · Safety and privacy", "No diagnosis. Concerning symptoms (a sudden, extremely severe headache; new neurological symptoms; severe blood-pressure elevation with concerning symptoms) lead to urgent-medical-care guidance, not routine training advice. Health and symptom entries are sensitive: local persistence, user access, permission boundaries and deletion are defined before implementation. Lab stays synthetic and isolated."),
                 ("G · Visual", "Obsidian. Graph prominent on top, journal below, concise insights under the relevant information, approved dock and navigation kept, easy first screen with optional detail."),
                 ("H · Workflow", "Review before building: three-column comparison; mockups of the default week, Morning journal, Evening journal, a selected point, and no measurements; mockups clearly told apart from simulator screenshots. Implementation only after the owner's visual approval, then focused checks and before / after simulator screenshots in Cyclift Lab. Approved screens are not changed to implement it.")],
        design=["PROPOSED (mockups): title 'Sleep & wellness'. Graph card: 7 / 30 / 90 days; measure chips; ONE primary measure on its own left axis with at most one overlay on a labelled right axis (the caption names both units); small ride and strength marks under each day. Tapping a point shows a label at the point and an inspection card listing every measure of that day with 'Measured · source · time', 'Entered by you · time' or 'Recorded in Cyclift', plus 'Open day' (the approved Day page) and 'Edit this day's journal'.",
                "PROPOSED: 'Today's journal' card under the graph with the state of the Morning and Evening entries and one action. Journal as its own page with a Morning | Evening selector. Morning: sleep prefilled from the connected source when one exists (labelled, changeable), bedtime and wake time, times woken, how you woke, energy, soreness, headache. Evening: energy, stress, headache (location and timing appear only when above zero), tiredness, water, caffeine and last caffeine time, and today's training read from the records.",
                "PROPOSED: a slider that has not been touched reads 'Not answered' and is drawn differently from zero.",
                "PROPOSED: one Coach card 'COACH · FROM YOUR RECORDS' with the observation and, beneath it, what it rests on; an empty state when there is too little data."],
        mandatory=["OWNER'S FINAL UI/UX APPROVAL (28 Nov 2026, 19:59) — twelve minor refinements: 1 a compact latest-night sleep summary above the graph: latest recorded sleep duration, seven-day average, personal sleep target if configured, source. 2 Keep it compact so the graph is not pushed down unnecessarily. 3 Manual and measured sleep entries kept separately. 4 Morning and evening entries optional. 5 Unanswered is distinct from an entered zero. 6 The journal stays quick; additional symptom questions appear conditionally. 7 At most two measures on the main graph, with clearly identified axes, units and series. 8 All measures is a dedicated, approved expanded analytical view belonging to Sleep & Wellness. 9 Shared day selection across measures. 10 The normalised view is clearly labelled a comparison against personal history, not a wellness score. 11 The same underlying sleep, resting heart rate and HRV measurements as Recovery and Key Metrics. 12 One compact Coach card. SYMPTOM SAFETY: the urgent-care presentation and interruption state is accepted as a UI/UX component, reusable for other clinically concerning symptoms, not hardcoded to headaches. Clinical triage rules are NOT finalised or validated in the design phase: exact medical wording, triggering symptoms, escalation criteria and suppression of training advice require qualified clinical review in the functionality phase. Urgent guidance must not depend on the athlete completing or saving the journal. No additional medical screening questionnaires in this UI review. PURPOSE: sleep, subjective wellbeing, lifestyle factors and their relationship with training.",
                 "APPROVED DECISIONS, 25 Nov 2026, 20:11. (1) Structure kept: interactive graph, Today's Journal, one Coach card, Readings and Sources. (2) Morning and Evening entries clearly clickable, each showing Saved, Not started or Partially completed. (3) The graph is simple by default: no more than two measures, on properly labelled axes; more measurements through filters and an expanded view; points interactive. (4) Manual entries stored securely in the athlete's existing profile, with editing, deletion of an individual entry, deletion of the whole journal, and backup / export where supported. (5) Manual and device-measured sleep values are both preserved, each with its original source and timestamp; one never silently overwrites the other. (6) At least seven days of paired observations before an association is suggested; observations labelled tentative; correlation never presented as causation or as a medical diagnosis. (7) Appropriate urgent-care guidance when concerning headache symptoms are reported. (8) Existing Recovery and Health measurements are reused, not duplicated. (9) Morning / Evening journal completion indicators — and NO wellness score. (10) The approved Obsidian visual language and bottom dock preserved. Other approved screens are not to be modified.",
                   "HOW THE REFINED MOCKUPS SHOW THEM: journal rows as tappable cards with a status chip and chevron; 'Saved' = every question shown was answered, 'Partially completed' = saved with some unanswered, 'Not started' = nothing saved; two small marks under each day of the graph (morning, evening), filled when saved; caption 'Two measures at most' with 'Filters' and 'All measures' for the expanded view; the Morning entry shows the measured sleep with its source and time and a separate 'Your own entry' kept beside it; the Coach card says how many paired days exist against the seven needed, and a statement that qualifies carries a TENTATIVE mark and what it rests on; a short question follows a reported headache and, answered Yes, shows urgent-care guidance and withholds training advice; 'Delete entry' on a day, and edit, delete and export under Readings and sources.",
                   "EXISTING TODAY (audit): sleep duration, resting heart rate and HRV are read from Apple Health as one reading per day with source and time, kept 90 days. Recorded rides and strength sessions with their durations exist. A post-session check-in holds effort, pain level and area.",
                   "NOT EXISTING — needed before this can work: a journal store (morning and evening entries per day, each answer optional, each with its entry time and 'entered by you'); energy, headache, stress, soreness as daily entries; water and caffeine; bedtime, wake time and interruptions (Apple Health sleep timing is not read today); steps; the association rules for the Coach card and the minimum number of observations each needs; the wording and thresholds of the safety notice; deletion and export of journal entries.",
                   "STILL TO BE SETTLED AT VISUAL REVIEW: the exact urgent-care wording and the question that triggers it (proposed in mockup 6); which symptoms beyond headache, if any, get the same handling; the layout of the expanded 'All measures' view and the Readings and sources panel, which are described but not drawn.",
                   "REUSABLE: the dashboard kit of the approved Consistency, Training Mix and Recovery pages (chart with point selection and floating label, period selector, cards, inspection card, Coach card, disclosures); the readings log and its source labels; the approved Day page as the 'Open day' destination; the Lab scenario mechanism for synthetic data."],
        rejected=[],
        commits="None. Nothing is implemented.",
        stages=[('Approved design', 'YES — UI/UX approved and locked (mockups)', 'Owner, 28 Nov 2026, 19:59: refined mockups with five additional views and twelve minor refinements.'),
                ("Implemented in code", "NO", "Not started; waits for approval."),
                ("Compiled", "NO", ""),
                ("Simulator-verified", "NO", "The images are design mockups."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification='APPROVED by the owner on 28 Nov 2026, 19:59 from the refined mockups and the five additional views (Review Package 1). The approved set (H06_ap_1, H06_ap_2) adds refinement 1, the latest-night summary above the graph, which the owner has not separately viewed and need not unless it materially changes the design. No simulator screenshot exists.',
        functional_verification="None — not implemented.",
        remaining=['NOT IMPLEMENTED; implementation has not been requested. Functional dependencies are in release/FUNCTIONAL_DEVELOPMENT_BACKLOG.md section 3a (journal store; sleep target setting; sleep timing from Apple Health; association rules; usual range for entered values; clinical review of the urgent-care component). The Home Sleep row keeps opening the older Recovery page until Sleep & Wellness is built.',
                 "REVIEW PACKAGE 1 (28 Nov 2026) — RECOMMENDED, awaiting the owner: the refined mockups of 25 Nov as the base, completed by the five new views (30 days, 90 days, All measures, normalised view, Readings and sources). Still the owner's to settle: the urgent-care wording and whether other symptoms get the same handling. Current destination of the Sleep row captured in check 88 (run 46122974856, request commit 0f5ea21b, passed): it opens the older Recovery page.", "Owner's visual decision on the mockups and the open decisions listed above.",
                   "The 'existing' column shows the Recovery page from an older main-app run on a small iPhone with no readings; a current Cyclift Lab screenshot of that page will be taken as the 'before' when implementation is authorised.",
                   "30- and 90-day views, the 'More' measures, the normalised view and the sources panel are described but not drawn."],
        images=[('H06_ap_1_dashboard.png', 'APPROVED AND LOCKED (28 Nov 2026) — DESIGN MOCKUPS, illustrative data, not implemented. Dashboard with the latest-night summary: 7 days, a day selected, 30 days, 90 days, nothing recorded, Readings and sources opened.'),
                 ('H06_ap_2_journal_measures.png', 'APPROVED AND LOCKED (28 Nov 2026) — DESIGN MOCKUPS, illustrative data, not implemented. Journal (morning, evening), the reusable urgent-care component, All measures on own scales and against personal history.'),
                 ('H06_p1_1_versions.png', "REVIEW PACKAGE 1 (28 Nov 2026) — FOR THE OWNER'S DECISION, NOT APPROVED. Home's Sleep row and its destination today (older Recovery page, check 88), the first mockup (direction approved), the refined mockups (recommended base)."),
                ('H06_p1_2_journal.png', 'REVIEW PACKAGE 1 — the daily journal, first and refined mockups, and the concerning-headache state.'),
                ('H06_p1_3_new_views.png', "REVIEW PACKAGE 1 — PROPOSED DESIGN MOCKUPS drawn new for this review, illustrative data, not implemented: 30 days, 90 days, All measures on their own scales, the normalised view against the athlete's usual range, Readings and sources opened."),
                ("H06_r2_sleep_refined_mockups.png", "REFINED DESIGN MOCKUPS — NOT SIMULATOR SCREENSHOTS, NOT IMPLEMENTED, AWAITING VISUAL APPROVAL. Default dashboard; Morning journal; Evening journal; graph inspection; no data; a concerning headache reported. Illustrative values."),
                ("H06_sleep_three_columns.png", "COMPARISON BOARD. Left: the owner's requirements. Middle: the existing destination (Recovery page; main-app run 241, older commit, small iPhone, no readings). Right: DESIGN MOCKUP of the proposed default dashboard — not implemented, not approved."),
                ("H06_sleep_proposed_mockups.png", "FIRST MOCKUPS — direction approved from these (25 Nov 20:11), superseded by the refined set. Default dashboard with a week recorded; Morning journal; Evening journal; a selected point with its inspection card; nothing recorded. Illustrative values.")],
        history=[('28 Nov 2026, 19:59', "'Package 1 — Final UI/UX Approval': the refined mockups of 25 Nov 20:12 with the five additional views approved and locked, with twelve minor refinements; no further review cycle. Urgent-care presentation accepted as a reusable UI component; clinical rules deferred to qualified review in the functionality phase. Navigation fixed: Recovery ring → Recovery Dashboard; Sleep row → Sleep & Wellness; the approved Home layout is not modified.", 'IN FORCE — recorded'),
                 ('28 Nov 2026, 12:38', "'Remaining UI/UX Review Workflow': the audit is accepted as the progress reference; every remaining screen is reviewed by the standard comparison method (approved reference, all earlier versions, current working screen, recommended existing version, necessary refinements; historical designs recovered, never recreated; no new alternatives unless existing ones are materially inadequate); eleven review packages in a fixed order; Package 1 is Recovery Dashboard and Sleep & Wellness, presented together. Stop after the boards and recommendations.", "IN FORCE — Package 1 presented, awaiting the owner's selection"),
                 ("25 Nov 2026, 20:11", "OVERALL UI/UX DIRECTION APPROVED subject to ten refinements: structure kept; clickable Morning / Evening entries with Saved, Not started or Partially completed; at most two measures by default with filters and an expanded view; manual entries stored securely in the existing profile with edit, individual and full deletion, and backup / export where supported; manual and measured sleep both preserved with source and timestamp; at least seven days of paired observations before a tentative association, never causation or diagnosis; urgent-care guidance for concerning headache symptoms; existing Recovery and Health measurements reused; completion indicators but no wellness score; Obsidian and the dock preserved. Refined default, Morning, Evening, inspection and no-data screens to be prepared for visual approval before implementation. Other approved screens not to be modified.", "IN FORCE — refined mockups presented, awaiting visual approval"),
                 ("25 Nov 2026, 19:21", "Next screen: Home → Sleep. Full design direction for a Sleep & Wellness dashboard given (graph, daily journal, sources, Coach insights, relationship to training, safety and privacy, visual design, workflow). Review before building: three-column comparison and mockups of five states; wait for visual approval before implementing; approved screens not to be changed; every approved decision to be recorded in this report.", "IN FORCE")],
    ),
    dict(
        number=15, id="APP-07", name="Home › Key Metrics › Resting Heart Rate — UNDER REVIEW",
        location="Main app · Home › Key metrics › Resting HR (item 12 of the Home review). Today the Resting HR, HRV and Sleep rows all open the one shared Recovery page; the FTP row switches to the Progress tab.",
        approved_on="NOT APPROVED. Review requested by the owner on 25 Nov 2026 (20:21); audit, full-page comparison and a proposed layout presented; awaiting the owner's visual decision. Nothing is implemented.",
        status="UNDER REVIEW — PROPOSAL PRESENTED, NOT APPROVED, NOT IMPLEMENTED. The proposed screens are design mockups, not simulator screenshots. Review order set by the owner: Resting HR, then HRV, then Sleep, then FTP and other sport-specific performance metrics.",
        reference="No approved design of a Resting Heart Rate page exists. Visual-language reference named by the owner: the approved Consistency and Training Mix dashboards and the Recovery dashboard (whose own final approval is still separate).",
        wording=[("Existing page", "Title 'Recovery'. A 'Today' card ('Train as planned' / 'Make today's session easier' / 'Train as planned — and notice how it feels' / 'Training is on hold') with 'Based on' lines; then one card each for Sleep, Resting heart rate and HRV: latest value, source · time · freshness, '52 bpm, inside your usual 49–57 bpm over 23 days.', a 14-day bar chart, 'Last 14 days · 12 with a reading'; a closing note that no recovery score is computed and readings are not medical advice."),
                 ("Proposed page (mockup)", "Title 'Resting heart rate'. Latest reading with day, time and source, and 'Inside / Above / Below your usual range · 49–57 bpm' or 'No usual range yet · 5 of the 7 earlier readings needed'. Graph: 7 days | 30 days | 90 days; 'Resting heart rate in bpm · one reading a day · a dash marks a day without a reading'. Inspection card for the chosen day. 'COACH · FROM YOUR RECORDS'. 'Your usual range … Your own middle range, not a medical reference.' A 'Sleep & wellness — Open' row. 'Readings and sources'.")],
        design=["PROPOSED (mockups): header with the latest reading; one graph of one measure on its own bpm scale with the athlete's usual range as a shaded band; a day without a reading is a dash on the baseline, never zero; selectable points with a label at the point; an inspection card with that day's reading, its comparison with the range, that night's sleep, the previous day's training and 'Open day'; ONE Coach note; a 'Your usual range' card; one row to Sleep & wellness; 'Readings and sources' as a disclosure.",
                "PROPOSED states drawn: default 30 days; a point selected; too few readings for a usual range; no readings (not connected); the sources panel opened."],
        mandatory=["AUDIT OF THE EXISTING DESTINATION (code and check 77). CONTROLS: Back; 'Open Connections' only when there are no readings. Nothing on the charts can be selected and there is no period choice. NAVIGATION: Home › Key metrics › Resting HR, HRV or Sleep, and Home's Sleep row, all open this one page; the Recovery dashboard's 'View recovery details' opens it too. DATA: one reading per indicator per day read from Apple Health, with the source Apple Health names and the sample time, kept 90 days; resting heart rate cannot be entered by hand. HISTORY SHOWN: the last 14 days as bars. BASELINE: the athlete's own readings of the 28 days before the latest reading, at least 7 of them; the middle half widened; the latest reading is inside, below or above it. FRESHNESS: a reading older than a day is labelled and not used as today's.",
                   "EXISTING COACH LOGIC ON THIS PAGE (rules-based, not AI): the 'Today' card gives TRAINING ADVICE from the readings — two fresh readings outside the usual range: 'Make today's session easier' (shorten the session or drop one zone); one outside: 'Train as planned — and notice how it feels'; all inside: 'Train as planned'; no fresh reading: says so; training on hold from the health check: says so. It changes no plan and states that one day's readings are not a diagnosis. FOR THE OWNER'S DECISION: whether a Key metrics page keeps this advice. The proposed layout does not carry it: its one Coach note describes the readings and draws no health or training conclusion.",
                   "DEFECT SEEN IN THE EXISTING PAGE (check 77): the value labels above the bars are cut off ('7 h…', '50…').",
                   "DATA DISTINCTIONS TO PRESERVE: measured (Apple Health, with source and time) · source not recorded (older readings saved before the source was kept) · missing (no reading; never zero) · not today's (older than a day, labelled with its age). Manual entry of resting heart rate does not exist and is not proposed. No reading and no medical conclusion is fabricated.",
                   "INTEGRATION WITH SLEEP & WELLNESS (requirement): one set of records. This page, the Recovery pages and Sleep & wellness all read the same stored readings; none creates or edits them. This page is the single-measure view (history, usual range, sources); Sleep & wellness is the multi-measure view with the journal and associations. Each links to the other; neither repeats the other's features — no journal here, no per-measure baseline panel there.",
                   "OUTSTANDING INTEGRATION REQUIREMENTS: decide the fate of the shared Recovery page once Resting HR, HRV and Sleep have their own destinations (kept as an overview, or retired); where Home's Sleep row goes (Sleep & wellness, as approved in direction) versus the Key metrics Sleep row; the relationship to the Recovery dashboard, whose final visual approval is still separate; the same page pattern for HRV and Sleep; FTP and other sport-specific performance metrics as a different kind of page."],
        rejected=[],
        commits="None for this screen. Capture-only check de922bc4 (no app code changed).",
        stages=[("Approved design", "NO — proposal awaiting the owner's visual decision", "Mockups presented 25 Nov 2026."),
                ("Implemented in code", "NO", "Not started; waits for approval."),
                ("Compiled", "NO", ""),
                ("Simulator-verified", "EXISTING PAGE CAPTURED ONLY", "Focused check 77, run 45653454881, commit e59b21ed: the Resting HR, HRV and Sleep rows each opened the Recovery page and its complete page was captured (Cyclift Lab, Obsidian, iPhone 15 Pro, demo readings). The check then FAILED at the FTP row through an error in the check itself — it matched a different button whose label contains 'FTP' — so the FTP destination and the no-readings state were not captured; to be corrected when FTP is reviewed. The first attempt of this run found no runner and was cancelled in the queue."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification="NOT APPROVED. Comparison and mockups presented for the owner's decision.",
        functional_verification="None for the proposal — not implemented.",
        remaining=["Owner's visual decision on the proposed layout, and on whether training advice stays on this page.",
                   "The 'previous' image is the same page in the main app from an older run on a small iPhone without readings; the page's code has not changed since 10 Nov 2026, so previous and current are one design.",
                   "Then, in order: HRV, Sleep, FTP and other sport-specific performance metrics."],
        images=[("H07_rhr_comparison.png", "COMPARISON BOARD. 1: the approved Home (no approved Resting HR design exists). 2: previous — the Recovery page, main-app run 241. 3: current — the complete Recovery page that Resting HR opens today (check 77, simulator). 4: DESIGN MOCKUP of the proposed page — not implemented, not approved."),
                ("H07_rhr_proposed_mockups.png", "DESIGN MOCKUPS — NOT SIMULATOR SCREENSHOTS, NOT IMPLEMENTED, NOT APPROVED. Default 30 days; a point selected; no usual range yet; no readings; readings and sources opened. Illustrative values.")],
        history=[("25 Nov 2026, 20:21", "Home → Key Metrics review begun: all four clickable rows in order — Resting HR, HRV, Sleep, FTP — starting with Resting Heart Rate only. Find the existing destination; show any approved reference beside the previous and current implementations as complete iPhone 15 Pro pages; audit controls, navigation, data sources, history and Coach logic; propose a refined screen in the language of the approved dashboards (interactive historical graph, selectable points, period inspection, one Coach note, baseline comparison, source details); keep measured, manual, missing and unverified data distinct; show the integration with Sleep & Wellness without duplication; approved Home and locked screens unchanged. No implementation before the owner's visual decision.", "IN FORCE — presented, awaiting decision")],
    ),
    dict(
        number=16, id="APP-08", name="Key Metrics hub and Choose four for Home",
        location="Main app · Home › Key metrics. A hub of 16 metrics in four categories, each tile opening its own detail screen; Home keeps four compact, customizable Key Metrics.",
        approved_on="27 Nov 2026, 19:22 — APPROVED AND LOCKED: the Key Metrics hub and 'Choose four for Home' as shown in focused check 81 (app code 22d7cc15). Design direction approved 27 Nov 11:40; further decisions 13:20; carousel refinement requested 15:26.",
        status="APPROVED AND LOCKED (owner, 27 Nov 2026, 19:22) — the Key Metrics hub (four swipeable category rows) and 'Choose four for Home' exactly as shown in focused check 81, app code 22d7cc15. The approved design and functionality are preserved; no change without the owner's approval. The approval is of the design and workflow as simulator-verified in Cyclift Lab; it is not evidence of the outstanding verification listed below. The individual metric pages are as built and simulator-checked in check 80 and were not changed by the refinement. Production is unchanged; no TestFlight upload.",
        reference="Owner's direction of 26 Nov 2026 (02:33). Visual language: the approved Obsidian dashboards (Consistency, Training Mix) and bottom dock. The Resting Heart Rate proposal (APP-07) is the pattern for a Heart & recovery detail screen.",
        wording=[("The sixteen metrics", "HEART & RECOVERY: Resting Heart Rate, HRV, Blood Oxygen (SpO₂), Respiratory Rate. SLEEP & WELLNESS: Sleep Duration, Sleep Stages, Daily Energy, Stress & Soreness. ACTIVITY & PERFORMANCE: Daily Steps, Active Calories, Heart Rate Zones, Strength Progression. ADVANCED INSIGHTS: Recovery Readiness, Training Strain, Recovery vs. Strain, Personal Baselines."),
                 ("Hub (mockup)", "Title 'Key metrics'. 'On Home · 4 of 4' with 'Edit'. Four category headings, each with 'n of 4 collected'; Advanced insights is marked 'NOT AVAILABLE YET' with 'These stay off until each has a researched definition that you have approved. Nothing is estimated in the meantime.' A tile without data shows a dash and the reason: 'Not collected yet', 'Needs the journal', 'Apple Health not connected', 'No score is calculated'."),
                 ("Detail screen (mockup)", "'Latest' value and unit; day, time and source; comparison line; '7 days | 30 days | 90 days'; 'Tap a point to inspect that day'; 'COACH · FROM YOUR RECORDS'; 'Compared with your usual'; expandable rows such as 'About this measure' and 'Readings and sources'.")],
        design=["APPROVED HUB (check 81): title 'Key metrics'; an 'On Home · n of 4' line with Edit; four category rows — Heart & recovery, Sleep & wellness, Activity & performance, Advanced insights — each headed with 'n of 4 available' and swiping sideways through exactly four cards, about one and a half in view, with four position dots beneath. Card: icon, short title, value with unit, one short status; a small house icon marks a metric shown on Home; without data a dash and a short true reason. Under Advanced insights: 'Readiness and strain are not calculated: Cyclift shows no score it cannot stand behind.' Sources, times and detailed comparisons are on each metric's own page.",
                "APPROVED 'CHOOSE FOUR FOR HOME' (check 81): 'n of 4 chosen'; four slots naming the choice; 'Tap a metric to add it to Home or take it off.'; per category only the metrics that can be chosen, as rows with their value and a tick; metrics without a value named in one line ('No value yet · …' / 'Nothing to choose yet · …'); 'Also available': FTP and Weight; a fifth choice is refused with 'Four are chosen. Untick one to choose another.'; 'Your choice is kept with your Cyclift data, so it is in your backup and your export.'",
                "INTERACTION MAP — Home › Key metrics › 'See all' → hub. Back → Home. Swipe a row sideways → that row's next cards and dots only; vertical scrolling is unaffected. Card → that metric's own page; Back → hub. Edit → Choose four for Home; row → adds or removes the metric (at most four); Back → hub, whose Home line and house icons follow; Home's Key metrics rows follow the choice and keep it after the app is reopened. The hub reads records only.",
                "SUPERSEDED (design history): the two-column grid of tiles with source lines and an 'ON HOME' mark (check 80), and the chooser that listed every metric with those without a value greyed out.",
                "Detail pattern, the same on every metric (as built, check 80): large current value and unit · source and timestamp · personal baseline or comparison · one interactive graph (7 / 30 / 90 days, selectable points, a day without a reading drawn as a dash, never zero) · ONE Coach card that only describes the records · expandable metric-specific information.",
                "Drawn details: HRV (point selected); Sleep duration; Strength progression (exercise and measure choosers); Recovery readiness (explicitly unavailable — no value, no graph, what is needed before it can be switched on, and the three existing readings shown separately, not combined).",
                "Drawn empty states: hub with nothing connected; HRV not connected; Blood oxygen not collected by Cyclift; Sleep duration with no nights; Strength progression with no sessions.",
                "COLOUR: health readings are neutral (inside / above / below the athlete's own range, no green or red). Green or red appears only on Strength progression, under the comparison rules already approved for the Day page."],
        mandatory=["CAROUSEL REFINEMENT — APPROVED 27 Nov 2026, 19:22 (owner's request of 15:26; app code 22d7cc15). HUB: the two-column grid is replaced by four rows, one per category, each swiping sideways through exactly four cards with about one and a half cards in view and four position dots beneath. CARD: icon, short title, the value with its unit, one short status; a small house icon marks a metric shown on Home; the whole card opens the metric's page; without data a dash and a short true reason. Sources, times and detailed comparisons are no longer on the hub; they remain on each metric's page. CHOOSE FOUR FOR HOME: 'n of 4 chosen', four slots naming the choice, then only the metrics that can be chosen as rows; metrics without a value are named in one line per category. UNCHANGED: the 16 metrics, the four categories, data sources, every metric page, graphs, Coach explanations, where the Home choice is stored, the limit of four, and the Home layout. AS APPROVED, for the record: the strength card's status is coloured under the approved strength comparison rule (red here: top load 2 kg lower); in the nothing-recorded state the chooser still lists the four default Home metrics so they can be taken off; the fifth-refused capture shows the top of the page only.",
                   "OWNER'S FURTHER DECISIONS (27 Nov 2026, 13:20). WEIGHT is an optional Home metric alongside FTP, without changing the 16-metric catalogue. The HOME SELECTION is part of backup, restore and export, and existing choices are preserved during updates. HEART RATE ZONES stays unavailable until actual heart-rate-zone calculations are supported; power zones are never substituted. The 90-DAY view keeps weekly averages, clearly labelled, with the underlying records open to inspection. Do not lock the UI or move to the next screen before the owner has reviewed the screenshots.",
                   "AS BUILT (app code 170c4d66). HOME: 'See all' beside the Key metrics heading; nothing else changed; the existing row destinations are kept (Resting HR, HRV, Sleep and Weight open the Recovery page, FTP opens Progress); a row the athlete adds opens its own page. HUB: 16 tiles in four categories. WORKING PAGES on existing records: Resting heart rate, HRV, Sleep duration (7 and 30 days daily, 90 days as 13 weekly averages; usual-range band; selectable points with a label and an inspection card; a chosen week lists the stored readings behind its average; readings and sources); Strength progression (per exercise; top load, reps, sets, volume; previous and current; the Day page's comparison rule); Personal baselines (the three existing ranges; no score); Stress & soreness (soreness answers from session reviews only). PAGES WITHOUT A SOURCE: Blood oxygen, Respiratory rate, Sleep stages, Daily energy, Daily steps, Active calories, Heart rate zones, Recovery readiness, Training strain, Recovery vs. strain — a dash, the reason, no graph. CHOOSE FOUR FOR HOME: any metric with a value, plus FTP and Weight; stored in the athlete's settings (additive, optional field), so the stored record, its backup copy and the export carry it; without a choice Home is exactly as before.",
                   "DIFFERENCES FROM THE MOCKUPS, for the owner's review: Heart rate zones is an unavailable page (stored ride zones are power zones whenever a power meter was used); 90 days shows weekly averages; Sleep duration has no link to the Sleep & wellness journal because the journal is not built; the Recovery readiness page no longer lists other readings (no unnecessary links); Personal baselines writes the sleep range in hours ('6.5–8.1 h') while the Sleep duration page writes it as a duration — same values, two formats, left unchanged for the owner's decision.",
                   "OWNER'S DECISIONS (27 Nov 2026, 11:40). 1 FTP: stays in Performance Settings and is an optional Home metric; existing FTP functionality is not removed and FTP does not replace one of the 16. 2 HUB NAVIGATION: a subtle 'See all' control beside the approved Home 'Key metrics' heading — the ONLY Home layout adjustment authorised. 3 PERSONAL BASELINES: activated as a dashboard of the existing sleep, resting-HR and HRV personal ranges; no invented score, no medical interpretation. 4 STRENGTH PROGRESSION: exercise-specific; top load, reps, sets and volume with previous and current values and the approved green / red / neutral rules. 5 DEDICATED PAGES: each metric opens its own functional dashboard; unnecessary links to other features removed; existing navigation preserved until replacement destinations are verified. 6 HOME PERSONALISATION: the athlete selects four Home metrics from the available measurable metrics, with FTP as an additional eligible option; existing selections preserved, sensible defaults. 7 DATA AVAILABILITY: build on actual available measurements first; other metrics show honest unavailable states; no readiness, strain or health score is invented. 8 PRIVACY: no additional Apple Health permission is requested and no new data collection is activated without separate approval. The four categories and their 16 metrics stay exactly as proposed.",
                   "OWNER'S REQUIREMENTS (26 Nov 2026, 02:33): four compact, customizable Key Metrics on Home without overcrowding or redesigning the approved Home; all 16 metrics in four clearly separated categories; every tile clickable with a dedicated detail screen and no unnecessary links to unrelated features; one consistent dashboard design; colour only where a favourable or unfavourable reading is justified; missing information never shown as zero; reuse existing HealthKit readings, strength history, charts, Coach components and approved navigation; no fabricated measurements; no unvalidated scores or medical interpretations — Advanced metrics stay explicitly unavailable until researched, defined and approved; approved Resting HR, HRV, Sleep and other directions stay intact unless a specific change is approved; Obsidian visual language and bottom dock preserved.",
                   "WHAT CYCLIFT CAN SUPPLY TODAY (code audit, app commit e59b21ed). AVAILABLE NOW: Resting Heart Rate, HRV and Sleep Duration (one Apple Health reading a day with source and time, kept 90 days, own usual range from the previous 28 days); Strength Progression (recorded strength history and the approved Day-page comparison rules); Heart Rate Zones (time in zone is stored per recorded ride only — not for other activities and not as a daily total). PARTLY: Stress & Soreness (soreness exists only as an answer in a session review; stress is not collected). NOT COLLECTED — NEW WORK AND NEW APPLE HEALTH PERMISSIONS: Blood Oxygen, Respiratory Rate, Daily Steps, daily Active Calories (energy is read per imported workout only), Sleep Stages (only total time asleep is kept). WAITS FOR THE SLEEP & WELLNESS JOURNAL (APP-06, not built): Daily Energy, Stress. NOT DEFINED: all four Advanced insights.",
                   "ADVANCED INSIGHTS stay unavailable: no Recovery Readiness, Training Strain or Recovery vs. Strain figure is calculated or shown. This keeps the standing rule that no synthetic recovery percentage is created.",
                   "No approved screen is changed by this proposal: Home (APP-01), Consistency, Training Mix, Day page and the Sleep & Wellness direction are untouched."],
        rejected=[],
        commits="App code 170c4d66 (ios/lab): 8d9776b9 hub, pages and Home choice; 170c4d66 Weight, stored choice, weekly records. Checks: 830c0cfe (check correction), 540ea9f7 (request for check 80). PROPOSED REFINEMENT: app code 22d7cc15 (carousels and simpler chooser); 547737cd (request for check 81).",
        stages=[("Approved design", "YES", "Owner, 27 Nov 2026 19:22: approved and locked as shown in focused check 81 (app code 22d7cc15). Direction 11:40; further decisions 13:20; refinement requested 15:26."),
                ("Implemented in code", "YES — redesigned app (Cyclift Lab)", "App code 22d7cc15 (ios/lab), on 170c4d66. Production UI is not reached by it."),
                ("Compiled", "YES — Cyclift Lab", "Focused check 81, run 45991430962, request commit 547737cd. The redesigned main-app target has not been built at this commit."),
                ("Simulator-verified — metric pages and first hub (check 80)", "YES — focused check only", "Focused check 80 PASSED on iPhone 15 Pro, Obsidian, Cyclift Lab demo data: all 16 tiles open their own correctly titled page; no page without a source shows a figure or a graph; day, week and session points can be chosen; a chosen week lists its readings; the Home choice changes Home and is still there after the app is reopened without restoring the athlete. Earlier runs: check 78 (run 45962023557) failed on three lines of the check itself that read a system flag the row does not expose — corrected with the reason written in the check; check 79 (run 45967945081) passed on the earlier code. NOT verified: larger text, other themes, VoiceOver, the redesigned main app, full Lab regression, Weight with a reading (logic test only). Of the mockup comparison, only the two 'current' images are simulator screenshots (focused check 77, run 45653454881, commit e59b21ed)."),
                ("Simulator-verified", "YES — visual and functional, Cyclift Lab (Obsidian, iPhone 15 Pro); focused check only", "THE APPROVED STATE. Focused check 81 PASSED (run 45991430962, request commit 547737cd, app code 22d7cc15) on iPhone 15 Pro, Obsidian, Cyclift Lab demo data: four cards in each category; each row starts at '1 of 4' with the first card whole, the second at the edge and the third off-screen; swiping one row moves only that row and its dots; each row reaches '4 of 4' with the last card fully in view; all sixteen cards open their own correctly titled page and pages without a source show a dash and no graph; the chooser refuses a fifth, a change reaches Home and is still there after the app is reopened without restoring the athlete; the nothing-recorded athlete sees dashes only. The check itself ran about 50 minutes, well over the 15-minute target for a focused check. NOT verified: larger text, other themes, VoiceOver, tap-target measurement, the redesigned main app, full Lab regression, physical iPhone."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification="APPROVED by the owner on 27 Nov 2026, 19:22, from the check 81 screenshots (app code 22d7cc15). Obsidian, iPhone 15 Pro simulator, Cyclift Lab only.",
        functional_verification="Lab simulator: focused check 81 (hub, sixteen destinations, chooser, persistence) and focused check 80 (metric pages), as listed. Logic tests on Linux: KeyMetricsTests 8 of 8 on 22d7cc15. No physical-iPhone check.",
        remaining=["OUTSTANDING — accessibility: larger text sizes, VoiceOver order and labels, High Contrast and the other four themes; tap-target sizes were not measured.",
                   "OUTSTANDING — main-app integration: the redesigned main-app target has not been built or run with the hub; production keeps its existing interface.",
                   "OUTSTANDING — wider regression: the full Lab regression and the full logic suite have not been run on 22d7cc15; the metric pages were last checked on 170c4d66 (check 80) and their files are unchanged since.",
                   "OUTSTANDING — physical iPhone: nothing here has been run on a device or seen with a real athlete's Apple Health readings; swiping feel and the row's resting positions are simulator-only.",
                   "OUTSTANDING — Weight as a Home metric with a real reading: logic-tested only. An older build (216) would ignore a stored Home choice. There is no in-app restore from an export.",
                   "FOR A LATER DECISION: the sleep range is written in hours on Personal baselines and as a duration on the Sleep duration page; Sleep duration has no link to the Sleep & wellness journal (not built); the fate of the shared Recovery page that Home's Resting HR, HRV and Sleep rows still open (see APP-07).",
                   "A half-visible card cuts its status line at the screen edge; the 'fifth refused' capture shows the top of the page only.",
                   "The focused check takes about 50 minutes (target 15) and should be split before routine use.",
                   "Ten metrics need a data source before their pages can show anything: Blood oxygen, Respiratory rate, Sleep stages, Daily energy, Daily steps, Active calories, Heart rate zones (real heart-rate zones), Recovery readiness, Training strain, Recovery vs. strain. New Apple Health permissions need separate approval and a privacy review; the Advanced insights need researched, approved definitions."],
        images=[("H08_r3_sim_1_hub_before_after.png", "APPROVED DESIGN — as implemented (the AFTER columns; BEFORE is the superseded grid). SIMULATOR. Complete hub: before (check 80, two-column grid); after with every row at its start; after with every row at its end (check 81)."),
                ("H08_r3_sim_2_positions_empty.png", "APPROVED DESIGN — as implemented. SIMULATOR, check 81. One row swiped while the others stay; the hub after the Home choice changed; the complete hub for an athlete with nothing recorded."),
                ("H08_r3_sim_3_choose_four.png", "APPROVED DESIGN — as implemented (the AFTER columns; BEFORE is superseded). SIMULATOR. 'Choose four for Home': before (check 80); after; a fifth refused (top of page only); FTP swapped for Strength; nothing recorded (check 81)."),
                ("H08_r3_sim_4_home.png", "APPROVED — Home with the athlete's choice. SIMULATOR, check 81. Home is unchanged by the refinement: before the choice, after choosing Strength, and after closing and reopening the app."),
                ("H08_r2_sim_1_home_hub_choice.png", "SUPERSEDED FOR THE HUB AND CHOOSER (design history); Home images still current. SIMULATOR, check 80. Home before the choice ('See all' is the only change), Home after it, Home after reopening the app; the grid hub; the earlier 'Choose four for Home'; after the change."),
                ("H08_r2_sim_2_supported_pages.png", "SIMULATOR, check 80. Complete pages: Resting heart rate (a day chosen), HRV, Sleep duration, Strength progression, Personal baselines."),
                ("H08_r2_sim_3_interaction.png", "SIMULATOR, check 80. 7 days; 90 days labelled WEEKLY AVERAGES; a week chosen with the readings behind its average; readings and sources opened; strength by volume with a session chosen; a second exercise."),
                ("H08_r2_sim_4_unavailable_pages.png", "SIMULATOR, check 80. Stress & soreness; Blood oxygen; Heart rate zones (unavailable, power zones not substituted); Recovery readiness (no score)."),
                ("H08_r2_sim_5_empty_states.png", "SIMULATOR, check 80, athlete with nothing recorded (its hub and chooser images are the superseded versions). Hub; Resting heart rate; Strength progression; Personal baselines; Choose four."),
                ("H08_km_hub_comparison.png", "COMPARISON. 1: current approved Home (simulator, check 77). 2: the Recovery page that three Key Metrics rows open today (simulator, check 77). 3–5: DESIGN MOCKUPS — the proposed hub, the hub with no data, and 'Choose four for Home'. Not implemented, not approved."),
                ("H08_km_detail_screens.png", "DESIGN MOCKUPS — NOT SIMULATOR SCREENSHOTS, NOT IMPLEMENTED, NOT APPROVED. One detail screen per category: HRV, Sleep duration, Strength progression, Recovery readiness (unavailable). Illustrative values."),
                ("H08_km_empty_states.png", "DESIGN MOCKUPS — NOT IMPLEMENTED, NOT APPROVED. Empty states: HRV not connected; Blood oxygen not collected; Sleep duration with no nights; Strength progression with no sessions.")],
        history=[("26 Nov 2026, 02:33", "Key Metrics design direction: a hub with four categories of four metrics each (Heart & Recovery, Sleep & Wellness, Activity & Performance, Advanced Insights); four compact customizable Key Metrics on Home; every tile clickable with a dedicated, consistent detail screen; colour only where justified; missing never zero; reuse existing readings and components; no unvalidated scores or medical interpretation; Advanced metrics explicitly unavailable until researched, defined and approved; approved directions kept intact. First deliverable: an iPhone 15 Pro design comparison of the hub and one detail screen per category with empty states, recorded as a proposal, with no change to approved production screens before the owner's visual decision.", "IN FORCE"),
                 ("27 Nov 2026, 11:40", "Key Metrics hub design direction and the consistent detail-screen pattern APPROVED with eight decisions (FTP optional on Home; a 'See all' control as the only Home adjustment; Personal Baselines activated from existing ranges; exercise-specific Strength Progression; dedicated pages without unnecessary links, existing navigation kept until replacements are verified; four selectable Home metrics; honest unavailable states; no new Apple Health permissions). Implement the hub and the currently supported metric pages in Cyclift Lab; provide full-page iPhone 15 Pro simulator screenshots before final visual approval. No production change and no TestFlight upload without approval.", "IN FORCE"),
                 ("27 Nov 2026, 13:20", "Further decisions: Weight as an optional Home metric alongside FTP; the Home selection in backup, restore and export and preserved during updates; Heart rate zones unavailable until real heart-rate-zone calculations exist, power zones never substituted; 90-day weekly averages kept, clearly labelled, with the underlying records open to inspection. Verify that all 16 tiles open their correct pages, the supported graphs are interactive, the four Home selections persist and unavailable metrics never show invented values; send the complete screenshots. Do not lock the UI or proceed to the next screen before the owner's review. Production and TestFlight unchanged.", "IN FORCE — implemented, awaiting the owner's visual review"),
                 ("27 Nov 2026, 15:26", "Redesign the Key Metrics hub to feel cleaner, more elegant and less crowded: four horizontal swipeable carousels, one per category, about one and a half cards visible, each card with icon, short title, prominent value with unit and one concise status, the whole card clickable, a dash and a short truthful explanation without data, exactly four per category, subtle position indicators, horizontal swiping not interfering with vertical scrolling. The same minimalist treatment for 'Choose four for Home' without changing selection persistence or the maximum of four. The 16 metrics, categories, data sources, metric pages, graphs, Coach explanations, Home selections and functionality unchanged; the approved Home layout and the metric detail screens not modified. Capture complete before/after iPhone 15 Pro screenshots including carousel positions; test all sixteen destinations and selection persistence. Record as a proposed refinement; not approved until the owner reviews the screenshots.", "IN FORCE — approved 19:22"),
                 ("27 Nov 2026, 19:22", "APPROVED AND LOCKED: the Key Metrics hub and 'Choose four for Home' as shown in focused check 81 (app code 22d7cc15). The approved design and functionality are to be preserved; the report and PDF carry the approved screenshots, interactions and remaining verification items. Next: the next unreviewed Home interaction, comparison first; no approved screen, production or TestFlight change.", "IN FORCE")],
    ),
    dict(
        number=17, id="APP-09", name="Home › Endurance card › Endurance Performance (today: Cycling summary) — UI DESIGN APPROVED · NOT IMPLEMENTED",
        location="Main app · Home › the Endurance card (item 5 of the Home review). It opens the page titled 'Cycling summary'. The Strength card (item 6) opens a sister page and is reviewed next.",
        approved_on="28 Nov 2026, 01:27 — UI DESIGN APPROVED AND LOCKED: Option C, Revision 1.1, with eight refinements. Option C selected 28 Nov 01:18; redesign instructions 27 Nov 22:06. UI approval only: not approval of unvalidated calculations or of production implementation.",
        status="UI DESIGN APPROVED AND LOCKED (owner, 28 Nov 2026, 01:27) — Option C Revision 1.1 with the eight refinements is the official Endurance Performance UI reference. NOT IMPLEMENTED: nothing is built, compiled or run; the approved images are DESIGN MOCKUPS with illustrative demo data, not simulator screenshots. The approval does not approve any unvalidated calculation, any storage change or production implementation. The page in the app today is still the existing 'Cycling summary'. Approved reference and requirements: product/endurance/ENDURANCE_PERFORMANCE_V1_APPROVED_DESIGN_AND_REQUIREMENTS.md and docs/design/proposals/endurance-performance-v1/Cyclift_Endurance_Performance_Approved_UI_Reference.pdf.",
        reference="No approved design of this page exists. The only earlier note is the unapproved Home v2 prototype screen map, which sent the Endurance card to Progress › Cycling.",
        wording=[("Existing page", "Title 'Cycling summary'. Period: This week | 4 weeks | All (opens on 4 weeks). Tiles: Rides, Time, Distance, Avg power, Avg heart rate, Avg cadence — 'recorded' / 'rides that measured it' with a 'Measured' mark, or a dash with 'not measured in this period' and 'Needs data'. 'NEXT PLANNED RIDE' with 'View workout' — or 'No ride planned from today — the Plan tab shows the week.' 'RECENT RIDES', unplanned rides marked. Footer: 'Weekly power, heart-rate and cadence trends and time in zones are in the Progress tab. Nothing here is estimated.' Empty: 'No rides recorded'.")],
        design=["APPROVED PAGE, top to bottom: header 'Endurance performance' and period (This week · 4 weeks · 12 weeks · 1 year · All) → Endurance development card (short default line; detailed methodology behind its information control) → three figures labelled 'Endurance only · strength is not included' (endurance time, sessions, plan completed) → history graph with four views: Volume (stacked by activity with a planned line; months when 1 year is chosen), Consistency, Training load ('Not calculated'), Fitness ('Not assessed') → three rows that show a final figure when closed and expand in the page: Planned and completed, Intensity distribution, Recovery response (90-day coverage stated) → one Coach card → 'Your activities': one reusable card per roster endurance activity (primary measure, comparison, small trend, statistics; expands to sport-specific modules) → Next planned endurance activity with View workout → Recent endurance recordings, expanding in the page grouped by month.",
                "SELF-CONTAINED: no button or card leads to Training Mix, Consistency, Key Metrics, Recovery, Progress or Training Hub. Preserved operational navigation: Back, the approved dock, View workout, opening an individual recording. No new dedicated screen.",
                "COLOURS: cycling blue, running teal, swimming violet, rowing pink. Seven measurement states: Measured · Estimated · Entered by you · Establishing baseline · Needs data · Not supported · Too few comparable sessions.",
                "EXISTING PAGE TODAY (unchanged until implementation): a period selector, six tiles in two columns, the next planned ride card, a list of recent rides, a footnote."],
        mandatory=["OWNER'S DECISIONS (28 Nov 2026, 01:27): 1 endurance-only plan completion, strength excluded, scope clearly identified. 2 Consistency is the second graph view. 3 The comparable-effort methodology is accepted as an INITIAL CANDIDATE for testing and validation, not a final validated calculation. 4 The FTP history storage feasibility and compatibility review is AUTHORISED; no storage change is implemented yet. 5 Colours: blue cycling, teal running, violet swimming, pink rowing. 6 Long recording lists grouped by month within the page. 7 All analytical components self-contained; no links to previously approved analytical screens. 8 The Endurance Development card's default explanation shortened, detailed methodology behind its information control. STANDING PRINCIPLE (01:18): share the data and calculations, not unnecessary screen navigation.",
                   "SHARED CALCULATIONS: every figure that also appears elsewhere uses the same calculation and source — the recorded-time ledger (Home, Training Mix), the one completion rule (Home Consistency, here filtered to endurance sessions), the existing zone calculation and the athlete's own thresholds, the one readings log and usual-range rule. No separate calculation engine.",
                   "OUTSTANDING, RECORDED SEPARATELY and NOT approved by the UI approval — calculations (comparable-effort validation, power-curve roll-up, decoupling, intensity roll-up, Intensity Factor / Training Stress, training load, fitness / fatigue / form), storage (FTP history review only; downgrade risk; 90-day recovery readings), sensors (power meter, heart-rate zones, temperature, VO₂ max, cycling dynamics) and multisport (recording, importing and scheduling for non-cycling activities; the missing Home Endurance card for running-based athletes; adding an activity after onboarding): see product/endurance/ENDURANCE_PERFORMANCE_V1_APPROVED_DESIGN_AND_REQUIREMENTS.md.",
                   "AUDIT (code and check 83). CONTROLS: Back; the three periods; 'View workout' (opens the session sheet with Move to today, Skip, why this session, steps and target zone; for a ride planned today the same place holds the start action — not exercised); each recent ride → its ride record. DATA: recorded and imported rides; averages are taken only over rides that measured the value; nothing is estimated. The Home card and the 'This week' page agree (1 h 33 min, 43.0 km, 2 rides).",
                   "MISSING OR INCONSISTENT, for the owner's decision: (1) no graph, selection or Coach note, unlike the approved dashboards; trends are only referred to Progress. (2) The card is named Endurance but the page is cycling only and titled 'Cycling summary'; the approved Training Mix places running and swimming in Endurance too. (3) A running-and-strength athlete has no Endurance card on Home at all (INT-01). (4) The empty state says 'start one from the Ride tab or the Training Hub' — the redesigned dock has no Ride tab. (5) Overlap with the approved Key Metrics and Day pages is undecided.",
                   "NESTED SCREEN STILL TO REVIEW — the ride record. Seen in check 83: its 'RECORDS · 41 RIDES ON RECORD' card says 'No records yet: this is your first ride on record.', and the graph's selector labels break mid-word ('Po wer', 'Ca- dence', 'Spe ed'). Not changed.",
                   "The page's code has not changed since 10 Nov 2026, so previous and current are one design."],
        rejected=[],
        commits="None for this page. Capture-only check: ef4d3a5a, corrected 67f3ca16 (no app code changed).",
        stages=[("Approved design", "YES — UI design (mockups)", "Owner, 28 Nov 2026 01:27: Option C Revision 1.1 with eight refinements, approved and locked."),
                ("Implemented in code", "NO — the existing Cycling summary is still the page", "The existing page is unchanged since 10 Nov 2026."),
                ("Compiled", "NO (approved design); existing page: yes", "Check 83 built the existing page only."),
                ("Simulator-verified", "NO (approved design); existing page captured only", "Focused check 83, run 46030152050, request commit ee8c19fc, PASSED: the card opens the page, the three periods can be chosen, a recent ride opens its record and Back returns. Check 82 (run 46024788745) failed on an error in the check itself — it swiped the session sheet instead of pressing Done, leaving it open — corrected with the reason written in the check."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification="UI design APPROVED by the owner on 28 Nov 2026, 01:27, from the Revision 1.1 design mockups; the two mockup-level refinements (shorter development card, month grouping) are drawn in the approved set. No simulator screenshot of the approved design exists yet.",
        functional_verification="None for the approved design — not implemented. Existing page: capture only (check 83).",
        remaining=["NOT IMPLEMENTED. Implementation in Cyclift Lab has not been requested or started; simulator screenshots, focused checks and a visual comparison with the approved mockups follow it.", "Comparable-effort method: testing and validation before any efficiency figure is shown.", "FTP history: feasibility and compatibility review authorised and still to be written; no storage change.", "Non-cycling endurance recording, importing and scheduling; the Home Endurance card for running-based athletes — separate functional requirements.", "Accessibility, other themes, the redesigned main app and a physical iPhone: all outstanding.", "Nested ride record: contradictory Records card and labels broken mid-word, for the ride-record review."],
        images=[("H09_ap_1_scenarios.png", "APPROVED UI DESIGN (28 Nov 2026) — DESIGN MOCKUPS, illustrative demo data, not simulator screenshots, not implemented. The five scenarios, complete pages."),
                ("H09_ap_2_first_screens.png", "APPROVED UI DESIGN — mockups. First screens of the five scenarios."),
                ("H09_ap_3_expandables.png", "APPROVED UI DESIGN — mockups. Development information opened; Planned and completed; Intensity distribution; Recovery response; recovery with 1 year chosen; scenario 2 with all three expanded."),
                ("H09_ap_4_card_recordings.png", "APPROVED UI DESIGN — mockups. Cycling card expanded with complete and incomplete measurements; all recordings grouped by month inside the page."),
                ("H09_ap_5_graphs.png", "APPROVED UI DESIGN — mockups. Graph views: Volume by week and by month, Consistency, Training load (not calculated), Fitness (not assessed)."),
                ("H09_r11_1_v10_vs_v11.png", "DESIGN HISTORY — Revision 1.1 as presented for review, before the two drawn refinements. Option C v1.0 beside Revision 1.1, scenarios 1 and 2."),
                ("H09_r11_2_scenarios.png", "DESIGN HISTORY — Revision 1.1 as presented for review. The five scenarios, complete pages."),
                ("H09_r11_3_expandables.png", "DESIGN HISTORY — Revision 1.1 as presented for review. Analytical rows collapsed with their final figure, and each expanded inside the page; recovery with 1 year chosen states its 90-day coverage."),
                ("H09_r11_4_card_recordings.png", "DESIGN HISTORY — Revision 1.1 as presented for review. Cycling card expanded with complete and incomplete measurements; all recordings expanded inside the page."),
                ("H09_r11_5_graphs.png", "DESIGN HISTORY — Revision 1.1 as presented for review. Graph views: Volume by week and by month, Consistency, Training load (not calculated), Fitness (not assessed); the measurement states."),
                ("H09_ep_1_comparison.png", "SUPERSEDED (v1.0 exploration; Options A and B closed). Previous and current Cycling summary (simulator) beside Options A, B and C for the same athlete (scenario 2)."),
                ("H09_ep_2_optionC_scenarios.png", "SUPERSEDED (v1.0 exploration; Options A and B closed). Option C across the five scenarios: cycling complete; cycling incomplete; multisport; newly added activity; no history. Options A and B across the same scenarios are in the consolidated PDF."),
                ("H09_ep_3_card_states.png", "SUPERSEDED (v1.0 exploration; Options A and B closed). Activity card collapsed and expanded, with complete and with incomplete measurements."),
                ("H09_ep_4_graphs_states.png", "SUPERSEDED (v1.0 exploration; Options A and B closed). Graph views (Volume, Intensity, Recovery; Training load and Fitness shown as not calculated / illustrative only) and the seven measurement states."),
                ("H09_end_1_reference_previous_current.png", "COMPARISON. 1: no approved reference. 2: previous (Lab run 34, first screen only). 3: current — the card on the approved Home and the complete Cycling summary (check 83, simulator)."),
                ("H09_end_2_states.png", "CURRENT, SIMULATOR, check 83. This week; All; the next planned ride row; 'View workout' opened."),
                ("H09_end_3_record_other_athletes.png", "CURRENT, SIMULATOR, check 83. A recent ride's record; an athlete with nothing recorded (Home and page); a running-and-strength athlete's Home, which has no Endurance card.")],
        history=[("27 Nov 2026, 19:22", "Proceed to the next unreviewed Home interaction: first present the approved reference (if one exists), previous implementation and current implementation as complete iPhone 15 Pro screenshots with all relevant interaction states, and identify missing functionality. Do not modify the screen before the owner reviews its comparison; no change to approved screens, production or TestFlight.", "IN FORCE — presented"),
                 ("27 Nov 2026, 22:06", "'Endurance Performance v1.0 — UI redesign instructions': rename the destination to Endurance Performance; an endurance-first, activity-second multisport dashboard answering 'Am I improving?', 'What is contributing?', 'What should I train next, and why?'; page order header and period → overall endurance performance → overall analysis → one compact Coach insight → dynamic activity cards from the roster → expandable advanced analytics → next planned activity → recent recordings; one reusable activity card; seven measurement states, missing never zero, no fictional trends, no unvalidated load or fitness scores, no FTP inferred from insufficient data, incompatible sports never compared; existing functionality preserved; three alternatives (A performance-first, B Coach-first, C balanced — preferred start, none approved) across five scenarios; a data-availability audit before any new calculation; three phases. A design exploration and feasibility audit only: no production change, no unvalidated calculation, nothing approved, locked or merged; Home, the navigation bar, Training Hub, Plan, Progress and onboarding untouched. Stop at the approval gate.", "IN FORCE — exploration presented; Option C then selected"),
                 ("28 Nov 2026, 01:18", "OPTION C — BALANCED SELECTED as the design direction; Options A and B not to be developed further. Revision 1.1 before final approval: a self-contained page with no buttons or cards redirecting to Training Mix, Consistency, Key Metrics, Recovery, Progress or Training Hub; every component is a final figure, an in-page expansion, or a separately proposed and approved new screen; shared calculations and data sources with independent presentation, endurance-specific scope identified, no separate calculation engines; Option C's structure kept; duplication between the graph selector and the expandable sections removed (graph = historical trend, sections = breakdown); the overall section must communicate development, not only duration — Fitness and Training load kept in the inventory but no figure shown until validated; separate proposals for the comparable-effort methodology and for dated FTP history storage, neither implemented nor authorised; periods This week, 4 weeks, 12 weeks, 1 year, All, with recovery graphs reflecting the actual 90-day coverage; multisport cards kept, non-cycling recording / import / scheduling and the missing Home Endurance card for runners recorded as separate dependencies, Home not modified; Back, the dock, Next planned activity / View workout and opening a recording preserved; Show all recordings preferably expands in the page. No production change, nothing locked. Standing principle: share the data and calculations, not unnecessary screen navigation.", "IN FORCE — approved 01:27"),
                 ("28 Nov 2026, 01:27", "FINAL UI APPROVAL: Option C Revision 1.1 is approved and locked as the official Endurance Performance UI design, subject to eight refinements (endurance-only plan completion; Consistency as the second graph view; the comparable-effort methodology as an initial candidate for testing and validation only; the FTP history storage feasibility and compatibility review authorised with no storage change yet; the activity colours; long recording lists grouped by month in the page; all analytical components self-contained; a shorter Endurance Development card with the methodology behind its information control). Governance: update the Approved Screens Report, design registry and development tracker; preserve the approved screenshots and consolidated documentation; record outstanding calculation, storage, sensor and multisport requirements separately; UI approval is not approval of unvalidated calculations or production implementation; previously approved screens preserved; production and TestFlight unchanged. Next review: Home → Strength card, existing functionality first, stop at the review gate.", "IN FORCE")],
    ),
    dict(
        number=18, id="APP-10", name="Home › Strength card › Strength Performance (today: Strength summary) — UI/UX APPROVED AND LOCKED · NOT IMPLEMENTED",
        location="Main app · Home › the Strength card (item 6 of the Home review). It opens the page titled 'Strength summary'.",
        approved_on='28 Nov 2026, 11:47 — UI/UX APPROVED AND LOCKED: Strength Performance v1.0 Revision 1.1, with nine minor refinements that need no further approval cycle. Balanced direction accepted 28 Nov 10:38; exploration instructions 28 Nov 02:55. UI/UX approval only: the calculation methodologies are deferred to the functional development backlog and are not approved; nothing is implemented.',
        status="UI/UX APPROVED AND LOCKED (owner, 28 Nov 2026, 11:47) — Revision 1.1 is the official Strength Performance UI/UX reference: page hierarchy, graphs, expandable analytics, muscle map, progressive overload, activity cards, workout history and navigation architecture. The nine minor refinements are drawn in the approved reference boards (H10_ap_1 to 5). NOT IMPLEMENTED: the images are design mockups with illustrative data, not simulator screenshots; the existing 'Strength summary' is still the page in the app. Methodologies (mapping, attribution, targets, overload classification, plan matching, volume standard) are NOT approved and sit in the functional development backlog. Not to be reopened unless a material UI/UX conflict is identified.",
        reference="No approved design of this page exists. The only earlier note is the unapproved Home v2 prototype screen map, which sent the Strength card to Progress › Strength. No earlier capture of the page is held; its code is unchanged since the 10 Nov 2026 baseline.",
        wording=[("Existing page", "Title 'Strength summary'. Period: This week | 4 weeks | All (opens on 4 weeks). Tiles: Sessions ('logged'), Time ('recorded duration' or 'duration not recorded · Needs data'). 'NEXT PLANNED WORKOUT' with the planned exercises as sets × reps and a Start or View workout button. 'RECENT WORKOUTS', each with 'n exercises' to expand. Footer: 'Personal records, top-set trends and muscle-group coverage are in the Progress tab. Only logged sets are shown.' Empty: 'No strength session logged'.")],
        design=["EXISTING: a period selector, two tiles, the next planned workout card, a list of recent workouts each expandable to its exercise lines, a footnote. No graph, no selectable history, no progression figure, no Coach note."],
        mandatory=["OWNER'S FINAL UI/UX APPROVAL (28 Nov 2026, 11:47) — nine minor refinements: 1 the current anatomical muscle-map illustration is accepted; muscle regions and their selection states stay clear and accessible. 2 The three primary figures stay: Sessions, Working sets, Plan completed. 3 Completed sessions, saved records and records awaiting review stay distinct. 4 The four plan-matching presentation states are accepted; the matching criteria are deferred to the functionality phase. 5 The complete muscle-group analysis UI is retained, including target ranges as designed future-state functionality. 6 Lengthy calculation explanations and technical warnings move into information controls where appropriate. 7 Terminology, typography, spacing and measurement states stay consistent with the approved Endurance Performance page. 8 Dynamic strength activity cards for all relevant strength disciplines, not only conventional gym training. 9 The self-contained analytical navigation rule is preserved. WORKFLOW (same message): the whole Cyclift UI/UX is completed and approved before detailed functionality; every review is separated into UI/UX approval and the functional development backlog; the intended complete experience is designed, with clearly identified illustrative data for future functionality.",
                   "OWNER'S DECISIONS (28 Nov 2026, 10:38). APPROVED: the three figures Sessions, Working sets, Plan completed, with recorded duration in the supporting modules and activity cards; the colour direction (amber resistance, gold calisthenics, orchid Pilates) with labels and icons so colour is never the only identifier. ACCEPTED AS CANDIDATE FOR VALIDATION ONLY: one set to a primary muscle and half a set to a secondary muscle — not a final physiological calculation; raw working sets kept separate from weighted estimates, which are never summed and shown as completed sets. REQUIRED: completed, logged and awaiting-review records distinguished by the one existing completion rule (Lab athlete: six saved, five with completed sets, one awaiting review); working-set scope named for disciplines without sets; one matching architecture with explicit, automatic, unplanned and ambiguous outcomes — no change until approved and tested; a professional front-and-back muscle map with selectable regions and in-page analysis; no numerical targets or classifications while the mapping is unvalidated; untrained told apart from insufficient mapping; targets from goal, programme and discipline only; movement balance with performed, prescribed, not recorded and intentionally excluded; refined progressive overload (a single poor session is not a decline; harder variations not counted without a defensible relationship); a standardised volume proposal with an audit of every existing volume display — no storage or calculation change; only selected activities, each once, in four states; Start when eligible today and View workout for a later session; the first-tap issue kept open.",
                   "REVISION 1.1 AS DRAWN: 'Sessions' counts sessions with completed sets (Lab: 5 · '6 saved · 1 awaiting review'); working-set scope stated; Start / View workout by the existing rule; anatomical muscle map with tap-to-select, main and supporting sets shown separately and a labelled candidate estimate, a candidate-mapping banner and no targets; 'no sets recorded' and 'not enough mapping or data' drawn differently; movement balance in four states; overload cards with previous → current, type, size, effort and trend; activity cards in four states with future examples on a separate sheet; workout rows tagged Completed · matched to plan / automatically, Logged · outside the plan, Needs your decision, Awaiting review.",
                   "VOLUME AUDIT (code, read not run): TWO existing rules. The per-set rule used by the approved Day page, approved Key Metrics › Strength progression and the workout log is weight × reps, doubled for one-sided sets. The Progress total is weight × reps without that doubling. Neither doubles two dumbbells; dumbbell weight is stored per hand; the app does not store which or how many implements a set used. CORRECTS the earlier line here that one-sided kilograms are not doubled.",
                   "PLAN MATCHING (code): the completion ledger uses a stored link first (never to a later day's session), otherwise an unlinked workout of the same day unless marked unplanned; the Strength summary labels 'unplanned' from the link alone.",
                   "PROPOSED PAGE (mockups): period → Strength development (exercises progressing / stable / declining / mixed, or cannot be assessed; no combined score) → three figures labelled 'Strength only · endurance is not included' (Sessions, Working sets, Plan completed; recorded duration kept in Planned and completed, the activity card and the history) → history graph (Performance · Volume · Consistency) → five rows that show a final figure when closed and expand in the page (Muscle-group coverage, Movement balance, Progressive overload, Planned and completed, Recovery response) → one Coach card → Your strength activities (one reusable card) → Next planned strength workout → Recent strength workouts, grouped by month when expanded. Self-contained: no link to Progress, Key Metrics, Recovery, Training Mix, Consistency or Training Hub; Start, View workout, opening, editing and deleting a workout, and the incomplete-record review are preserved.",
                   "CODE AUDIT (commit 22d7cc15, read not run). DISCIPLINES: only gym-style resistance training (gym, free weights, machines — one thing to the app) is selectable, recordable and schedulable; Apple Health imports strength workouts as a duration only. Bodyweight and calisthenics are selectable in the roster but not recordable or schedulable as activities, though their exercises and timed, assisted and added-weight sets can be logged in a strength session. Pilates, Lagree, kettlebell, bands, powerlifting, Olympic lifting, functional and isometric training have no roster entry. A session stores a focus, not a discipline. EXISTING CALCULATIONS: top load, reps, volume and like-for-like comparison (Day page, Key Metrics); estimated one-rep maximum (Epley; planner and Progress); personal records (heaviest set per exercise, in Progress — verified in the code); movement coverage on eight stored patterns; session completion (ledger). MUSCLES: all 165 library exercises name one to three muscles (22 labels) — CORRECTING the earlier statement in this entry that muscles are not stored; missing are a validated rule for sharing a set between muscles and targets; Progress today gives every listed muscle a full set. NOT AVAILABLE: a strength score, load or fatigue model; tested maximum; equipment per set; variation ladders; warm-up and substitution markers; daily soreness.",
                   "DEFECT FINDINGS. D1 empty record counted — ESTABLISHED FROM THE CODE: the page counts every saved record; an existing rule flags a record with no completed set as 'needs review … not counted until you confirm it' and treats a duration of two minutes or less as a timer artefact. D2 'unplanned' — ESTABLISHED FROM THE CODE: the page labels from the stored link only, while the completion ledger uses the link and otherwise an unlinked log of the same day; the Lab demo workouts are written without a link. Matching not changed. D3 red trend line and D4 pure-black background on the nested workout log — recorded separately. D5 first tap — NOT REPRODUCED: 8 of 8 fresh launches opened at the first tap (check 87, run 46079605132); one failure in seventeen launches overall; cause not established. D6 load volume: dumbbell weights are per hand and not doubled; one-sided sets double the rep count but not kilograms — decision needed.",
                   "PROPOSALS ONLY (not approved): exercise-to-muscle registry with primary / secondary muscles on ten groups and a candidate sharing rule; movement taxonomy kept at the eight stored patterns in Phase 1; progressive-overload comparability (the approved Day-page rule) with five states; definitions of logged, completed and awaiting review.",
                   "CONTROLS AND NESTED VIEWS (check 86): Back; three periods; next planned workout (Start for a workout planned today — seen, not pressed; View workout for a later day — not seen); recent workout → its workout log (Edit, Delete; per-exercise sets, a small trend with 'Progressing' / 'Steady' / 'fell', volume, movements trained); 'n exercises' expands in place — the only expandable section; a record without exercises opens a 'needs review' page (Keep it, Delete, Add exercises).",
                   "MEASUREMENTS AVAILABLE: per session — date, duration, focus, overall effort, notes, source, link to the planned workout; per exercise (detailed logs) — movement pattern, superset group, rest, notes; per set — reps, weight or bodyweight, one-sided, set effort, done, plus skipped, timed, added-weight and assisted sets. ALREADY CALCULATED ELSEWHERE: top load, reps, sets and volume with previous against current (Day page, Key Metrics); per-exercise trend (workout log); personal records, top-set trends, movement coverage and weekly sets (Progress); planned against completed. NOT AVAILABLE: a strength score or training load; tempo, bar speed, heart rate during lifting. (An earlier version of this line said muscles are not stored; that was wrong — see the code audit above.) An estimated one-rep maximum exists in the code for planning; whether it is validated for display is not established.",
                   "DEFECTS AND GAPS SEEN: an empty record (saved with no completed set) counts as a session here (1 this week) while the Home card reads '0 / 2 sessions' — different measures, not explained on the page; that record shows 'duration not recorded' though the demo record holds one minute (cause not established); every demo workout reads 'unplanned' although planned sessions exist on those days (cause not established); workout-log trend lines are red even beside 'Progressing'; the workout log is drawn on pure black, not the Obsidian page colour; the footnote points to the Progress tab for analytics.",
                   "FIRST TAP: in check 84 the first tap on the Strength card did not open the page; it opened at the first tap in checks 85 and 86. Cause not established (slow simulator or a real first-tap defect)."],
        rejected=[],
        commits="None for this page. Capture-only check: 64e2d494, 8e21df76, 26d4f8d2 (no app code changed).",
        stages=[("Approved design", "YES — UI/UX design (mockups)", "Owner, 28 Nov 2026 11:47: Revision 1.1 with nine minor refinements, approved and locked."),
                ("Implemented in code", "NO — the existing Strength summary is still the page", "The existing page is unchanged since the 10 Nov 2026 baseline."),
                ("Compiled", "NO (approved design); existing page: yes", "Check 86 built the existing page only."),
                ("Simulator-verified", "NO (approved design); existing page captured only", "Focused check 86, run 46075621105, request commit 984866fd, PASSED: the card opens the page, the three periods can be chosen, a workout's exercises expand in place, a workout opens its log and Back returns. Check 84 (run 46070572765) FAILED: the card did not open at the first tap. Check 85 (run 46072617517) FAILED on an error in the check itself: it asked for the exercises of a record that has none; corrected with the reason written in the check."),
                ("Physically verified on iPhone", "NO", "")],
        visual_verification='UI/UX APPROVED by the owner on 28 Nov 2026, 11:47, from the Revision 1.1 design mockups. The refinements that change what is drawn (lengthy calculation explanations and technical warnings moved behind information controls) are drawn in the approved set; the owner has not separately viewed that set and need not, unless it materially changes the approved design. No simulator screenshot of the approved design exists.',
        functional_verification='None for the approved design — not implemented. Existing page: capture only (check 86).',
        remaining=['NOT IMPLEMENTED. Implementation in Cyclift Lab has not been requested or started; simulator screenshots, focused checks and a visual comparison with the approved boards follow it.', 'FUNCTIONAL DEVELOPMENT BACKLOG (release/FUNCTIONAL_DEVELOPMENT_BACKLOG.md), deferred by the owner and NOT approved by this UI/UX approval: review of all 165 exercise-to-muscle mappings; primary and secondary attribution; muscle-group target methodology; progressive-overload classification; plan-matching criteria; standardised exercise-volume calculations; dumbbell and unilateral recording conventions; non-gym recording, importing and scheduling; exercise variation and difficulty progression; strength fatigue and workload modelling; existing workout-log defects; the intermittent first-tap issue (1 failure in 17 launches, cause not established).', 'Preserved for the functionality phase: the research notes, the candidate proposals and the exercise-mapping workbook (every row still NOT REVIEWED).', "Accessibility (including the muscle map's selection states under VoiceOver, larger text and High Contrast), other themes, the redesigned main app and a physical iPhone: all outstanding.", 'Nested workout log: not yet reviewed as its own screen.'],
        images=[('H10_ap_1_scenarios_1-4.png', 'APPROVED UI/UX (28 Nov 2026) — DESIGN MOCKUPS, illustrative demo data, not simulator screenshots, not implemented. Scenarios 1–4, complete pages, with the approved refinements drawn.'),
                ('H10_ap_2_scenarios_5-7.png', 'APPROVED UI/UX — mockups. Scenarios 5–7.'),
                ('H10_ap_3_muscle_map.png', 'APPROVED UI/UX — mockups. Muscle map: nothing selected; a muscle selected; no sets recorded; incomplete mapping; target ranges as designed future-state functionality.'),
                ('H10_ap_4_overload_movement.png', 'APPROVED UI/UX — mockups. Progressive overload and movement balance.'),
                ('H10_ap_5_states_graphs.png', 'APPROVED UI/UX — mockups. Activity-card states, next planned workout, the four record and plan-matching presentation states, planned and completed, recovery response, Volume graph.'),
                ("H10_r11_1_v10_v11_endurance.png", "DESIGN HISTORY — Revision 1.1 as presented for final review, before the drawn refinements. v1.0 beside Revision 1.1 for scenarios 1 and 2, and the approved Endurance layout."),
                ("H10_r11_2_scenarios_1-4.png", "DESIGN HISTORY — Revision 1.1 as presented for final review, before the drawn refinements. Scenarios 1–4."),
                ("H10_r11_3_scenarios_5-7.png", "DESIGN HISTORY — Revision 1.1 as presented for final review, before the drawn refinements. Scenarios 5–7."),
                ("H10_r11_4_muscle_map.png", "DESIGN HISTORY — Revision 1.1 as presented for final review, before the drawn refinements. Muscle map: nothing selected; a muscle selected; no sets recorded; incomplete mapping; a FUTURE state with the athlete's own targets after validation."),
                ("H10_r11_5_overload_movement.png", "DESIGN HISTORY — Revision 1.1 as presented for final review, before the drawn refinements. Revised progressive overload (resistance, Lab athlete, calisthenics) and movement balance in four states."),
                ("H10_r11_6_states_graphs.png", "DESIGN HISTORY — Revision 1.1 as presented for final review, before the drawn refinements. Component sheets: activity-card states, a future-state example, next-workout states; record states in the history; Volume and Consistency views."),
                ("H10_sp_1_comparison.png", "DESIGN HISTORY — v1.0 exploration. The existing Strength summary (simulator) beside the proposed Strength performance for the same Lab athlete and for a complete history, and the approved Endurance performance layout."),
                ("H10_sp_2_scenarios_1-4.png", "DESIGN HISTORY — v1.0 exploration. Scenarios 1–4: resistance; the current Lab athlete; calisthenics; Pilates / Lagree (not supported today)."),
                ("H10_sp_3_scenarios_5-7.png", "DESIGN HISTORY — v1.0 exploration. Scenarios 5–7: mixed disciplines; hybrid; newly added activity with no history."),
                ("H10_sp_5_muscle_movement.png", "DESIGN HISTORY — v1.0 exploration. Muscle-group coverage (schematic map, weekly sets, target range) and movement balance."),
                ("H10_sp_6_expandables.png", "DESIGN HISTORY — v1.0 exploration. Progressive overload, Planned and completed, Recovery response, and the development information."),
                ("H10_sp_7_cards_graphs_history.png", "DESIGN HISTORY — v1.0 exploration. Activity cards with advanced analytics, the Volume and Consistency graph views, the workout history by month, and the measurement states."),
                ("H10_str_1_reference_previous_current.png", "COMPARISON. 1: no approved reference. 3: current — the card on the approved Home and the complete Strength summary (check 86, simulator). No previous capture is held."),
                ("H10_str_2_states.png", "CURRENT, SIMULATOR, check 86. This week; All; a workout's exercises expanded; the next planned workout."),
                ("H10_str_3_nested_views.png", "CURRENT, SIMULATOR, check 86. A workout log; a record without exercises (needs review); the superset athlete's summary and workout log."),
                ("H10_str_4_other_athletes.png", "CURRENT, SIMULATOR, check 86. An athlete with nothing recorded (Home and page); a running-and-strength athlete (Home and page).")],
        history=[("28 Nov 2026, 01:27", "Next review: Home → Strength card. Before any redesign: any previously approved reference, the previous design, the current approved Home showing the card, the complete current destination page, all expandable sections, all buttons and nested views, a complete inventory of existing functionality and available strength measurements, and known defects, unsupported features or missing data — as iPhone 15 Pro simulator screenshots in Obsidian, in the same side-by-side format as the Endurance card review. No redesign or modification yet. Stop at the review gate.", "IN FORCE — presented"),
                 ("28 Nov 2026, 02:55", "'Strength Performance v1.0 — UI design exploration and feasibility audit': rename the destination to Strength Performance; apply the approved Endurance Performance Option C Revision 1.1 structure and governance with the existing orange strength accent; answer whether the athlete is getting stronger, which exercises, muscles and movements are progressing, what is under-trained relative to the goals, and what to train next and why; universal strength architecture (gym, bodyweight, calisthenics, Pilates, Lagree, kettlebell, bands, powerlifting, Olympic lifting, functional, isometric, other) with an audit of what is actually selectable, recordable, importable and schedulable, and mixed-method workouts never counted twice; fourteen-part hierarchy; no combined strength score; development from comparable exercise evidence; graph views Performance, Volume, Consistency with no incompatible units combined; expandable muscle-group coverage with a map and a verified mapping architecture, movement balance, progressive overload, planned against completed, recovery response with no invented muscular recovery or fatigue score; one Coach card; reusable activity cards; self-contained navigation with operational workflows preserved; five periods; the seven measurement states; four defects to investigate; a data and calculation audit; seven scenarios; three phases; fifteen deliverables. A design exploration only: no production code, approved screen or TestFlight change, no unsupported calculation, nothing locked or approved. Update the design registry and tracker; stop at the approval gate.", "IN FORCE — exploration presented; direction then accepted"),
                 ("28 Nov 2026, 10:38", "'Strength Performance v1.0 — Revision 1.1 instructions': the balanced architecture is accepted as the design direction; final UI approval pending Revision 1.1; no alternative architectures; Endurance standards and the orange accent retained. Three figures approved (Sessions, Working sets, Plan completed). Requirements for the revision on record states, working-set scope, plan matching, the muscle map and muscle analysis, the exercise-to-muscle mapping review, targets, movement balance, progressive overload, a standardised volume proposal with an audit of existing calculations, multidiscipline activity cards, colours, graphs, the Coach card, preserved workflows with Start / View workout, and open defects — as listed under the owner's decisions above. Fourteen deliverables. No production change, no approved screen altered, nothing approved or locked; return for final UI review; stop at the approval gate.", "IN FORCE — Revision 1.1 presented for final UI review"),
                 ('28 Nov 2026, 11:47', "'Strength Performance — Final UI/UX Approval': Revision 1.1 approved and locked as the official Strength Performance UI/UX reference, with nine minor refinements needing no further approval cycle unless they materially change the design. Project workflow changed: complete and approve the entire UI/UX before detailed functionality; every review split into UI/UX approval and the functional development backlog; unresolved functionality decisions must not delay UI/UX approval. Twelve Strength requirements transferred to the functional backlog; methodologies not to be implemented or finalised now; research, candidate proposals and the mapping workbook preserved. No production or TestFlight change. Next review: Home Sleep row.", 'IN FORCE — recorded')],
    ),
]
