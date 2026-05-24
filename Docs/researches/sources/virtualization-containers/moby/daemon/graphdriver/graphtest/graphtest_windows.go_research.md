# Research: sources/virtualization-containers/moby/daemon/graphdriver/graphtest/graphtest_windows.go

Source group: `group-032424-a0b179dc32b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/graphdriver/graphtest/graphbench_unix.go`
- **Purpose**: Linux/FreeBSD benchmark helpers for storage-driver behavior (`Exists`, `Get`/`Put`, `Diff`, `ApplyDiff`, deep-layer read/diff).
- **Important symbols/config**:
  - `DriverBenchExists`, `DriverBenchGetEmpty`, `DriverBenchDiffBase`, `DriverBenchDiffN`, `DriverBenchDiffApplyN`, `DriverBenchDeepLayerDiff`, `DriverBenchDeepLayerRead`.
  - Uses `b.ResetTimer()/StartTimer()/StopTimer()` carefully to exclude setup/validation overhead.
  - `//go:build linux || freebsd`.
- **Dependencies**:
  - Internal harness: `GetDriver`/`PutDriver` and helpers from `testutil.go`.
  - `graphdriver.Driver` API methods: `Create`, `Exists`, `Get`, `Put`, `Diff`, `ApplyDiff`, `DiffSize`.
  - `stringid` for unique layer IDs; `gotest.tools/assert` for deep equality.
- **Integration role**: Provides reusable perf probes for different graphdriver implementations under a uniform workload shape (file count, depth, base/upper layering).
- **Risks**:
  - Global shared driver state (via `GetDriver`) can make parallel benchmark execution unsafe.
  - `DriverBenchDiffApplyN` intentionally suppresses strict `applyDiffSize == diffSize` enforcement (TODO left unresolved), so size regressions may slip through.
  - Resource cleanup in loops depends on `arch.Close()` correctness.
- **Study notes**:
  - Distinguishes “driver operation cost” from content verification cost with timer control.
  - Deep-layer cases are targeted at union filesystem lookup/path traversal overhead.

### `sources/virtualization-containers/moby/daemon/graphdriver/graphtest/graphtest_unix.go`
- **Purpose**: Core functional test harness for graphdrivers on Linux/FreeBSD, including creation/snapshot correctness, diff/apply semantics, changesets, deep-layer integrity, and quota behavior.
- **Important symbols/config**:
  - Global `var drv *Driver` with refcounting wrapper type `Driver`.
  - Lifecycle: `newDriver`, `GetDriver`, `PutDriver`, `cleanup`.
  - Test entry helpers: `DriverTestCreateEmpty`, `DriverTestCreateBase`, `DriverTestCreateSnap`, `DriverTestDeepLayerRead`, `DriverTestDiffApply`, `DriverTestChanges`, `DriverTestSetQuota`.
  - Quota path: `CreateReadWrite(... StorageOpt["size"]="50M")`, expects `EDQUOT` or `ENOSPC`.
- **Dependencies**:
  - `graphdriver.New` and `graphdriver.Driver` interface.
  - Helpers from `testutil.go`/`testutil_unix.go`.
  - `quota.ErrQuotaNotSupported`, `docker/go-units`, `golang.org/x/sys/unix`, `gotest.tools`.
- **Integration role**: Standardized conformance test layer shared by concrete storage drivers; centralizes setup and cross-driver behavior assertions.
- **Risks**:
  - Package-global mutable `drv` is not concurrency-safe across tests.
  - `cleanup` references global `drv` instead of its parameter when calling `Cleanup()`, increasing coupling/fragility.
  - Quota expectations may vary by backing filesystem and kernel behavior; test can be environment-sensitive.
- **Study notes**:
  - `DriverTestDiffApply` validates whiteout/removal semantics (file + directory delete) and byte-size parity between `DiffSize` and `ApplyDiff`.
  - `newDriver` explicitly forbids empty driver name to avoid auto-detection ambiguity.

### `sources/virtualization-containers/moby/daemon/graphdriver/graphtest/graphtest_windows.go`
- **Purpose**: Windows stub for package presence/build partitioning.
- **Important symbols/config**: Only `package graphtest`; no tests/helpers.
- **Dependencies**: None in-file.
- **Integration role**: Prevents missing-package issues on Windows builds while Unix-specific logic lives behind build tags.
- **Risks**: No Windows-specific coverage here; behavior must be validated elsewhere.
- **Study notes**: Indicates this directory’s substantive logic is Unix-focused.

### `sources/virtualization-containers/moby/daemon/graphdriver/graphtest/testutil.go`
- **Purpose**: Shared filesystem/layer mutation and verification utilities used by graphdriver tests/benchmarks.
- **Important symbols/config**:
  - Content generation: `randomContent(size, seed)`.
  - File/layer ops: `addFiles`, `addFile`, `addDirectory`, `removeAll`, `addManyFiles`, `addManyLayers`, `addLayerFiles`.
  - Verification: `checkFile`, `checkFileRemoved`, `checkManyFiles`, `checkManyLayers`, `checkChanges`.
  - Change synthesis: `changeManyFiles` with expected `archive.Change{Add/Modify/Delete}`.
  - `readDir` filters `lost+found`.
- **Dependencies**:
  - `graphdriver.Driver` mount lifecycle (`Get`/`Put`) around all FS operations.
  - `github.com/moby/go-archive` change model.
  - `stringid` for generated layer names.
- **Integration role**: Supplies deterministic, reusable fixtures and assertions so high-level tests focus on driver semantics rather than raw file plumbing.
- **Risks**:
  - `math/rand` deterministic content is good for repeatability, not randomness/security.
  - Any missing `Put` in callers/helpers would leak mounts; helpers generally handle this correctly.
  - `readDir` hard-codes `lost+found` filtering assumption (ext4-centric).
- **Study notes**:
  - `changeManyFiles` intentionally mutates per modulo-3 pattern, useful for asserting `Changes()` correctness across mixed operations.
  - Layer-chain metadata files (`top-id`, `layer-id`, `parent-id`) are a lightweight lineage integrity check.

### `sources/virtualization-containers/moby/daemon/graphdriver/graphtest/testutil_unix.go`
- **Purpose**: Unix-specific permission/ownership fixture creation and validation helpers.
- **Important symbols/config**:
  - `verifyFile` compares type bits, perm bits, sticky/setuid/setgid, and UID/GID from `syscall.Stat_t`.
  - `createBase` sets umask to `0`, creates RW layer, writes:
    - `"a subdir"` with sticky bit and chown `1:2`.
    - `"a file"` with mode `0222|setuid`.
  - `verifyBase` validates those artifacts and directory entry count.
  - `//go:build linux || freebsd`.
- **Dependencies**:
  - `contdriver.LocalDriver.Lchown` (containerd continuity) for ownership manipulation.
  - `unix.Umask`, `graphdriver.Driver`, `gotest.tools`.
- **Integration role**: Encodes POSIX metadata expectations for snapshot/base-layer correctness tests.
- **Risks**:
  - Ownership assertions may be sensitive to privilege/user namespace/rootless environments.
  - Filesystem or platform differences in mode/ownership handling can cause flaky cross-env behavior.
- **Study notes**:
  - Umask reset is critical; otherwise test-created modes become environment-dependent.
  - Complements `testutil.go` by validating metadata fidelity, not just content.

