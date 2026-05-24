# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/devices/config/mknod_unix.go

Source group: `group-027784-fa8dc9c13e45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/devices/config/device.go`

### Purpose
Defines the core data model and rule logic for cgroup device access control: device metadata (`Device`), cgroup rule representation (`Rule`), permission set operations (`Permissions`), and device type semantics (`Type`).

### Important symbols / configuration
- `const Wildcard = -1`: sentinel for “any” major/minor.
- `type Device struct { Rule; Path; FileMode; Uid; Gid }`: full device object, embedding rule + filesystem ownership/mode metadata.
- `type Permissions string`: cgroupv1-style `"rwm"` encoding kept as string for compatibility.
- Permission bit helpers:
  - `toSet()`, `fromSet()`
  - set ops: `Union`, `Difference`, `Intersection`
  - validators: `IsEmpty`, `IsValid`
- `type Type rune` with constants:
  - `WildcardDevice ('a')`, `BlockDevice ('b')`, `CharDevice ('c')`, `FifoDevice ('p')`
  - behavior checks: `IsValid`, `CanMknod`, `CanCgroup`
- `type Rule`:
  - fields: `Type`, `Major`, `Minor`, `Permissions`, `Allow`
  - `CgroupString()`: emits canonical cgroup rule format (`"<type> <major>:<minor> <perms>"`), using `"*"` for wildcard values.
  - `Mkdev()`: delegates to platform helper `mkDev`.

### Dependencies
- Standard library: `fmt`, `os`, `strconv`.
- Internal dependency on same package function `mkDev` (implemented per-platform).

### Integration role
- Central normalization layer between higher-level container runtime config and low-level cgroup/device node operations.
- Provides serializable structs (`json` tags) likely consumed by config I/O and OCI/runtime adapters.
- Ensures callers can perform permission algebra without parsing raw strings repeatedly.

### Risks / edge cases
- `Permissions` ignores unknown chars in `toSet`; invalid strings are detectable only if `IsValid()` is called.
- `Mkdev()` path depends on `Rule` values fitting into uint32 in downstream conversion (see Unix helper); oversized/negative non-wildcard values are not guarded here.
- `CgroupString()` does not itself validate `Type` or permissions before formatting.

### Study notes
- String-based permissions are intentionally legacy-compatible; set helpers provide safer manipulation.
- `Type` methods encode policy distinctions:
  - `CanCgroup`: only `a/b/c`
  - `CanMknod`: `b/c/p`
- Treat `Wildcard` specially whenever building kernel-facing values.

---

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/devices/config/mknod_unix.go`

### Purpose
Unix-specific implementation of rule-to-device-number conversion (`mkDev`) for creating a kernel device ID from major/minor numbers.

### Important symbols / configuration
- `mkDev(d *Rule) (uint64, error)`:
  - rejects wildcard major/minor (`-1`) with explicit error.
  - returns `unix.Mkdev(uint32(d.Major), uint32(d.Minor))`.

### Dependencies
- `errors` from stdlib.
- `golang.org/x/sys/unix` for `Mkdev`.

### Integration role
- Backend for `Rule.Mkdev()` in `device.go`.
- Enforces precondition that wildcard rules are valid for cgroups matching but invalid for concrete device-number construction.

### Risks / edge cases
- No explicit range/sign checks beyond wildcard; casting `int64` to `uint32` can wrap for negative or very large values.
- Error message is specific to wildcard case only; other invalid numeric inputs are not rejected here.

### Study notes
- This file isolates OS-specific mechanics cleanly behind package-level `mkDev`.
- Validation responsibilities are split: wildcard check here; broader numeric validation likely expected upstream.

