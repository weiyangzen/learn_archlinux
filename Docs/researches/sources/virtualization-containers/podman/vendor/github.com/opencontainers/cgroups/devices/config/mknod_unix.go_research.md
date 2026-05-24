# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/devices/config/mknod_unix.go

Source group: `group-035414-96b1a80256d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/devices/config/device.go`

**Purpose**
- Defines core device-rule data model for cgroup device control: device identity (`Type`, major/minor), permission set (`rwm`), allow/deny semantics, and optional filesystem metadata (`Path`, mode, uid/gid).
- Provides utility logic for permission set algebra and rule serialization to cgroup-style strings.

**Important symbols / configuration**
- `const Wildcard = -1`: sentinel for “any major/minor”.
- `type Device struct { Rule; Path; FileMode; Uid; Gid }`: extends `Rule` with host device-node attributes.
- `type Permissions string`: cgroupv1-compatible encoding (`"rwm"` combinations).
  - Internal bitset mapping: `deviceRead`, `deviceWrite`, `deviceMknod`.
  - Set ops: `Union`, `Difference`, `Intersection`, plus `IsEmpty`, `IsValid`.
- `type Type rune` with allowed values:
  - `WildcardDevice ('a')`, `BlockDevice ('b')`, `CharDevice ('c')`, `FifoDevice ('p')`.
  - Capability checks: `IsValid`, `CanMknod`, `CanCgroup`.
- `type Rule`: minimal cgroup rule payload (`Type`, `Major`, `Minor`, `Permissions`, `Allow`).
- `(*Rule).CgroupString()`: emits `<type> <major>:<minor> <perm>` with `*` for wildcard.
- `(*Rule).Mkdev()`: delegates to platform-specific `mkDev`.

**Dependencies**
- Stdlib: `fmt`, `os`, `strconv`.
- Relies on same-package platform split (`mkDev` implemented per OS/target file).

**Integration role**
- Central contract used by higher-level cgroup/device code to:
  - validate and manipulate permission sets,
  - serialize rules into kernel-facing cgroup format,
  - derive device numbers for mknod-related operations.

**Risks / edge cases**
- `Permissions` accepts arbitrary strings unless explicitly checked via `IsValid`; invalid chars are silently ignored in `toSet`, which can normalize unexpected input.
- `Type` validity is not enforced in constructors here; callers must validate before use.
- `Mkdev` behavior depends on wildcard checks and platform helper correctness.
- `Uid`/`Gid` naming uses non-idiomatic capitalization (intentional for compatibility/lint suppression).

**Study notes**
- Permission normalization (`fromSet(p.toSet())`) is key to understanding ordering/dedup (`"wr"` -> `"rw"`).
- `Allow` is not represented in `CgroupString`; likely applied by caller selecting allow/deny cgroup file.
- Check call sites to confirm where `IsValid`/`CanCgroup`/`CanMknod` are enforced.

---

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/devices/config/mknod_unix.go`

**Purpose**
- Unix-specific implementation of `mkDev` to convert major/minor into kernel device number.

**Important symbols / configuration**
- `func mkDev(d *Rule) (uint64, error)`:
  - rejects wildcard major/minor with explicit error,
  - uses `unix.Mkdev(uint32(d.Major), uint32(d.Minor))`.

**Dependencies**
- Stdlib: `errors`.
- External: `golang.org/x/sys/unix` for canonical `Mkdev` encoding.

**Integration role**
- Backend for `(*Rule).Mkdev()` in `device.go`; enables platform-aware device number generation while preserving shared API.

**Risks / edge cases**
- Cast to `uint32` means negative/non-wildcard values would wrap if not validated elsewhere.
- No range checks beyond wildcard rejection; oversized `int64` values may truncate.
- Unix-only file implies alternate implementations (or absence) on non-Unix targets; behavior portability depends on build tags/file set outside this excerpt.

**Study notes**
- Wildcard rejection enforces semantic distinction: wildcard rules are for cgroup matching, not concrete device-node creation.
- Review callers to ensure major/minor are validated non-negative and in expected kernel range before `Mkdev()`.

