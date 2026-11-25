# METHOD.md: Shared Agent Rules

Version 0.2 · 2026-11-24 · Draft for review · Applies to every model that touches ORBIT (orbit-helios) or the Neural Network.

Sources: HARDENED_BUILD_SPEC.md (File Canonicalizer v0.5), orbit-helios ADR-005, 006, 007, 010, and the NN convention (canon v3.1). AI 101 and PM method documents were not read; rules below come from the spec and notes. Mark as unverified until checked.

## How to use this file

Every rule has a **Check** (pass or fail) and a **Fix** (what to do on fail). Run the check before moving to the next step. Never run a whole process in one go.

## Rules

**R1. Deterministic gates only.** PASS, WARN, FAIL come from observable fields and rules, never from model confidence scores. Check: no gate reads a probability or confidence value. Fix: replace with a field-presence or keyword rule and add a test.

**R2. Propose, then a human executes.** Agents compute proposals. Renames, moves, deletes, approvals and sign-offs need a named human. Check: every write path has a human confirmation step. Fix: split into propose and apply.

**R3. Every change is audited.** Each update appends record_id, modified_by, modified_timestamp, previous_value, new_value. Nothing is edited in place. Check: sample five changes, all five have complete log rows. Fix: add the missing field at the write path.

**R4. One slice, one failure mode.** Each build step targets one failure and has its own test. Check: the step description names one failure and one test. Fix: split the step.

**R5. Do-not-build list first.** Every spec states what is out of scope before what is in scope. If it is not listed, do not build it. Check: spec has a do-not-build section. Fix: add it before any code.

**R6. Label every fact.** Verified (with source), assumption, proposal, open_decision or unknown. Never guess a number, date or name. Check: each fact has a source or a label. Fix: mark unknown or remove.

**R7. Structural test values only.** Tests use IDs and numbers, no names or real data. Check: grep tests for names. Fix: replace with IDs.

**R8. Corrections become tests.** When a human corrects an output, add a test from it. Adopt new rules only if the gate stays at or above 90% with no regression. Check: each correction has a matching test row. Fix: write the test, rerun the gate.

**R9. Independent rounds.** In evaluations, Round 1 runs in a fresh chat per model with only the frozen packet. Check: packet tag matches across models. Fix: rerun on the tag.

**R10. Same source of truth.** All models read the tagged packet and the files in this repo. Per-model notes may add strengths, never facts. Check: no per-model note states a fact missing from the shared pack. Fix: move the fact into the pack.

**R11. Monthly research scan (provisional).** Each month an agent scans Palantir release notes, the newest models, and agent-building practice, plus peer-reviewed or well-sourced publications on the same items. Every finding gets a dated source and a grade: documented (release notes, official docs, papers) or unverified (blogs, demos, social). A finding never changes a spec by itself. It goes in research/findings/YYYY-MM.md, and the human decides whether it needs an ADR. Check: the month's findings file exists and every row has a date, source and grade. Fix: add the missing field or drop the row. The monthly cadence is provisional until the agent-loop design replaces it.

**R12. Platform-first check.** Before proposing any build step, check current Palantir docs and release notes for a native capability that already does it. Cite the page and date. A native feature is a candidate, not a lock-in: ORBIT stays platform-agnostic (ADR-001). Docs show what Palantir offers, not what the enrollment has turned on, so tenant availability stays unverified until tested. Record each feature in research/palantir-capability-register.md. Check: each proposed step names a register row or says "no native feature found". Fix: search again and add the row.

## Reply format (D3)

Every reply rates every option (A, B, C) with a whole number from 1 to 5 on each criterion (C1 to C7), with a one-line reason in the `reason` field: 21 entries in `option_criterion_ratings`, each with exactly `option`, `criterion`, `rating` and `reason`. Fact labels go in `claim_register` (R6). Replies are saved in evals/round-N/replies/. The person saving the reply adds the header block (model, round, packet_tag, date) above the verbatim reply. The reply body is never edited. Check: scripts/eval_check.py (needs PyYAML) gives FAIL for invalid YAML, a missing, extra or repeated field, a missing or duplicate rating, a score outside 1 to 5, a score that is not a whole number, a missing reason, the wrong packet_version, or a verified claim without a source. Fix: a human moves the failed reply, verbatim, to evals/_rejected/ (R2), then reruns that model in a fresh chat on the same tag (R9). The check scores only evals/round-N/replies/ and gives FAIL for a reply elsewhere under evals/round-N/.

## Where evaluators run

EVAL-001 Round 1 is run by the evaluators listed in REVIEW.md (evals/round-1/REVIEW.md), in the place listed there. The source export does not go to any model outside AFNET without a recorded release decision.

Two runs of one model family: two models of the same family may each run Round 1, in separate fresh chats, with a different model name in each header. The two runs are weighed as one non-independent evaluator. Check: REVIEW.md names both runs. Fix: add the missing run, or rerun in a fresh chat.

Reply review: before a reply is saved in this repo, a human reads it for record data, names, IDs and tenant facts not cleared to leave AFNET. Approver and owner names that already appear in the v2.1 packet (for example "Maj Ruiz") are allowed. Any other person's name fails review. Check: the reply holds none, other than those allowed names. Fix: do not save it or edit it; rerun the model in a fresh chat on the same tag and record why.

## Option C gate (D1)

C7 keeps its 5% weight. Option C is scored in Round 1 but cannot be the selected option until the PMO hosting answer is recorded. The answer is not needed for Round 1 (D7). The packet's FS-01 row is the only source; status/STATUS.md points to it. Record it there by setting the label to `verified` and starting the last cell "Evidence: Yes," or "Evidence: No," with the evidence. A recorded answer is a new packet version and a new tag, never an edit to a tagged packet; update the version in scripts/eval_check.py to match. Check: until FS-01 says Yes, the dashboard and report mark Option C "conditional: awaiting PMO hosting" (or "not selectable" on No), and a reply that recommends C is a FAIL. The script never selects an option (R2). Fix: get the PMO answer and have a human record it with evidence.

## Option B gate

Option B is rated in Round 1. It can't be selected until the PMO authorizes custom Workshop widgets with evidence, unless the evaluator shows B meets the EVAL-001 boundary without custom widgets. Record PMO authorization in the packet's FS-13 row the same way as FS-01. If recommended_option is "B", the reply must include option_b_basis: either "FS-13 evidence" or a one-line reason B meets the boundary without custom widgets. Check: scripts/eval_check.py gives FAIL when B is recommended with neither FS-13 evidence nor a basis. With only a basis it prints "REVIEW: human must confirm the no-custom-widget case". Fix: rerun the model, or have a human confirm or reject the basis.

## Same revision

Every evaluator in a round receives the same packet revision and source export, identified by the SHA-256 values in packet/MANIFEST.md. Check: the SHA-256 of each file matches packet/MANIFEST.md. Fix: replace the file from the tag.

## Open items

- Document type list decided (D2, 2026-11-24). Primary: SOI, ROPs, SURF, ARMS, PSDM (ADR-010 board types). Generic fallbacks: meeting, agenda, minutes, sop, checklist, report. Catch-all: UNKNOWN. Spec and ADR-010 edits done 2026-11-24: orbit-helios `spec/data-model.yaml` and ADR-010 (commit d029ded, merged to main in a29d89d, PR #1).
- Confirm whether the NN classifier follows R1. Unverified.
- AI 101 five-layer and PM ten-phase documents not yet read. Rules are paraphrase until checked.
- Done 2026-11-25: packet v2.1 carries the D3 fields, and the Gemini handoff is in the packet.

## Next step

Round 1, by the evaluators listed in REVIEW.md.
