# Architecture Specification - PHANToM ContextGuard

> Codegeist 2026 | Forge app `ari:cloud:ecosystem::app/a42d0602-1073-48f2-b6b0-05b811979f67`
> Runtime: Atlassian Forge `nodejs22.x` (Runs on Atlassian, zero external egress)
> This document embeds the Four Diagrams + One Table. Machine-readable copies live in `01~04.mmd` and `table1_resource_defense_matrix.csv`.

## 1. System Topology

- **Modules**:
  - `jira:issuePanel` (`phantom-contextguard-panel`): Custom UI (`styles.css` + bundled `app.js` using `@forge/bridge`) invoking Forge Resolver `getIssueContextAudit`.
  - `rovo:agent` (`phantom-contextguard-agent`): Rovo Agent backed by `analyze-issue-context` and `verify-release-gate`.
  - `rovo:mcp` (`phantom-contextguard-mcp`): MCP tool exposure (`tools: [analyze-issue-context, verify-release-gate]`).
- **Deterministic Core (`src/analyzer.js`)**:
  - Flattens Atlassian Document Format (ADF) JSON recursively (`extractPlainText`).
  - Evaluates 4 required release-gate sections: Acceptance Criteria, Test / Verification Evidence, Rollback / Mitigation Plan, Technical Scope / Affected Components.
  - Detects 4 high-risk engineering surfaces (`HIGH_RISK_AUTH`, `HIGH_RISK_SCHEMA`, `HIGH_RISK_PAYMENT`, `HIGH_RISK_BREAKING`) plus `SPARSE_CONTEXT` (`< 40 chars`).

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

*Figure 1 - System topology (`01_system_topology.mmd`).*

## 2. Sequence Flow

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

*Figure 2 - Request/response sequence (`02_sequence_flow.mmd`).*

## 3. State Machine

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

*Figure 3 - Release gate state machine (`03_state_machine.mmd`).*

## 4. Security Boundary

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

*Figure 4 - Trust boundary (`04_security_boundary.mmd`).*

## 5. Resource Defense Matrix (Table 1)

| Resource / Risk | Defense Mechanism | Threshold | Verification | Status |
| :--- | :--- | :--- | :--- | :---: |
| External egress | No `permissions.external` + zero outbound calls | 0 external endpoints | manifest audit + source review | PASS |
| Personal data | Stateless per-invocation evaluation / no persistence | 0 records stored | Personal Data Declaration: No | PASS |
| Jira scopes | Least-privilege declaration | 3 scopes only | `manifest.yml` review (read/write jira-work + confluence summary read) | PASS |
| Audit latency | Pure-function analyzer (no LLM round-trip) | < 1 ms per payload | 10,000-iteration benchmark: 0.0034 ms average | PASS |
| Untrusted input | Recursive ADF flatten + sparse-context guard | 100% normalized | 3/3 unit tests incl. sparse ticket case | PASS |
| Runaway loop | Bounded single-pass ADF traversal | no unbounded recursion | code review + `node --test` | PASS |
| Delivery gate | Gate-Before-Ship dual seal | all green | Codegeist 2026 gate suite | PASS |

*Table 1 - Resource defense matrix (`table1_resource_defense_matrix.csv`).*

## 6. Repository File Structure

```text
20261222_Codegeist_2026_Atlassian_Forge/
├── README.md
├── .gitignore                          # excludes node_modules/, .env, *.log
├── 01_Specs/
│   ├── ARCHITECTURE_SPEC.md            # this document (narrative + 4 diagrams + 1 table)
│   ├── forge_installation_link.txt     # judges installation link + App ID
│   ├── 01_system_topology.mmd
│   ├── 02_sequence_flow.mmd
│   ├── 03_state_machine.mmd
│   ├── 04_security_boundary.mmd
│   └── table1_resource_defense_matrix.csv
├── 02_SourceCode/
│   ├── manifest.yml                   # jira:issuePanel + rovo:agent + rovo:mcp
│   ├── package.json
│   ├── package-lock.json
│   ├── skill.md                       # open-source MCP skill description
│   ├── src/
│   │   ├── analyzer.js                # deterministic core (pure functions)
│   │   └── index.js                   # Forge resolver getIssueContextAudit
│   ├── static/hello-world/
│   │   ├── build/                     # app.js, index.html, styles.css (CSP-safe)
│   │   └── src/app.js                 # Custom UI source (@forge/bridge)
│   └── tests/
│       └── contextguard.test.cjs       # node --test suite (3 cases)
├── 03_Tests/
│   └── TEST_REPORT.md                 # 3/3 PASS + live Jira verification
├── 04_Data_Models/
│   └── issue_audit_schema.json         # JSON Schema draft 2020-12
├── 05_Benchmarks/
│   └── DETERMINISTIC_LATENCY_BENCHMARK.md
├── 06_Security_Audit/
│   └── RUNS_ON_ATLASSIAN_SECURITY.md   # egress, PII, scopes, CSP
├── 07_Docs_Whitepaper/
│   ├── PHANTOM_CONTEXTGUARD_WHITEPAPER.md
│   ├── PHANToM_ContextGuard_Whitepaper_v2_10pages.pdf
│   ├── whitepaper.html
│   └── render_whitepaper_pdf.py
├── 08_Media_Demo/
│   ├── cover.jpg                      # legacy cover (3:2)
│   ├── cover_16x9.png                 # compliant 1920x1080 cover
│   ├── app_screenshot.png             # real Jira panel capture
│   ├── DEMO_VIDEO_LINK.txt
│   ├── DEMO_VIDEO_SCRIPT.md
│   ├── PHANToM_ContextGuard_Demo_1440P.mp4
│   ├── build_contextguard_video.py
│   └── make_cover.py
├── 09_Submissions/
│   ├── DEVPOST_SUBMISSION_DRAFT.md
│   ├── SUBMITTED_URL.txt
│   └── AUDIT_REPORT_20261220.md
└── 10_Releases/
    └── RELEASE_v2.3.0.md
```

*Figure 5 - File structure diagram. `node_modules/` is present locally but excluded from git.*

