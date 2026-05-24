# Research: sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/internal/unshare/unshare_linux.go

Source group: `group-033721-0f56b85f4bab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/internal/unshare/unshare_linux.go`

**Purpose**
- Provides a Linux-specific helper `Go(...)` to run code in a goroutine bound to its own OS thread after calling `unshare(2)`, so per-thread kernel state changes (namespaces, etc.) are isolated from the rest of the process.
- Defends against `/proc/self` inconsistency hazards by locking the process startup thread in `init()`.

**Important symbols / configuration**
- `init()`: calls `runtime.LockOSThread()` on startup thread to prevent random goroutines from modifying startup-thread-visible state used by `/proc/self/...`.
- `reversibleSetnsFlags map[int]string`: whitelist of namespace flags considered restorable via `setns(2)`:
  - `CLONE_NEWCGROUP`, `CLONE_NEWNET`, `CLONE_NEWUTS`, `CLONE_NEWPID`, `CLONE_NEWTIME`.
- Explicitly excludes irreversible/implying flags:
  - `CLONE_NEWIPC` (implies `CLONE_SYSVSEM`)
  - `CLONE_NEWNS` (implies `CLONE_FS`)
  - `CLONE_NEWUSER` (implies `CLONE_FS` on Linux >= 3.9)
- `Go(flags, setupfn, fn) error`:
  - Detects whether requested flags are fully reversible.
  - For reversible flags, opens `/proc/self/task/<tid>/ns/<ns>` FDs and defers `setns` restore.
  - Calls `unix.Unshare(flags)`, then `setupfn`, then signals caller via channel, then runs `fn`.

**Dependencies**
- Stdlib: `fmt`, `os`, `runtime`.
- Syscalls: `golang.org/x/sys/unix` (`Unshare`, `Setns`, `Open`, `Close`, `Gettid`, clone flags).

**Integration role**
- Internal infrastructure for archive/container code paths that need temporary thread-local namespace changes without globally contaminating process state.
- Vendored under Moby, so behavior is tightly coupled to Linux threading/runtime semantics and expected by higher-level mount/archive flows.

**Risks / caveats**
- If any restore step fails, thread is treated as non-fungible and intentionally not unlocked; runtime may terminate/replace thread.
- Using irreversible flags can force thread disposal semantics.
- Documented side effect: thread termination can trigger `Pdeathsig` behavior for subprocesses (Go issue 27505 risk).
- Relies on `/proc/self/task/<tid>/ns/*` availability/permissions; failures surface as `PathError` or syscall errors.
- Non-Linux portability: file is Linux-specific by design.

**Study notes**
- Key design tension: Go goroutine scheduling vs Linux per-thread namespace state.
- Core safety pattern: lock thread -> snapshot namespace FDs -> unshare -> optional setup -> execute -> best-effort restore.
- Important to understand startup-thread specialness for `/proc/self` views; this is why locking in `init()` is central, not optional.

