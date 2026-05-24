# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/retry/retry_unsupported.go

Source group: `group-035638-c021847d8c4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/retry/retry.go`

**Purpose**
- Provides retry utilities with backoff/jitter (`IfNecessary`) and a heuristic classifier for retryable errors (`IsErrorRetryable`).

**Important symbols / configuration**
- `type Options`:
  - `MaxRetry`: maximum retry attempts.
  - `Delay`: fixed delay override; otherwise exponential backoff (`2^attempt` seconds).
  - `IsErrorRetryable`: optional custom classifier.
- `RetryOptions` and `RetryIfNecessary`: deprecated compatibility aliases/wrappers.
- `IfNecessary(ctx, operation, options)`:
  - Executes once, then retries while error is retryable and attempts remain.
  - Adds 10% random jitter via `rand/v2`.
  - Stops early on `ctx.Done()`, returning the last operation error.
- `IsErrorRetryable(err)`:
  - Explicitly non-retryable: `nil`, `context.Canceled`, `context.DeadlineExceeded`, auth/name/manifest-not-found registry errors.
  - Retryable classes include selected registry errors, 5xx gateway class from `docker.UnexpectedHTTPStatusError`, EOF in `url.Error`, retryable `syscall.Errno`, timeout-capable `net.Error`, and recursively unwrapped errors.
  - Aggregates (`errcode.Errors`, `*multierror.Error`) are retryable only if all children are retryable.
- `isErrnoRetryable(e)`:
  - Whitelist of network/transient errno values, plus platform-specific `isErrnoERESTART`.

**Dependencies**
- Stdlib: `context`, `time`, `math`, `math/rand/v2`, `net`, `net/http`, `net/url`, `io`, `syscall`.
- External:
  - Docker registry errcodes (`github.com/docker/distribution/...`).
  - `go.podman.io/image/v5/docker` for HTTP status error type.
  - `github.com/hashicorp/go-multierror`.
  - `github.com/sirupsen/logrus`.

**Integration role**
- Shared reliability primitive for Podman/common vendored code paths that perform network/registry operations and need transient-failure retries.

**Risks / edge cases**
- `options` is dereferenced without nil checks; caller must provide non-nil.
- `ctx.Done()` returns prior operation error, not `ctx.Err()`, which may obscure cancellation cause.
- Backoff uses integer-power seconds and unbounded growth per attempt (bounded only by `MaxRetry`).
- Heuristic behavior is intentionally unstable; callers needing strict semantics should provide `Options.IsErrorRetryable`.
- Comment says “502, 502 and 503”; implementation actually accepts status `502..504`.

**Study notes**
- Key design choice is recursive error unwrapping and “all-errors-must-pass” behavior for grouped errors.
- Retry policy is split cleanly: orchestration (`IfNecessary`) vs classification (`IsErrorRetryable`), enabling caller override.


## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/retry/retry_linux.go`

**Purpose**
- Linux-specific implementation of `isErrnoERESTART`.

**Important symbols / configuration**
- `isErrnoERESTART(e error) bool` returns `true` when `e == syscall.ERESTART`.

**Dependencies**
- Stdlib `syscall`.

**Integration role**
- Extends `isErrnoRetryable` in `retry.go` with Linux-only errno handling.

**Risks / edge cases**
- Equality check assumes direct errno value comparison; works for expected wrapped path where `syscall.Errno` is matched upstream.

**Study notes**
- This file exists solely for build-target specialization; no retry loop logic here.


## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/retry/retry_unsupported.go`

**Purpose**
- Non-Linux fallback for `isErrnoERESTART`.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- `isErrnoERESTART(e error) bool` always returns `false`.

**Dependencies**
- None beyond package scope.

**Integration role**
- Keeps cross-platform build compatibility by providing the same symbol as Linux file, without unsupported errno semantics.

**Risks / edge cases**
- On non-Linux platforms, ERESTART-like transient conditions are never classified through this path.

**Study notes**
- Standard Go build-tag split: one API surface, platform-dependent behavior.

