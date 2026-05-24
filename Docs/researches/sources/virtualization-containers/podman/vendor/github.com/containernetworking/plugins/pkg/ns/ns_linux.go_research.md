# Research: sources/virtualization-containers/podman/vendor/github.com/containernetworking/plugins/pkg/ns/ns_linux.go

Source group: `group-035144-2df9098f1294`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/containernetworking/plugins/pkg/ns/README.md`
- **Purpose**: Documents Linux network-namespace behavior in Go and explains why naive `Setns` usage is unsafe under goroutine scheduling.
- **Important symbols/configuration**:
  - Recommends `NetNS.Do()` as the primary API pattern.
  - Warns `ns.Set()` is unsafe unless paired with strict `runtime.LockOSThread()` discipline.
  - Notes historical runtime issue: Go versions **before 1.10** could spawn threads inheriting the wrong namespace.
- **Dependencies/concepts**:
  - Linux per-thread namespaces.
  - Go scheduler and `runtime.LockOSThread()/UnlockOSThread()`.
  - CNI plugin execution model (short-lived processes).
- **Integration role**: Serves as behavioral contract and usage guidance for consumers of `pkg/ns`; explains why APIs in `ns_linux.go` are structured around thread locking + closure execution.
- **Risks called out**:
  - Any network-related call (including indirect library calls like DNS) after namespace switch can run in wrong namespace if not wrapped correctly.
  - Goroutines spawned inside `Do()` do **not** inherit target namespace.
  - Long-lived multithreaded processes are high risk unless carefully isolated.
- **Study notes**:
  - Treat `Do()` as a scoped “critical section” for namespace-sensitive work.
  - Namespace creation is intentionally not maintained here; runtime authors should own that separately.

### `sources/virtualization-containers/podman/vendor/github.com/containernetworking/plugins/pkg/ns/ns_linux.go`
- **Purpose**: Linux implementation of network namespace handle management and scoped execution (`GetNS`, `Set`, `Do`, temp namespace creation).
- **Important symbols/configuration**:
  - `NetNS` interface: `Do`, `Set`, `Path`, `Fd`, `Close`.
  - `getCurrentThreadNetNSPath()`: uses `/proc/<pid>/task/<tid>/ns/net` (thread-specific, not `/proc/self/ns/net`).
  - `IsNSorErr()`: validates namespace path via `Statfs`; accepts `PROCFS_MAGIC` or `NSFS_MAGIC`.
  - `TempNetNS()`: `unshare(CLONE_NEWNET)` on locked thread, then attempts restore.
  - `WithNetNSPath()`: convenience wrapper (`GetNS` + `Do`).
- **Dependencies**:
  - `golang.org/x/sys/unix` for `Setns`, `Unshare`, `Gettid`, magic constants.
  - `runtime` for OS-thread pinning.
  - `sync.WaitGroup` for goroutine synchronization.
  - `syscall.Statfs` + `os` for fs/path and FD operations.
- **Integration role**:
  - Core low-level namespace primitive used by higher-level CNI/plugin logic.
  - Encapsulates thread-locking pattern so callers can run namespace-sensitive callbacks with reduced scheduler risk.
- **Risks/footguns**:
  - `Set()` alone is unsafe in general concurrent Go code (matches README warning).
  - `Do()` reduces risk but is not absolute isolation; spawned goroutines in callback are outside guarantee.
  - Restore failure (`threadNS.Set()` in deferred cleanup) is not returned; code intentionally keeps thread locked to force runtime thread discard, favoring safety over visibility/perf.
  - `netNS.closed` has no synchronization; concurrent use of one handle could race.
- **Study notes**:
  - Design pattern is “lock thread + switch + run closure + best-effort restore + unlock only on successful restore”.
  - Passing `hostNS` into callback enables explicit operations back in original namespace if needed.
  - Error typing (`NSPathNotExistErr`, `NSPathNotNSErr`) supports differentiated handling of missing path vs non-namespace path.

