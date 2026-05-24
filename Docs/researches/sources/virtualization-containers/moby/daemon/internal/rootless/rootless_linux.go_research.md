# Research: sources/virtualization-containers/moby/daemon/internal/rootless/rootless_linux.go

Source group: `group-032486-6e401ca3dd18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/rootless/rootless.go`

- **Purpose**: Minimal rootless-environment probe. Detects whether the daemon is running under RootlessKit by checking environment state.
- **Important symbols/configuration**:
  - `RunningWithRootlessKit() bool`: returns `true` when `ROOTLESSKIT_STATE_DIR` is non-empty.
  - Config input: environment variable `ROOTLESSKIT_STATE_DIR`.
- **Dependencies**:
  - Standard library only: `os.Getenv`.
- **Integration role**:
  - Acts as a cheap feature gate for rootless-specific behavior in higher layers.
  - Avoids filesystem/syscall work when rootless is clearly not active.
- **Risks/edge cases**:
  - Presence-only check can yield false positives if env var is set incorrectly.
  - No validation that the directory exists or is usable.
- **Study notes**:
  - This is intentionally lightweight; deeper validation is delegated to Linux-specific logic in `rootless_linux.go`.

## FILE: `sources/virtualization-containers/moby/daemon/internal/rootless/rootless_linux.go`

- **Purpose**: Linux-specific rootless namespace helpers for detached RootlessKit netns operation and thread-local sandbox netns tracking.
- **Important symbols/configuration**:
  - `DetachedNetNS = sync.OnceValues(detachedNetNS)`: memoized resolver for detached netns path.
  - `detachedNetNS() (string, error)`: reads `ROOTLESSKIT_STATE_DIR`, checks `<stateDir>/netns`, returns empty string when not configured/missing.
  - `RunInNetNS(nsPath string, f func() error) error`: executes `f` inside detached netns on a dedicated locked OS thread; avoids reusing tainted thread when restoring netns fails.
  - `sandboxNSThreads sync.Map`: thread-ID set tracking “currently in container sandbox netns”.
  - `MarkInSandboxNS()`, `UnmarkInSandboxNS()`, `InSandboxNS()`: API for wrapper logic (iptables/nftables) to avoid redundant `nsenter`.
- **Dependencies**:
  - Stdlib: `errors`, `fmt`, `os`, `path/filepath`, `runtime`, `sync`, `syscall`.
  - External: `github.com/vishvananda/netns` for namespace get/set operations.
- **Integration role**:
  - Bridges rootless daemon behavior with networking tooling when RootlessKit uses `--detach-netns`.
  - Ensures commands run in the intended namespace context and prevents incorrect double-namespace entry.
  - Thread-marking API coordinates with call sites that lock OS threads and enter sandbox namespaces.
- **Risks/edge cases**:
  - Correctness depends on strict `runtime.LockOSThread` discipline by callers for mark/unmark APIs.
  - If `f()` panics, mark cleanup (at call sites) may be skipped unless deferred there.
  - `RunInNetNS` intentionally leaks locked thread on restore failure; safe by design but can increase thread churn under repeated failures.
  - `DetachedNetNS` is one-shot cached; runtime env/path changes after first call are ignored.
- **Study notes**:
  - The EPERM restoration comment explains a key rootless constraint: host netns ownership/capability mismatch.
  - `sync.OnceValues` indicates Go version assumptions and a deliberate “compute once, reuse everywhere” contract.
  - Netns detection behavior distinguishes “not configured” (`""`, nil error) from real I/O errors (non-nil error).

