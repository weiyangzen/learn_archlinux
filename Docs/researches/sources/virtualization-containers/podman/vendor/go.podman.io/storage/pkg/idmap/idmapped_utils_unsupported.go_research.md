# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idmap/idmapped_utils_unsupported.go

Source group: `group-035767-24d52e29506a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idmap/idmapped_utils.go`

**Purpose**
- Linux implementation for two core helpers:
  - `CreateIDMappedMount(...)`: creates an idmapped bind mount from `source` to `target` using another process’s user namespace.
  - `CreateUsernsProcess(...)`: creates a helper process in a new user namespace and writes UID/GID maps for it.

**Important symbols / configuration**
- Build tag: `//go:build linux` (this file is Linux-only).
- `CreateIDMappedMount` flow:
  - Opens `/proc/<pid>/ns/user` to get a userns FD.
  - Calls `unix.OpenTree(..., OPEN_TREE_CLONE)` on `source`.
  - Calls `unix.MountSetattr(..., MOUNT_ATTR_IDMAP, Userns_fd=...)` with `MS_PRIVATE`.
  - Ensures `target` exists (`os.Mkdir(..., 0700)`, tolerates existing dir).
  - Attaches cloned mount via `unix.MoveMount(..., MOVE_MOUNT_F_EMPTY_PATH)`.
- `CreateUsernsProcess` flow:
  - Raw `clone` syscall with `CLONE_NEWUSER|SIGCHLD` (special argument order on `s390x`).
  - Child sets `PR_SET_PDEATHSIG=SIGKILL` and blocks in `Pause()`.
  - Parent writes `/proc/<pid>/uid_map` and `/proc/<pid>/gid_map`.
  - Returns cleanup func that `SIGKILL`s and `wait4`s child.

**Dependencies**
- `golang.org/x/sys/unix`: `OpenTree`, `MountSetattr`, `MoveMount`, `Prctl`, `Kill`, `Wait4`, constants.
- `syscall`: low-level `Syscall6`, `Pause`, errno handling.
- `go.podman.io/storage/pkg/idtools`: `IDMap` structure.
- `logrus`: warning logs during cleanup failures.

**Integration role**
- Provides low-level namespace/mount primitives likely consumed by higher storage/container setup paths when ownership shifting via idmapped mounts is needed without recursive chown.
- The “userns process + mount_setattr(Userns_fd)” pairing is the key integration contract.

**Risks / edge cases**
- Kernel/privilege requirements for `open_tree`, `mount_setattr(MOUNT_ATTR_IDMAP)`, and `move_mount` can fail at runtime.
- UID/GID map writes may fail due to policy/permission constraints; function does cleanup on failure.
- If caller forgets returned cleanup func, helper process may linger.
- `gid_map` writing may require extra procfs setup on some systems (not handled in this snippet).
- Uses raw clone syscall; architecture branch (`s390x`) is correctness-sensitive.

**Study notes**
- Understand modern mount API (`open_tree` + `mount_setattr` + `move_mount`) and how idmapped mounts differ from userns remap/chown.
- Review procfs UID/GID mapping rules and lifecycle expectations for helper namespace processes.
- Track where cleanup func is invoked by callers to avoid process leaks.

---

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/idmap/idmapped_utils_unsupported.go`

**Purpose**
- Non-Linux fallback that explicitly disables idmapped mount/userns helper behavior.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- Both exported functions exist with same signatures as Linux version:
  - `CreateIDMappedMount(...)`
  - `CreateUsernsProcess(...)`
- Both return `"IDMapped mounts are not supported"` errors (and `-1, nil` for process result).

**Dependencies**
- `fmt` for error creation.
- `idtools.IDMap` only for API compatibility.

**Integration role**
- Preserves cross-platform compileability and a stable API surface while making unsupported behavior explicit at runtime.

**Risks / edge cases**
- Callers must handle these errors; otherwise non-Linux behavior may fail late.
- Error text is generic (no platform detail), so higher layers should wrap/annotate if they need better UX.

**Study notes**
- Confirm higher-level code gates idmapped features by OS/capability and degrades cleanly when this fallback is hit.

