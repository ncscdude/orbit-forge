# MODEL_ROLES.md: who does what

Version 0.1 · 2026-11-24. Roles change the job, never the facts. All models read the same frozen packet and the same files in this repo (R10). EVAL-001 Round 1 is run by the evaluators listed in REVIEW.md (evals/round-1/REVIEW.md), in the place listed there.

| Actor | Job | Does not do |
|---|---|---|
| Gemini (project agent) | Tenant evidence: sanitized Evidence Handoff on what Envision actually did, errors, settings | Pick the option. Its project history is evidence, not authority. |
| Gemini (evaluator) | Round 1 in a fresh chat with the frozen packet only | Use project memory |
| ChatGPT | Packet structure, rubric and schema consistency, change logs | Decide |
| Claude | Spec and ADR consistency; checks other models' output against the ADRs; builds repo files and the check script | Decide. Does not see tenant screens. |
| Claude (evaluator) | Round 1 non-independent evaluator, claude.ai, outside AFNET, fresh chat, released files only (evals/round-1/REVIEW.md) | Use project memory. Read others' replies before saving its own |
| Grok | Round 1 independent evaluator | Read others' replies before saving its own |
| Check script | Mechanical rules: R1, R6, R7 (IDs), R9 | Judge quality |
| Auditor agent (later) | Checks that rules were followed and nothing drifted | Pick a winner. Not defined yet. |
| Robert | Freeze and tag the packet, save replies, decide, record ADR-011 | |
| Maj Ruiz | POC requester. ADR-009 (MVP scope) approved for EVAL-001, 2026-11-24 | |
| Envision PMO | Hosting, storage, models for PII, ATO inheritance | |

## Round flow
1. Gemini project agent produces the Evidence Handoff (data-free).
2. Human reviews, adds verified items to the packet, freezes, tags EVAL-001-v2.1.
3. Round 1: each model, fresh chat, packet only, schema only.
4. Review each reply (docs/METHOD.md), then save it under evals/round-1/replies/. Run the check.
5. Round 2: workflow tests (file gate, rollback with two approvals, ledger visibility, certification).
6. Round 3: independent challenge.
7. Human decision recorded as ADR-011 in orbit-helios.
