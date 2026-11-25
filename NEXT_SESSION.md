# NEXT_SESSION.md: pick up here

Written 2026-11-24.

## Do first
1. Set git name and email on your machine, then create the private repo orbit-forge. Commit this folder. Only your name shows (see AGENTS.md).
2. Ask Gemini (existing project) for the Evidence Handoff using ChatGPT's Step 2 prompt. Do not build anything in Envision.
3. Decide D1 (C7), D3 (rating scale, per-option field) and D6 (rollbackScoring is outside the 17-Action MVP: tell ChatGPT to mark the Round 2 rollback step as next increment, or extend scope by ADR). Send ChatGPT the change requests; get packet v2.

## Then
4. Add STATE.md dated line in orbit-helios, run the guard, freeze, tag EVAL-001-v1.
5. Round 1 in three fresh chats. Save replies in evals/round-1. Run `python3 scripts/eval_check.py`.

## Open items
See status/STATUS.md. Research queue: peer-reviewed agent-design publications (R11), Gemini step-6 pipeline list (BF-001).

## Not done
- No push to GitHub from this session.
- AI 101 and PM documents not read; phase and layer names are from notes.
- Auditor agent not defined.
- Tenant availability of every Palantir feature is unverified.
