# Test Report — PHANToM ContextGuard

## Unit Tests (`node --test tests/contextguard.test.cjs`)
- `extractPlainText flattens ADF JSON`: PASS (0.5513ms)
- `analyzeIssuePayload passes release gate when all 4 sections are present`: PASS (0.5537ms)
- `analyzeIssuePayload flags missing context on sparse ticket`: PASS (0.4165ms)
- **Summary**: `3/3 pass`, `0 fail`, `0 skipped` (duration: `66.9119ms`)

## Live Jira Cloud Verification (`jackhu24.atlassian.net`)
- Deployed `v2.3.0` to `production` (`Runs on Atlassian` eligible).
- Verified live on `KAN-1` (`Create your first tasks`): Issue Panel renders `NEEDS CONTEXT • BLOCKED` with deterministic missing sections and `Re-run Audit` trigger.

## Re-run 2026-12-20 (audit refresh)
- `npm test` -> `3/3 pass`, `0 fail`, `0 skipped` (suite duration `190.6073 ms`; individual `1.6426` / `1.9867` / `1.4655 ms`).
- Note: wall-clock timings vary per machine and load; the stable contract is the PASS/FAIL count.
- Micro-benchmark: `10,000` iterations of `analyzeIssuePayload` -> `0.0034 ms` average per call.
