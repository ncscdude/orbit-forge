---
model: claude-sonnet
round: 1
packet_tag: EVAL-001-v2.1
date: 2026-11-25
---
evaluation_id: "EVAL-001"
evaluator:
  model: "Claude Sonnet 5.5 (Anthropic)"
  environment: "claude.ai incognito chat, outside AFNET; packet rule 9 release decision not recorded in the frozen packet (see open_decisions)"
  date: "2026-11-25"
  packet_version: "v2.1-2026-11-25"
  repository_baseline: "orbit-helios main a29d89d"

recommended_option: "A"
option_b_basis: ""
option_selection_status:
  option_a: "eligible"
  option_b: "ineligible"
  option_c: "selection_pending_pmo_hosting_evidence"
confidence: "low"

summary:
  decision_logic: "Ratings are 1 to 5 where 5 is best fit and, for C7, lowest residual risk. Weighted totals are A 3.40, B 3.55, C 2.70. B leads on score only because of the custom scoring dock, and B cannot be selected until FS-13 PMO evidence exists. C cannot be selected until FS-01 evidence exists. A is the only option with no unmet selection gate and the fewest unverified dependencies. Of the 8 MVP pages, only the Panel Workspace scoring dock maps to a custom widget (docs/specs/screens.md), so A leaves a UX gap, not a boundary gap. All three options share the same unverified platform dependencies: Function-backed Actions, nested row policy for orbitScore, and file storage. Nothing about A is observed in the tenant, so confidence is low."

option_criterion_ratings:
  - option: "A"
    criterion: "C1"
    rating: 3
    reason: "Row security is platform-enforced and the policy builder is verified, but nested ANY/ALL for orbitScore is untested."
  - option: "A"
    criterion: "C2"
    rating: 4
    reason: "Function-backed Actions with a same-transaction DecisionEvent fit natively with the platform Action log, though none are observed built."
  - option: "A"
    criterion: "C3"
    rating: 4
    reason: "Standard Workshop widgets and Actions avoid a new app, hosting and adapter work for the 17-Action boundary."
  - option: "A"
    criterion: "C4"
    rating: 3
    reason: "Object tables, filters and Action forms cover queues, ledger and file workflow, but are less tailored for panel work."
  - option: "A"
    criterion: "C5"
    rating: 2
    reason: "Anti-anchoring holds via row security and conditional visibility, but there is no scoring dock or keyboard interaction."
  - option: "A"
    criterion: "C6"
    rating: 4
    reason: "AIP Logic proposals with an Approve Action keep agents advisory, though approved PII models are unknown."
  - option: "A"
    criterion: "C7"
    rating: 4
    reason: "No custom hosting is needed and the lighter review path is assumed, but ATO inheritance is unconfirmed."
  - option: "B"
    criterion: "C1"
    rating: 3
    reason: "Same platform-enforced policies as A, with a small added client surface from the custom widget."
  - option: "B"
    criterion: "C2"
    rating: 4
    reason: "Widgets call the same governed Actions as A, so audit integrity is equivalent."
  - option: "B"
    criterion: "C3"
    rating: 3
    reason: "A scoring-dock widget adds build and publish work and waits on PMO widget authorization."
  - option: "B"
    criterion: "C4"
    rating: 4
    reason: "Standard dashboards plus a tailored scoring surface suit panel users best, if the widget is allowed."
  - option: "B"
    criterion: "C5"
    rating: 4
    reason: "A custom scoring dock supports anti-anchored keyboard scoring, but widget embedding is unverified."
  - option: "B"
    criterion: "C6"
    rating: 4
    reason: "Bounded advisory agents are explicit in B and the same approval gates apply as in A."
  - option: "B"
    criterion: "C7"
    rating: 3
    reason: "Widget hosting authorization (FS-13) is open and widget code adds a maintenance burden."
  - option: "C"
    criterion: "C1"
    rating: 2
    reason: "Security stays at the platform but a new identity and OSDK trust boundary needs separate proof."
  - option: "C"
    criterion: "C2"
    rating: 3
    reason: "OSDK calls reach the same Actions, but core rules duplicated in app code add drift risk."
  - option: "C"
    criterion: "C3"
    rating: 1
    reason: "A full React app, adapters and a hosting path are needed before any MVP page runs."
  - option: "C"
    criterion: "C4"
    rating: 4
    reason: "Closest to demo parity and fully tailorable, but nothing is built or proven in the tenant."
  - option: "C"
    criterion: "C5"
    rating: 5
    reason: "Full control of the scoring dock and every interaction pattern."
  - option: "C"
    criterion: "C6"
    rating: 3
    reason: "More paths for agent output to reach the UI, and approved PII models are unknown."
  - option: "C"
    criterion: "C7"
    rating: 1
    reason: "Hosting is unresolved (FS-01) and a fuller ATO and sustained code ownership are likely."

claim_register:
  - statement: "The Envision granular policy builder offers only Current user and Property conditions, with the operators is equal to and is included in, and has no related-object condition."
    label: "verified"
    source: "platforms/envision/mapping.yaml (tenant_facts_confirmed_2026_10_28); packet/gemini-handoff.yaml STEP-2"
  - statement: "The arbiter:dod-id attribute is available on the current user, so no DoD ID bridge object is needed for the conflict-of-interest check."
    label: "verified"
    source: "platforms/envision/mapping.yaml; platforms/envision/build-spec.md (Security rules)"
  - statement: "Airman/Guardian, Academic Education, Duty, Airman/Guardian Training and Decoration object types exist in the tenant."
    label: "verified"
    source: "platforms/envision/mapping.yaml; platforms/envision/build-spec.md; packet/gemini-handoff.yaml STEP-1 and CAP-1 (observed part only)"
  - statement: "AIP Assist was wrong once about a related-object condition, so its feature claims need tenant verification."
    label: "verified"
    source: "platforms/envision/mapping.yaml; CONTRIBUTING.md"
  - statement: "No PMO evidence is recorded for custom-app hosting (FS-01) or for custom Workshop widgets (FS-13)."
    label: "verified"
    source: "EVAL-001 packet v2.1, Future State Needs table, FS-01 and FS-13; packet/gemini-handoff.yaml PMO-1"
  - statement: "Maj Ruiz's approval covers the ADR-009 boundary for EVAL-001 only; the full MVP remains proposed."
    label: "verified"
    source: "docs/architecture/decisions/ADR-009-mvp-scope-one-board.md; AGENTS.md; spec/mvp-scope.yaml"
  - statement: "The MVP boundary is 1 board, 5 roles, 8 pages and 17 Actions, and rollbackScoring, flagRecord, postChatMessage and logRecordOpen are not among them."
    label: "verified"
    source: "spec/mvp-scope.yaml"
  - statement: "Among the 8 MVP pages, the only element mapped to a custom widget is the Panel Workspace scoring dock; the radar chart has a non-custom fallback."
    label: "verified"
    source: "docs/specs/screens.md sections 2 and 3; platforms/envision/build-spec.md (Workshop pages)"
  - statement: "The orbitScore row policy needs nested any/all conditions and a Group IDs check, and the builder's support for both is untested."
    label: "verified"
    source: "spec/security-rules.yaml (Score); packet/gemini-handoff.yaml MISS-3 and MISS-4"
  - statement: "seatMember and vacateSeat maintain seatedUserIds on Board, BoardRecords, Scores and DecisionEvents only, yet the CanonicalFile read policy depends on seatedUserIds, so seat changes after a file is received may not reach it."
    label: "verified"
    source: "spec/actions.yaml (seatMember, vacateSeat, receiveFile); spec/security-rules.yaml (CanonicalFile); spec/data-model.yaml (CanonicalFile)"
  - statement: "Workshop Action forms and buttons can run Function-backed Actions with identity fields filled from the signed-in user."
    label: "assumption"
    source: "packet gap: CAP-5 and CAP-2 are not observed in the tenant"
  - statement: "Standard Workshop widgets can build the MVP queue, oversight, audit, statistics, ledger, file-gate and Failure Tests pages."
    label: "assumption"
    source: "packet gap: no Workshop pages observed (CAP-5)"
  - statement: "Anti-anchored scoring in Option A is met by row security plus canSeeAiItem conditional visibility, without a keyboard scoring dock."
    label: "assumption"
    source: "packet gap: canSeeAiItem is specified, not observed"
  - statement: "Custom React widgets can be embedded in Workshop with @osdk/widget.client-react."
    label: "assumption"
    source: "packet/gemini-handoff.yaml CAP-6"
  - statement: "The platform Action log can be read in Workshop to populate Failure Tests decision guards."
    label: "assumption"
    source: "packet gap: not addressed in tenant evidence"
  - statement: "In-platform apps inherit Envision's IL5/6 ATO and PIA, so Options A and B get a lighter review."
    label: "assumption"
    source: "security/design-note.md; packet gap: PMO-4 unknown"
  - statement: "Recommended path: run Round 2 with A as preferred and B as alternate, and record B's widget dependency against FS-13."
    label: "proposal"
    source: ""
  - statement: "Custom-app hosting path (FS-01), custom Workshop widget authorization (FS-13), upload storage (FS-02), PII-approved models and ATO inheritance (FS-03), and whole-document health screening (FS-04) need PMO, IA or security decisions."
    label: "open_decision"
    source: "EVAL-001 packet v2.1, Future State Needs table"
  - statement: "Whether file uploads are allowed and where files are stored in the tenant is unknown."
    label: "unknown"
    source: "packet/gemini-handoff.yaml PMO-2, CAP-8"
  - statement: "Which LLMs are approved for PII in AIP Logic is unknown."
    label: "unknown"
    source: "packet/gemini-handoff.yaml PMO-3, CAP-10"
  - statement: "Whole-document health screening is unknown."
    label: "unknown"
    source: "FS-08"
  - statement: "intents/ and scripts/guard.py are referenced by README.md and HANDOFF.md but are not in the frozen packet, so INTENT-002 rules and guard checks cannot be assessed."
    label: "unknown"
    source: "packet/sources-a29d89d.md manifest (28 files; neither present)"

verified_facts_used:
  - "Granular policy builder: Current user and Property conditions only; is equal to and is included in; no related-object condition."
  - "arbiter:dod-id is a current-user attribute."
  - "Five core DAF object types exist in the tenant."
  - "AIP Assist has been wrong once."
  - "No PMO evidence for FS-01 or FS-13 is recorded."
  - "Maj Ruiz approval covers EVAL-001 only."
  - "MVP is 1 board, 5 roles, 8 pages, 17 Actions; rollbackScoring is out."
  - "Only the scoring dock is a custom widget among MVP pages."
  - "The orbitScore policy needs nested any/all."
  - "CanonicalFile seatedUserIds is not maintained by seatMember or vacateSeat as specified."

assumptions_made:
  - "Workshop runs Function-backed Actions and Function-driven conditional visibility."
  - "Standard widgets cover the 8 MVP pages."
  - "Anti-anchoring is met by row security and canSeeAiItem without a keyboard dock."
  - "Custom widgets can be embedded in Workshop."
  - "Platform Action log is readable in Workshop."
  - "ATO and PIA inheritance applies to in-platform apps."

proposals:
  - "Run Round 2 with A preferred and B alternate."
  - "Add CanonicalFile to the seatedUserIds maintenance lists in seatMember, vacateSeat and resyncSeatedUserIds, spec first, as a human-approved change."
  - "Ask the PMO for written evidence for FS-13 now, since it decides whether B can be selected."

open_decisions:
  - "FS-01 custom-app hosting path (gates Option C)."
  - "FS-13 PMO authorization for custom Workshop widgets (gates Option B)."
  - "FS-02 upload storage and whether uploads are allowed."
  - "FS-03 approved PII models and ATO inheritance."
  - "FS-04 security approval for whole-document health screening."
  - "FS-11 / D6 whether rollbackScoring joins EVAL-001 scope."
  - "Packet rule 9 release decision for running this evaluation outside AFNET; none is recorded in the packet."

unknowns:
  - "Whether nested ANY/ALL conditions work in the granular policy builder."
  - "Which operator Group IDs offers."
  - "Whether Action submission criteria can compare arbiter:dod-id with an object parameter property."
  - "Whether the builder role can create the 8 ORBIT groups."
  - "Whether uploads are allowed and where files are stored."
  - "Approved models for PII."
  - "Whole-document health screening availability."
  - "Contents of intents/ and scripts/guard.py."

unsupported_or_uncertain_claims:
  - "STEP-5, CONF-1 and FG-2 in the Gemini handoff quote orbit-helios before a29d89d; the packet's file-gate rule controls."
  - "CAP-1 and SET-4 mix tenant observations with planned items; only the observed parts are treated as verified."
  - "Every Option A and B capability beyond the policy builder and the five DAF objects is unobserved."
  - "CONF-3 (Workshop-only wording vs ADR-001 React-first) stays open for Round 3."

required_tenant_tests:
  - "Compose the orbitScore policy with nested ANY/ALL and Group IDs; record the available operators."
  - "Build submitScore as a Function-backed Action that fills voterId from the signed-in user and is not typed."
  - "Confirm an Action can write one orbitDecisionEvent in the same transaction as the primary edit."
  - "Test an Action submission criterion comparing arbiter:dod-id with a record personId property."
  - "Test Workshop conditional visibility driven by a Function equivalent to canSeeAiItem."
  - "Test whether file upload is available and where bytes are stored; otherwise test the source-link fallback (FS-07)."
  - "Test whether the Action log is readable from Workshop for Failure Tests."
  - "Confirm the builder role can create the 8 groups or record the PMO request."
  - "Test whether seatedUserIds on CanonicalFile can be kept current on seat and vacate."

required_security_tests:
  - "Five-user policy test per object type: seated panelist, unseated panelist, seated president, BMO Lead, Admin."
  - "Unseated user cannot see board records, scores or committed files."
  - "Panelist sees only their own score before certification and all scores after."
  - "Panelist sees only their own ledger entries; Admin, BMO Lead and Recorder see all; seated President sees own board only."
  - "No DecisionEvent summary or payload contains a score value."
  - "Voter whose arbiter:dod-id equals the record personId is blocked from scoring."
  - "Admin cannot vote, edit a score, accept a file or certify."
  - "Panelist sees a file only after it is committed; a seat change after receipt is reflected on the file."
  - "File gate: sole unknown-type failure becomes UNKNOWN and WARN in 00SRT; any other FAIL, including health screen, is rejected; a post-lock file is WARN and only the BMO Lead accepts it with a 20+ character reason."
  - "Certification is blocked while any WARN file is uncommitted."
  - "Agents cannot run any decision Action; AI summary requires a named approval."

required_business_decisions:
  - "PMO evidence for FS-01 and FS-13."
  - "PMO answers for FS-02 and FS-03."
  - "IA or security decision for FS-04 document health screening."
  - "Decision owner ruling on D6 / FS-11 rollbackScoring scope."
  - "Release decision for running EVAL-001 outside AFNET."
  - "Full MVP approval stays a separate business-owner decision (FS-06)."

features_to_defer:
  - "Keyboard scoring dock shortcuts and the custom radar, unless FS-13 evidence exists."
  - "rollbackScoring, pending D6."
  - "Source freshness in the app (screens.md open decision 3) and Failure Tests decision guards if the Action log is not readable."
  - "Whole-document health screening (FS-08)."
  - "AI fit, similar records and other AI items beyond summary and visibility."
  - "Assignments Officer, HQ Viewer and Career Planner roles and pages."
  - "Exports."

no_go_conditions:
  - "Selecting Option C without recorded FS-01 evidence."
  - "Selecting Option B without FS-13 evidence or a stated basis that B meets the boundary without custom widgets."
  - "Neither nested ANY/ALL policy nor a denormalized fallback passes the five-user test for orbitScore (blocks every option)."
  - "Actions cannot write exactly one DecisionEvent in the same transaction."
  - "Identity fields (voterId, actorId, userId) can be typed by the user."
  - "File upload is unavailable and the source-link fallback is not validated, so the ADR-010 file gate cannot be built."
  - "A health-screen failure on a file or free text can be saved or committed."
  - "Any build step uses fictional or sample records."
  - "Treating EVAL-001 or ADR-011 as authority for Phase B, a pilot, data onboarding or scope expansion."

recommended_next_step: "Decision owner: send the PMO request for FS-13 and FS-01 evidence, run the tenant tests for nested policy, Group IDs, same-transaction DecisionEvent and CanonicalFile seat propagation, then start Round 2 with A preferred and B alternate."