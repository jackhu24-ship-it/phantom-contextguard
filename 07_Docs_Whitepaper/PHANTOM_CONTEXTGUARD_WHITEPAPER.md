# PHANToM ContextGuard Whitepaper

## Problem Statement
Engineering teams lose velocity and introduce production incidents when Jira issues advance toward release without verified Acceptance Criteria, Testing Evidence, Rollback Plans, or clear Technical Scope. Relying purely on generative LLMs for release readiness creates non-deterministic, un-auditable approvals.

## Solution
**PHANToM ContextGuard** combines:
1. **Deterministic Context Intelligence** (`src/analyzer.js`): Reproducible scoring (`0–100`), ADF JSON flattening, and weighted risk-surface detection (`Auth`, `Schema`, `Payment`, `Breaking Change`).
2. **Atlassian Forge Native UI**: Zero-egress Issue Panel directly inside Jira issues.
3. **Rovo Agent + Atlassian MCP**: Exposes `analyze-issue-context` and `verify-release-gate` so any Rovo or MCP-compatible AI workflow can enforce deterministic release gates.
