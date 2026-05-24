# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/idmap/idmapped_utils_unsupported.go

Source group: `group-037575-959e50770e68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/idmap/idmapped_utils.go`

- **Purpose**
  - Linux-only implementation for creating idmapped mounts and helper user-namespace processes.
  - Exposes two core helpers: `CreateIDMappedMount(...)` and `CreateUsernsProcess(...)`.

- **Important symbols / configuration**
  - Build tag: `//go:build linux`.
  - `CreateIDMappedMount(source, target, pid)`:
    - Opens `/proc/<pid>/ns/user` to get a userns FD.
    - Uses `unix.OpenTree(..., OPEN_TREE_CLONE)` to clone source mount tree.
    - Calls `unix.MountSetattr(..., MOUNT_ATTR_IDMAP, Userns_fd=...)` with recursive + private propagation.
    - Ensures target dir exists (`0700`), then attaches with `unix.MoveMount(..., MOVE_MOUNT_F_EMPTY_PATH)`.
  - `CreateUsernsProcess(uidMaps, gidMaps)`:
    - Raw `clone(2)` via `syscall.Syscall6` with `CLONE_NEWUSER|SIGCHLD`.
    - Architecture-specific syscall argument ordering for `s390x`.
    - Child sets `PR_SET_PDEATHSIG=SIGKILL` and pauses forever.
    - Parent writes `/proc/<pid>/uid_map` and `/proc/<pid>/gid_map`.
    - Returns cleanup func that `SIGKILL`s and `wait4`s child.

- **Dependencies**
  - Standard: `os`, `syscall`, `runtime`, `fmt`, `io/fs`, `errors`.
  - External: `golang.org/x/sys/unix`, `go.podman.io/storage/pkg/idtools`, `github.com/sirupsen/logrus`.

- **Integration role**
  - Low-level kernel/plumbing utility for storage/container flows that need shifted UID/GID views without chowning files.
  - `CreateUsernsProcess` provides a disposable namespace context; `CreateIDMappedMount` binds mount identity mapping to that namespace.

- **Risks / edge cases**
  - Strong Linux kernel feature dependency (`open_tree`, `mount_setattr`, idmapped mounts); older kernels fail.
  - Requires sufficient privileges/capabilities; permission failures likely in restricted environments.
  - `gid_map` writing may fail on systems requiring `/proc/<pid>/setgroups` handling; not shown here.
  - Child blocks forever by design until cleanup; caller must always run returned cleanup to avoid leaked processes.
  - Uses raw clone syscall: portability/ABI sensitivity (already partially handled for `s390x`).

- **Study notes**
  - This file intentionally avoids higher-level namespace helpers and uses direct kernel primitives for precise control.
  - Error wrapping with `os.PathError` improves syscall-level observability for mount operations.


## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/idmap/idmapped_utils_unsupported.go`

- **Purpose**
  - Non-Linux stub implementation to keep API surface consistent across platforms.

- **Important symbols / configuration**
  - Build tag: `//go:build !linux`.
  - Both exported functions return `"IDMapped mounts are not supported"`:
    - `CreateIDMappedMount(...)`
    - `CreateUsernsProcess(...)` (returns `-1, nil, error`)

- **Dependencies**
  - Minimal: `fmt`, `go.podman.io/storage/pkg/idtools` (for signature compatibility).

- **Integration role**
  - Compile-time fallback preventing accidental platform-specific behavior on unsupported OSes.
  - Lets callers branch on returned errors instead of compile failures.

- **Risks / edge cases**
  - Runtime-only failure path if caller doesn’t pre-check platform support.
  - Generic error string (no platform detail) may reduce diagnosability.

- **Study notes**
  - Standard Go pattern: split implementation by build tags while preserving identical exported API signatures.

