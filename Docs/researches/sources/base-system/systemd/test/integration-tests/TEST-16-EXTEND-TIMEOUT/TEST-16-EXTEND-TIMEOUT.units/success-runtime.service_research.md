# Research: sources/base-system/systemd/test/integration-tests/TEST-16-EXTEND-TIMEOUT/TEST-16-EXTEND-TIMEOUT.units/success-runtime.service

Source group: `group-008962-a4503bea2d91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `extend-timeout.sh`
- **Purpose:** Test helper process for `Type=notify` services that repeatedly sends `EXTEND_TIMEOUT_USEC` during start, runtime, and stop phases, and drops marker files (`/*.startfail`, `/*.runtimefail`, `/*.stopfail`, `/*.success`, `/*.terminated`) so the integration harness can assert phase outcomes.
- **Important symbols/configuration:**
  - `sleep_interval`, `extend_timeout_interval`, `start_intervals`, `run_intervals`, `stop_intervals` are driven by unit `Environment=...`.
  - Converts `extend_timeout_interval` from seconds to microseconds before calling `systemd-notify`.
  - Sends `--ready` after startup loop; sends `STOPPING=1` before shutdown loop.
  - `trap ... SIGTERM SIGABRT` writes `/${SERVICE}.terminated` and exits nonzero.
- **Dependencies:** `bash`, `systemd-notify`, writable `/` for marker files, and `SERVICE` env var.
- **Integration role:** Shared executable used by all `.service` variants to model timing patterns that should pass or fail timeout extension logic.
- **Risks/edge cases:**
  - Writes directly to root (`/`), assuming test image permissions and cleanup isolation.
  - Missing/empty `SERVICE` would create ambiguous filenames like `/.startfail`.
  - Timing-sensitive behavior can be flaky under scheduler delays.
- **Study notes:** Phase transitions are explicit: start loop -> `READY=1` -> runtime loop -> `STOPPING=1` -> stop loop. Fail/success units only differ by timeout/env tuning.

## `fail-runtime.service`
- **Purpose:** Negative test: runtime extension should be too late, causing timeout after runtime window extension expectations.
- **Important symbols/configuration:**
  - `Type=notify`, `RuntimeMaxSec=10`, `TimeoutStartSec=4`, `TimeoutStopSec=4`.
  - Env: `extend_timeout_interval=5`, `sleep_interval=7`, `run_intervals=2`, no start/stop loops.
- **Dependencies:** `extend-timeout.sh` path under testdata; systemd notify protocol.
- **Integration role:** Validates manager behavior when `EXTEND_TIMEOUT_USEC` cadence during runtime misses expected deadline.
- **Risks:** Highly timing-derived assertion; comment assumes deterministic timeout point.

## `fail-start.service`
- **Purpose:** Negative test: startup should timeout because next extension arrives after the expected window.
- **Important symbols/configuration:**
  - `TimeoutStartSec=10`, `RuntimeMaxSec=4`, `start_intervals=2`, `sleep_interval=7`, `extend_timeout_interval=5`.
  - Startup loop emits extension, sleeps twice, delaying readiness.
- **Dependencies:** Same shared helper + notify semantics.
- **Integration role:** Confirms start-phase timeout extension enforcement (before `READY=1`).
- **Risks:** Tight coupling to wall-clock assumptions in comments.

## `fail-stop.service`
- **Purpose:** Negative test: stop-phase extension arrives too late, expecting timeout during shutdown.
- **Important symbols/configuration:**
  - `TimeoutStopSec=10`, `stop_intervals=2`, `sleep_interval=7`, `extend_timeout_interval=5`.
  - `ExecStopPost` conditionally touches marker when result is timeout+killed.
- **Dependencies:** Shared helper, systemd `$SERVICE_RESULT`/`$EXIT_CODE` in `ExecStopPost`.
- **Integration role:** Exercises timeout handling after `STOPPING=1` path.
- **Risks/notes:**
  - `ExecStopPost` touches `/fail_runtime.terminated` (not `/fail_stop.terminated`), which is surprising and could be intentional harness coupling or a naming bug.
  - Comment references behavior change where SIGTERM may not be sent after `STOPPING=1`, so trap-based marker may be absent.

## `success-all.service`
- **Purpose:** Positive test: startup, runtime, and shutdown all rely on periodic extension and should succeed.
- **Important symbols/configuration:**
  - Very short base limits (`TimeoutStartSec=4`, `RuntimeMaxSec=4`, `TimeoutStopSec=4`) but extension every `4s` with `sleep_interval=2`, `*_intervals=3`.
- **Dependencies:** Shared helper + periodic `systemd-notify`.
- **Integration role:** End-to-end “all phases extended successfully” baseline.
- **Risks:** Long-ish runtime (~24s by comment) increases test duration and timing variance.

## `success-runtime.service`
- **Purpose:** Positive runtime-focused case where runtime completes within `RuntimeMaxSec` despite sparse extension cadence.
- **Important symbols/configuration:**
  - `RuntimeMaxSec=8`, `run_intervals=1`, `sleep_interval=6`, `extend_timeout_interval=4`.
  - No start/stop loops.
- **Dependencies:** Shared helper.
- **Integration role:** Separates runtime success criteria from start/stop behavior.
- **Risks:** Description/comment mentions `WATCHDOG_USEC`, but watchdog is not configured here; wording may confuse intent.

## `success-start.service`
- **Purpose:** Positive startup-focused case; startup delay is still below `TimeoutStartSec`.
- **Important symbols/configuration:**
  - `TimeoutStartSec=8`, `start_intervals=1`, `sleep_interval=6`, `extend_timeout_interval=4`.
  - Runtime/stop loops disabled.
- **Dependencies:** Shared helper.
- **Integration role:** Ensures start-phase handling succeeds with this timing profile.
- **Risks:** Same `WATCHDOG_USEC` wording mismatch in description/comment.

## `success-stop.service`
- **Purpose:** Positive stop-focused case; shutdown delay remains within stop timeout.
- **Important symbols/configuration:**
  - `TimeoutStopSec=8`, `stop_intervals=1`, `sleep_interval=6`, `extend_timeout_interval=4`.
  - Start/runtime loops disabled.
- **Dependencies:** Shared helper.
- **Integration role:** Isolates successful stop-phase timeout behavior.
- **Risks:** Also uses `WATCHDOG_USEC` phrasing without explicit watchdog config, potentially misleading future readers.

