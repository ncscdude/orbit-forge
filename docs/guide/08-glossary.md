# 8. Glossary (built around ORBIT)

| Term | Plain meaning |
|---|---|
| ADR | Architecture Decision Record. A short signed-off decision. Accepted ones are not dropped quietly. |
| Action | The only governed way to change data. Checks permission, writes, logs. |
| AIP | Palantir's AI layer (Logic, Chatbot Studio, Evals, Assist). |
| AI FDE | Palantir agent that operates Foundry by conversation; proposes changes for review. |
| BMO | Board Management Office. BMO Lead is a role. |
| Canonical file | A document renamed, typed and gated to the standard. PASS, WARN or FAIL. |
| Certify | Close the Order of Merit. Blocked while a WARN file is uncommitted. |
| DecisionEvent | A create-only log entry of a consequential change. Never holds score values. |
| Envision | DAF's Foundry tenant. |
| EVAL-001 | The multi-model deployment evaluation. |
| Foundry | Palantir's data and operations platform. |
| Frozen packet | The tagged set of files every evaluator reads. |
| Gate | Pass/fail check before the next step. |
| Global branch | Palantir's safe place to test changes without touching main (documented). |
| Ledger | The visible list of DecisionEvents, scoped by role (ADR-005). |
| Link | A relationship between objects. |
| MCP | A standard way for AI tools to call tools. Palantir offers Palantir MCP and Ontology MCP (documented). |
| MVP | One board, five roles, eight pages, seventeen Actions. |
| Object type | A kind of thing: Board, BoardRecord, Score. |
| Ontology | Shared model of things, links, verbs and rules. |
| OSDK | Generated SDK so an outside app can read objects and run Actions. |
| Order of Merit | The certified ranking a board produces. |
| R1 to R12 | Method rules in docs/METHOD.md. |
| RAG file | A document set a model reads as reference, for example a Gemini project. |
| Roster rule | Who is eligible for a board. |
| Slice | One build step with one failure mode and one test. |
| STATE.md | Current status in orbit-helios. |
| Tag | A fixed named commit, for example EVAL-001-v2.1. Never moves. |
| Workshop | Palantir's low-code app builder. |
| WARN | Needs a human. Not a pass. |
