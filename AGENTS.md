# AGENTS.md: rules for every model and agent in orbit-forge

Applies to Claude, Gemini, ChatGPT, Grok and any other tool. Facts come only from files in this repo and the frozen packet. docs/METHOD.md holds the full rules.

## Authorship
- Do not add Co-Authored-By, Generated-by or tool-attribution lines to commits, PR text or files.
- Commits use the repo owner's git name and email. Do not change git config.
- Do not name a model or tool as author in file headers. Use the model field in the reply header only.

## Data
- Real data only in production, never in this repo. No names, DoD IDs, grades, narrative text, PHI, credentials or exports.
- Tests and samples use IDs and numbers only (BR-1, 7.5).
- Project owners and approvers may be named in decision fields (for example the ADR owner). Board members, candidates and anyone on a record may not.

## Authority
- Agents are advisory. They do not score, rank, select, certify, approve files, change access or export data.
- Propose, then a named human executes. Nothing is deleted or moved without human confirmation.
- The human decision owner records the final choice as ADR-011 in orbit-helios.

## Facts
- Label every claim: verified (with source), assumption, proposal, open_decision or unknown.
- Never invent Envision features, approvals or test results. If evidence is missing, name the tenant test or decision needed.

## Evaluation
- Round 1: fresh chat, frozen packet only, return the required YAML schema only.
- Do not read another model's reply before your own is saved.
- Saved replies are verbatim. Human review goes in a separate labeled block.

## Process
- One step at a time. Each step has a pass/fail check and a fix path before the next.
- No confidence scores in any gate. Gates use observable fields.
- If something is not in a spec, do not build it.
