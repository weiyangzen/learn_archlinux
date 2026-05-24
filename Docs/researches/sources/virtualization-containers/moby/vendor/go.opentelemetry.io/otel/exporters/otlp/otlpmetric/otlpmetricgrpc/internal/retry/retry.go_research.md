# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc/internal/retry/retry.go

Source group: `group-034148-5bc7c113bc2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc/internal/retry/retry.go`

### Purpose
Implements reusable retry orchestration for OTLP metric gRPC export requests, with exponential backoff plus server-provided throttling delay support. This is vendored, generated code (`gotmpl`) from a shared OTLP retry template.

### Important symbols and configuration
- `DefaultConfig`: recommended retry defaults (`Enabled=true`, `InitialInterval=5s`, `MaxInterval=30s`, `MaxElapsedTime=1m`).
- `Config`: retry policy surface.
- `RequestFunc`: higher-order wrapper type that runs a request function with retry behavior.
- `EvaluateFunc`: caller-provided classifier returning `(retryable, throttleDuration)`.
- `(Config) RequestFunc(evaluate EvaluateFunc)`: builds the retry wrapper.
- `waitFunc` / `wait`: sleep-with-context-cancel helper; overridable for tests.

### Dependencies
- Standard library: `context`, `fmt`, `time`.
- External: `github.com/cenkalti/backoff/v5` for exponential backoff progression.
- Runtime contract dependency: caller must provide correct `EvaluateFunc` semantics and request function behavior.

### Integration role
- Sits in OTLP exporter internal path (`otlpmetricgrpc/internal/retry`), likely used by metric export send loops.
- Centralizes retry termination conditions:
  - non-retryable error
  - context cancellation
  - max elapsed retry window reached or would be exceeded
  - successful send
- Preserves original request error context by wrapping returned errors.

### Risks / edge cases
- `maxElapsedTime` pre-check uses `elapsed+throttle`, but actual wait is `max(throttle, backoff)`. If backoff > throttle, total elapsed can exceed max window without being caught by that specific check.
- `waitFunc` is a package-global override hook; test-time mutation can be race-prone if parallel tests touch it.
- Behavior depends heavily on `EvaluateFunc`; misclassification can cause drops or excessive retries.
- File is generated; direct edits are fragile and can be overwritten on regeneration/vendor updates.

### Study notes
- For authoritative logic changes, inspect template source referenced in header: `internal/shared/otlp/retry/retry.go.tmpl`.
- `wait` intentionally treats simultaneous timer/context completion as retry-allowed (returns `nil`) to avoid false cancellation at boundary timing.
- Uses Go built-in `max` for durations, implying expectation of a newer Go toolchain.

