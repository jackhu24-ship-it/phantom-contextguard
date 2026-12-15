---
name: phantom-contextguard-mcp
description: Audit Jira issue context completeness, detect deployment risk flags, and verify deterministic release gates via Atlassian MCP (`rovo:mcp`).
---

# PHANToM ContextGuard Skill (Codegeist 2026)

## Tools Exposed via `rovo:mcp`
1. `analyze-issue-context(issueKey: string)`
   - Inspects Jira issue summary, Atlassian Document Format (ADF) description, labels, and priority.
   - Returns `contextCompleteness` (0-100), `readinessScore` (0-100), `riskScore` (0-100), `missingSections`, and `riskFlags`.
2. `verify-release-gate(issueKey: string)`
   - Evaluates whether Acceptance Criteria, Test Evidence, Rollback Plan, and Technical Scope are all present before deployment.
   - Returns `releaseGatePassed` (`true`/`false`) and `verdict` (`PASS` / `NEEDS_CONTEXT`).
