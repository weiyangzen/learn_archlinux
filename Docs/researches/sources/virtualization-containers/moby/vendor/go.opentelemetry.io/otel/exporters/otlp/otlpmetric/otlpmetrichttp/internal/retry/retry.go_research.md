# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp/internal/retry/retry.go

Source group: `group-034154-c7f3f69e5bab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp/internal/retry/retry.go`

### Purpose
Implements reusable retry logic for OTLP metric HTTP exports with exponential backoff plus server-directed throttling support. It wraps a request function and retries only when an evaluator marks errors as transient/retryable.

### Important Symbols / Configuration
- `DefaultConfig`: opinionated defaults:
  - `Enabled: true`
  - `InitialInterval: 5s`
  - `MaxInterval: 30s`
  - `MaxElapsedTime: 1m`
- `Config`: retry policy surface (`Enabled`, `InitialInterval`, `MaxInterval`, `MaxElapsedTime`).
- `type RequestFunc func(context.Context, func(context.Context) error) error`:
  - Higher-order wrapper for export requests.
- `type EvaluateFunc func(error) (bool, time.Duration)`:
  - Returns `(retryable, throttleDelay)`.
  - `throttleDelay` lets protocol/server signals override normal pacing.
- `(Config) RequestFunc(evaluate EvaluateFunc) RequestFunc`:
  - Core retry loop.
  - Uses `backoff.ExponentialBackOff` from `cenkalti/backoff/v5`.
  - Delay per iteration is `max(throttle, nextBackoff)`.
- `waitFunc` (var) and `wait(...)`:
  - Injectable wait implementation for tests.
  - Handles context cancellation carefully when timer/deadline race.

### Dependencies
- Standard library: `context`, `fmt`, `time`.
- External: `github.com/cenkalti/backoff/v5`.
- Uses built-in `max` (Go 1.21+ behavior for ordered types), relevant for toolchain compatibility.

### Integration Role
- Sits in vendored OpenTelemetry exporter internals.
- Called by higher OTLP metric exporter paths to standardize retry semantics.
- `EvaluateFunc` decouples transport/protocol error classification from retry machinery.

### Risks / Edge Cases
- `MaxElapsedTime` checks are best-effort and based on wall-clock `time.Since(startTime)`.
- Pre-wait guard checks `elapsed + throttle` (not explicitly `+ delay`), so backoff-only overflow may rely on outer elapsed checks in subsequent loops.
- Returning wrapped errors (`fmt.Errorf("%w: %w", ...)`) preserves both context and original failure but may alter matching expectations if callers assume exact error shapes.
- If `Enabled=false`, all retry/throttle behavior is bypassed.

### Study Notes
- Generated file (`gotmpl`) from shared OTLP retry template; direct edits are non-authoritative.
- Key extension point for behavior comprehension is the `EvaluateFunc` implementation in calling exporter code (defines what is retryable and throttle extraction rules).
- Good candidate for tests around:
  - context cancellation during wait,
  - throttle > backoff precedence,
  - `MaxElapsedTime` boundary behavior.

