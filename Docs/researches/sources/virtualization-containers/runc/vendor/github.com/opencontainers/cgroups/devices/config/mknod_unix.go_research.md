# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/config/mknod_unix.go

Source group: `group-037114-c188de32f1ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/config/device.go`

**Purpose**
Defines the core data model and helper logic for device access rules used by cgroup device controls: device identity, permission-set behavior, device type semantics, and string formatting for cgroup rule lines.

**Important symbols / configuration**
- `const Wildcard = -1`: sentinel for wildcard major/minor.
- `type Device struct { Rule; Path; FileMode; Uid; Gid }`: full device spec (rule + node metadata).
- `type Permissions string`: cgroupv1-style permission string (`rwm`) with set-like ops:
  - `Union`, `Difference`, `Intersection`, `IsEmpty`, `IsValid`.
  - Internal bitset conversion via `toSet()` / `fromSet()`.
- `type Type rune` and constants:
  - `WildcardDevice ('a')`, `BlockDevice ('b')`, `CharDevice ('c')`, `FifoDevice ('p')`.
  - Validation/capability helpers: `IsValid`, `CanMknod`, `CanCgroup`.
- `type Rule struct`: minimal cgroup rule (`Type`, `Major`, `Minor`, `Permissions`, `Allow`).
  - `CgroupString()`: emits `<type> <major>:<minor> <perms>` with `*` for wildcard.
  - `Mkdev()`: delegates to platform `mkDev`.

**Dependencies**
- Stdlib: `fmt`, `os`, `strconv`.
- Depends on same-package platform impl via `mkDev(d)` (implemented in OS-specific files).

**Integration role**
- Central representation used by higher layers to:
  - express allowed/denied device rules,
  - serialize rules into kernel/cgroup text format,
  - compute permission set combinations safely-ish via canonicalized bitset.
- `Device` extends `Rule` for actual node creation/ownership metadata workflows.

**Risks / edge cases**
- `Permissions.toSet()` ignores unknown chars silently; only `IsValid()` detects invalid input.
- `fromSet()` canonicalizes ordering to `rwm`, so original string order/duplicates are lost.
- `Rule.CgroupString()` does not validate `Type`/`Permissions` before formatting.
- Wildcard sentinel is numeric `-1`; callers must consistently use it for major/minor.

**Study notes**
- This file models both policy (`Rule`) and node metadata (`Device`); keep them conceptually separate.
- Capability helpers (`CanMknod`, `CanCgroup`) encode Linux-specific constraints and are likely used as guardrails elsewhere.

---

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/devices/config/mknod_unix.go`

**Purpose**
Unix-specific implementation of device number encoding for rules (`mkDev`), used by `Rule.Mkdev()`.

**Important symbols / configuration**
- `func mkDev(d *Rule) (uint64, error)`:
  - Rejects wildcard major/minor (`Wildcard`) with explicit error.
  - Calls `unix.Mkdev(uint32(d.Major), uint32(d.Minor))`.

**Dependencies**
- Stdlib: `errors`.
- External: `golang.org/x/sys/unix` (`unix.Mkdev`).

**Integration role**
- Provides OS-specific backing for the generic `Rule.Mkdev()` method in `device.go`.
- Bridges rule model (`int64` major/minor) to kernel device number format (`uint64`).

**Risks / edge cases**
- No explicit range/sign checks before `int64 -> uint32` cast; negative/non-wildcard or oversized values can wrap.
- Wildcard check only covers exact `-1`; other invalid negatives pass cast path.

**Study notes**
- Validation responsibility appears split: this function enforces “no wildcard,” but not full numeric validity.
- If upstream callers rely on this alone, range safety is a potential bug surface.

