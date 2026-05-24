# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/cgroups/devices/config/mknod_unix.go

Source group: `group-033857-d0d075a8d0f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/cgroups/devices/config/device.go`

**Purpose**
Defines core data model and utility logic for OCI cgroup device rules: device identity (`Type`, major/minor), permission set handling (`Permissions`), serialization-friendly structs (`Rule`, `Device`), and cgroup-format rendering.

**Important symbols / configuration**
- `const Wildcard = -1`: sentinel for wildcard major/minor (`*` in cgroup syntax).
- `type Device struct { Rule; Path; FileMode; Uid; Gid }`:
  - Embeds `Rule` plus filesystem metadata for actual device nodes.
  - JSON tags indicate this is exchanged/configured via structured runtime config.
- `type Permissions string`:
  - Backward-compatible cgroupv1-style permission encoding (`"rwm"` combinations).
  - Set algebra helpers:
    - `Union`, `Difference`, `Intersection`
    - `IsEmpty`, `IsValid`
  - Internal bitset mapping via `toSet()` / `fromSet()`.
- `type Type rune` with constants:
  - `WildcardDevice ('a')`, `BlockDevice ('b')`, `CharDevice ('c')`, `FifoDevice ('p')`
  - Validation/capability gates:
    - `IsValid()`
    - `CanMknod()` (excludes wildcard)
    - `CanCgroup()` (excludes FIFO)
- `type Rule`:
  - `Type`, `Major`, `Minor`, `Permissions`, `Allow`.
  - `CgroupString()` emits canonical line: `"<type> <major>:<minor> <perms>"` with `*` wildcard substitution.
  - `Mkdev()` delegates OS-specific device number composition to `mkDev`.

**Dependencies**
- Standard library: `fmt`, `os`, `strconv`.
- Local package linkage to platform-specific `mkDev` implementation.

**Integration role**
This is the package’s central contract layer:
- Used by callers building device allow/deny cgroup rules.
- Bridges JSON config representation and cgroup textual format.
- Provides deterministic permission/type validation before lower-level enforcement or node creation.

**Risks / edge cases**
- `Permissions.toSet()` silently ignores unknown chars; safety depends on callers using `IsValid()`.
- `Type` accepts only specific runes; invalid values compile but should be checked by caller.
- `Wildcard` major/minor are valid for cgroup matching but invalid for `Mkdev()` path.
- `CharDevice` comment notes `'u'` alias, but only `'c'` constant is defined here.

**Study notes**
- Distinguish two domains:
  - cgroup rule matching (`Wildcard`, `CgroupString`, `CanCgroup`)
  - actual node-number creation (`Mkdev`, `CanMknod`)
- `Permissions` preserves canonical order `r`,`w`,`m` via `fromSet()`, useful for stable output/comparison.


### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/cgroups/devices/config/mknod_unix.go`

**Purpose**
Implements Unix-specific device number creation for a `Rule` by combining major/minor into kernel `dev_t`-style value.

**Important symbols / configuration**
- `func mkDev(d *Rule) (uint64, error)`:
  - Rejects wildcard major/minor with explicit error.
  - Calls `unix.Mkdev(uint32(d.Major), uint32(d.Minor))` on success.

**Dependencies**
- `golang.org/x/sys/unix` for platform syscall-compatible `Mkdev`.
- `errors` for explicit failure reporting.

**Integration role**
Backend for `Rule.Mkdev()` from `device.go`; isolates OS-specific logic while keeping public API in shared config model.

**Risks / edge cases**
- No range checks before `int64 -> uint32` cast; out-of-range positive/negative values could wrap if validation is not done earlier.
- Wildcard guard is present and prevents nonsensical device-number generation for pattern rules.

**Study notes**
- This file enforces an important invariant: wildcard rules are matching constructs, not concrete device IDs.
- Look for upstream validation points if auditing correctness of major/minor bounds.

