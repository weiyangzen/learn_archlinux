# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/btrfs/dummy_unsupported.go

Source group: `group-037547-04b28bc5a296`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/btrfs/btrfs.go`

**Purpose**
Implements Podman/storage’s Btrfs graphdriver backend (Linux + cgo only): layer create/snapshot/delete, quota management via qgroups, basic driver metadata/status, and integration with the generic diff/idmap wrappers.

**Important symbols/configuration**
- `init()` + `graphdriver.MustRegister("btrfs", Init)`: driver registration hook.
- `Init(home, options)`: validates `home` is on Btrfs (`FsMagicBtrfs`), creates `subvolumes/`, makes mount private, parses driver opts, optionally enables quota, returns wrapped driver via `NewNaiveDiffDriver`.
- `btrfsOptions{minSpace,size}` + `parseOptions(...)`:
  - supports `min_space`, `size`
  - rejects `mountopt` and unknown keys.
- `Driver` fields: `home`, `options`, `quotaEnabled`, `once` (lazy quota-status probe).
- Core subvolume ioctls via cgo/unix syscalls:
  - `subvolCreate`, `subvolSnapshot`, `subvolDelete`, `isSubvolume`
  - qgroup helpers: `qgroupStatus`, `subvolLookupQgroup`, `subvolLimitQgroup`
- Layer lifecycle:
  - `Create`/`CreateReadWrite`/`create`: creates subvolume or snapshot, applies quota, SELinux relabel.
  - `Remove`: removes quota record, tries subvolume delete (with quota-aware path), fallback `EnsureRemoveAll` if quota path unavailable, then quota rescan.
  - `Get`: validates options (only ignores `ro`), reapplies persisted quota from `quotas/<id>` file.
- Quota policy:
  - `parseStorageOpt` applies default `options.size` only for RW layers.
  - per-layer override via storage-opt `size`.
  - `setStorageSize` enforces `minSpace` lower bound.

**Dependencies**
- External/system: Btrfs kernel ioctls, libc dir APIs (`opendir/dirfd`), cgo headers (`btrfs/ioctl.h`, `ctree.h`).
- Go packages:
  - `go.podman.io/storage/drivers` (driver interfaces/wrappers)
  - `.../pkg/{mount,fileutils,directory,idtools,system}`
  - `github.com/docker/go-units`, SELinux label pkg, `x/sys/unix`, `logrus`.

**Integration role**
Acts as one storage-driver implementation under `go.podman.io/storage/drivers`; upper layers call generic graphdriver operations, this file translates them to Btrfs subvolume/qgroup primitives and exposes driver capabilities (`Status`, `ListLayers`, etc.).

**Risks**
- Low-level ABI coupling: direct ioctl structs/fields (`max_rfer` aliasing, version/header differences) can break across btrfs-progs/kernel variants.
- Recursive delete (`WalkDir` + nested `subvolDelete`) is correctness-sensitive on deep/nested subvolume trees.
- Quota behavior is partially best-effort:
  - qgroup delete failures are logged but non-fatal.
  - `once`-guarded status probe may hide runtime state changes after first check.
- `Get` silently ignores malformed quota file parse (only applies when parse succeeds and `>= minSpace`).

**Study notes**
- Trace call chain from higher-level storage engine to confirm when `Create` vs `CreateReadWrite` is used and how `readOnly` quota defaults affect real workloads.
- Validate expected kernel behavior for unprivileged deletion fallback comments (kernel >= 4.18 note) against current deployment targets.
- Compare with other drivers’ quota persistence semantics for consistency.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/btrfs/dummy_unsupported.go`

**Purpose**
Build-constraint stub for unsupported targets (`!linux || !cgo`), defining package presence without functional implementation.

**Important symbols/configuration**
- Build tag: `//go:build !linux || !cgo`
- Contains only `package btrfs`.

**Dependencies**
None at runtime; compile-time role only.

**Integration role**
Prevents Linux/cgo-specific Btrfs implementation from being built on unsupported platforms while keeping package resolution valid in vendor tree.

**Risks**
- If callers assume Btrfs availability without build-tag gating elsewhere, unsupported builds may fail later due to missing exported symbols.

**Study notes**
- Check surrounding package files for complementary stubs/error-returning `Init` on unsupported platforms (not shown in this work item).

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/btrfs/version.go`

**Purpose**
Exposes Btrfs userspace library/build version constants from C headers for driver status reporting.

**Important symbols/configuration**
- Build tag: `//go:build linux && cgo`.
- C include: `<btrfs/version.h>`.
- Compatibility fallbacks:
  - `BTRFS_LIB_VERSION` defaults to `-1` if absent.
  - `BTRFS_BUILD_VERSION` defaults to `"-"` if absent.
- Go wrappers:
  - `btrfsBuildVersion() string`
  - `btrfsLibVersion() int`

**Dependencies**
cgo + btrfs-progs headers at build time.

**Integration role**
Used by `Driver.Status()` to populate `"Build Version"` / `"Library Version"` diagnostics, useful for kernel/userspace compatibility troubleshooting.

**Risks**
- Header macro availability varies by btrfs-progs version; fallback values reduce crash risk but can obscure precise versioning.

**Study notes**
- Confirm that status output consumers treat `"-"`/`-1` as “unknown” rather than hard failure.

