# Research: sources/virtualization-containers/containerd/pkg/sys/reaper/reaper_utils_linux.go

Source group: `group-028551-0e957526fc6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/pkg/sys/reaper/reaper_unix.go`

**Purpose**
- Unix-side process reaping and exit-event fanout for containerd-managed child processes.
- Provides a package-level `Default` `Monitor` and helpers to start/track commands and consume `SIGCHLD`-driven exits.

**Important symbols / configuration**
- `ErrNoSuchProcess`: returned when a wait channel closes before target PID is observed.
- `bufferSize = 32`: per-subscriber exit channel buffer.
- `subscriber`: wraps channel with mutex + `closed` flag to avoid send/close races.
- `Monitor`:
  - `Subscribe` / `Unsubscribe`: register listeners for `runc.Exit` events.
  - `Start` / `StartLocked`: start `exec.Cmd` and auto-subscribe (`StartLocked` pins OS thread).
  - `Wait`: scans exit stream for matching PID, then calls `c.Wait()` to flush IO and unsubscribes.
  - `WaitTimeout`: wraps `Wait` in goroutine; on timeout sends `SIGKILL`.
- `Reap()`: calls internal `reap(false)` (nonblocking `wait4` loop), converts exits to `runc.Exit`, and notifies subscribers.
- `reap(wait bool)`: drains dead children via `unix.Wait4(-1, ..., WNOHANG|0)`.
- `exitStatus(...)` + `exitSignalOffset = 128`: shell-style signal exit code mapping (`128 + signal`).

**Dependencies**
- `golang.org/x/sys/unix` for `Wait4`, `WaitStatus`.
- `github.com/containerd/go-runc` for `runc.Exit` type.
- stdlib: `os/exec`, `runtime`, `sync`, `syscall`, `time`, `maps`, `errors`, `fmt`.

**Integration role**
- Core bridge between OS child-state changes and higher-level runtime/task code expecting asynchronous exit notifications.
- `Reap()` is designed to be called from SIGCHLD handling path; `Monitor` clients subscribe and filter by PID.

**Risks / edge cases**
- `notify` retries until all current subscribers receive event; with slow/stuck consumers it can loop repeatedly (small 1ms send timeout), potentially causing CPU churn.
- `WaitTimeout` kills process on timeout but does not itself guarantee final reap before returning.
- PID matching is linear over all events in subscriber stream; high event volume could delay match.
- Channel close/send concurrency is carefully guarded, but logic is nontrivial and worth race-focused testing.

**Study notes**
- Read this with containerd’s signal handling code to see exactly where `Reap()` is invoked.
- Verify expected ordering between `Start`/`Subscribe`, `SIGCHLD`, and `Wait` in integration tests.
- Compare `exitStatus` semantics with caller expectations (especially signal-terminated tasks).

---

### `sources/virtualization-containers/containerd/pkg/sys/reaper/reaper_utils_linux.go`

**Purpose**
- Linux-specific helpers to configure/read process subreaper status via `prctl`.

**Important symbols / configuration**
- `SetSubreaper(i int)`: `PR_SET_CHILD_SUBREAPER`.
- `GetSubreaper() (int, error)`: `PR_GET_CHILD_SUBREAPER`; uses `unsafe.Pointer` to pass output storage.

**Dependencies**
- `golang.org/x/sys/unix` for `Prctl` and `PR_*` constants.
- `unsafe` for pointer conversion in getter.

**Integration role**
- Enables containerd process to adopt/reap orphaned descendants (critical when acting as an init-like supervisor for container process trees).

**Risks / edge cases**
- Linux-only behavior; portability depends on build/file selection.
- Incorrect subreaper setup can leak zombies or shift reaping responsibility unexpectedly.
- `unsafe` usage is minimal but requires careful ABI assumptions (handled by `unix.Prctl` contract).

**Study notes**
- Confirm where startup path calls `SetSubreaper(1)` and whether failures are fatal or degraded.
- Cross-check operational docs/tests that validate orphan reaping behavior under nested process trees.

