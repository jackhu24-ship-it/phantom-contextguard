# PHANToM ContextGuard — Deterministic Jira Release Gate, Rovo Agent & MCP Server

> **Codegeist 2026 Submission** · Runs on Atlassian (`v2.3.0` Production Live)  
> **App ID**: `ari:cloud:ecosystem::app/a42d0602-1073-48f2-b6b0-05b811979f67`

## Overview
**PHANToM ContextGuard** eliminates subjective LLM guesswork in engineering release readiness. Running 100% natively on **Atlassian Forge** (**Runs on Atlassian** eligible, zero external egress, zero PII storage), it provides:
1. **Jira Issue Panel (`PHANToM ContextGuard :: Release Gate`)**: Live deterministic readiness scoring, completeness auditing, and risk surface detection directly inside every Jira issue.
2. **Atlassian Rovo Agent (`PHANToM ContextGuard Agent`)**: Context-aware engineering triage and release checklist generation.
3. **Atlassian MCP Server (`PHANToM ContextGuard MCP`)**: Exposes `analyze-issue-context` and `verify-release-gate` tools for AI agents.

## Repository Structure (10-Drawer Standard)
- `01_Specs/` — Architecture specification & official Forge installation link
- `02_SourceCode/` — Atlassian Forge app (`manifest.yml`, `src/`, `static/hello-world/`, `skill.md`, `tests/`)
- `03_Tests/` — Deterministic unit test report (`3/3 pass`)
- `04_Data_Models/` — JSON Schema for issue audit & release gate payloads
- `05_Benchmarks/` — Deterministic analyzer execution latency report
- `06_Security_Audit/` — Runs on Atlassian, CSP, least-privilege scopes & zero-PII audit
- `07_Docs_Whitepaper/` — Technical whitepaper
- `08_Media_Demo/` — 2.5-minute Devpost demo recording script
- `09_Submissions/` — Devpost submission copy & checklist
- `10_Releases/` — Production `v2.3.0` release notes

## Quick Start
```bash
cd 02_SourceCode
npm install
npm test
forge lint
forge deploy -e production --non-interactive
```
