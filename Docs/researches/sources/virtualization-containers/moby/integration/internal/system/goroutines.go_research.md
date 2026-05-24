# Research: sources/virtualization-containers/moby/integration/internal/system/goroutines.go

Source group: `group-032727-5591fac05595`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/integration/internal/system/goroutines.go`

**Purpose**
- Provides polling helpers for Moby integration tests that wait on daemon goroutine metrics from `Info` API.
- Supports two testing needs: “wait until stable” and “wait until count is at/below expected”.

**Important symbols / behavior**
- `WaitForStableGoroutineCount(...) int`
  - Wrapper around polling check.
  - Default poll settings: `timeout=1m`, `delay=1s`, then appends caller-provided options.
  - Writes stable count into `out` and returns it.
- `StableGoroutineCount(...) poll.Check`
  - Closure state: `numStable`, `nRoutines`.
  - Calls `getGoroutineNumber` each iteration.
  - Stability rule: same count across repeated iterations; succeeds when `numStable > 3` (effectively 4 same-value repeats after initialization/reset).
- `CheckGoroutineCount(...) poll.Check`
  - Polls until `n <= expected`; continues only when `n > expected`.
  - Logs “Waiting for goroutines to stabilize” once on first overshoot.
- `getGoroutineNumber(...)`
  - Calls `apiClient.Info(ctx, client.InfoOptions{})`, returns `result.Info.NGoroutines`.

**Dependencies**
- `context`, `time` from stdlib.
- `github.com/moby/moby/client` for `SystemAPIClient` and `InfoOptions`.
- `gotest.tools/v3/poll` for polling API (`Check`, `WaitOn`, `Result`, settings).

**Integration role**
- Internal test utility under `integration/internal/system`; intended for reuse across integration tests that need deterministic daemon-state assertions around goroutine churn/leaks.

**Risks / edge cases**
- Stability threshold uses `> 3`, not `>= 3`; stricter than comment wording (“same for 3 iterations”).
- `nRoutines` starts at `0`; first observed nonzero count resets stability (expected but affects interpretation of iteration count).
- `CheckGoroutineCount` accepts undershoot (`n < expected`) as success, so it is a ceiling check, not exact-match check.
- Reliant on daemon `Info` API responsiveness; failures propagate as poll errors.

**Study notes**
- Useful pattern: encapsulating poll state in closure for test checks.
- Option merging pattern (`defaults` then `append(defaults, opts...)`) allows per-test override while keeping conservative defaults.
- For precise semantics in tests, verify whether caller needs “stable exact value” vs “not above threshold.”

