# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/netns/netns_linux.go

Source group: `group-035632-ea3981e29e82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/netns/netns_linux.go`

### Purpose
Linux-only helper layer for creating, validating, entering, persisting, and cleaning up network namespaces used by Podman/common code. It wraps low-level `setns/unshare/mount` flows behind a `NetNS` interface and safe thread-handling patterns.

### Important symbols and configuration
- `NetNS` interface: `Do`, `Set`, `Path`, `Fd`, `Close`.
- `netNS` struct: holds namespace file descriptor and closed state.
- Constants:
  - `threadNsPath = "/proc/thread-self/ns/net"` (current thread namespace handle).
  - FS magic checks: `nsfsMagic`, `procfsMagic`.
- Validation/types:
  - `IsNSorErr`, `NSPathNotExistErr`, `NSPathNotNSErr`.
- Namespace access/switch:
  - `GetNS`, `GetCurrentNS`, `WithNetNSPath`, `(*netNS).Set`, `(*netNS).Do`.
- Namespace lifecycle:
  - `GetNSRunDir` (`/run/netns` for root; `$XDG_RUNTIME_DIR/netns` for rootless).
  - `NewNS`, `NewNSAtPath`, `NewNSFrom`, `newNSPath`, `UnmountNS`.
  - Helpers: `makeNetnsDir`, `createNetnsFile`, `getRandomNetnsName`.
- Retry/timeout behavior:
  - Name collision retry loops up to `10000`.
  - Unmount cleanup retries remove every `10ms` up to `60s`.

### Dependencies
- Stdlib: `os`, `syscall`, `runtime`, `sync`, `time`, `filepath`, `crypto/rand`, etc.
- External:
  - `golang.org/x/sys/unix` for `Setns`, `Unshare`, `Mount`, `Unmount`, `Flock`.
  - `go.podman.io/storage/pkg/unshare` and `.../homedir` for rootless runtime dir logic.
  - `github.com/sirupsen/logrus` for debug logs during busy cleanup.

### Integration role
- Vendorized shared primitive used by higher Podman networking logic to:
  - enter target netns safely (`Do`),
  - create persistent bind-mounted netns handles (`NewNS`, `NewNSFrom`),
  - remove stale namespace mounts (`UnmountNS`),
  - support rootless and rootful runtime paths consistently.

### Risks and edge cases
- Thread/namespace correctness is fragile; misuse outside `Do` can run in wrong netns.
- `Do` uses goroutine + OS thread lock to reduce leak risk, but failures restoring namespace can strand thread intentionally.
- Mount propagation setup (`make-rshared`) is race-sensitive; locking via `flock` mitigates cross-process races.
- Requires kernel capabilities/permissions for `unshare`, `mount`, `setns`; rootless behavior depends on runtime environment.
- Cleanup loops can stall up to 60s if namespace remains busy.

### Study notes
- Key safety pattern: lock OS thread before `setns/unshare`, and treat namespace switching as thread-scoped.
- Persistent netns in Linux is implemented by bind-mounting `/proc/thread-self/ns/net` onto a filesystem path.
- `makeNetnsDir` mirrors iproute2-style locking/mountpoint upgrade to avoid duplicated/racy mount trees.
- Error modeling distinguishes “path missing” vs “path exists but not netns”, useful for callers deciding recovery paths.

