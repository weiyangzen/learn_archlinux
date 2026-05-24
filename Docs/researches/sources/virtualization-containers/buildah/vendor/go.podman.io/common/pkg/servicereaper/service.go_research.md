# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/servicereaper/service.go

Source group: `group-027929-7dd2f6ca25cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/servicereaper/service.go`

**Purpose**
- Implements a lightweight global child-process reaper for Linux/FreeBSD.
- Tracks selected child PIDs and reaps them on `SIGCHLD` to avoid zombies.

**Important Symbols / Configuration**
- `type service`: holds:
  - `pidMap map[int]bool`: set of tracked PIDs.
  - `mutex *sync.Mutex`: protects `pidMap`.
- Global singleton `s`: shared reaper state for package-level use.
- `AddPID(pid int)`: registers a PID for later reap attempts.
- `Start()`: subscribes to `SIGCHLD` via `signal.Notify` and starts background `reaper`.
- `reaper(sigc chan os.Signal)`:
  - Waits for signal events.
  - Iterates tracked PIDs and calls `syscall.Wait4(pid, ..., WNOHANG, nil)`.
  - Removes PID on:
    - successful observed exit/signal (`status.Exited()` / `status.Signaled()`), or
    - error (including expected `ECHILD`, silently handled).

**Dependencies**
- Stdlib: `os`, `os/signal`, `sync`, `syscall`.
- External: `github.com/sirupsen/logrus` (warning logs for non-`ECHILD` wait failures).

**Integration Role**
- Meant to be started once in a long-lived process that spawns subprocesses.
- Other components add child PIDs through `AddPID`; this package asynchronously cleans them up.
- Vendor path indicates shared utility reused by Buildah/Podman-related process-management flows.

**Risks / Edge Cases**
- `Start()` is not guarded against multiple calls; repeated calls create multiple goroutines and signal registrations.
- Global mutable singleton may complicate test isolation and lifecycle control.
- `reaper` holds mutex while calling `Wait4` per PID; `WNOHANG` minimizes blocking but still serializes map access.
- No shutdown/unregister path for `signal.Notify`; background goroutine is effectively process-lifetime.
- PID reuse race is theoretically possible if stale entries persist long enough (mitigated by cleanup on `ECHILD`/exit).

**Study Notes**
- This is selective reaping (tracked PIDs only), not a blanket `waitpid(-1, ...)` loop.
- `SIGCHLD` can coalesce; loop-over-map on each signal is the mechanism to catch all tracked exits.
- Silent `ECHILD` handling is intentional: child already reaped elsewhere or never a child in current context.

