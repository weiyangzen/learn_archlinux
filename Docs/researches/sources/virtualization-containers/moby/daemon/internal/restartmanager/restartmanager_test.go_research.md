# Research: sources/virtualization-containers/moby/daemon/internal/restartmanager/restartmanager_test.go

Source group: `group-032485-130e2a93239f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/restartmanager/restartmanager.go`

**Purpose**
- Implements a container restart decision engine with policy-aware restart eligibility and exponential backoff timing.
- Exposes `ShouldRestart(...)` to decide restart + return an async wait channel, and `Cancel()` to permanently disable future restarts.

**Important symbols / configuration**
- Constants:
- `defaultTimeout = 100ms`, `backoffMultiplier = 2`, `maxRestartTimeout = 1m`.
- Error:
- `ErrRestartCanceled` indicates restart flow has been canceled globally.
- State in `RestartManager`:
- `policy` (`container.RestartPolicy`), `restartCount`, `timeout`, `active`, `cancel` channel, `canceled`.
- Concurrency primitives:
- `sync.Mutex` guards mutable state.
- `sync.Once` ensures `Cancel()` is idempotent (single close of `cancel` channel).

**Dependencies**
- Standard library: `sync`, `time`, `errors`.
- Moby type: `github.com/moby/moby/api/types/container.RestartPolicy` (`IsNone`, `IsAlways`, `IsUnlessStopped`, `IsOnFailure`, `MaximumRetryCount`).

**Integration role**
- Likely called by daemon/container lifecycle code after container exit.
- Returns `(bool, chan error, error)`:
- `bool`: restart decision.
- `chan error`: signals either cancellation (`ErrRestartCanceled`) or timeout completion (channel closed without error value).
- `error`: immediate API misuse or canceled manager state.

**Behavior details**
- Backoff resets to default if prior run duration is `>=10s`.
- Otherwise timeout doubles until capped at 1 minute.
- `on-failure` restarts only for non-zero exit code and within retry limit (unless limit is `0`, meaning unlimited).
- `active` prevents overlapping `ShouldRestart` calls while a backoff wait is in progress.

**Risks / edge cases**
- Returned channel semantics are asymmetric: cancel path sends `ErrRestartCanceled` then closes; timeout path only closes. Callers must handle close-without-value correctly.
- `ShouldRestart` returns error if called while `active`; integration code must serialize calls correctly.
- If restart is not needed, code sets `active=false` (already expected false), harmless but indicates strict state assumptions.
- `restartCount` only increments when restart is scheduled, not on all exits (intentional, but important for retry interpretation).

**Study notes**
- Key design intent: centralize policy + backoff + cancellation with thread-safe one-shot cancel.
- The 10-second reset threshold is hardcoded policy behavior worth checking against higher-level daemon expectations.


## FILE: `sources/virtualization-containers/moby/daemon/internal/restartmanager/restartmanager_test.go`

**Purpose**
- Unit-tests timeout behavior for restart scheduling in `RestartManager`.

**Important symbols / coverage**
- `TestRestartManagerTimeout`:
- Verifies first `ShouldRestart` under `always` policy sets timeout to `defaultTimeout` (100ms) and restart is true.
- `TestRestartManagerTimeoutReset`:
- Seeds `rm.timeout = 5s`, calls `ShouldRestart` with `executionDuration = 10s`, verifies reset to `defaultTimeout`.

**Dependencies**
- `testing`, `time`, and `container.RestartPolicy` from Moby API package.

**Integration role**
- Guards core backoff initialization/reset logic used by daemon restart flow.

**Risks / gaps**
- No tests for:
- backoff doubling/cap at `maxRestartTimeout`,
- `on-failure` retry counting and exit-code gating,
- `unless-stopped` + manual stop interaction,
- cancellation behavior/channel signaling,
- concurrent/active-call rejection path.

**Study notes**
- Current tests focus narrowly on timeout state transitions; broader policy-state machine behavior remains largely unverified here.

