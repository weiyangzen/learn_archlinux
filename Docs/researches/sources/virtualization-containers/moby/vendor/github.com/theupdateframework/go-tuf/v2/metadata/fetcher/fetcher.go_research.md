# Research: sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/fetcher/fetcher.go

Source group: `group-034031-c2a80bb1760f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/fetcher/fetcher.go`

### Purpose
Implements a pluggable HTTP fetcher for TUF metadata/content downloads with:
- response status validation,
- strict max-size enforcement,
- optional user-agent customization,
- configurable retry behavior.

### Important symbols / configuration
- `type Fetcher interface`
  - `DownloadFile(urlPath string, maxLength int64, _ time.Duration) ([]byte, error)`
  - Third arg is deprecated and intentionally unused.
- `type DefaultFetcher struct`
  - `httpUserAgent string`
  - `client httpClient` (interface wrapper over `Do(*http.Request)` for testability/custom clients)
  - `retryOptions []backoff.RetryOption`
- `DownloadFile(...)`
  - Builds GET request.
  - Sets `User-Agent` if configured.
  - Falls back to `http.DefaultClient` if client is nil.
  - Executes inside `backoff.Retry(...)`.
  - Enforces `StatusOK`, maps non-200 to `metadata.ErrDownloadHTTP`.
  - Checks `Content-Length` header when present; rejects if `> maxLength`.
  - Uses `io.LimitReader(..., maxLength+1)` + `io.ReadAll` to enforce actual byte limit even if header is missing/wrong.
  - Returns `metadata.ErrDownloadLengthMismatch` when oversized.
- Construction/config APIs:
  - `NewDefaultFetcher()` sets default client and one try (`WithMaxTries(1)`).
  - `NewFetcherWithHTTPClient(...)` / `NewFetcherWithRoundTripper(...)` return new instances.
  - `SetHTTPClient`, `SetTransport`, `SetRetry`, `SetRetryOptions`, `SetHTTPUserAgent`.

### Dependencies
- Stdlib: `net/http`, `io`, `strconv`, `context`, `fmt`, `time`.
- External:
  - `github.com/cenkalti/backoff/v5` for retry strategy.
  - `github.com/theupdateframework/go-tuf/v2/metadata` for typed download errors.

### Integration role
This is the network boundary for go-tuf metadata retrieval. It centralizes transport injection (custom client/round-tripper), retry policy, and download safety checks, so higher-level TUF flows can depend on consistent error types and bounded reads.

### Risks / edge cases
- `NewFetcherWithRoundTripper` mutates `http.DefaultClient.Transport` (global shared client side effect).
- Default retry is single attempt; unless caller configures retries, transient failures are not retried.
- `backoff.Retry` uses `context.Background()` (no caller cancellation/deadline propagation).
- `SetTransport` only works when `f.client` is `*http.Client`; otherwise returns error.
- `Content-Length` parse failure aborts download even if body might be readable.

### Study notes
- The design defends against oversized downloads twice (header precheck + bounded read), which is important for TUF safety.
- Deprecated timeout parameter indicates migration toward fetcher-level client/retry configuration rather than per-call timeout control.
- Error typing via `metadata` package is likely consumed upstream for policy-specific handling.

