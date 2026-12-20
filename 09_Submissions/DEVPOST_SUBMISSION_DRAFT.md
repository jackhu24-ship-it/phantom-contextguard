# Devpost Submission Copy - Codegeist 2026

> Final copy for the Codegeist 2026 submission form. English only (Rule 127).

- **Project Name**: PHANToM ContextGuard
- **Tagline**: Deterministic Jira Release Gate, Rovo Agent & MCP Server - Runs on Atlassian with Zero External Egress.
- **Category**: Apps for Software Teams
- **Bonus Prizes**: Best Agents - Rovo / Assignable agents (`rovo:agent`); Best app with Atlassian MCP (`rovo:mcp`)
- **Built With**: `atlassian-forge`, `rovo`, `mcp`, `nodejs`, `javascript`, `custom-ui`
- **App ID**: `ari:cloud:ecosystem::app/a42d0602-1073-48f2-b6b0-05b811979f67`
- **Installation Link**: see `01_Specs/forge_installation_link.txt`
- **Demo Video**: https://youtu.be/xRD0Zv1FklQ
- **GitHub**: https://github.com/jackhu24-ship-it/phantom-contextguard

## Summary

PHANToM ContextGuard brings deterministic, sub-millisecond engineering context auditing directly into Jira. It verifies Acceptance Criteria, Test Evidence, Rollback Plans and Technical Scope while flagging high-risk surfaces (Auth, Schema, Payment, Breaking APIs) before code ships.

Three surfaces share one engine:

1. **Jira Issue Panel** (`PHANToM ContextGuard :: Release Gate`): live readiness scoring, completeness auditing and risk flags inside every issue, with one-click re-audit.
2. **Rovo Agent**: context-aware engineering triage and release checklist generation.
3. **Atlassian MCP Server**: exposes `analyze-issue-context` and `verify-release-gate` as tools for AI workflows.

## How it meets the main technology requirement

The project is a Forge app (`nodejs22.x`) that integrates with Jira through a `jira:issuePanel` module, with a Custom UI front end talking to a Forge Resolver over `@forge/bridge`, and additionally exposes Rovo (`rovo:agent`) and Atlassian MCP (`rovo:mcp`) capabilities. It runs natively on Forge, is eligible for Runs on Atlassian (no external egress, no personal data storage), and requires only least-privilege scopes (`read:jira-work`, `write:jira-work`, `read:confluence-content.summary`).

## What it does in numbers

- Unit tests: 3/3 PASS, 0 fail.
- Deterministic audit latency: 0.0034 ms average per issue payload (10,000-iteration benchmark).
- Production: v2.3.0 live on `jackhu24.atlassian.net`.

## What's next

- Automated PR and Confluence cross-referencing for the release gate.
- Team-level trend dashboards.
- Marketplace publication and configurable policy profiles.
