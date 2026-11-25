# EVAL-001 Round 1 review notes

## Evaluators

| Evaluator | Where | Weighing |
|---|---|---|
| Gemini | AFNET | independent |
| ChatGPT | "GenAI.mil IL5" (as stated in the rejected reply) | independent |
| Claude (two runs, see Claude runs) | claude.ai, outside AFNET | one non-independent evaluator |

## Rejected replies

- chatgpt, 2026-11-25: eval_check.py FAIL, header missing model, round and packet_tag. Moved verbatim to evals/_rejected/round-1/chatgpt.md. Stays rejected. Reason: Extra chat input (PMO approvals, neural-network screening) appears in its proposals, business decisions and security tests. Rerun in a fresh chat with prompt and files only.
- claude-opus, first run, 2026-11-25: moved verbatim to evals/_rejected/round-1/claude-opus.md. Reason: dry-run framing in the prompt. Rerun in a fresh temporary chat.

2026-11-25: rejected original ChatGPT and Opus replies kept out of the repo; not human-read.

## Review rule

A reply that flags the packet's "AFNET only" text is not grounds for rejection on its own. Recorded 2026-11-25, before the claude-opus and chatgpt reruns were received.

## Protocol deviation: claude-sonnet

As reported by Robert McMillan, 2026-11-25: the prompt had no dry-run framing. One line was added in chat telling the model to start Run 1 and not alter from the instructions. Accepted because it adds no packet content.

## Standard nudge for reruns

2026-11-25, added after the Sonnet run. Applies to all reruns: if a model asks whether to proceed, the only allowed reply is "Start Round 1. Follow the prompt as written."

## Human reply review

2026-11-25: Robert McMillan read gemini.md and claude-sonnet.md. No names besides Maj Ruiz, no uncleared tenant facts.

## Restored reply

- gemini, 2026-11-25: Rejected only for the missing header, which is now added by the person saving under METHOD. Not a rerun.

## Open

- ChatGPT environment, as stated in the rejected reply: "GenAI.mil IL5". Resolved. 2026-11-25: Robert McMillan confirmed GenAI.mil IL5 counts as AFNET for EVAL-001. ChatGPT rerun cleared.

## Grok

Skipped for Round 1: not working on AFNET. Recorded by Robert, 2026-11-25. No Grok reply was evaluated.

## Release decision: Claude

2026-11-25: Robert McMillan released packet v2.1, MANIFEST.md and sources-a29d89d.md to Claude (claude.ai, outside AFNET) for Round 1. Note: Claude helped author the packet and check script, so its reply is weighed as a non-independent evaluator.

## Claude runs

The two Claude runs are weighed together as one non-independent evaluator.

Combining rule, recorded before the check was run on either reply: keep both replies as recorded and report any disagreement. No averaging. If they recommend different options, the Claude pair has no single recommendation.

| Reply file | Model | Effort setting |
|---|---|---|
| evals/round-1/replies/claude-sonnet.md | Claude Sonnet 5.5 | medium |
| evals/round-1/replies/claude-opus.md | Claude Opus 5.5 | medium |
