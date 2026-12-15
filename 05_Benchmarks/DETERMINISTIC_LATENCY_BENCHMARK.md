# Deterministic Latency Benchmark — PHANToM ContextGuard

## Observed Execution Timings (`node --test tests/contextguard.test.cjs`)
- `extractPlainText flattens ADF JSON`: `0.5513 ms`
- `analyzeIssuePayload` (full 4-section pass): `0.5537 ms`
- `analyzeIssuePayload` (sparse ticket flag): `0.4165 ms`
- **Total Suite Duration**: `66.9119 ms`

Because `src/analyzer.js` executes deterministically without external LLM round-trips, release-gate scoring completes in `< 1 ms` per issue payload inside the Forge `nodejs22.x` runtime.
