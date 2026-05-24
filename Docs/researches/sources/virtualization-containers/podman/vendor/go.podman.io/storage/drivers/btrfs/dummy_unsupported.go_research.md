# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/btrfs/dummy_unsupported.go

Source group: `group-035739-86ce05357722`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/btrfs/btrfs.go`

**Purpose**
- Implements Podman storage `graphdriver.Driver` for Btrfs on `linux && cgo`.
- Manages layer lifecycle via Btrfs subvolumes/snapshots and optional qgroup-based quotas.

**Important symbols/configuration**
- `init()` registers driver name `"btrfs"` via `graphdriver.MustRegister`.
- `Init(home, options)` enforces Btrfs FS (`GetFSMagic`), prepares `subvolumes/`, makes mount private, parses `min_space`/`size`.
- `Driver` fields: `home`, `options`, `quotaEnabled`, `once` (lazy quota-status probe).
- Option parsing:
  - Driver options: `min_space`, `size`; rejects `mountopt` and unknown keys.
  - Per-layer `StorageOpt`: only `size`.
- Subvolume ops through ioctl wrappers:
  - `subvolCreate`, `subvolSnapshot`, `subvolDelete`, `isSubvolume`.
- Quota/qgroup ops:
  - `enableQuota`, `qgroupStatus`, `subvolLookupQgroup`, `subvolLimitQgroup`, `subvolRescanQuota`.
- Layer APIs:
  - `Create`/`CreateReadWrite`/`create`, `Remove`, `Get`, `Put`, `Exists`, `ListLayers`.
- Metadata/status helpers:
  - `Status()` exposes Btrfs build/lib version.
  - `Metadata()` returns nil, `SyncMode()` is `SyncModeNone`.

**Dependencies**
- C headers/ioctls: `btrfs/ioctl.h`, `btrfs/ctree.h`, `dirent.h`, libc allocation/opendir APIs.
- Go/system libs: `golang.org/x/sys/unix`, `unsafe`, filesystem/path utilities.
- Podman/storage internals: `drivers`, `mount`, `system`, `fileutils`, `directory`, `idtools`, `tempdir`.
- External libs: `docker/go-units`, SELinux relabeling, `logrus`.

**Integration role**
- Acts as concrete backend under `go.podman.io/storage/drivers`.
- Wrapped by `graphdriver.NewNaiveDiffDriver(...)`, so diff/idmap behavior is provided by shared “naive diff” layer while this file handles Btrfs-native storage primitives.

**Risks**
- Heavy `unsafe` + raw ioctl ABI coupling; kernel/userspace header mismatches can break behavior.
- Recursive deletion (`WalkDir` + nested subvol delete) can race with concurrent filesystem changes.
- Qgroup deletion path uses `BTRFS_IOC_QGROUP_CREATE` with partially populated struct; correctness depends on kernel ABI defaults.
- Quota state is lazily cached (`sync.Once`), so runtime external quota toggles may not be reflected after first probe.
- `Get()` reapplies quota from on-disk quota file; malformed file is mostly ignored (best-effort parse), which may hide drift.
- Non-Btrfs options are strictly rejected, potentially surfacing config incompatibilities early.

**Study notes**
- Trace call chain: `Init` → `create/remove/get` to understand where quotas are enforced.
- Verify Btrfs qgroup ioctl semantics against target kernel/progs version when debugging quota issues.
- Pay attention to SELinux relabel call in `create`; mount label propagation is part of container runtime integration.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/btrfs/dummy_unsupported.go`

**Purpose**
- Build-tagged stub for unsupported environments (`!linux || !cgo`).

**Important symbols/configuration**
- Only declares `package btrfs`; no registration, no implementation.

**Dependencies**
- None beyond Go package declaration and build tags.

**Integration role**
- Prevents Linux+cgo-specific code from compiling on unsupported targets.
- Effectively means Btrfs driver is unavailable on those builds.

**Risks**
- Availability is compile-time gated; downstream users may only discover lack of Btrfs at runtime selection/config time.

**Study notes**
- Confirm target build enables both Linux and CGO before expecting this driver to exist.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/btrfs/version.go`

**Purpose**
- Exposes Btrfs library/build version values from C headers for driver status reporting.

**Important symbols/configuration**
- Includes `<btrfs/version.h>`.
- Defines compatibility fallbacks when macros are missing:
  - `BTRFS_LIB_VERSION` → `-1`
  - `BTRFS_BUILD_VERSION` → `"-"`
- Functions:
  - `btrfsBuildVersion() string`
  - `btrfsLibVersion() int`

**Dependencies**
- `linux && cgo` build constraint.
- Relies on `btrfs-progs` headers at build time.

**Integration role**
- Used by `Driver.Status()` in `btrfs.go` to report version metadata for diagnostics/compatibility checks.

**Risks**
- Header-provided values may differ from runtime kernel behavior; status info is useful but not authoritative for feature support.

**Study notes**
- Missing macro fallbacks explain why `Status()` conditionally omits version fields.

