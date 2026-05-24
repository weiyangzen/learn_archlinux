# Research: sources/virtualization-containers/moby/daemon/internal/unshare/unshare_linux.go

Source group: `group-032501-09888bfb9224`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/internal/unshare/unshare_linux.go`

**Purpose**
- Provides a Linux-only helper (`Go`) to run code in a goroutine bound to a dedicated OS thread after `unshare(2)` of selected kernel execution state.
- Protects process-wide correctness around `/proc/self/*` by locking the process startup thread in `init()` so it is never reused for namespace-mutating work.

**Important symbols / configuration**
- `init()`: calls `runtime.LockOSThread()` on startup thread to prevent nondeterministic mutation of startup-thread state visible via `/proc/self`.
- `reversibleSetnsFlags map[int]string`: whitelist of `CLONE_*` flags that can be restored via `setns(2)` (`cgroup`, `net`, `uts`, `pid`, `time`).
- `Go(flags, setupfn, fn) error`:
  - Computes `isReversible` by masking out supported reversible flags.
  - Spawns goroutine, locks its OS thread, optionally snapshots namespace FDs from `/proc/self/task/<tid>/ns/*`.
  - Calls `unix.Unshare(flags)`, then `setupfn`, then signals readiness via `started` channel; runs `fn` afterward.
  - On reversible path, deferred `setns` attempts restoration and unlocks thread only if restoration remains successful.

**Dependencies**
- Go stdlib: `fmt`, `os`, `runtime`.
- Syscalls: `golang.org/x/sys/unix` (`Gettid`, `Open`, `Setns`, `Unshare`, `Close`, `CLONE_*`).
- Linux kernel facilities: `unshare(2)`, `setns(2)`, `/proc/self/task/<tid>/ns/*`.

**Integration role**
- Internal daemon utility for isolating thread-scoped namespace changes safely inside a long-running multithreaded process (Moby daemon).
- Enables callers to perform namespace-sensitive setup/work without contaminating global daemon behavior.

**Risks / edge cases**
- Irreversible flags (or failed restoration) can force thread disposal; this may interact badly with subprocesses using `Pdeathsig` (explicitly documented).
- Restore failures silently downgrade reversibility (`isReversible = false`), leaving thread non-fungible and intentionally not unlocked.
- Uses `/proc/self/task/<tid>/...` instead of `/proc/thread-self` for kernel compatibility; relies on procfs availability.
- `started` only confirms `setupfn` completion, not `fn` completion.

**Study notes**
- Key design tension: namespace isolation vs. Go runtime thread scheduling semantics.
- `started` channel is the synchronization contract: caller blocks until unshare+setup succeed/fail.
- Defer ordering is important: saved ns FDs are restored on function exit, and thread unlock only occurs if all restores succeed.

