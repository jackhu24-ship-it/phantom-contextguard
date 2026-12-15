# 2.5-Minute Demo Video Recording Script (Codegeist 2026)

1. **0:00–0:30 | Problem & Intro**: Show `KAN-1` (`Create your first tasks`) on `jackhu24.atlassian.net` with `PHANToM ContextGuard :: Release Gate` open — immediately displays `NEEDS CONTEXT • BLOCKED`, `0%` Readiness, and 4 missing gate sections.
2. **0:30–1:15 | Live Gate Turnaround**: Create or edit a Jira issue with:
   - `Scope: Upgrade OAuth2 token rotation in auth-gateway API.`
   - `Acceptance Criteria: Given valid refresh token, when rotated, then old token is revoked within 50ms.`
   - `Testing: Unit + integration test suite passed (100% coverage).`
   - `Rollback: Revert feature flag AUTH_ROTATION_V2 and drain active sessions.`
   Click **Re-run Audit** -> badge flips live to **`PASS • RELEASE READY`**, while still flagging `HIGH_RISK_AUTH (+25)` so engineers know security review applies!
3. **1:15–2:00 | Rovo Agent & MCP**: Show `manifest.yml` (`rovo:agent`, `rovo:mcp`, `actionVerb: GET`) and `Runs on Atlassian` zero-egress architecture.
4. **2:00–2:30 | Wrap-up**: Highlight deterministic `<1ms` audit speed, zero PII storage, and production installation link.
