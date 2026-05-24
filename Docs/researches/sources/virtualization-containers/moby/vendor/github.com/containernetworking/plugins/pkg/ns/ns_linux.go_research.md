# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/plugins/pkg/ns/ns_linux.go

Source group: `group-033258-baa91e7a64ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containernetworking/plugins/pkg/ns/README.md`

**Purpose**
- Documents why Go network-namespace handling is unsafe by default due to goroutine↔OS-thread rescheduling, and establishes `ns.Do()` as the recommended usage pattern.
- Explains historical runtime behavior (pre-Go 1.10 thread-parent selection) that could permanently contaminate new threads with the wrong namespace.

**Important symbols / configuration**
- `ns.Set()` is explicitly discouraged as a standalone primitive in multi-goroutine code.
- `runtime.LockOSThread()` / `runtime.UnlockOSThread()` are required for any reliable temporary namespace switch.
- `ns.Do(func(hostNs ns.NetNS) error { ... })` is the documented safe wrapper pattern.
- Notes that namespace-creation support was removed from this library; points to `pkg/testutils/netns_linux.go` as reference for runtimes needing creation logic.

**Dependencies and external context**
- Depends conceptually on Linux per-thread network namespaces and Go runtime scheduler semantics.
- References CNI issue/discussion and Go runtime docs/wiki for behavior details.

**Integration role**
- Serves as behavioral contract for consumers of the `pkg/ns` API in vendored CNI plugins (and by extension Moby networking paths that rely on those plugins).
- Sets operational expectations: namespace-sensitive calls must be tightly scoped and short-lived.

**Risks**
- Easy misuse risk: callers may still use `Set()` directly and assume process-wide effect.
- Hidden calls risk: libraries invoked inside `Do()` may perform network operations not intentionally namespaced.
- Goroutine inheritance caveat: goroutines spawned inside `Do()` do not inherit the switched namespace.

**Study notes**
- The README’s “partial control” language is important: `Do()` improves safety but does not remove all concurrency hazards.
- The Go version warning is historically significant; verify actual toolchain constraints elsewhere in the repo before assuming current-runtime behavior alone is sufficient.


### FILE: `sources/virtualization-containers/moby/vendor/github.com/containernetworking/plugins/pkg/ns/ns_linux.go`

**Purpose**
- Implements Linux network namespace access/switching primitives and safety wrappers for Go (`NetNS`, `GetNS`, `GetCurrentNS`, `Do`, `TempNetNS`, `WithNetNSPath`).
- Encapsulates thread-locking and namespace restoration patterns to reduce scheduler-related namespace leakage.

**Important symbols / configuration**
- `NetNS` interface: `Do`, `Set`, `Path`, `Fd`, `Close`.
- `GetCurrentNS()` locks OS thread, then opens `/proc/<pid>/task/<tid>/ns/net` (thread-specific, not main-thread alias).
- `IsNSorErr()` validates namespace path via `statfs` magic values: `PROCFS_MAGIC`, `NSFS_MAGIC`; custom errors `NSPathNotExistErr`, `NSPathNotNSErr`.
- `Set()` uses `unix.Setns(fd, CLONE_NEWNET)`.
- `Do()` pattern:
  - capture host namespace,
  - run callback in a new goroutine with `LockOSThread`,
  - switch to target ns,
  - defer restore to original ns,
  - only `UnlockOSThread` if restore succeeded (else keep thread locked so runtime discards it).
- `TempNetNS()` uses `unix.Unshare(CLONE_NEWNET)` in a locked goroutine, then restores original namespace similarly.
- `WithNetNSPath()` convenience helper = `GetNS` + `Do`.

**Dependencies**
- Standard libs: `os`, `runtime`, `sync`, `syscall`, `fmt`.
- External: `golang.org/x/sys/unix` for `Setns`, `Unshare`, `Gettid`, namespace constants.
- Linux `/proc` and kernel namespace filesystem behavior.

**Integration role**
- Core vendored namespace utility used by CNI plugin code paths to run network setup in container/target netns while returning safely to host netns.
- Provides both low-level handles (`Fd`, `Path`, `Set`) and high-level execution wrapper (`Do`) expected by higher networking layers.

**Risks**
- `innerError`/`err` shared across goroutine boundaries without explicit synchronization beyond `WaitGroup`; current usage is serialized by `wg.Wait()`, but readability/concurrency safety is subtle.
- If namespace restoration fails, intentionally leaked locked thread is “safe but costly”; repeated failures could degrade runtime resources.
- `Do()` safety assumes callback does not call `runtime.UnlockOSThread()` and avoids uncontrolled async work.
- Vendored code may lag upstream fixes/security updates.

**Study notes**
- The key defensive design is “sacrifice thread, preserve namespace correctness.”
- Distinguish handle lifetime (`Close`) from kernel namespace lifetime semantics (especially for temp namespaces).
- `getCurrentThreadNetNSPath()` choice is critical: avoids `/proc/self/ns/net` main-thread ambiguity in multithreaded Go.

