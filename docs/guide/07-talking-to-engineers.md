# 7. Talking to engineers

## Sentences you can use
| Say | Means |
|---|---|
| "Which Action changes that, and who can run it?" | You want writes to go through governed Actions with permissions |
| "Is that enforced by the platform or by the screen?" | ADR-003: security cannot live in hidden UI |
| "Show me the DecisionEvent for that change." | Audit trail (ADR-005) |
| "Is that stored or computed?" | Object property versus function |
| "What is documented and what have we tested in our tenant?" | R12 and the unverified label |
| "What is the failure mode for this slice, and what is its test?" | R4 |
| "Can we try it on a global branch first?" | Palantir's safe test path (documented) |
| "Where does the agent stop and the human start?" | Agents are advisory |

## Questions by topic
| Topic | Ask | A good answer sounds like |
|---|---|---|
| Hosting | Can a custom app run inside Envision, or does it need another accredited AFNET host? | "PMO confirmed X on date Y" or "Unknown, PMO question sent" |
| Security | How does a panelist see only their own score? | "Object and action permissions in the platform; here is the test" |
| Files | Where are uploaded documents stored? | "Storage location confirmed" or the source-system-link fallback (ADR-010) |
| Agents | What can the agent change? | "Nothing directly; it proposes, a person approves" |
| Audit | Where does the ledger entry come from? | "Create-only DecisionEvent plus platform Action log" |
| Sustainment | Who maintains this when you leave? | A named team and a runbook |
| Cost of change | If the rubric changes, what reruns? | "Rerun Round 1 on a new tag" |

## Red flags
- "The demo already does it." (Demo uses fictional data and its own hash chain.)
- "The screen hides it." (Not security.)
- "It's in the docs, so we have it." (Docs show offers, not your enrollment.)
- "The model is 90% sure." (R1: no confidence gates.)
- One big step with no check.

## Use the repo, not memory
Point to a file: spec/actions.yaml, ADR number, register row, report line. If it is not in a file, it is not yet a fact.
