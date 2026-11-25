# NEXT_SESSION.md: pick up here

Written 2026-11-24.

## Do first
1. Ask Gemini (existing project) for the Evidence Handoff using ChatGPT's Step 2 prompt. Do not build anything in Envision.
2. Decide D6 (rollbackScoring is outside the 17-Action MVP: tell ChatGPT to mark the Round 2 rollback step as next increment, or extend scope by ADR). Send ChatGPT the change requests, including the D3 schema fields (option, whole-number rating 1 to 5, reason); get packet v2.

## Then
3. Freeze, tag EVAL-001-v1.
4. Round 1 in three fresh chats. Save replies in evals/round-1. Run `python3 scripts/eval_check.py`.

## Done
- Git identity set, private repo orbit-forge created, initial commit (f9bee7f) pushed.
- eval_check.py accepts open_decision, and fails duplicate replies.
- D3 decided and enforced: every option, every criterion, whole number 1 to 5, one-line reason.
- D1 decided: C7 stays at 5%; Option C is scored but not selectable until the PMO hosting answer is recorded in status/STATUS.md.
- D2 decided: Primary: SOI, ROPs, SURF, ARMS, PSDM (ADR-010 board types). Generic fallbacks: meeting, agenda, minutes, sop, checklist, report. Catch-all: UNKNOWN.
- D2 spec and ADR-010 edits done 2026-11-24: orbit-helios `spec/data-model.yaml` and ADR-010 (commit d029ded, branch d2-document-types, not yet merged).
- STATE.md dated line added in orbit-helios and guard run clean, 2026-11-24 (commit ba93eeb, branch d2-document-types, not yet merged).
- D4: ADR-009 approved by Maj Ruiz for EVAL-001.
- D7 decided: PMO hosting answer not needed for Round 1; the D1 gate stays.
- D8: Maj Ruiz is the POC requester.

## Open items
See status/STATUS.md. Research queue: peer-reviewed agent-design publications (R11), Gemini step-6 pipeline list (BF-001).

## Not done
- Push only when the owner approves. Run `git status -sb` to see unpushed commits.
- AI 101 and PM documents not read; phase and layer names are from notes.
- Auditor agent not defined.
- Tenant availability of every Palantir feature is unverified.
