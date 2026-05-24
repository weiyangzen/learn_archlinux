# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/retry/retry_unsupported.go

Source group: `group-037469-673c77f95746`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/retry/retry.go`

- **Purpose:** Provides a generic retry wrapper (`IfNecessary`) with backoff/jitter and a heuristic classifier (`IsErrorRetryable`) for transient errors in network/registry flows.
- **Important symbols/config:**
  - `Options{MaxRetry, Delay, IsErrorRetryable}` controls retry count, delay policy, and classifier override.
  - `RetryOptions` and `RetryIfNecessary` are compatibility aliases/deprecations.
  - `IfNecessary(ctx, operation, options)` runs operation once, then retries while error is retryable and `attempt < MaxRetry`.
  - Delay defaults to exponential (`2^attempt` seconds), unless `Options.Delay` is set (fixed delay override).
  - Adds jitter: `rand.N(delay/10)` (10%).
- **Dependencies:**
  - Stdlib: `context`, `net`, `net/http`, `net/url`, `syscall`, `time`, `math`.
  - External: Docker registry error types (`errcode`, `errcodev2`), Podman image error (`docker.UnexpectedHTTPStatusError`), `go-multierror`, `logrus`.
- **Integration role:** Central retry utility for vendored Podman/Skopeo code paths that talk to registries or networks; callers can use built-in heuristic or inject stricter domain-specific policy.
- **Risks / edge behavior:**
  - `MaxRetry` means “extra attempts after first call” (total calls = `1 + MaxRetry`).
  - If context is canceled during wait, function returns the **last operation error**, not `ctx.Err()`.
  - Heuristic is intentionally unstable (documented); behavior may change across upstream updates.
  - Group errors (`errcode.Errors`, `multierror.Error`) require **all** constituent errors to be retryable.
  - HTTP retry branch effectively covers `502..504` via range check despite comment wording.
- **Study notes:** Error unwrapping order matters (`net.Error`, custom `Unwrap`, `url.Error`, `net.OpError`, `syscall.Errno`), so classification can recurse deeply into wrapped transport failures.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/retry/retry_linux.go`

- **Purpose:** Linux-specific extension for errno classification.
- **Important symbols/config:** `isErrnoERESTART(e error) bool` returns true for `syscall.ERESTART`.
- **Dependencies:** Linux `syscall` constants.
- **Integration role:** Completes `isErrnoRetryable` in `retry.go` so Linux-only restartable syscall condition is treated as retryable.
- **Risks:** Platform-specific behavior divergence; retryability matrix differs between Linux and non-Linux builds.
- **Study notes:** Small build-target shim; key for portability and deterministic compile-time selection.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/retry/retry_unsupported.go`

- **Purpose:** Non-Linux fallback for `isErrnoERESTART`.
- **Important symbols/config:** Build tag `//go:build !linux`; `isErrnoERESTART` always returns `false`.
- **Dependencies:** None beyond package scope.
- **Integration role:** Keeps API/logic shape consistent across platforms while disabling Linux-only errno handling.
- **Risks:** Non-Linux builds will never retry on `ERESTART`-equivalent (if any), potentially changing behavior under rare syscall-interruption conditions.
- **Study notes:** Clear conditional-compilation pattern paired with `retry_linux.go`; useful example of minimal OS-specific branching.

