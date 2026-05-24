# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/retry/retry_unsupported.go

Source group: `group-027926-d43ea82bfa43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/retry/retry.go`

**Purpose**
- Central retry utility for Podman/Buildah vendored code.
- Provides exponential backoff execution (`IfNecessary`) and a heuristic classifier for retryable errors (`IsErrorRetryable`).

**Important symbols / configuration**
- `type Options`:
  - `MaxRetry`: max retry attempts after initial failure.
  - `Delay`: fixed delay override; if `0`, uses exponential `2^attempt` seconds.
  - `IsErrorRetryable`: optional caller-supplied predicate; defaults to package heuristic.
- `IfNecessary(ctx, operation, options)`:
  - Runs operation once, then retries while error exists, is retryable, and attempts remain.
  - Adds jitter `rand.N(delay/10)` (10%) to reduce synchronized retries.
  - Stops early on `ctx.Done()` and returns last operation error.
- `RetryIfNecessary` / `RetryOptions` are deprecated aliases.
- `IsErrorRetryable(err)`:
  - Non-retryable: `nil`, `context.Canceled`, `context.DeadlineExceeded`, auth/denied/name/manifest unknown registry errors.
  - Retryable examples: HTTP 502–504 from `docker.UnexpectedHTTPStatusError`, `io.EOF` under `*url.Error`, timeout-capable `net.Error`, selected transient `syscall.Errno`.
  - Recursively unwraps wrapped errors and evaluates grouped errors (`errcode.Errors`, `*multierror.Error`) all-or-nothing.

**Dependencies**
- Stdlib: `context`, `time`, `math`, `math/rand/v2`, `net`, `net/http`, `net/url`, `syscall`, `io`.
- External:
  - Docker distribution errcode packages.
  - `go.podman.io/image/v5/docker` for HTTP status error type.
  - `hashicorp/go-multierror`.
  - `sirupsen/logrus`.

**Integration role**
- Shared low-level resilience layer for network/registry operations in container tooling.
- Lets higher-level callers plug stricter retry policy via `Options.IsErrorRetryable` when needed.

**Risks**
- Heuristic is explicitly unstable; behavior may shift across vendor updates.
- Potential panic if `options == nil` (no nil guard).
- `ctx.Done()` returns prior operation error, not `ctx.Err()`, which may obscure cancellation cause.
- Backoff uses `math.Pow` and `int` conversion; extreme retry counts could overflow duration semantics.
- Comment typo says “502, 502 and 503” while logic is 502–504.

**Study notes**
- Key design pattern: retry loop + pluggable classifier + recursive unwrap handling.
- Important semantic: for grouped errors, one non-retryable member makes the whole group non-retryable.
- `rand/v2` jitter indicates modern Go usage and anti-thundering-herd intent.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/retry/retry_linux.go`

**Purpose**
- Linux-specific errno extension for retry classification.

**Important symbols / configuration**
- `isErrnoERESTART(e error) bool` returns `true` only for `syscall.ERESTART`.

**Dependencies**
- Stdlib `syscall`.

**Integration role**
- Called by `isErrnoRetryable` in `retry.go` to include Linux-only transient restart errno.

**Risks**
- Platform-conditional behavior: retry decisions differ between Linux and non-Linux builds.

**Study notes**
- Small build-tag split keeps core logic portable while preserving Linux fidelity.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/retry/retry_unsupported.go`

**Purpose**
- Non-Linux fallback for `isErrnoERESTART`.

**Important symbols / configuration**
- Build tag `//go:build !linux`.
- `isErrnoERESTART(e error) bool` always returns `false`.

**Dependencies**
- None.

**Integration role**
- Completes cross-platform compilation by providing the same helper symbol when Linux errno is unavailable.

**Risks**
- Non-Linux builds will never treat `ERESTART`-equivalent conditions as retryable via this path.

**Study notes**
- Standard Go portability pattern: same function signature, OS-specific implementation via build constraints.

