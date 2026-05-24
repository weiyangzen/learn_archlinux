# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/retryhandler/retry.go

Source group: `group-033692-e762d07e5c82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `retry.go` — `retryhandler`

### Purpose
Wraps a `containerd` `images.HandlerFunc` with retry behavior for transient pull/fetch-style failures, using exponential backoff and optional logging.

### Important symbols and configuration
- `var MaxRetryBackoff = 8 * time.Second`
  - Global cap for retry delay before aborting.
  - Exposed as a variable so embedding code can override default behavior.
- `func New(f images.HandlerFunc, logger func([]byte)) images.HandlerFunc`
  - Returns a handler that:
    - Calls `f(ctx, desc)`.
    - Retries on retryable errors (`retryError`).
    - Sleeps with exponential backoff (`1s`, `2s`, `4s`, …) until reaching `MaxRetryBackoff`.
    - Emits log lines via provided `logger`.
- `func retryError(err error) bool`
  - Retry conditions:
    - `ErrUnexpectedStatus` with HTTP `5xx`.
    - `io.EOF`, `ECONNRESET`, `EPIPE`, `net.ErrClosed`.
    - `net.Error` where `Temporary()` is true (explicitly keeps deprecated API behavior).

### Dependencies
- `containerd`:
  - `images.HandlerFunc` (handler integration point).
  - `remotes/errors.ErrUnexpectedStatus` (HTTP status classification).
- OCI descriptor type: `ocispecs.Descriptor`.
- Error helpers: `github.com/pkg/errors` (`As`, `Is` wrappers).
- Standard library: `context`, `net`, `syscall`, `time`, `io`, `fmt`.

### Integration role
Sits in BuildKit’s resolver path as a resilience wrapper around descriptor-processing handlers. It centralizes transient network/registry retry policy without requiring each caller to implement retries.

### Risks / edge cases
- Uses `time.Sleep(backoff)` instead of context-aware sleep, so cancellation can be delayed during sleep windows.
- Retry budget is based on backoff threshold, not explicit attempt count.
- `logger` takes raw `[]byte`; call sites must handle formatting/streaming safely.
- `net.Error.Temporary()` is deprecated; retained intentionally, but future behavior compatibility should be monitored.

### Study notes
- Retry stops when `backoff >= MaxRetryBackoff` after an error.
- Current sequence with default cap effectively allows retries at `1s`, `2s`, `4s`; next check at `8s` exits.
- This file is policy-focused and narrowly scoped: classification (`retryError`) + loop/backoff orchestration (`New`).

