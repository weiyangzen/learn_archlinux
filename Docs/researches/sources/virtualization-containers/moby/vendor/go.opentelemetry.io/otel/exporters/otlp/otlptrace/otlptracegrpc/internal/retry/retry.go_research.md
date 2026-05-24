# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/retry/retry.go

Source group: `group-034164-630346eaa729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/retry/retry.go`

### Purpose
Implements retry orchestration for OTLP trace export requests over gRPC with exponential backoff and optional server-provided throttling delays. It wraps a request function and decides when to retry, stop, or fail fast.

### Important symbols / configuration
- `DefaultConfig`: sane defaults (`Enabled=true`, `InitialInterval=5s`, `MaxInterval=30s`, `MaxElapsedTime=1m`).
- `Config`: retry policy knobs.
  - `Enabled`: bypasses retry entirely when false.
  - `InitialInterval`, `MaxInterval`: exponential backoff timing bounds.
  - `MaxElapsedTime`: total retry budget (0 means unbounded).
- `EvaluateFunc`: classifier for export errors:
  - `retryable bool`
  - `throttle time.Duration` (explicit server throttle hint)
- `Config.RequestFunc(evaluate)`: returns middleware-style retry wrapper.
- `waitFunc` / `wait`: context-aware sleep, overridable for tests.

### Dependencies
- Standard lib: `context`, `fmt`, `time`.
- External: `github.com/cenkalti/backoff/v5` (`ExponentialBackOff`).
- Uses built-in `max(...)` for durations (requires modern Go where `max` exists).

### Integration role
This is internal vendor code in OTLP trace exporter path; it sits between exporter send logic and transport call, repeatedly invoking `fn(ctx)` until success, non-retryable error, context cancellation, or retry budget exhaustion.

### Risks / edge cases
- `MaxElapsedTime` pre-check uses `elapsed + throttle` instead of `elapsed + delay`; if backoff is larger than throttle, budget overrun may only be caught after waiting.
- `Enabled` field comment wording is inverted (“whether to not retry”), easy to misread.
- If `MaxElapsedTime == 0`, retries can continue indefinitely unless context is bounded.
- Wrapping errors with `fmt.Errorf("%w: %w", ...)` preserves causes but may complicate exact error matching in callers if not using `errors.Is/As`.

### Study notes
- Retry decision is fully delegated to `EvaluateFunc`; this file is policy execution, not protocol-specific classification.
- Delay selection is `max(throttle, backoff)` to honor both client and server pacing.
- `wait` intentionally prefers timer-expiry success over simultaneous context cancellation to avoid spurious cancellation failures at boundary timing.

