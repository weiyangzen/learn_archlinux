# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/plugins/pkg/ns/ns_linux.go

Source group: `group-028813-2edcdf4bb40f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/plugins/pkg/ns/README.md`

### Purpose
Defines the concurrency/runtime model for using Linux network namespaces from Go, and explains why direct namespace switching is unsafe unless thread affinity is controlled.

### Important symbols / configuration
- `ns.Set()`: low-level namespace switch; explicitly discouraged as a standalone pattern.
- `runtime.LockOSThread()` / `runtime.UnlockOSThread()`: required primitives to prevent goroutine migration across OS threads during namespace-sensitive operations.
- `ns.Do(func(hostNs ns.NetNS) error { ... })`: recommended wrapper for namespace-bound code execution.
- Go version constraint: warns that pre-`1.10` runtimes could spawn threads from random parent threads, causing namespace contamination.

### Dependencies
- Linux per-thread namespace semantics.
- Go scheduler behavior (goroutine migration, thread creation behavior).
- Downstream networking calls (e.g., netlink, DNS/library calls) that must remain in the intended namespace.

### Integration role
Acts as the usage contract for `pkg/ns`: callers should treat namespace operations as scoped execution blocks (`Do`) rather than global process state changes.

### Risks
- Any namespace-dependent call outside `Do()` can run in the wrong namespace.
- Calling `UnlockOSThread()` inside protected flows weakens safety guarantees.
- Goroutines spawned inside `Do()` do not inherit the switched namespace.
- Long-lived multithreaded processes are high-risk if namespace switching is frequent.

### Study notes
- `Do()` is “partial control,” not absolute isolation.
- The guidance prioritizes correctness over scheduler efficiency; lock threads briefly and in isolated goroutines.
- Namespace creation was removed from core library scope; runtime authors should manage it separately.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/plugins/pkg/ns/ns_linux.go`

### Purpose
Implements Linux network namespace handle management and safe(ish) execution patterns for switching namespaces in Go (`GetNS`, `GetCurrentNS`, `Do`, `TempNetNS`, `WithNetNSPath`).

### Important symbols / configuration
- Interface: `NetNS` with `Do`, `Set`, `Path`, `Fd`, `Close`.
- Core helpers:
  - `GetCurrentNS()` locks thread, captures current thread namespace handle.
  - `getCurrentThreadNetNSPath()` uses `/proc/<pid>/task/<tid>/ns/net` (thread-specific, not process-main-thread path).
  - `Set()` uses `unix.Setns(fd, unix.CLONE_NEWNET)`.
  - `Do()` runs callback in dedicated goroutine + locked OS thread, captures host NS, switches to target, then restores.
  - `TempNetNS()` creates ephemeral namespace with `unix.Unshare(CLONE_NEWNET)` and returns handle.
  - `WithNetNSPath()` convenience wrapper around `GetNS(...).Do(...)`.
- Validation/constants:
  - `IsNSorErr()` validates path fs type (`PROCFS_MAGIC` or `NSFS_MAGIC`).
  - Typed errors: `NSPathNotExistErr`, `NSPathNotNSErr`.

### Dependencies
- Standard lib: `os`, `runtime`, `sync`, `syscall`, `fmt`.
- External: `golang.org/x/sys/unix` for `Gettid`, `Setns`, `Unshare`, fs magic constants.
- Linux `/proc` and namespace filesystem behavior.

### Integration role
Provides the low-level namespace execution primitive used by CNI/plugin code to safely run network configuration operations against target namespaces while attempting rollback to host namespace.

### Risks
- Safety is best-effort; if restore (`threadNS.Set()`) fails, code intentionally leaves thread locked so runtime can discard it. Correctness favored over thread reuse.
- `Do()` requires all namespace-sensitive side effects to happen inside callback; indirect/library calls outside scope can break assumptions.
- Uses goroutine + shared outer variables (`tempNS`, `err`, `innerError`) synchronized via `WaitGroup`; ordering is safe here but future edits could introduce races if synchronization changes.
- `GetNS` opens FDs; caller must `Close()` to avoid descriptor/resource leaks.
- `IsNSorErr` accepts both `procfs` and `nsfs`; path validity is FS-type based, not semantic ownership/permission guarantees.

### Study notes
- Design mirrors README guidance: thread locking is encapsulated rather than delegated to caller.
- Important subtlety: `/proc/self/ns/net` is avoided because it can reflect main thread, not current executing thread.
- `hostNS` passed into callback represents original namespace handle; callback can use it explicitly if needed.

