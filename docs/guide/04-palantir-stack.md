# 4. The Palantir stack: general, then ORBIT

All "documented" items were read on 2026-11-24. Re-check by rule R12 each cycle. Tenant availability is unverified for everything.

## Part A. General reference

Palantir's own framing of the Ontology has three parts ([Ontology system](https://palantir.com/docs/foundry/architecture-center/ontology-system/)):

| Part | What it is |
|---|---|
| Language | Objects, links, properties, actions, automations, logic |
| Engine | Reads (SQL at scale, real-time subscriptions, materializations) and writes (atomic transactions, batch mutations, streams, change data capture) |
| Toolchain | OSDK and DevOps so developers use the Ontology as a backend |

The data stack, from the [platform summary](https://www.palantir.com/docs/foundry/getting-started/foundry-platform-summary-llm/):

| Layer | Components (documented) |
|---|---|
| 1. Connect | Connectors, syncs (batch, streaming, CDC, media) |
| 2. Pipelines | Datasets, transforms, Pipeline Builder, Code Repositories, Data Expectations, Data Health |
| 3. Ontology | Object types, link types, action types, functions, interfaces |
| 4. Applications | Workshop (low-code), Slate (code-first), OSDK (external apps) |
| 5. AIP | AIP Logic, Chatbot Studio, Evals, Assist |
| 6. Security and governance | Projects, organizations, roles, markings, audit logging, data lineage |

That is six layers in the platform summary. It is a product stack, not a named "six-layer methodology." Earlier we could not find such a methodology in current docs (finding F7).

```mermaid
flowchart TB
  L1[1 Connect] --> L2[2 Pipelines and transforms] --> L3[3 Ontology] --> L4[4 Applications] --> L5[5 AIP]
  L6[6 Security and governance] -. spans every layer .- L3
```

Developer toolchain ([dev toolchain](https://www.palantir.com/docs/foundry/dev-toolchain/overview/)): OSDK generates Python, Java and TypeScript SDKs. Global Branching gives a safe place to build end to end. Palantir MCP lets AI tools build on the platform. Ontology MCP exposes object types, action types and query functions to outside agents. A custom React app: generate an OSDK, build in a VS Code workspace from Developer Console, authenticate with OAuth, then read objects, apply actions and call functions.

Agents: AI FDE "operates Foundry for you through conversational commands," follows the user's permissions, and by default proposes changes as a Global Branch proposal or code repository pull request for review ([AI FDE](https://www.palantir.com/docs/foundry/ai-fde/overview)). It needs AIP enabled and an enabled model.

## Part B. The same layers applied to ORBIT

| Layer | ORBIT piece | Label |
|---|---|---|
| Connect | MilPDS, AFVEC, DCPDS read-only feeds. ARMS, MyVector, DAFLR still "to-find" in the spec. | spec; Envision connection unverified |
| Pipelines | Roster build and record generation (generateBoardRecords) | planned |
| Ontology | 18 ORBIT entities, 17 MVP Actions, role groups orbit-<role> | spec |
| Applications | Option A or B: Workshop. Option B widgets and Option C: React with OSDK. Hosting a custom app inside Envision is the PMO gate. | open decision |
| AIP | Advisory summaries and fit only. AiVisibilitySetting: On, After scoring, Off. Agents never score, rank, certify, approve files or export. | spec |
| Security | Platform-enforced board, seat, record and score visibility. Health data blocked. Whole-document health screening is an open item. | spec; Markings use unverified |
| Audit | create-only DecisionEvents plus the platform Action log (ADR-005). Demo's hash chain is not carried. | spec |

## Part C. What to watch each month (R11)
| Item | Why |
|---|---|
| Ontology SQL (GA 2026-11-12) | Reports and dashboard source |
| SuperRepo remote preview (2026-11-10) | Option C development loop |
| Global branches | Safe tests for rollback and file gate |
| Audit Explorer (beta) | Platform audit view |
| AI FDE and MCP changes | Faster builds, still human-reviewed |
| Approved models for your enrollment | PMO answer; Gemini 4 in AIP is listed as experimental |
