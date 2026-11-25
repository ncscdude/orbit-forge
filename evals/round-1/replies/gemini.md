---
model: gemini
round: 1
packet_tag: EVAL-001-v2.1
date: 2026-11-25
---
evaluation_id: "EVAL-001"
evaluator:
  model: "Gemini"
  environment: "AFNET"
  date: "2026-11-25"
  packet_version: "v2.1-2026-11-25"
  repository_baseline: "orbit-helios main a29d89d"
recommended_option: "A"
option_b_basis: ""
option_selection_status:
  option_a: "eligible"
  option_b: "ineligible"
  option_c: "selection_pending_pmo_hosting_evidence"
confidence: "medium"
summary:
  decision_logic: "Option A (Workshop-first) is recommended for the EVAL-001 one-board boundary because it is the only currently eligible option that avoids both unverified PMO gates (FS-13 for custom Workshop widgets and FS-01 for custom React/OSDK hosting), delivers the fastest path to the 8-page and 17-Action MVP, and relies on the same platform-enforced granular security policies and Function-backed Actions as Options B and C; confidence is medium until Phase A discovery and tenant policy/Action tests are executed."
option_criterion_ratings:
  - option: "A"
    criterion: "C1"
    rating: 4
    reason: "Enforces board, score, file, and ledger visibility through confirmed Envision granular policies and Function-backed Actions, pending tenant tests on nested ANY/ALL and Group IDs operators."
  - option: "A"
    criterion: "C2"
    rating: 4
    reason: "Supports all 17 EVAL-001 Actions, create-only DecisionEvents, and ADR-010 file canonicalizer gates through Ontology Actions, pending PMO confirmation of file upload storage (FS-02)."
  - option: "A"
    criterion: "C3"
    rating: 5
    reason: "Fastest path to build and test the 8-page, 17-Action EVAL-001 boundary using standard Workshop widgets without custom React/OSDK engineering or PMO widget/hosting gates."
  - option: "A"
    criterion: "C4"
    rating: 4
    reason: "Standard Workshop Object Tables, Filter Lists, Metric Cards, Tabs, and Action forms cover core queues, dashboards, file workflow, and controlled Actions across 7 of 8 MVP pages."
  - option: "A"
    criterion: "C5"
    rating: 2
    reason: "Standard Workshop widgets cannot natively replicate the keyboard-driven scoring dock or specialized anti-anchored reveal UX, relying on conditional visibility via canSeeAiItem as a fallback."
  - option: "A"
    criterion: "C6"
    rating: 4
    reason: "Supports advisory, approval-gated AIP Logic functions with President-controlled visibility natively in Envision, pending PMO confirmation of PII-approved models (FS-03)."
  - option: "A"
    criterion: "C7"
    rating: 4
    reason: "Lowest hosting and sustainment risk by staying inside Envision without custom front-end hosting or custom widget maintenance, pending PMO ATO inheritance confirmation (FS-03)."
  - option: "B"
    criterion: "C1"
    rating: 4
    reason: "Uses the same platform-enforced Envision granular security policies and Function-backed Actions as Option A, with an added custom-widget-to-Action boundary to verify."
  - option: "B"
    criterion: "C2"
    rating: 4
    reason: "Preserves the same 17 Function-backed Actions and create-only DecisionEvents as Option A, while requiring verification of custom widget event bindings to governed Actions."
  - option: "B"
    criterion: "C3"
    rating: 3
    reason: "Moderate MVP speed because standard Workshop covers most pages, but building and binding custom React widgets adds engineering effort and is blocked by unverified PMO authorization (FS-13)."
  - option: "B"
    criterion: "C4"
    rating: 4
    reason: "Provides strong operator usability by pairing standard Workshop tables, filters, and forms with a tailored scoring dock on Panel Workspace."
  - option: "B"
    criterion: "C5"
    rating: 4
    reason: "Embedding a custom React/TypeScript widget in Workshop can support the keyboard scoring dock and anti-anchored reveal on Panel Workspace if PMO authorization (FS-13) and tenant tests pass."
  - option: "B"
    criterion: "C6"
    rating: 4
    reason: "Maintains the same advisory, human-in-the-loop AIP Logic governance and President visibility controls as Option A, pending PMO model approval (FS-03)."
  - option: "B"
    criterion: "C7"
    rating: 3
    reason: "Carries moderate sustainment risk from unverified PMO custom-widget authorization (FS-13), Vite/OSDK widget code maintenance, and unconfirmed web.git.mil release paths."
  - option: "C"
    criterion: "C1"
    rating: 3
    reason: "Relies on Envision platform policies through the OSDK, but adds an unverified external or custom-app hosting and identity-adapter boundary that requires tenant and security validation."
  - option: "C"
    criterion: "C2"
    rating: 4
    reason: "Executes the same 17 Function-backed Ontology Actions and create-only DecisionEvents through the data adapter, pending verification of OSDK Action execution and file upload handling."
  - option: "C"
    criterion: "C3"
    rating: 2
    reason: "Slowest path to the EVAL-001 boundary because it requires building the full 8-page React app, identity/data adapters, and OSDK integration while waiting on PMO hosting approval (FS-01)."
  - option: "C"
    criterion: "C4"
    rating: 4
    reason: "Full front-end control enables tailored queues, filters, dashboards, and file canonicalizer workflows closely aligned with the orbit-envision mvp-scope reference."
  - option: "C"
    criterion: "C5"
    rating: 5
    reason: "Offers the highest flexibility for the anti-anchored scoring dock, keyboard shortcuts, 8-lens Panel Workspace, and future specialized views without Workshop widget constraints."
  - option: "C"
    criterion: "C6"
    rating: 3
    reason: "Keeps agents advisory through platform Actions and pending PMO-approved models (FS-03), but requires custom adapter wiring to enforce canSeeAiItem and human approval flows in React."
  - option: "C"
    criterion: "C7"
    rating: 1
    reason: "Highest hosting and sustainment risk due to absent PMO hosting evidence (FS-01), potential standalone AFNET ATO/security package if hosted outside Envision, and full React codebase sustainment."
claim_register:
  - statement: "Envision granular policy builder offers Current user and Property conditions only, with operators 'is equal to' and 'is included in', and no related-object condition."
    label: "verified"
    source: "sources-a29d89d.md (platforms/envision/mapping.yaml, tenant_facts_confirmed_2026_10_28)"
  - statement: "Current user attributes confirmed in Envision include User ID, Group IDs, Markings, arbiter:dod-id, geoaxis:dodid, arbiter:uic, and arbiter:assignment."
    label: "verified"
    source: "sources-a29d89d.md (platforms/envision/mapping.yaml, tenant_facts_confirmed_2026_10_28)"
  - statement: "Existing DAF Ontology objects confirmed to exist are Airman/Guardian, Academic Education (u0gjzvsc.academic-education), Duty (u0gjzvsc.duty), Airman/Guardian Training (u0gjzvsc.airman-training), and Decoration."
    label: "verified"
    source: "sources-a29d89d.md (platforms/envision/mapping.yaml; platforms/envision/build-spec.md)"
  - statement: "EVAL-001 boundary is 1 board, 5 roles, 8 pages, and 17 Actions, approved by Maj Ruiz for EVAL-001 only while the full MVP remains proposed."
    label: "verified"
    source: "sources-a29d89d.md (ADR-009; spec/mvp-scope.yaml; STATE.md)"
  - statement: "Phase A Discovery (S1 to S5) is recorded as not started as of 2026-11-24, and Step 6 / BF-001 tenant work after 2026-11-12 is superseded and not evaluation evidence."
    label: "verified"
    source: "sources-a29d89d.md (STATE.md) and EVAL-001 packet v2.1 (Baseline update required before Round 1)"
  - statement: "AIP Assist has been wrong once about a tenant feature (claiming a related-object security policy condition existed)."
    label: "verified"
    source: "sources-a29d89d.md (platforms/envision/mapping.yaml; platforms/envision/runbook.md)"
  - statement: "Workshop is the main app builder and can embed custom React/TypeScript widgets (@osdk/widget.client-react on Vite), and Envision IL5/6 ATO covers apps inside the platform."
    label: "assumption"
    source: "EVAL-001 packet v2.1 (gemini-handoff.yaml STEP-4, CAP-5, CAP-6)"
  - statement: "If Envision file uploads are unavailable, source systems can retain files while ORBIT stores CanonicalFile metadata and links."
    label: "assumption"
    source: "EVAL-001 packet v2.1 (FS-07)"
  - statement: "The full MVP scope beyond the EVAL-001 boundary, 12+ custom orbit* object types, 8 security groups, and 17 Function-backed Actions are planned designs not yet built in the tenant."
    label: "proposal"
    source: "EVAL-001 packet v2.1 (FS-06; gemini-handoff.yaml CAP-2, CAP-3, SET-1 to SET-5)"
  - statement: "PMO hosting evidence for a custom React app inside Envision or at another accredited AFNET host is not recorded."
    label: "open_decision"
    source: "EVAL-001 packet v2.1 (FS-01)"
  - statement: "PMO authorization for custom Workshop widgets in Envision is not recorded."
    label: "open_decision"
    source: "EVAL-001 packet v2.1 (FS-13)"
  - statement: "PMO confirmation of uploaded-file storage location, whether uploads are allowed, approved PII LLM models, and ATO inheritance is not recorded."
    label: "open_decision"
    source: "EVAL-001 packet v2.1 (FS-02, FS-03)"
  - statement: "Inclusion of rollbackScoring in Round 2 testing (D6) and security approval for whole-document health screening (FS-04) remain undecided."
    label: "open_decision"
    source: "EVAL-001 packet v2.1 (FS-04, FS-11)"
  - statement: "Full document health-screening capability beyond free-text screening and specific PMO-approved LLM models for PII in AIP Logic are unknown."
    label: "unknown"
    source: "EVAL-001 packet v2.1 (FS-08; gemini-handoff.yaml CAP-10)"
verified_facts_used:
  - "Envision granular policy builder supports Current user and Property conditions with 'is equal to' and 'is included in' operators only, and no related-object condition (platforms/envision/mapping.yaml)."
  - "Confirmed user attributes include User ID, Group IDs, Markings, arbiter:dod-id, geoaxis:dodid, arbiter:uic, and arbiter:assignment (platforms/envision/mapping.yaml)."
  - "Five DAF Ontology objects are confirmed to exist: Airman/Guardian, Academic Education, Duty, Airman/Guardian Training, and Decoration (platforms/envision/build-spec.md)."
  - "EVAL-001 boundary is 1 board, 5 roles, 8 pages, and 17 Actions, approved by Maj Ruiz for EVAL-001 only (ADR-009, spec/mvp-scope.yaml)."
  - "ADR-010 defines the file canonicalizer with primary types (SOI, ROPs, SURF, ARMS, PSDM), fallback types (meeting, agenda, minutes, sop, checklist, report), catch-all UNKNOWN, 00SRT buffer, post-lock WARN requiring BMO Lead acceptance with reason, and certification blocking while any WARN file is uncommitted (ADR-010, spec/actions.yaml)."
  - "ADR-005 requires role-scoped DecisionEvent access and prohibits score values in event summaries or payloads (ADR-005, spec/security-rules.yaml)."
  - "For EVAL-001 only, ADR-001's front-end choice is not binding until ADR-011 (EVAL-001 packet v2.1)."
assumptions_made:
  - "Standard Workshop widgets and conditional visibility (bound to canSeeAiItem) can implement the 8 EVAL-001 pages without custom widgets, with reduced keyboard/UX polish on the scoring dock."
  - "Workshop, TypeScript Functions, Function-backed Actions, create-only object permissions, and branches behave in the tenant as described by AIP Assist (CAP-5, CAP-9, CAP-11)."
  - "Staying inside Envision with standard Workshop widgets avoids a standalone AFNET ATO package, subject to PMO ATO inheritance confirmation (FS-03)."
  - "If Envision file uploads are not permitted, the source-system file-link fallback (FS-07) can satisfy CanonicalFile workflows."
proposals:
  - "Select Option A (Workshop-first) as the leading candidate for Round 2 thin one-board workflow, security, and failure testing."
  - "Complete Phase A discovery (S1 to S5) and tenant security/Action capability tests before building Workshop pages or committing to custom widgets or OSDK."
  - "Keep Option B and Option C as documented alternates only if PMO provides written evidence for FS-13 (custom widgets) or FS-01 (custom-app hosting)."
open_decisions:
  - "FS-01: PMO evidence for a compliant custom-app hosting path inside Envision or another accredited AFNET host (gates Option C selection)."
  - "FS-13: PMO authorization for custom Workshop widgets in Envision (gates Option B selection with custom widgets)."
  - "FS-02: PMO confirmation of uploaded-file storage location and whether uploads are allowed in the Envision project."
  - "FS-03: PMO confirmation of LLM models approved for PII in AIP Logic and ATO inheritance coverage."
  - "FS-04: IA office / Gov Lead approval for screening whole uploaded documents for health information."
  - "FS-05: Enterprise policy confirmation for the BMO-confirmed document taxonomy."
  - "FS-11 (D6): Decision owner determination on whether rollbackScoring is added to Round 2 scope."
  - "AO decision on whether exports (packet CSV, PSDM package) are allowed or view-only."
unknowns:
  - "Availability and schema of unlocated DAF sources: Evaluation (OPR/EPR), Unit, Position/Billet (UMD), MyVector SOI/endorsement, DAFLR Certifications, and MilPDS SEI codes."
  - "Whether Envision granular policy builder supports nesting ANY and ALL condition groups (needed for orbitScore) and which operator Group IDs offers against a list of groups."
  - "Whether Action submission criteria can compare arbiter:dod-id against an object parameter property for conflict-of-interest enforcement."
  - "Whether the builder role can create the 8 ORBIT security groups in Envision."
  - "Full document health-screening capability beyond free-text screening (FS-08)."
  - "Specific PMO-approved LLM models available for PII in the tenant (CAP-10)."
unsupported_or_uncertain_claims:
  - "AIP Assist claims regarding Workshop custom widget embedding (@osdk/widget.client-react), Action audit logging, branching on real subsets, and IL5/6 ATO inheritance have not been verified by tenant build execution."
  - "Repository runbook and build-spec contain an unresolved internal contradiction on Workshop-only controls versus ADR-001 custom React app (CONF-3)."
required_tenant_tests:
  - "Execute Phase A Discovery (S1 to S5) in Ontology Manager, Data Catalog, and Data Source Dashboard to record schema and refresh cadence for Airman/Guardian, Evaluation, Unit, Position, SOI/endorsement, Certifications, and SEI."
  - "Test granular policy builder in Ontology Manager Security tab for nested ANY/ALL condition groups on orbitScore (MISS-3) and Group IDs list operators (MISS-4)."
  - "Test Action submission criteria comparing Current user arbiter:dod-id against a BoardRecord personId property for conflict-of-interest blocking (MISS-5)."
  - "Verify whether the builder role can create the 8 ORBIT security groups in Session S6 (MISS-6)."
  - "Verify create-only object permissions with targeted field exceptions (seatedUserIds, boardCertified) and Function-backed Action execution in the tenant."
  - "Verify Workshop conditional visibility bound to a Function (canSeeAiItem) and standard widget support for the 8 EVAL-001 pages."
required_security_tests:
  - "Five-user policy test matrix (seated panelist, unseated panelist, seated president, BMO lead, admin) across BoardRecord, Score, DecisionEvent, and CanonicalFile."
  - "Verify unseated users cannot view board-scoped records, protected scores, or committed files."
  - "Verify panelists see only their own scores before certification and only their own DecisionEvents, with zero score values in event summaries or payloads."
  - "Verify conflict-of-interest check blocks self-scoring and Admin cannot vote, edit scores, make roster decisions, certify, or accept files."
  - "Verify ADR-010 file gate: sole unknown-type FAIL routes as UNKNOWN/WARN in 00SRT, health-screen or other FAIL rejects, post-lock files force WARN requiring BMO Lead acceptance with reason, uncommitted WARN blocks certification, and panelists see committed files only."
  - "Verify agent boundary: AI outputs remain advisory proposals requiring human approval and cannot execute decision Actions."
required_business_decisions:
  - "PMO written responses on FS-01 (custom-app hosting), FS-13 (custom Workshop widgets), FS-02 (file upload storage), and FS-03 (approved PII models and ATO inheritance) requested by Maj Ruiz."
  - "Decision owner resolution of D6 (FS-11) on whether rollbackScoring is added to Round 2 testing."
  - "IA office / Gov Lead approval of whole-document health screening (FS-04)."
  - "Business owner (Maj Ruiz) approval of full MVP scope beyond EVAL-001 (FS-06) before cutting Phase B/C to MVP."
features_to_defer:
  - "Future-state roles outside EVAL-001: Assignments Officer, HQ Strategic Viewer, and CFM / Career Planner (FS-09)."
  - "Next-increment pages: Command Center, Match Lab, Cross Analytics, Career Planner N-Box, Operations Registers, and Access Admin."
  - "rollbackScoring unless D6 (FS-11) is explicitly resolved to include it in EVAL-001."
  - "Custom React widgets (scoring dock, Match Lab sliders, 3x3 N-Box) and full custom React/OSDK front end until PMO evidence resolves FS-13 or FS-01."
  - "Demo hash-chain verification, demo drill buttons, and export features pending AO approval."
no_go_conditions:
  - "Granular security policies cannot enforce board scoping, pre-certification score isolation, role-scoped DecisionEvent access, or committed-only CanonicalFile visibility at the platform layer."
  - "Conflict-of-interest blocking or Admin non-decision enforcement cannot be guaranteed by platform Actions."
  - "Health data cannot be excluded from ORBIT or flagged free text/files are not rejected."
  - "No compliant file-handling mechanism (upload storage or approved source-link fallback) exists to enforce ADR-010 WARN/00SRT and certification gates."
  - "Any attempt to select Option C without FS-01 PMO hosting evidence or Option B with custom widgets without FS-13 PMO authorization."
recommended_next_step: "Send the PMO questions (FS-01, FS-02, FS-03, FS-13) via Maj Ruiz and execute Phase A discovery (S1 to S5) plus the tenant granular-policy and Action-criteria tests (MISS-3, MISS-4, MISS-5) to prepare Option A for Round 2 workflow, security, and failure testing."