# PHANToM ContextGuard

> **Deterministic Jira Release Gate, Rovo Agent & MCP Server** - Runs on Atlassian with zero external egress.
> Codegeist 2026 submission | Forge app `v2.3.0` (Production Live)

![PHANToM ContextGuard cover](08_Media_Demo/cover_16x9.png)

**App ID**: `ari:cloud:ecosystem::app/a42d0602-1073-48f2-b6b0-05b811979f67`

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [How the Release Gate Works](#how-the-release-gate-works)
- [Quick Start](#quick-start)
- [Repository Structure (10-Drawer Standard)](#repository-structure-10-drawer-standard)
- [Verification & Evidence](#verification--evidence)
- [Security & Compliance](#security--compliance)
- [Submission & Links](#submission--links)
- [Roadmap](#roadmap)
- [Credits](#credits)

---

## Overview

Engineering teams lose velocity and introduce production incidents when Jira issues advance
toward release without verified **Acceptance Criteria**, **Testing Evidence**, **Rollback Plans**,
or clear **Technical Scope**. PHANToM ContextGuard makes release readiness a deterministic,
auditable function of the issue itself: the same payload always produces the same verdict,
fully inside Atlassian Forge - no LLM round-trip, no external egress, no personal data storage.

## Key Features

- **Jira Issue Panel** (`PHANToM ContextGuard :: Release Gate`) - live readiness scoring,
  completeness auditing and high-risk surface detection inside every issue, with one-click re-audit.
- **Rovo Agent** - context-aware engineering triage and release checklist generation.
- **Atlassian MCP Server** - exposes `analyze-issue-context` and `verify-release-gate`
  as tools for any AI workflow.
- **Deterministic analyzer** - pure functions, unit tested, reproducible scoring `0-100`.
- **Weighted risk flags** - `HIGH_RISK_AUTH`, `HIGH_RISK_SCHEMA`, `HIGH_RISK_PAYMENT`,
  `HIGH_RISK_BREAKING`, `SPARSE_CONTEXT`.
- **Runs on Atlassian** - zero egress, zero PII, least-privilege scopes.

## Architecture

- **Runtime**: Atlassian Forge `nodejs22.x`, Custom UI + Forge Resolver (`@forge/api`, `@forge/resolver`, `@forge/bridge`).
- **Core**: `02_SourceCode/src/analyzer.js` - recursive ADF flattening and a four-section audit.
- **Contract**: `04_Data_Models/issue_audit_schema.json` (JSON Schema draft 2020-12).
- **Diagrams**: `01_Specs/01_system_topology.mmd`, `02_sequence_flow.mmd`, `03_state_machine.mmd`,
  `04_security_boundary.mmd`, `table1_resource_defense_matrix.csv`, and the full
  [Architecture Specification](01_Specs/ARCHITECTURE_SPEC.md).

### Four Diagrams + One Table

**Figure 1 - System topology**

```mermaid
flowchart TD
    Eng["Engineer / Reviewer"] --> PJ["Jira Cloud Issue Panel (Custom UI)"]
    PJ --> RS["Forge Resolver: getIssueContextAudit"]
    RS --> JA["Jira REST API via @forge/api"]
    JA --> AN["Deterministic Analyzer (src/analyzer.js)"]
    AN --> RP["Typed Audit Report (JSON Schema 2020-12)"]
    RP --> PJ
    RV["Rovo Agent (rovo:agent)"] --> AN
    MC["Atlassian MCP Server (rovo:mcp)"] --> AN
    AN --> SG["Release Gate Verdict: PASS / NEEDS_CONTEXT"]
    SG --> PJ
```

**Figure 2 - Request/response sequence**

```mermaid
sequenceDiagram
    autonumber
    participant U as Engineer
    participant P as Issue Panel (Custom UI)
    participant R as Forge Resolver
    participant J as Jira REST API
    participant A as Analyzer (pure)
    U->>P: Open Jira issue
    P->>R: invoke getIssueContextAudit(issueKey)
    R->>J: GET issue fields (description, labels, priority, status)
    J-->>R: ADF JSON payload
    R->>A: analyzeIssuePayload(issue)
    A->>A: extractPlainText (recursive ADF flatten)
    A->>A: audit 4 gate sections + weighted risk flags
    A-->>R: AuditReport (schema-validated)
    R-->>P: readinessScore, missingSections, riskFlags, verdict
    P-->>U: Render BLOCKED / PASS badge + progress bars
    U->>P: Edit description, click Re-run Audit
    P->>R: invoke getIssueContextAudit(issueKey)
    R->>A: analyzeIssuePayload(updated issue)
    A-->>P: verdict flips to PASS when evidence complete
```

**Figure 3 - Release gate state machine**

```mermaid
stateDiagram-v2
    [*] --> AwaitingIssue
    AwaitingIssue --> Auditing: Panel opened / Re-run Audit
    Auditing --> NeedsContext: missing sections > 0
    Auditing --> ReleaseReady: 4/4 sections present
    NeedsContext --> Auditing: Engineer edits description
    ReleaseReady --> Auditing: Description changed
    NeedsContext --> RiskFlagged: weighted risk detected
    ReleaseReady --> RiskFlagged: HIGH_RISK_* detected
    RiskFlagged --> Auditing: Security review / edit
    ReleaseReady --> [*]: Ship with confidence
    NeedsContext: verdict = NEEDS_CONTEXT
    ReleaseReady: verdict = PASS
    RiskFlagged: verdict stays PASS with advisory flag
```

**Figure 4 - Trust boundary**

```mermaid
flowchart LR
    subgraph Tenant["Jira Cloud Tenant (jackhu24.atlassian.net)"]
        U["Authenticated User"] --> PJ["Issue Panel / Rovo / MCP"]
    end
    subgraph Forge["Atlassian Forge Boundary (Runs on Atlassian)"]
        PJ --> RS["Forge Resolver + Agent Tools"]
        RS --> JA["@forge/api Jira Client"]
        RS --> AN["Deterministic Analyzer"]
        AN --> SC["Schema Validation (report contract)"]
        SC --> RS
    end
    subgraph Scopes["Least-Privilege Scopes"]
        S1["read:jira-work"]
        S2["write:jira-work"]
        S3["read:confluence-content.summary"]
    end
    JA --> S1
    RS --> S2
    RS --> S3
    X["External Internet"] -.->|"BLOCKED: no permissions.external, zero egress"| Forge
    PII["Personal Data Store"] -.->|"BLOCKED: stateless, zero PII storage"| Forge
```

**Table 1 - Resource defense matrix**

| Resource / Risk | Defense Mechanism | Threshold | Verification | Status |
| :--- | :--- | :--- | :--- | :---: |
| External egress | No `permissions.external` + zero outbound calls | 0 external endpoints | manifest audit + source review | PASS |
| Personal data | Stateless per-invocation evaluation / no persistence | 0 records stored | Personal Data Declaration: No | PASS |
| Jira scopes | Least-privilege declaration | 3 scopes only | `manifest.yml` review | PASS |
| Audit latency | Pure-function analyzer (no LLM round-trip) | < 1 ms per payload | 10,000-iteration benchmark: 0.0034 ms | PASS |
| Untrusted input | Recursive ADF flatten + sparse-context guard | 100% normalized | 3/3 unit tests incl. sparse ticket | PASS |
| Runaway loop | Bounded single-pass ADF traversal | no unbounded recursion | code review + `node --test` | PASS |
| Delivery gate | Gate-Before-Ship dual seal | all green | Codegeist 2026 gate suite | PASS |

Source files: [01_system_topology.mmd](01_Specs/01_system_topology.mmd) ·
[02_sequence_flow.mmd](01_Specs/02_sequence_flow.mmd) ·
[03_state_machine.mmd](01_Specs/03_state_machine.mmd) ·
[04_security_boundary.mmd](01_Specs/04_security_boundary.mmd) ·
[table1_resource_defense_matrix.csv](01_Specs/table1_resource_defense_matrix.csv)

## How the Release Gate Works

1. The panel calls the Forge Resolver `getIssueContextAudit` for the current issue.
2. The resolver pulls Jira fields through `@forge/api`.
3. The analyzer flattens the ADF description and audits four required sections.
4. Weighted risk flags are computed from scope, labels and description.
5. A typed report returns to the UI: `readinessScore`, `missingSections`, `riskFlags`, `verdict`.
6. `PASS` only appears when the evidence exists; `NEEDS_CONTEXT` lists exactly what is missing.

## Quick Start

```bash
cd 02_SourceCode
npm install
npm test          # node --test suite, 3/3 pass
forge lint
forge deploy -e production --non-interactive
```

For judges: use the installation link in [`01_Specs/forge_installation_link.txt`](01_Specs/forge_installation_link.txt).

## Repository Structure (10-Drawer Standard)

| Drawer | Contents | Open |
| :--- | :--- | :--- |
| 01_Specs | Architecture spec, installation link, four diagrams + resource matrix | [01_Specs](01_Specs) |
| 02_SourceCode | Forge app (`manifest.yml`, `src/`, Custom UI, tests, `skill.md`) | [02_SourceCode](02_SourceCode) |
| 03_Tests | Deterministic unit test report | [03_Tests](03_Tests) |
| 04_Data_Models | JSON Schema for audit and gate payloads | [04_Data_Models](04_Data_Models) |
| 05_Benchmarks | Deterministic latency benchmark | [05_Benchmarks](05_Benchmarks) |
| 06_Security_Audit | Runs on Atlassian, CSP, scopes, zero-PII audit | [06_Security_Audit](06_Security_Audit) |
| 07_Docs_Whitepaper | Whitepaper and 10-page landscape PDF | [07_Docs_Whitepaper](07_Docs_Whitepaper) |
| 08_Media_Demo | 16:9 cover, app screenshot, demo video link and script | [08_Media_Demo](08_Media_Demo) |
| 09_Submissions | Devpost copy, submitted URL, audit report | [09_Submissions](09_Submissions) |
| 10_Releases | Production release notes | [10_Releases](10_Releases) |

## Verification & Evidence

| Check | Result |
| :--- | :--- |
| Unit tests (`node --test`) | 3/3 PASS, 0 fail, 0 skipped |
| Audit latency (10,000 iterations) | 0.0034 ms average per payload |
| Live deployment | v2.3.0 on `jackhu24.atlassian.net` (production) |
| Live issue panel | Verified on `KAN-1` |

See [03_Tests/TEST_REPORT.md](03_Tests/TEST_REPORT.md) and [05_Benchmarks](05_Benchmarks).

## Security & Compliance

- Runs on Atlassian eligible: no `permissions.external`, no outbound network calls.
- Zero personal data storage: stateless evaluation, Personal Data Declaration `No`.
- Least privilege: `read:jira-work`, `write:jira-work`, `read:confluence-content.summary`.
- Strict CSP Custom UI: external stylesheet, bundled script, native progress elements.

Full posture: [06_Security_Audit/RUNS_ON_ATLASSIAN_SECURITY.md](06_Security_Audit/RUNS_ON_ATLASSIAN_SECURITY.md).

## Submission & Links

| Artifact | Link |
| :--- | :--- |
| Devpost project | https://devpost.com/software/phantom-contextguard |
| Demo video (YouTube) | https://youtu.be/xRD0Zv1FklQ |
| Installation link | [01_Specs/forge_installation_link.txt](01_Specs/forge_installation_link.txt) |
| Event | [Codegeist 2026](https://codegeist2026.devpost.com/) (deadline 2026-12-22 12:00 PST) |

## Roadmap

- Automated PR and Confluence cross-referencing for the release gate.
- Team-level trend dashboards.
- Marketplace publication and configurable policy profiles.

## Credits

Built for **Codegeist 2026** by **Jack Hu** and the PHANToM Grid agent fleet.
Deterministic engineering, zero guesswork.
