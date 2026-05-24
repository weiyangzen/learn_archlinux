# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/internal/retry/retry.go

Source group: `group-029070-7f4a53e49103`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/internal/retry/retry.go`

**Purpose**
- Provides reusable retry orchestration for OTLP trace HTTP export requests.
- Implements configurable exponential backoff plus server-provided throttle delay handling.
- Encapsulates retry behavior behind `RequestFunc` so exporter code can pass a request closure.

**Important symbols / configuration**
- `DefaultConfig`:
  - `Enabled: true`
  - `InitialInterval: 5s`
  - `MaxInterval: 30s`
  - `MaxElapsedTime: 1m`
- `Config` fields:
  - `Enabled`: bypass retry when false.
  - `InitialInterval`, `MaxInterval`: backoff bounds.
  - `MaxElapsedTime`: total retry budget (`0` means no elapsed-time cap in this logic).
- `EvaluateFunc func(error) (bool, time.Duration)`:
  - Controls retryability decision.
  - Supplies explicit throttle duration from error (if any).
- `Config.RequestFunc(evaluate)`:
  - Builds a `RequestFunc` that loops request attempts.
  - Uses `backoff.ExponentialBackOff` (manual struct init + `Reset()`).
  - Retry delay is `max(throttle, backoffNext)`.
- `waitFunc` / `wait`:
  - Context-aware delay helper.
  - `waitFunc` is overridable for tests.

**Dependencies**
- Standard library: `context`, `fmt`, `time`.
- External: `github.com/cenkalti/backoff/v5` for exponential backoff progression.
- Relies on Go builtin `max` for duration comparison.

**Integration role**
- Internal vendor package for OTLP trace HTTP exporter retry path.
- Caller supplies actual transport/send function (`fn`) and error classifier (`evaluate`).
- Keeps transport-layer retry policy centralized and configurable without coupling to protocol specifics.

**Risks / edge cases**
- Max-elapsed pre-check uses `elapsed + throttle > maxElapsedTime`, while actual wait uses `max(throttle, backoff)`; if backoff > throttle, this check may under-account before wait.
- When `MaxElapsedTime == 0`, retries can continue indefinitely unless context is canceled.
- Correctness depends heavily on `EvaluateFunc`; misclassification can cause dropped retries or retry storms.
- Wrapped errors (`fmt.Errorf("%w: %w", ...)`) may complicate downstream error matching if callers do not use `errors.Is/As`.

**Study notes**
- This file is generated (`gotmpl`) from shared OTLP retry template, so behavior may be mirrored in sibling exporters.
- `wait` intentionally handles timer/context simultaneous completion by preferring successful timer expiry semantics.
- Testing hooks likely replace `waitFunc` to avoid real sleeps and assert retry timing behavior.

