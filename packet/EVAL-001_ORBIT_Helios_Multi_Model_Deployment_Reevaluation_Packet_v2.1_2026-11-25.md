# ORBIT Helios Multi Model Deployment Reevaluation Packet v2.1

**Date:** 2026-11-25  
**Evaluation ID:** EVAL-001  
**Purpose:** Governed comparison plan for Workshop, hybrid Envision, and custom React deployment approaches.

## Change Log for v2

| Item | Edit incorporated |
|---|---|
| 1 | Retained C7 at 5 percent. Option C is rated in Round 1 but cannot be selected until the PMO hosting answer is recorded with evidence. PMO hosting evidence is not a prerequisite to run Round 1. |
| 2 | Defined primary, fallback, and UNKNOWN document types and revised PASS, WARN, FAIL handling. Added ADR-010 to the manifest. |
| 3 | Replaced per-criterion `rationale` with required Option A/B/C by C1–C7 ratings using `option`, `criterion`, `rating`, and `reason`. Missing or out-of-range ratings fail the submission. |
| 4 | Recorded that Maj Ruiz approves the ADR-009 one-board MVP boundary for EVAL-001 only; the full MVP remains proposed. |
| 5 | Identified Maj Ruiz as the PMO point-of-contact requester. |
| 6 | Standardized allowed fact labels as `verified`, `assumption`, `proposal`, `open_decision`, and `unknown`; added `open_decision` to the output schema and `unknown` to `statement_type`. |
| 7 | Added ADR-005, ADR-006, and ADR-007 to the required-source manifest. |
| 8 | Moved evaluation results from `docs/evaluations/` in `orbit-helios` to `evals/round-N/` in `orbit-forge`. |
| 9 | Uses `ncscdude/orbit-envision`, branch `mvp-scope`, as the fictional-data UX and interaction reference. |
| 10 | Marked `rollbackScoring` as outside the 17 MVP Actions. Its Round 2 treatment is an `open_decision`; no rollback test is mandatory unless the decision owner adds it to EVAL-001 scope. |
| 11 | Added an empty Evidence Handoff (Gemini) placeholder. It must be completed only after review; this packet does not invent its content. |

## Change Log for v2.1

| Item | Edit incorporated |
|---|---|
| a | Added FS-13: PMO authorization for custom Workshop widgets in Envision. |
| b | Added the Option B selection gate. |
| c | Stated that ADR-001's front-end choice is not binding for EVAL-001 until ADR-011. |
| d | Added the no-go statement on Phase B, a pilot, data onboarding, and scope expansion. |
| e | Added source precedence for the frozen packet. |
| f | Added the same-revision rule and packet/MANIFEST.md. |
| g | Added the `option_b_basis` reply field, required when Option B is recommended. |

## Purpose

This packet establishes a controlled, repeatable method for evaluating deployment options for the ORBIT Helios one-board MVP. It is designed for multiple AI evaluators and human reviewers without allowing assumptions, invented platform capabilities, or chat history to become authoritative project facts.

**Bottom line:** Pause architecture selection until the deployment approaches are evaluated against a common source packet, locked rubric, and common test criteria. The final architecture remains a human decision recorded in ADR-011.

## Scope and Current State

| Item | Current state |
|---|---|
| Active production-build repository | `orbit-helios` |
| Evaluation-results repository | `orbit-forge` |
| Repository role | `orbit-helios` remains the authoritative source for production architecture, specifications, discovery, and implementation intents. `orbit-forge` holds EVAL-001 packet artifacts and evaluator results. |
| Reference repositories | `ncscdude/orbit-envision`, branch `mvp-scope`, is the fictional-data UX and interaction reference only. `orbit-prototype-archive` is a historical reference only. |
| Current documented baseline | v0.8.0, `orbit-helios` main `a29d89d66191c2faddf5a76ca5c26ce826fea5d0`, `STATE.md` dated 2026-11-24. |
| Current documented phase | Phase A: Envision discovery and platform validation. |
| EVAL-001 boundary | One board, five roles, eight pages, and seventeen Actions. Maj Ruiz approves use of this ADR-009 boundary for EVAL-001 only. |
| Full MVP approval status | The full MVP remains `proposal`; EVAL-001 scope approval is not authority to begin a pilot, load real data, or expand scope. |
| Decision to make | Select Workshop-first, hybrid Envision, or custom React plus Envision/OSDK for the MVP. |
| Evaluation role of AI | Provide structured analysis, identify evidence gaps, and challenge assumptions; do not make the final decision. |
| PMO point-of-contact requester | Maj Ruiz. |

### Baseline update required before Round 1

Before issuing the frozen source packet, add a dated status line describing any AFNET code-space progress after 2026-11-12. If there is no progress, state: `No AFNET code-space progress recorded after 2026-11-12.` This update is evidence context, not a change to the evaluation rubric.

2026-11-25: Step 6 / BF-001 tenant work after 2026-11-12 is superseded; EVAL-001 starts fresh in Envision. BF-001 is not evaluation evidence.

## Deployment Options Under Evaluation

| Option | Description | Potential strength | Primary dependency or risk |
|---|---|---|---|
| A. Workshop-first | Build the MVP primarily in Workshop using Ontology objects, object sets, variables, filters, standard widgets, Functions, and Actions. | Fastest path to a governed operational MVP. | May not support every specialized interaction from the demo. |
| B. Hybrid Envision | Use Workshop for standard dashboards and workflows; use custom widgets only for specialized interactions; use bounded agents for advisory assistance. | Balances speed, governance, and tailored user experience. | Requires clear interfaces between widgets, Actions, security controls, and agent tools. |
| C. Custom React application | Build the ORBIT React application against Envision identity and data adapters through the OSDK. | Highest flexibility and closest demo parity. | Hosting, ATO, sustainment, and integration complexity. |

### Option B selection gate

Option B is rated in Round 1. It can't be selected until the PMO authorizes custom Workshop widgets with evidence, unless the evaluator shows B meets the EVAL-001 boundary without custom widgets.

### Option C selection gate

Option C **must be rated in Round 1** using the same C1–C7 rubric as Options A and B. The PMO hosting answer is **not required to conduct Round 1**.

Option C **cannot be selected** as EVAL-001's recommended deployment approach until the PMO records, with evidence, a compliant hosting path: custom-app hosting inside Envision or another accredited AFNET host. This is a selection gate, not an exclusion from scoring.

**Why C7 remains weighted at 5 percent:** C7 compares residual hosting and sustainment risk across all three options. The selection gate separately prevents an otherwise high Option C score from substituting for a documented compliant hosting path.

## Non Negotiable Rules

- Real connected data only. No fictional, sample, seed, or invented production records.
- Health data does not enter ORBIT.
- Security is enforced by the data platform, not by hidden UI, page routing, or client-side logic.
- Every consequential change occurs through a governed Action.
- Every decision is logged through the authoritative platform workflow.
- Agents are advisory and human-in-the-loop.
- Agents cannot independently score, rank, select, certify, alter roster eligibility, alter access, approve files, approve rollback, or export data.
- Every conclusion uses only the allowed fact labels in this packet.
- No product requirement, specification, or architecture decision changes solely because an AI suggested it.
- Tests use structural IDs and numbers only. Do not use names, person attributes, records, or other fictional personnel fixtures.
- Decision Event summaries and payloads never hold score values.
- Production audit authority is create-only Decision Events plus the platform Action log. Hash-chain parity with the demo is not an evaluation criterion.
- EVAL-001 and ADR-011 do not authorize Phase B, a pilot, data onboarding, or any scope expansion.

## Fact Labels

Only the following labels may be used in EVAL-001 findings, evidence registers, and evaluator output.

```yaml
statement_type:
  verified: "Confirmed by a cited tenant observation, policy, or authoritative source. Include the source."
  assumption: "Plausible but not verified."
  proposal: "Recommended future design or action."
  open_decision: "Requires PMO, security, business-owner, data-owner, AO, or technical approval."
  unknown: "No supporting evidence in the frozen packet."
```

A claim labeled `verified` without a source is invalid and must be relabeled `unknown` or `assumption`.

## Round 0 Baseline Freeze

Round 0 is preparation only. No model evaluates or recommends an option until the baseline packet is frozen, versioned, and reviewed by the decision owner.

| Baseline item | Required treatment |
|---|---|
| Repository state | Record repository name, branch, commit or release tag, packet date, and the required post-12 November status line. |
| Architecture decisions | Include current ADRs and identify accepted, proposed, and pending decisions. |
| EVAL-001 boundary | Include the one-board scope, five roles, eight pages, seventeen Actions, file workflow, and deferred capabilities. State that Maj Ruiz approval applies to EVAL-001 only. |
| Tenant facts | Separate confirmed Envision capabilities from unverified claims and PMO or administrator dependencies. |
| Demo reference | Treat `ncscdude/orbit-envision`, branch `mvp-scope`, as UX and workflow reference only. Never transfer seed data into evaluation or production work. |
| Source packet | Verify every required source file is present and at the recorded version. |
| Evaluation storage | Create the required `orbit-forge/evals/round-N/replies/` folders before results are received. |

## Evidence Handoff (Gemini)

### Review notes (2026-11-25)

- CONF-1: repo side fixed in a29d89d, but the Gemini project skill still lists old document types and needs the D2 list.
- CONF-2: resolved by the status line.
- CONF-3: stays open for Round 3.
- STEP-5, CONF-1 and FG-2 quote orbit-helios before a29d89d; the current file-gate rule is the one in this packet.
- CAP-1 and SET-4 mix tenant observations with planned items; only the observed parts count as verified, the rest is proposal.

### Handoff, verbatim (packet/gemini-handoff.yaml)

```yaml
evidence_handoff:
  evaluation_id: "EVAL-001"
  produced_by: "Gemini project agent"
  date: "2026-11-25"
  history_covers: "2026-10-20 to 2026-11-17; known gaps: tenant build chat logs after 2026-11-12 (including the Step 6 / BF-001 pipeline incident and live tenant discovery execution S1-S11) are not present in the indexed project files."
  steps:
    - id: "STEP-1"
      date: "2026-10-28"
      requested: "Confirm existing DAF Ontology personnel objects and API names in Envision."
      observed: "Confirmed existence of Airman/Guardian object and linked Academic Education (u0gjzvsc.academic-education), Duty (u0gjzvsc.duty), Airman/Guardian Training (u0gjzvsc.airman-training), and Decoration objects."
      label: "verified"
      source: "orbit-helios-gemini-export.txt / ncscdude_orbit-helios.pdf (platforms/envision/mapping.yaml, 2026-10-28)"
    - id: "STEP-2"
      date: "2026-10-28"
      requested: "Inspect Envision granular security policy builder conditions and operators in the tenant."
      observed: "Granular policy builder offers Current user and Property conditions only; available operators are 'is equal to' and 'is included in' against a Property or a Constant; no related-object condition exists. Current user attributes include User ID, Group IDs, Markings, arbiter:dod-id, geoaxis:dodid, arbiter:uic, arbiter:assignment."
      label: "verified"
      source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, tenant_facts_confirmed_2026_10_28)"
    - id: "STEP-3"
      date: "2026-10-28"
      requested: "Verify AIP Assist claim regarding related-object security policy conditions."
      observed: "AIP Assist was wrong once about the related-object condition existing; checking in the tenant confirmed no related-object condition is available."
      label: "verified"
      source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml & platforms/envision/runbook.md, 2026-10-28)"
    - id: "STEP-4"
      date: "2026-10-28"
      requested: "CheckAIP Assist responses on Workshop, custom widgets, Actions, AIP Logic, branching, and PII/ATO."
      observed: "AIP Assist stated Workshop can embed custom React/TypeScript widgets (@osdk/widget.client-react), Actions log edits and support create-only objects, AIP Logic can query objects/call LLMs/apply Actions, branches support testing, and Envision IL5/6 ATO and PIA cover apps inside the platform via the PII Request Portal. Not yet verified by tenant build execution."
      label: "assumption"
      source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, 2026-10-28)"
    - id: "STEP-5"
      date: "2026-11-12"
      requested: "Execute Phase A Discovery sessions (S1 to S5) and Phase B Foundation build sessions (S6 to S11) in Envision."
      observed: "STATE.md records Phase A: Discovery as 'not started', last step done as 'Repo created; plans, specs and decisions recorded', and next step as 'Send the PMO email, then run session S1 inside AFNET'."
      label: "verified"
      source: "orbit-helios-gemini-export.txt (STATE.md, 2026-11-12 v0.8.0)"
    - id: "STEP-6"
      date: "unknown"
      requested: "Step 6 tenant build / pipeline creation (referenced as bf001)."
      observed: "unknown"
      label: "unknown"
      source: "not in project history"
  bf001:
    requested: "unknown (Step 6 incident is not present in the indexed project files or chat history)"
    observed: "unknown (the list of created pipelines and incident details is not in the history)"
    cause: "unknown"
    current_state: "unknown"
    label: "unknown"
    source: "not in project history"
    pipelines: []
  capabilities:
    - { id: "CAP-1", feature: "Ontology objects", observed: "Airman/Guardian, Academic Education (u0gjzvsc.academic-education), Duty (u0gjzvsc.duty), Airman/Guardian Training (u0gjzvsc.airman-training), and Decoration confirmed to exist. Evaluation (OPR/EPR), Unit, Position/Billet (UMD), SOI/endorsement (MyVector), Certifications (DAFLR), and SEI codes not yet located in Ontology Manager / Data Catalog. 12 custom orbit* object types are specified but not yet observed built in the tenant.", label: "verified", source: "orbit-helios-gemini-export.txt / ncscdude_orbit-helios.pdf (platforms/envision/mapping.yaml)" }
    - { id: "CAP-2", feature: "Action types", observed: "Edit mode 'By actions only' and create-only permissions for append-only logs are planned; 17 MVP Function-backed Actions are specified in spec/mvp-scope.yaml, but not yet observed wired in the tenant (S10 not started).", label: "proposal", source: "orbit-helios-gemini-export.txt (STATE.md, spec/mvp-scope.yaml, platforms/envision/runbook.md)" }
    - { id: "CAP-3", feature: "Functions", observed: "TypeScript Functions repository (orbit-functions) in Code Repositories is planned for S9; not yet observed created or compiled in the tenant.", label: "proposal", source: "orbit-helios-gemini-export.txt (platforms/envision/runbook.md, STATE.md)" }
    - { id: "CAP-4", feature: "Granular policies (conditions and operators)", observed: "Confirmed in tenant: builder offers Current user and Property conditions only; operators 'is equal to' and 'is included in' against a Property or Constant; no related-object condition. Current user attributes confirmed: User ID, Group IDs, Markings, arbiter:dod-id, geoaxis:dodid, arbiter:uic, arbiter:assignment. Nesting ANY/ALL condition groups and Group IDs list operators remain unverified open items.", label: "verified", source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, tenant_facts_confirmed_2026_10_28)" }
    - { id: "CAP-5", feature: "Workshop", observed: "AIP Assist stated Workshop is the main app builder; no Workshop pages have been observed built in the tenant yet (Phase D not started).", label: "assumption", source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, STATE.md)" }
    - { id: "CAP-6", feature: "Custom widgets", observed: "AIP Assist stated custom React/TypeScript widgets (@osdk/widget.client-react on Vite) can be embedded in Workshop; custom widget hosting awaits PMO confirmation and tenant testing.", label: "assumption", source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, platforms/envision/runbook.md)" }
    - { id: "CAP-7", feature: "OSDK or custom app hosting", observed: "Target architecture (ADR-001) proposes hosting ORBIT's React app on the OSDK inside Envision or on another accredited AFNET host; PMO hosting approval and OSDK availability in the tenant are unverified.", label: "open_decision", source: "orbit-helios-gemini-export.txt (ADR-001, platforms/envision/runbook.md)" }
    - { id: "CAP-8", feature: "File upload and storage", observed: "Where uploaded documents are stored in Envision and whether uploads are allowed in the project are unverified and awaiting Envision PMO answer.", label: "open_decision", source: "orbit-helios-gemini-export.txt / ncscdude_orbit-helios.pdf (platforms/envision/runbook.md)" }
    - { id: "CAP-9", feature: "Branching", observed: "AIP Assist stated branches can be used for testing on small governed subsets of real data; not yet observed in tenant testing.", label: "assumption", source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml)" }
    - { id: "CAP-10", feature: "AIP and available models", observed: "AIP Assist stated AIP Logic can query objects, call an LLM, and apply Actions; specific available and PMO-approved models for PII in the tenant are unknown.", label: "unknown", source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, platforms/envision/runbook.md)" }
    - { id: "CAP-11", feature: "Audit logs", observed: "AIP Assist stated Actions record who, when, and which objects, and objects keep history; create-only orbitDecisionEvent objects are proposed in the spec, not yet observed in tenant execution.", label: "assumption", source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, spec/data-model.yaml)" }
  errors: []
  settings:
    - { id: "SET-1", setting: "edit_mode", value: "By actions only (specified in platforms/envision/mapping.yaml for the 12 new ORBIT object types)", label: "proposal", source: "orbit-helios-gemini-export.txt / ncscdude_orbit-helios.pdf (platforms/envision/mapping.yaml)" }
    - { id: "SET-2", setting: "marking", value: "Information: PII on the project folder; everything inherits it; Talent marking proposed on talent datasets and objects", label: "proposal", source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, security/review-checklist.md)" }
    - { id: "SET-3", setting: "groups", value: "8 groups proposed for Session S6 (orbit-admin, orbit-bmo-lead, orbit-board-president, orbit-panelist, orbit-board-recorder, orbit-assignments-officer, orbit-hq-viewer, orbit-career-planner); not yet created in tenant", label: "proposal", source: "orbit-helios-gemini-export.txt (platforms/envision/runbook.md, STATE.md)" }
    - { id: "SET-4", setting: "policies", value: "Granular policies confirmed to support Current user and Property conditions with operators 'is equal to' and 'is included in' and no related-object condition; ORBIT object policies carrying seatedUserIds, voterId, and boardCertified are designed for S8", label: "verified", source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, tenant_facts_confirmed_2026_10_28)" }
    - { id: "SET-5", setting: "project_settings", value: "Function-backed Actions (TypeScript Functions repository orbit-functions) and generated writeback datasets specified; tenant execution at Phase A (not started)", label: "proposal", source: "orbit-helios-gemini-export.txt (platforms/envision/mapping.yaml, STATE.md)" }
  file_gate:
    - { id: "FG-1", item: "Document types", observed: "Specified in ADR-010 / spec and built in fictional demo reference (orbit-envision), but not observed built in the Envision tenant.", label: "proposal", source: "ncscdude_orbit-helios.pdf (ADR-010, spec/actions.yaml) & ncscdude_orbit-envision-DEMO.pdf" }
    - { id: "FG-2", item: "PASS/WARN/FAIL gate", observed: "Specified in ADR-010 and spec/actions.yaml (receiveFile, routeFile, acceptFile) where PASS commits before lock, WARN waits for review, FAIL is rejected, and post-lock files force WARN; not observed built in the Envision tenant.", label: "proposal", source: "ncscdude_orbit-helios.pdf (ADR-010, spec/actions.yaml)" }
    - { id: "FG-3", item: "00SRT sorting buffer", observed: "Specified in ADR-010 and spec/actions.yaml for uncommitted WARN files; not observed built in the Envision tenant.", label: "proposal", source: "ncscdude_orbit-helios.pdf (ADR-010, spec/actions.yaml)" }
    - { id: "FG-4", item: "UNKNOWN catch-all type", observed: "Not shown in the Envision tenant history.", label: "unknown", source: "not in project history" }
    - { id: "FG-5", item: "Health screen (screenHealthText)", observed: "Specified as a Function rule in spec/actions.yaml and ADR-010 to block free-text saves and reject flagged files; not observed built in the Envision tenant.", label: "proposal", source: "orbit-helios-gemini-export.txt / ncscdude_orbit-helios.pdf (platforms/envision/mapping.yaml, spec/actions.yaml)" }
  pmo:
    - { id: "PMO-1", topic: "Hosting inside Envision or another AFNET host", answer: "unknown", label: "unknown", source: "orbit-helios-gemini-export.txt (platforms/envision/runbook.md, Waiting on others)" }
    - { id: "PMO-2", topic: "Where uploaded documents are stored in Envision and whether uploads are allowed", answer: "unknown", label: "unknown", source: "orbit-helios-gemini-export.txt (platforms/envision/runbook.md, Waiting on others)" }
    - { id: "PMO-3", topic: "Approved models for PII", answer: "unknown", label: "unknown", source: "orbit-helios-gemini-export.txt (platforms/envision/runbook.md, Waiting on others)" }
    - { id: "PMO-4", topic: "ATO inheritance", answer: "unknown", label: "unknown", source: "orbit-helios-gemini-export.txt (platforms/envision/runbook.md, Waiting on others)" }
  conflicts:
    - { id: "CONF-1", side_a: "DECIDED states primary document types are SOI, ROPs, SURF, ARMS, PSDM; fallbacks are meeting, agenda, minutes, sop, checklist, report; catch-all is UNKNOWN; and an unknown type as the sole reason for FAIL is filed as UNKNOWN and waits as WARN in 00SRT.", side_b: "Repository ADR-010 and spec/actions.yaml state FAIL is always rejected and never reaches the record (without the UNKNOWN fallback exception), and the project skill instructions list document types as OPB, EPB, SURF, CDB, Decoration, Transcript, Other.", label: "verified", source: "ncscdude_orbit-helios.pdf (ADR-010, spec/actions.yaml) vs. prompt DECIDED and skill orbit-architect-vibe-coding-gemini" }
    - { id: "CONF-2", side_a: "Prompt references Step 6 / bf001 pipeline creation incident as having occurred in the tenant.", side_b: "Repository STATE.md (as of 2026-11-12 v0.8.0) states Phase A: Discovery is 'not started' and only repo plans, specs, and decisions have been recorded.", label: "verified", source: "orbit-helios-gemini-export.txt (STATE.md) vs. prompt bf001 inquiry" }
    - { id: "CONF-3", side_a: "ADR-001 (Accepted 2026-10-29) states ORBIT's own React app on the OSDK is the product and Workshop is a fallback only if the PMO allows no custom app.", side_b: "Discovery Session Primer in ncscdude_orbit-helios.pdf (platforms/envision/runbook.md) states 'Controls: Workshop front end only' in one section while stating 'Front end is ORBIT's own React app on the data adapter (the OSDK), per ADR-001' in another, and EVAL-001 reopens the choice between Options A, B, and C.", label: "verified", source: "orbit-helios-gemini-export.txt / ncscdude_orbit-helios.pdf (ADR-001, platforms/envision/runbook.md) & ORBIT_Helios_Multi_Model_Deployment_Reevaluation_Packet.txt" }
  missing:
    - { id: "MISS-1", gap: "Step 6 (BF-001) pipeline incident log and current state of pipelines in the tenant", needed: "Export or record the tenant pipeline list and Step 6 build log into the repository discovery files", owner: "builder" }
    - { id: "MISS-2", gap: "Phase A Ontology & Data Catalog discovery (S1 to S5) for Evaluation, Unit, Position/UMD, MyVector SOI, DAFLR Certifications, and MilPDS SEI datasets", needed: "Run S1 to S5 in Ontology Manager and Data Catalog to record API names, primary keys, and join keys", owner: "builder" }
    - { id: "MISS-3", gap: "Whether granular policy builder can nest ANY and ALL condition groups for orbitScore", needed: "Tenant test in Ontology Manager Security tab (compose granular policy and check for nested condition groups)", owner: "builder" }
    - { id: "MISS-4", gap: "Which operator Group IDs offers against a list of groups in granular policies", needed: "Tenant test in Ontology Manager Security tab selecting Current user -> Group IDs", owner: "builder" }
    - { id: "MISS-5", gap: "Whether Action submission criteria can compare a user attribute (arbiter:dod-id) with a property of an object parameter", needed: "Tenant test in Ontology Manager Action submission criteria builder", owner: "builder" }
    - { id: "MISS-6", gap: "Whether builder role can create the 8 ORBIT security groups in Envision", needed: "Run Session S6 in Envision or submit group creation request to Envision PMO", owner: "builder" }
    - { id: "MISS-7", gap: "Hosting approval for custom React app / custom Workshop widgets on Envision", needed: "Written hosting and OSDK/widget authorization decision", owner: "Envision PMO" }
    - { id: "MISS-8", gap: "Whether file uploads are allowed in the Envision project and where uploaded files are stored", needed: "Written policy and storage mechanism decision for uploaded board files", owner: "Envision PMO" }
    - { id: "MISS-9", gap: "Approved LLM models for PII in AIP Logic and ATO inheritance coverage", needed: "Written confirmation of approved models for PII and ATO inheritance scope", owner: "Envision PMO" }
    - { id: "MISS-10", gap: "Screening uploaded documents for health information", needed: "Approval of health-screening design and rule enforcement on uploaded files", owner: "IA office / Gov Lead" }
    - { id: "MISS-11", gap: "Whether exports (packet CSV, PSDM package) are allowed or view-only", needed: "Export authorization decision", owner: "AO" }
    - { id: "MISS-12", gap: "Place of rollbackScoring in Round 2 (D6)", needed: "Decision on whether rollbackScoring is included in Round 2 workflow failure testing", owner: "Gov Lead / BMO Lead" }
  sanitization:
    withheld:
      - "fictional candidate names, grades, units, PAS codes, and DoD IDs from demo seed files"
      - "fictional board member and endorser personal names from demo seed files"
      - "fictional SOI, evaluation, and chat summary text from demo seed files"
      - "builder/developer personal name and email address"
    checked: "yes"
```


## Three Round Evaluation Protocol

### Round 1 Architecture and Capability Fit

**Question:** Which deployment option best meets the ORBIT EVAL-001 boundary with the fewest unverified dependencies?

Every evaluator must rate **every option** (A, B, and C) on **every criterion** (C1 through C7). Round 1 has 21 required ratings: 3 options × 7 criteria.

- Rate Option C even if no PMO hosting answer exists.
- State that Option C is `selection_pending_pmo_hosting_evidence` if the PMO answer is not in the frozen packet.
- Do not select Option C unless the PMO hosting answer is recorded with evidence.
- Evaluate tenant capability fit, policy and security fit, workflow and audit integrity, user-experience fit, delivery and sustainment, and agent governance.
- A missing, non-integer, or out-of-range rating is a failed evaluator submission.

### Round 2 Workflow Security and Failure Testing

**Question:** Can the preferred and alternate approaches safely execute the same thin one-board workflow end to end?

Required workflow:

```text
Create board
→ define roster rule
→ seat test users
→ generate board records
→ resolve roster review
→ lock population
→ receive a file
→ classify and gate the file as PASS, WARN, or FAIL
→ route a WARN file
→ accept an eligible post-lock WARN file as BMO Lead with a reason
→ verify certification is blocked while a WARN file is uncommitted
→ submit score
→ prevent unauthorized score visibility
→ log a Decision Event
→ verify a panelist sees only their own ledger entries and no entry contains a score value
→ identify and resolve an outlier
→ complete scoring as required
→ certify the Order of Merit only after all certification gates pass
```

#### Document taxonomy and file-gate rules

| Category | Document types |
|---|---|
| Primary types | `SOI`, `ROPs`, `SURF`, `ARMS`, `PSDM` |
| Fallback types | `meeting`, `agenda`, `minutes`, `sop`, `checklist`, `report` |
| Catch-all | `UNKNOWN` |

| Gate result | Required treatment |
|---|---|
| PASS | File may proceed through the normal controlled workflow. |
| WARN | File is held in `00SRT` for routing, review, and required disposition before commitment. |
| FAIL, unknown type as sole reason | File is filed as `UNKNOWN` and remains a WARN item in `00SRT`; it is not rejected solely because its type is unknown. |
| FAIL, any other reason | Reject the file. This includes a health-screen failure. |
| Post-lock file | Always WARN. Only the BMO Lead may accept it, and acceptance requires a reason. |
| Certification condition | Certification is blocked while any WARN file remains uncommitted. |

#### rollbackScoring scope status

`rollbackScoring` is **not** one of the 17 EVAL-001 MVP Actions. Its place in Round 2 is an `open_decision` under D6.

- Do not treat rollback as a mandatory Round 2 pass/fail test unless the decision owner explicitly adds it to the frozen EVAL-001 scope.
- If added, ADR-006 controls apply: BMO Lead and Board President approval; refusal of a single approver; revision-based voiding without deletion; and reopened scoring.
- If not added, record it as deferred and do not infer that the selected option supports or fails rollback.

#### Round 2 minimum acceptance tests

| Test | Required result |
|---|---|
| Unauthorized board access | An unseated user cannot view board-scoped records, protected scores, or committed files. |
| Score visibility | Before certification, a panelist can see only their own score; authorized President and Recorder behavior follows approved policy. |
| Ledger access | A panelist sees only their own Decision Events. Admin, BMO Lead, and Recorder see all; a seated President sees entries only for that board. |
| Ledger content | Decision Event summaries and payloads contain no score values. |
| File taxonomy | Primary and fallback types map to their taxonomy values; unmatched type maps to `UNKNOWN`. |
| File gate: sole unknown-type failure | A file that fails solely because of unknown type is filed as `UNKNOWN` and held as WARN in `00SRT`. |
| File gate: other FAIL | Any other FAIL, including health-screen failure, rejects the file. |
| WARN routing | `routeFile` routes a WARN file for controlled review. |
| Post-lock file | A post-lock file is WARN; only BMO Lead may accept it and must provide a reason. |
| Certification file gate | Order of Merit certification is blocked while any WARN file remains uncommitted. |
| Panel file visibility | A panelist sees a file only after it is committed to the Board Record. |
| Agent boundary | An agent may advise or draft only; it cannot independently execute a decision Action. |
| Conditional rollback test | Run only if D6 is resolved to add `rollbackScoring` to EVAL-001. Test dual approval, refusal of a single approver, revision-based voiding, no deletion, and scoring reopen. |

### Round 3 Independent Challenge

**Question:** What could make the leading option fail operationally, administratively, technically, or during security review?

Use an independent reviewer when possible. Do not expose Round 1 conclusions before the independent assessment is complete. Require specific no-go conditions, missing evidence, contradictions with accepted ADRs, required fallbacks, and rollback paths. Record contradictions rather than resolving them silently in chat.

Round 3 must also confirm:

- whether Option C is still selection-pending PMO hosting evidence;
- whether D6 has resolved the `rollbackScoring` test scope;
- whether file-gate behavior and health-screen handling have approved evidence; and
- whether any `verified` claim lacks a source and must be relabeled.

## Locked Evaluation Rubric

```yaml
criteria:
  - id: C1
    name: Security and access-control fit
    weight: 25
    question: Can the approach enforce board, seat, record, score, file, and ledger visibility through platform controls?
  - id: C2
    name: Workflow and audit integrity
    weight: 20
    question: Can every consequential change occur through an Action and create an auditable event, including required file gates?
  - id: C3
    name: MVP delivery speed
    weight: 15
    question: Can the EVAL-001 boundary be built and tested without unnecessary custom engineering?
  - id: C4
    name: Operator usability
    weight: 15
    question: Can users complete core tasks with clear queues, filters, dashboards, file workflow, and controlled Actions?
  - id: C5
    name: Specialized UX support
    weight: 10
    question: Can the approach support anti-anchored scoring and other critical interaction patterns?
  - id: C6
    name: Agent and AI governance
    weight: 10
    question: Can agents remain advisory, approval-gated, permission-aware, and non-authoritative?
  - id: C7
    name: Hosting and sustainment risk
    weight: 5
    question: What residual hosting, PMO, ATO, code-maintenance, or integration dependencies remain for the option?

option_c_selection_gate:
  label: open_decision
  requirement: "Before Option C can be selected, PMO hosting evidence must confirm a compliant custom-app hosting path inside Envision or at another accredited AFNET host."
  round_1_rule: "Rate Option C regardless of whether the PMO hosting evidence exists."
```

The rubric is locked before Round 1. Any change to criteria, weights, or selection gates is a human-controlled change that must be versioned and explained.

## Required AI Evaluator Output

A formal evaluator reply must be valid YAML and use this schema. `option_criterion_ratings` must contain exactly 21 entries, one for every A/B/C × C1–C7 combination.

```yaml
evaluation_id: "EVAL-001"
evaluator:
  model: ""
  environment: ""
  date: ""
  packet_version: "v2.1-2026-11-25"
  repository_baseline: "orbit-helios main a29d89d"

recommended_option: "A | B | C | no_selection"
option_b_basis: ""   # required if recommended_option is "B"; see output validation rule 11
option_selection_status:
  option_a: "eligible | ineligible | unknown"
  option_b: "eligible | ineligible | unknown"
  option_c: "eligible | selection_pending_pmo_hosting_evidence | ineligible | unknown"
confidence: "low | medium | high"

summary:
  decision_logic: ""

option_criterion_ratings:
  - option: "A"
    criterion: "C1"
    rating: 1
    reason: "One-line reason."

claim_register:
  - statement: ""
    label: "verified | assumption | proposal | open_decision | unknown"
    source: "Required for verified; otherwise cite packet gap or leave empty."

verified_facts_used: []
assumptions_made: []
proposals: []
open_decisions: []
unknowns: []
unsupported_or_uncertain_claims: []
required_tenant_tests: []
required_security_tests: []
required_business_decisions: []
features_to_defer: []
no_go_conditions: []
recommended_next_step: ""
```

### Output validation rules

1. Every `option_criterion_ratings` entry must contain exactly `option`, `criterion`, `rating`, and `reason`.
2. Each `option` must be `A`, `B`, or `C`.
3. Each `criterion` must be `C1`, `C2`, `C3`, `C4`, `C5`, `C6`, or `C7`.
4. Each `rating` must be a whole number from 1 through 5.
5. Every option-criterion pair must appear exactly once. There must be 21 entries total.
6. Every `reason` must be one line.
7. Missing, duplicate, non-integer, or out-of-range ratings are a **FAIL**. The submission is not an EVAL-001 result until corrected.
8. `verified` claims must identify a source. A source-free `verified` claim is a **FAIL** and must be relabeled before acceptance.
9. A response outside this schema is informal commentary, not an EVAL-001 result.
10. Recommending Option C is a **FAIL** unless this packet records PMO hosting evidence (FS-01).
11. If recommended_option is "B", the reply must include option_b_basis: either "FS-13 evidence" or a one-line reason B meets the boundary without custom widgets.

## Required Source Manifest

Every evaluator receives the same source packet. A filename list is not enough: attach the files or provide a single approved export that contains their full contents. The approved export is `packet/sources-a29d89d.md` (orbit-helios main a29d89d).

Every evaluator in a round receives the same packet revision and source export, identified by the SHA-256 values in packet/MANIFEST.md.

This frozen packet outranks older instructions, prompts, and project notes where they differ.

For EVAL-001 only, ADR-001's front-end choice is not binding until ADR-011. Its other principles stay in effect.

```yaml
evaluation_id: "EVAL-001"
packet_version: "v2.1-2026-11-25"
source_owner_repository: "orbit-helios"
evaluation_results_repository: "orbit-forge"

required_sources:
  - path: "README.md"
    role: "Product and repository context"
  - path: "AGENTS.md"
    role: "Non-negotiable build, data-handling, and AI working rules"
  - path: "STATE.md"
    role: "Current phase, critical-path gate, blockers, and dated baseline"
  - path: "HANDOFF.md"
    role: "Cross-AI operating method inside AFNET"
  - path: "CONTRIBUTING.md"
    role: "Repository change order, guard, branch, and review rules"
  - path: "docs/architecture/overview.md"
    role: "Target architecture and adapter model"
  - path: "docs/architecture/decisions/ADR-001-platform-agnostic-core-with-adapters.md"
    role: "Architecture and custom-app hosting dependency"
  - path: "docs/architecture/decisions/ADR-002-real-connected-data-only.md"
    role: "Production data boundary"
  - path: "docs/architecture/decisions/ADR-003-security-enforced-by-the-data-platform.md"
    role: "Security enforcement model"
  - path: "docs/architecture/decisions/ADR-004-ai-on-by-default-the-board-president-controls-it.md"
    role: "AI visibility and human approval design"
  - path: "docs/architecture/decisions/ADR-005-decision-event-access.md"
    role: "Role-scoped ledger access and prohibition on score values in event text or payloads"
  - path: "docs/architecture/decisions/ADR-006-rollback-needs-two-approvals.md"
    role: "Dual-approval, revision-based scoring rollback control if rollback is brought into EVAL-001 scope"
  - path: "docs/architecture/decisions/ADR-007-tests-use-structural-values-only.md"
    role: "Structural test-fixture boundary"
  - path: "docs/architecture/decisions/ADR-008-new-clean-repository.md"
    role: "Demo-to-production transfer rule"
  - path: "docs/architecture/decisions/ADR-009-mvp-scope-one-board.md"
    role: "EVAL-001 one-board boundary; Maj Ruiz approval applies to EVAL-001 only; full MVP remains proposed"
  - path: "docs/architecture/decisions/ADR-010-file-canonicalizer-carried-over.md"
    role: "Production file canonicalizer and certification gate"
  - path: "spec/data-model.yaml"
    role: "Canonical entity model"
  - path: "spec/permissions.yaml"
    role: "Canonical role and page-access model"
  - path: "spec/security-rules.yaml"
    role: "Canonical row-level security model"
  - path: "spec/actions.yaml"
    role: "Canonical workflow, file, and audit Actions; confirms the 17-Action EVAL-001 boundary"
  - path: "spec/mvp-scope.yaml"
    role: "MVP subset and deferred capabilities"
  - path: "docs/specs/screens.md"
    role: "Screen, page, and workflow requirements"
  - path: "platforms/envision/mapping.yaml"
    role: "Confirmed and unconfirmed tenant capability mapping"
  - path: "platforms/envision/build-spec.md"
    role: "Envision implementation plan"
  - path: "platforms/envision/runbook.md"
    role: "Discovery and build-session procedure"
  - path: "platforms/envision/aip-assist-brief-and-pmo-email.md"
    role: "PMO questions and AIP Assist working context; Maj Ruiz is the POC requester"
  - path: "security/design-note.md"
    role: "Security design assumptions and controls"
  - path: "security/review-checklist.md"
    role: "Security review criteria"

reference_only_sources:
  - repository: "ncscdude/orbit-envision"
    branch: "mvp-scope"
    role: "Fictional-data UX and interaction reference only"
  - repository: "ncscdude/orbit-prototype-archive"
    role: "Historical prototype reference only"

excluded_from_evaluation_packet:
  - "Live personnel records, names, DoD IDs, evaluation or SOI text, record screenshots, exports, credentials, secrets, or PHI"
  - "Demo seed data and fabricated personnel fixtures"
  - "Other evaluators' Round 1 answers"
```

## Future State Needs and Open Dependencies

The following items are not verified. An evaluator must preserve the listed label and must not upgrade it based on inference.

| ID | Item | Label | Required handling |
|---|---|---|---|
| FS-01 | PMO evidence for a compliant custom-app hosting path inside Envision or at another accredited AFNET host | `open_decision` | Option C must be rated in Round 1 but cannot be selected until evidence is recorded. |
| FS-02 | PMO confirmation of uploaded-file storage location and whether uploads are allowed | `open_decision` | Fallback: source system retains file; ORBIT stores CanonicalFile metadata and link. |
| FS-03 | PMO confirmation of models approved for PII and ATO inheritance | `open_decision` | AI functions remain approval-gated; Off is fallback. |
| FS-04 | Security approval for screening whole uploaded documents for health information | `open_decision` | Health data must not enter ORBIT. A health-screen failure is a file rejection. |
| FS-05 | Confirmation of the document taxonomy as enterprise policy | `open_decision` | The BMO confirmed the taxonomy (ADR-010). Use the EVAL-001 primary, fallback, and UNKNOWN taxonomy as the evaluation rule; do not represent it as final enterprise policy. |
| FS-06 | Full MVP approval beyond the EVAL-001 boundary | `proposal` | Maj Ruiz approval covers EVAL-001 only. The full MVP remains proposed. |
| FS-07 | Source-system file-link fallback if Envision upload is unavailable | `assumption` | Must be validated against source-system permissions and user workflow. |
| FS-08 | Full document screening capability beyond free-text screening | `unknown` | Must not be described as available until security and tenant evidence confirms it. |
| FS-09 | Future roles: Assignments Officer, HQ Strategic Viewer, Career Field Manager | `open_decision` | Outside EVAL-001 and not tested in the one-board boundary. |
| FS-10 | Progress inside AFNET code space after 2026-11-12 | Resolved 2026-11-25 (was `unknown`) | Dated status line added under "Baseline update required before Round 1". |
| FS-11 | Inclusion of `rollbackScoring` in Round 2 | `open_decision` | Not among the 17 EVAL-001 Actions. Apply ADR-006 only if the decision owner adds it to EVAL-001 scope. |
| FS-12 | Gemini Evidence Handoff content | Resolved 2026-11-25 (was `unknown`) | Handoff added under "Evidence Handoff (Gemini)" with review notes. |
| FS-13 | PMO authorization for custom Workshop widgets in Envision. | `open_decision` | Evidence: none recorded. |

## Explicit Evaluation Exclusions

- Do not score any option on demo SHA-256 hash-chain parity. Production authority is create-only Decision Events plus the platform Action log.
- Do not carry over demo control gaps as production behavior. The demo rollback deletes scores and is one-sided; demo Escalate only logs; demo Approve and Sign Off gates nothing. Neither behavior is acceptable evidence of production control.
- Do not test Assignments Officer, HQ Strategic Viewer, or Career Field Manager roles in EVAL-001.
- Do not use fictional data to demonstrate a production test. Use only structural IDs and numbers for repository-level tests; use authorized real test-board data only for the defined operational test gate.
- Do not include `rollbackScoring` as an EVAL-001 mandatory test unless D6 is resolved and the scope change is recorded.

## Repository Artifacts and Results Location

```text
orbit-forge/
├── packet/
│   ├── EVAL-001_ORBIT_Helios_Multi_Model_Deployment_Reevaluation_Packet_v2.1_2026-11-25.md
│   ├── MANIFEST.md
│   ├── gemini-handoff.yaml
│   └── sources-a29d89d.md
└── evals/
    ├── EVAL-001-deployment-reevaluation.md
    ├── EVAL-001-source-manifest.yaml
    ├── EVAL-001-verified-facts.yaml
    ├── EVAL-001-open-decisions.yaml
    ├── EVAL-001-evaluation-rubric.yaml
    ├── EVAL-001-required-output.yaml
    ├── round-0/
    │   └── baseline-freeze.md
    ├── round-1/
    │   ├── replies/
    │   └── EVAL-001-round-1-results.md
    ├── round-2/
    │   ├── replies/
    │   └── EVAL-001-round-2-results.md
    └── round-3/
        ├── replies/
        └── EVAL-001-round-3-results.md

orbit-helios/
└── docs/architecture/decisions/
    └── ADR-011-multi-model-deployment-reevaluation.md
```

Store the packet, its MANIFEST.md, the Gemini handoff and the source export in `orbit-forge/packet/`, and the manifest and all evaluator results in `orbit-forge/evals/`. Do not store EVAL-001 results under `docs/evaluations/` in `orbit-helios`.

Keep product specifications separate from evaluation artifacts. Product specifications define what ORBIT must do. Evaluation files compare methods of building ORBIT. ADRs record human-approved decisions.

## Prompting Protocol

1. Open a fresh evaluation chat for each model and round.
2. Attach the same frozen canonical source packet listed in the manifest.
3. Paste the same locked evaluator prompt and required-output schema.
4. Do not provide one evaluator with another evaluator's Round 1 answer before independent submissions are complete.
5. Save each model output verbatim in `orbit-forge/evals/round-N/replies/`, one file per model, followed by clearly labeled human review.
6. Validate each reply against the 21-rating rule before treating it as a result.
7. Do not alter product specs or ADRs until the applicable round is complete and the decision owner reviews the evidence.
8. The decision owner makes the final selection and records it in ADR-011.
9. EVAL-001 evaluators run inside AFNET only. The source export does not go to any model outside AFNET without a recorded release decision.

## Standard Evaluator Prompt

```text
You are evaluating deployment approaches for the ORBIT Helios EVAL-001 one-board boundary.

Use only the attached frozen source packet. Do not invent Envision capabilities,
approvals, data sources, policies, controls, or test results. Label every claim as
verified, assumption, proposal, open_decision, or unknown. A verified claim must
include its source.

Evaluate Options A, B, and C using the locked EVAL-001 v2.1 rubric. Rate every option
on every criterion C1 through C7. Use a whole-number rating from 1 through 5 and a
one-line reason for every rating. There must be exactly 21 ratings.

Apply the Option B selection gate and the option_b_basis rule in this packet.

Option C must be rated in Round 1 even if PMO hosting evidence is absent. If absent,
mark Option C as selection_pending_pmo_hosting_evidence. Do not recommend Option C as
the selected option until PMO evidence confirms a compliant hosting path inside
Envision or at another accredited AFNET host.

Treat agents as advisory and human-in-the-loop. Do not recommend agent authority for
scoring, ranking, selection, certification, roster eligibility, access changes, file
approval, rollback approval, or data export.

Apply the document taxonomy and file-gate rules in this packet. Do not score hash-chain
parity with the demo. Do not test or recommend future-state roles outside EVAL-001.
rollbackScoring is outside the 17 EVAL-001 Actions unless the D6 open decision is
resolved to add it.

Return only valid YAML matching the required-output schema.
Use block-style YAML, one field per line. If the packet lacks
evidence, identify the tenant test or human decision instead of filling the gap with
a guess.
```

## Project and Chat Organization

Use a dedicated ongoing Project for the reevaluation. Keep the repositories as the authoritative record. Chats are working sessions, not durable project truth.

| Workspace item | Recommended use |
|---|---|
| Current chat | Pin and retain as the repository-lineage and initial-assessment record. |
| Project | Create `ORBIT Helios Deployment Reevaluation`; upload only approved canonical source files. |
| Project instructions | Store non-negotiable rules, fact-labeling convention, Option C selection gate, and required review format. |
| Pinned chats | Pin baseline, each evaluation round, and final-decision chat. |
| Memory | Do not rely on memory for ORBIT project facts. Keep project facts in versioned repository files. |
| Custom GPT | Do not start with one. It creates a parallel instruction store and cannot be used inside the Project. |

## Decision Gate

Move into implementation only after the decision owner has reviewed all three rounds and the following conditions are satisfied:

- The selected option meets locked security, audit, ledger, and file-gate requirements.
- Required tenant capabilities are confirmed or have approved fallbacks.
- If Option C is selected, PMO hosting evidence confirms a compliant custom-app hosting path.
- The D6 `rollbackScoring` scope decision is recorded; if included, the selected approach has a test plan consistent with ADR-006.
- No-go conditions are resolved, accepted, or explicitly deferred.
- The EVAL-001 one-board boundary remains controlled and its limited approval status is accurately stated.
- The selected approach has a test plan for access, workflow, failures, file handling, ledger content, and agent boundaries.
- The Gemini Evidence Handoff placeholder is either reviewed and incorporated with labels or explicitly recorded as unavailable.
- The final decision is recorded in ADR-011 and reflected in `STATE.md`, relevant specs, and the Envision runbook.

## Source Basis

This packet is derived from the ORBIT Helios repository design, including the architecture overview, accepted and proposed decision records, EVAL-001 scope, Envision mapping/runbook, security design, and repository governance model. It is a planning artifact. It does not confirm a tenant feature, approval, hosting path, source-data availability, or deployment authorization.
