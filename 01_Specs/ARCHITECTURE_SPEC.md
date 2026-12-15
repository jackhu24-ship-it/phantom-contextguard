# Architecture Specification — PHANToM ContextGuard

## System Topology
- **Runtime**: Atlassian Forge `nodejs22.x` (Runs on Atlassian, zero external egress)
- **Modules**:
  - `jira:issuePanel` (`phantom-contextguard-panel`): Custom UI (`styles.css` + bundled `app.js` using `@forge/bridge`) invoking Forge Resolver `getIssueContextAudit`.
  - `rovo:agent` (`phantom-contextguard-agent`): Rovo Agent backed by `analyze-issue-context` and `verify-release-gate`.
  - `rovo:mcp` (`phantom-contextguard-mcp`): MCP tool exposure (`tools: [analyze-issue-context, verify-release-gate]`).
- **Deterministic Core (`src/analyzer.js`)**:
  - Flattens Atlassian Document Format (ADF) JSON recursively (`extractPlainText`).
  - Evaluates 4 required release-gate sections: Acceptance Criteria, Test / Verification Evidence, Rollback / Mitigation Plan, Technical Scope / Affected Components.
  - Detects 4 high-risk engineering surfaces (`HIGH_RISK_AUTH`, `HIGH_RISK_SCHEMA`, `HIGH_RISK_PAYMENT`, `HIGH_RISK_BREAKING`) plus `SPARSE_CONTEXT` (`< 40 chars`).
