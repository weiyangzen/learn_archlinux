# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idmap/idmapped_utils_unsupported.go

Source group: `group-028038-fd4ab91021a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idmap/idmapped_utils.go` (linux)

- **Purpose**
  - Linux-only implementation for ID-mapped mount setup:
    - `CreateUsernsProcess(...)` creates a helper process in a new user namespace and applies uid/gid maps.
    - `CreateIDMappedMount(...)` clones a mount tree from `source`, marks it `MOUNT_ATTR_IDMAP` using that namespace, then attaches it at `target`.

- **Important symbols / configuration**
  - Build tag: `//go:build linux`.
  - `CreateIDMappedMount(source, target, pid int) error`
    - Opens `/proc/<pid>/ns/user` for `Userns_fd`.
    - Uses `unix.OpenTree(..., OPEN_TREE_CLONE)`.
    - Uses `unix.MountSetattr(..., MOUNT_ATTR_IDMAP, AT_RECURSIVE, MS_PRIVATE)`.
    - Ensures target dir exists (`0700`), then `unix.MoveMount(..., MOVE_MOUNT_F_EMPTY_PATH)`.
  - `CreateUsernsProcess(uidMaps, gidMaps []idtools.IDMap) (int, func(), error)`
    - Raw `clone(CLONE_NEWUSER|SIGCHLD)` via `syscall.Syscall6`.
    - Has `s390x`-specific syscall argument ordering branch.
    - Child sets `PR_SET_PDEATHSIG=SIGKILL` and blocks in `Pause()`.
    - Parent writes `/proc/<pid>/{uid_map,gid_map}`.
    - Returns cleanup closure that `SIGKILL`s + `Wait4`s child.

- **Dependencies**
  - `golang.org/x/sys/unix` for modern mount/userns syscalls.
  - `go.podman.io/storage/pkg/idtools` for map entry type.
  - `syscall` for raw clone/pause; `runtime` for arch check.
  - `logrus` for cleanup warning logging.

- **Integration role**
  - Acts as low-level kernel-facing primitive likely consumed by higher-level storage/container mount code.
  - Encapsulates difficult sequence: namespace process lifecycle + idmapped bind mount wiring.

- **Risks / edge cases**
  - Kernel/privilege feature gating: `open_tree`, `mount_setattr`, and ID-mapped mounts require sufficiently new kernel/capabilities.
  - Userns map writes may fail depending on namespace policy (e.g., gid mapping constraints); no explicit `/proc/<pid>/setgroups` handling here.
  - Child process is intentionally idle and must be cleaned; caller must invoke returned cleanup to avoid orphaned process.
  - Uses raw clone syscall paths; arch-specific ABI handling is brittle if extended to more architectures.

- **Study notes**
  - This file combines namespace creation and mount remapping but keeps them as two callable functions.
  - Error wrapping is strong for mount operations (`os.PathError`), useful for diagnosing exact syscall failure site.
  - The helper child exists only to hold the user namespace alive while mount operations are performed.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/idmap/idmapped_utils_unsupported.go` (!linux)

- **Purpose**
  - Non-Linux stub implementation to keep API surface consistent across platforms while clearly reporting unsupported behavior.

- **Important symbols / configuration**
  - Build tag: `//go:build !linux`.
  - `CreateIDMappedMount(...)` and `CreateUsernsProcess(...)` both return `"IDMapped mounts are not supported"` error (and `-1,nil,error` for process creator).

- **Dependencies**
  - Minimal: `fmt` and `idtools` (for signature compatibility).

- **Integration role**
  - Compile-time platform switch partner to Linux file; prevents accidental usage on unsupported OSes with explicit runtime errors.

- **Risks / edge cases**
  - Callers must handle these errors gracefully in cross-platform flows; no fallback behavior provided here.

- **Study notes**
  - Straightforward portability shim; behavior parity is by function signatures, not feature emulation.

