# Deterministic Latency Benchmark — PHANToM ContextGuard

## Observed Execution Timings (`node --test tests/contextguard.test.cjs`)
- `extractPlainText flattens ADF JSON`: `0.5513 ms`
- `analyzeIssuePayload` (full 4-section pass): `0.5537 ms`
- `analyzeIssuePayload` (sparse ticket flag): `0.4165 ms`
- **Total Suite Duration**: `66.9119 ms`

Because `src/analyzer.js` executes deterministically without external LLM round-trips, release-gate scoring completes in `< 1 ms` per issue payload inside the Forge `nodejs22.x` runtime.

## Re-measured 2026-12-20 (audit refresh)
- Direct micro-benchmark of `analyzeIssuePayload` (10,000 iterations, warm-up 1,000): **`0.0034 ms` average per call**.
- The suite timings above are from an earlier run and will differ on every machine; the `< 1 ms` claim is verified by the direct benchmark, not by test-runner wall clock.
