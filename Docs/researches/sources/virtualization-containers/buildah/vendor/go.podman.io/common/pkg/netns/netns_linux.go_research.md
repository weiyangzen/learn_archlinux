# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/netns/netns_linux.go

Source group: `group-027923-6c49bf4a66e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/netns/netns_linux.go`

### Purpose
Linux network-namespace utility layer for Podman/Buildah vendored code. It provides:
- namespace handle abstraction (`NetNS`)
- safe thread-bound namespace switching (`Do`, `Set`, `WithNetNSPath`)
- persistent namespace creation via bind mounts (`NewNS`, `NewNSAtPath`, `NewNSFrom`)
- namespace mountpoint setup/teardown (`makeNetnsDir`, `UnmountNS`)

### Important symbols and configuration
- `NetNS` interface: `Do`, `Set`, `Path`, `Fd`, `Close`.
- `netNS` struct: wraps `*os.File` FD + closed-state guard.
- `threadNsPath = "/proc/thread-self/ns/net"`: thread-specific netns handle source.
- `GetNSRunDir()`:
  - rootless: `$XDG_RUNTIME_DIR/netns` via `homedir.GetRuntimeDir()`
  - rootful: `/run/netns`
- Validation/errors:
  - `IsNSorErr()` checks fs magic (`PROC_SUPER_MAGIC` / `NSFS_MAGIC`)
  - typed errors: `NSPathNotExistErr`, `NSPathNotNSErr`
- Name allocation: random `netns-...` names, retries up to `10000`, else `errNoFreeName`.
- Teardown behavior: `UnmountNS()` skips `/proc/*`, detach-unmounts and retries file removal up to 60s (10ms backoff).

### Dependencies
- Kernel/syscalls: `golang.org/x/sys/unix`, `syscall` (`Setns`, `Unshare`, `Mount`, `Unmount`, `Statfs`, `Flock`).
- Go runtime/threading: `runtime.LockOSThread` / `UnlockOSThread`, goroutines, `sync.WaitGroup`.
- Podman/storage helpers: `go.podman.io/storage/pkg/unshare`, `.../homedir`.
- Logging: `github.com/sirupsen/logrus` (busy-unmount debug logging).

### Integration role
This is a foundational low-level primitive for container networking setup. Higher layers can:
- open/validate existing netns paths
- run network operations inside target netns safely
- create persistent named netns mounts consumable across processes/namespaces
- cleanly unmount/remove netns paths during teardown

### Risks and edge cases
- Strong OS-thread assumptions: incorrect `LockOSThread` usage by callers (or `UnlockOSThread` inside callback chains) can break namespace safety.
- Privilege/environment sensitivity: `unshare`/`mount`/`setns` require compatible kernel features and permissions.
- Mountpoint races are explicitly mitigated with directory `flock`, but multi-process contention is still operationally sensitive.
- `UnmountNS` may time out after 60s if namespace mount stays busy.
- Uses `WaitGroup.Go(...)`; build compatibility depends on Go version supporting this API.

### Study notes
- Read call flow in order: `NewNS`/`newNSPath` -> `GetNS` -> `Do` -> `UnmountNS`.
- Key design pattern: perform namespace switching work in dedicated goroutine + locked OS thread to avoid contaminating caller thread state.
- Persistence mechanism to remember: `Unshare(CLONE_NEWNET)` then bind-mount `/proc/thread-self/ns/net` onto a file under netns run dir.

