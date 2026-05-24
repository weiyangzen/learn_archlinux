# Research: sources/virtualization-containers/moby/daemon/graphdriver/fuse-overlayfs/fuseoverlayfs_unsupported.go

Source group: `group-032423-3f21bcdf75f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/graphdriver/fuse-overlayfs/fuseoverlayfs.go`

**Purpose**
Implements Docker/Moby graphdriver backend `fuse-overlayfs` (Linux only), managing layer directories, mount/unmount lifecycle, and diff/apply behavior for container image/container filesystem layers when using the userspace `fuse-overlayfs` binary.

**Important symbols / configuration**
- `const driverName = "fuse-overlayfs"` and `init() -> graphdriver.Register(...)`: driver registration hook.
- `Init(home, options, idMap)`:
  - Hard requirements: `fuse-overlayfs` binary in `PATH` and kernel `>= 4.18`.
  - Creates driver home and link dir permissions/ownership via `idMap`.
- Layout constants:
  - `diff`, `work`, `merged`, `lower`, `l` (link dir), `maxDepth=128`, `idLength=26`.
  - Short link IDs mitigate mount-option page-size limits.
- `Driver` fields:
  - `ctr *mountref.Counter` for refcounted mount lifecycle.
  - `naiveDiff graphdriver.DiffDriver` fallback/general diff implementation.
  - `locker *locker.Locker` per-layer concurrency lock.
- Core methods:
  - `create/Create/CreateReadWrite`: builds layer dirs, `link` symlink indirection, lower chain.
  - `Get/Put`: mount/unmount `merged` with refcount and cleanup.
  - `ApplyDiff`: optimized untar into layer `diff` when parent chain matches expected direct parent.
  - `getLower/getLowerDirs`: lowerdir chain encode/decode.
  - `fusermountU`: tries `fusermount3`/`fusermount` before kernel unmount fallback.

**Dependencies**
- External process deps: `fuse-overlayfs`, `fusermount3`/`fusermount`.
- Internal Moby deps: `graphdriver`, `graphtest`-compatible interface contracts, `overlayutils`, `mountref`, `containerfs`, `directory`, `fstype`.
- System libs: `unix` syscalls, SELinux mount label formatting.
- Archive handling: `go-archive`, `chrootarchive` for diff application.

**Integration role**
Acts as one storage-driver implementation behind Docker layer management. It interoperates with graphdriver framework APIs (`Create`, `Get`, `Put`, `Diff`, `ApplyDiff`, etc.) and can fall back to `naiveDiff` for parent mismatch cases.

**Risks / edge cases**
- Runtime dependency failures (`fuse-overlayfs` or `fusermount*` missing) disable functionality.
- Lower chain depth capped at 128; deep image stacks can fail with `max depth exceeded`.
- Parent-chain validation (`isParent`) determines fast-path `ApplyDiff`; mismatches trigger slower fallback.
- Unmount cleanup is best-effort; namespace/kernel behavior differences may leave stale mountpoints.
- Uses on-disk `lower`/`link` files and symlinks; corruption/manual tampering can break layer resolution.
- Comments indicate kernel-version-sensitive behavior for `rmdir`-triggered cross-namespace unmount effects.

**Study notes**
- Good file to study graphdriver mount refcounting and external mount-program orchestration.
- Compare against kernel overlay2 driver to understand why FUSE path needs extra unmount handling and symlink-based lower indirection.
- `committed` sentinel controls read-only lower handling in mount option construction.

---

## `sources/virtualization-containers/moby/daemon/graphdriver/fuse-overlayfs/fuseoverlayfs_test.go`

**Purpose**
Linux test/benchmark harness wiring this driver into shared `graphtest` suites.

**Important symbols / configuration**
- `init()` overrides:
  - `untar = archive.UntarUncompressed` (no chroot untar in tests).
  - `graphdriver.ApplyUncompressedLayer = archive.ApplyUncompressedLayer`.
- Ordered setup/teardown:
  - `TestFUSEOverlayFSSetup` and `TestFUSEOverlayFSTeardown` reuse one driver instance across tests.
- Functional tests:
  - Create empty/base/snapshot layers and deep-layer read (`128` layers).
- Benchmarks:
  - Existence, get-empty, diff variants, diff/apply, deep-layer diff/read.

**Dependencies**
- `graphtest` shared test framework.
- `graphdriver` test-time global hook (`ApplyUncompressedLayer`).
- `go-archive` for tar application behavior during tests.

**Integration role**
Validates this backend conforms to graphdriver contract and gives basic performance signals relative to common operations.

**Risks / caveats**
- Global function overrides in `init()` can affect test isolation if package-level tests expand.
- Setup/teardown ordering assumption is explicitly documented; inserting tests outside intended sequence could cause flakiness/state leakage.
- Benchmarks depend on environment and availability of fuse-overlayfs tooling.

**Study notes**
- Start here to identify expected driver behaviors quickly via `graphtest` APIs.
- The deep-layer test (`128`) aligns with production max-depth constant in implementation.

---

## `sources/virtualization-containers/moby/daemon/graphdriver/fuse-overlayfs/fuseoverlayfs_unsupported.go`

**Purpose**
Build-tag stub for non-Linux targets (`//go:build !linux`) so package resolves without Linux implementation.

**Important symbols / configuration**
- Contains only package declaration; actual driver is Linux-gated elsewhere.

**Dependencies**
- None beyond Go build tags.

**Integration role**
Prevents Linux-specific code from compiling on unsupported platforms and keeps package structure consistent across OS targets.

**Risks / study notes**
- No runtime fallback logic here; non-Linux support is intentionally absent.
- Platform behavior is determined entirely by build constraints, not dynamic checks.

