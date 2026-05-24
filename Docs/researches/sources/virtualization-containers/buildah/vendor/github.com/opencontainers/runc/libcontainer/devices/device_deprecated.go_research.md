# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/libcontainer/devices/device_deprecated.go

Source group: `group-027796-448f56dd1d15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/libcontainer/devices/device_deprecated.go`

**Purpose**
- Provides backward-compatible aliases from `runc/libcontainer/devices` to `github.com/opencontainers/cgroups/devices/config`.
- Keeps older import paths compiling while steering callers to the newer config package.

**Important symbols / configuration**
- Constant aliases: `Wildcard`, `WildcardDevice`, `BlockDevice`, `CharDevice`, `FifoDevice`.
- Type aliases: `Device`, `Permissions`, `Type`, `Rule`.
- All are marked deprecated in comments.

**Dependencies**
- Single dependency: `github.com/opencontainers/cgroups/devices/config`.

**Integration role**
- Compatibility shim in vendored `runc` code.
- Lets existing code use `devices.Device`-style names while internally binding to cgroups config types.

**Risks**
- Deprecation drift: future upstream removal could break downstream code still relying on this layer.
- Namespace ambiguity: contributors may use deprecated aliases unintentionally instead of canonical package paths.

**Study notes**
- Treat this file as API surface glue, not logic.
- For new work, import/use `.../cgroups/devices/config` directly to reduce future churn.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/libcontainer/devices/device_unix.go`

**Purpose**
- Unix-only device discovery and normalization:
  - Build `Device` metadata from filesystem nodes (`DeviceFromPath`).
  - Recursively enumerate host device nodes (`GetDevices`, `HostDevices`).

**Important symbols / configuration**
- `ErrNotADevice`: sentinel for non-device files.
- Test seams: `unixLstat`, `osReadDir` vars allow dependency injection in tests.
- `DeviceFromPath(path, permissions)`:
  - Uses `unix.Lstat`, inspects `stat.Mode & unix.S_IFMT`.
  - Maps to `BlockDevice`, `CharDevice`, `FifoDevice`.
  - Populates `Rule{Type, Major, Minor, Permissions}`, `Path`, `FileMode`, `Uid`, `Gid`.
- `GetDevices(path)`:
  - Recursive traversal with skip list for directories: `pts`, `shm`, `fd`, `mqueue`, `.lxc`, `.lxd-mounts`, `.udev`.
  - Skips `console`.
  - Calls `DeviceFromPath(..., "rwm")`.
  - Ignores `ErrNotADevice`, `os.ErrNotExist`, and filters out FIFO devices.

**Dependencies**
- Standard: `errors`, `os`, `path/filepath`.
- Syscall layer: `golang.org/x/sys/unix`.
- Type/model dependency via same package aliases (`Device`, `Rule`, `Type`, etc., ultimately cgroups config types).

**Integration role**
- Supplies device inventory used for container runtime/cgroup device permission setup.
- Converts host `/dev` state into policy-relevant typed structures.

**Risks**
- Recursive traversal is fail-fast: unexpected permission/read errors abort full scan.
- Race windows in `/dev`: entries may disappear between `ReadDir` and `Lstat` (partially handled with `os.ErrNotExist`).
- Hardcoded skip list may miss environment-specific pseudo-filesystems or future directories.
- Always assigning `"rwm"` during discovery may overstate effective permissions versus real policy intent.

**Study notes**
- Key behavior is in filtering and error handling, not just stat parsing.
- Follow historical issue references in comments for why specific directories are excluded.
- If debugging device mismatches, inspect `Type` detection and skip conditions first.

