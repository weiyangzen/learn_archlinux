# Research: sources/virtualization-containers/containerd/plugins/snapshots/devmapper/snapshotter_test.go

Source group: `group-028609-bde8c9056187`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/config.go`
- **Purpose**: Defines devmapper snapshotter runtime config, TOML loading, parsing, and validation.
- **Important symbols/config**:
  - `Config` fields: `RootPath`, `PoolName`, `BaseImageSize`, `BaseImageSizeBytes`, `AsyncRemove`, `DiscardBlocks`, `FileSystemType`, `FsOptions`.
  - `LoadConfig(path)` reads TOML, calls `parse()` then `Validate()`.
  - `parse()` converts `BaseImageSize` via `units.RAMInBytes` and defaults `FileSystemType` to `ext4`.
  - `Validate()` enforces required fields and fs type allowlist (`ext4`, `xfs`, `ext2`).
- **Dependencies**: `github.com/docker/go-units` (size parsing), `github.com/pelletier/go-toml/v2` (decode), stdlib `os/errors/fmt`.
- **Integration role**: Input gate for `NewSnapshotter`/`NewPoolDevice`; prevents invalid pool/filesystem setup before device operations.
- **Risks**:
  - Empty/invalid `BaseImageSize` hard-fails startup.
  - Fs type validation is strict; unsupported value blocks initialization.
- **Study notes**: `BaseImageSizeBytes` is derived-only (`toml:"-"`), so persisted configs must provide `BaseImageSize` string.

## `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/config_test.go`
- **Purpose**: Verifies config load/parse/validate behavior and key error paths.
- **Important coverage**:
  - `TestLoadConfig` checks TOML roundtrip and byte conversion (`128Mb` => `128*1024*1024`).
  - `TestLoadConfigInvalidPath` checks not-found and invalid-file behavior.
  - `TestParseInvalidData` asserts parse error for invalid size token.
  - `TestFieldValidation` expects 4 aggregated validation errors.
  - `TestExistingPoolFieldValidation` checks a valid config passes.
- **Dependencies**: `testify/assert`, TOML encoder.
- **Integration role**: Guards startup contract relied on by snapshotter/pool creation.
- **Risks**:
  - Tests assert error count/order from `errors.Join` unwrapped list; future validation changes may break brittle expectations.
- **Study notes**: Good reference for minimum required config fields.

## `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/device_info.go`
- **Purpose**: Defines device metadata model and lifecycle state enum for thin devices.
- **Important symbols**:
  - `maxDeviceID = 0xffffff` (24-bit dm thin ID space).
  - `DeviceState` enum (`Unknown` through `Faulty`) with `String()` mapping.
  - `DeviceInfo` fields: `DeviceID`, `Size`, `Name`, `ParentName`, `State`, `Error`.
- **Dependencies**: stdlib `fmt` only.
- **Integration role**: Shared state contract between metadata DB and pool state transitions.
- **Risks**:
  - Unknown enum values stringify as `unknown <n>`, so corrupted/unsupported state values can propagate in logs.
- **Study notes**: `Faulty` is a first-class recovery state used to preserve problematic device IDs.

## `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/metadata.go`
- **Purpose**: Persistent metadata layer (BoltDB) for device records, ID allocation/reuse, and state updates.
- **Important symbols/config**:
  - `PoolMetadata` wraps `*bolt.DB`.
  - Buckets: `devices` (name -> `DeviceInfo` JSON), `device_ids` (id -> state byte).
  - Errors: aliases to `errdefs.ErrNotFound`/`ErrAlreadyExists`.
  - Core methods: `AddDevice`, `UpdateDevice`, `MarkFaulty`, `RemoveDevice`, `WalkDevices`, `GetDeviceNames`.
  - ID allocator `getNextDeviceID`: reuses free IDs first, then `NextSequence`, enforcing `maxDeviceID`.
- **Dependencies**: `go.etcd.io/bbolt`, `containerd/errdefs`, stdlib JSON/strconv/errors.
- **Integration role**: Source of truth for device lifecycle across restarts/crash recovery, used heavily by `PoolDevice` and async cleanup.
- **Risks**:
  - ID keys stored as decimal strings; cursor iterates byte-sorted strings, but reuse only checks `deviceFree` entries, so correctness depends on explicit state writes.
  - `ctx` parameters are unused in DB methods (no cancellation control).
  - `UpdateDevice` forbids name/deviceID mutation, protecting consistency but can reject callbacks unexpectedly.
- **Study notes**: Faulty IDs are intentionally not reclaimed automatically (`deviceFaulty`) to avoid reusing suspect IDs.

## `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/metadata_test.go`
- **Purpose**: Unit tests for metadata persistence, ID allocation/reuse, state transitions, and traversal.
- **Important coverage**:
  - Add/get/remove/update flows.
  - Duplicate-name rejection (`ErrAlreadyExists`).
  - Rollback semantics on failed add.
  - Device ID reuse after remove.
  - `MarkFaulty` also marks ID state in `device_ids` bucket.
  - `WalkDevices` and `GetDeviceNames` behavior.
- **Dependencies**: `testify/assert`, `bbolt` (direct bucket inspection).
- **Integration role**: Validates core invariants required by pool operations and recovery.
- **Risks**:
  - Some assertions depend on walk order (Bolt key order), which is deterministic by key bytes but still couples tests to insertion/key naming.
- **Study notes**: `createStore`/`cleanupStore` are local helpers reused by other tests.

## `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/pool_device.go`
- **Purpose**: Operational layer for thin-pool/thin-device lifecycle using `dmsetup`, with metadata-backed state machine.
- **Important symbols/config**:
  - `PoolDevice{poolName, metadata, discardBlocks}`.
  - `NewPoolDevice` validates tooling (`dmsetup`, optional `blkdiscard`), opens metadata DB, checks pool existence, normalizes states.
  - Transition helper `transition(...)` atomically records trying/success/error states around dm operations.
  - Lifecycle ops: `CreateThinDevice`, `CreateSnapshotDevice`, `SuspendDevice`, `ResumeDevice`, `DeactivateDevice`, `RemoveDevice`, `RemovePool`.
  - Recovery helpers: `ensureDeviceStates`, `rollbackActivate`, `retry` on `unix.EBUSY`.
- **Dependencies**: internal `dmsetup`, `blkdiscard`, `bbolt`-backed metadata layer, `golang.org/x/sys/unix`, containerd log.
- **Integration role**: Bridge between persisted state and kernel device-mapper operations; called by snapshotter for prepare/commit/remove/cleanup.
- **Risks**:
  - Retry logic in suspend/resume keys off string matching (`"invalid argument"`, `"device busy"`), brittle to error text changes.
  - `ensureDeviceStates` marks many nonterminal states as `Faulty` after crash; conservative but may require manual remediation.
  - Deactivation path may skip discard if device in use; potential space reclamation delay.
- **Study notes**: Snapshot creation suspends/resumes parent to follow dm-thin consistency guidance.

## `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/pool_device_test.go`
- **Purpose**: Root-required integration tests against real loop devices + dmsetup pool/device operations.
- **Important coverage**:
  - End-to-end thin device create, mkfs ext4, mount/write, snapshot consistency (v1 vs v2 file content), deactivate/remove.
  - `rollbackActivate` scenario.
  - `ensureDeviceStates` fault-marking behavior on synthetic metadata.
  - Usage checks via `GetUsage`.
- **Dependencies**: containerd `mount`, `testutil.RequiresRoot`, `dmsetup`, external `mkfs.ext4`, loop device attach/detach.
- **Integration role**: Validates real kernel/userspace interactions beyond unit-level metadata checks.
- **Risks**:
  - Environment-sensitive (root, dmsetup, mkfs binaries, loop device availability).
  - Some operations assert success with side effects; failures can leave host resources if cleanup breaks.
- **Study notes**: Pool/device naming uses nanoseconds for collision avoidance in shared test hosts.

## `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/snapshotter.go`
- **Purpose**: containerd snapshotter implementation backed by devmapper thin devices.
- **Important symbols/config**:
  - `Snapshotter{store, pool, config, cleanupFn, closeOnce}`.
  - Public API: `Stat`, `Update`, `Usage`, `Mounts`, `Prepare`, `View`, `Commit`, `Remove`, `Walk`, `Cleanup`, `Close`, `ResetPool`.
  - Filesystem handling:
    - fs label key `containerd.io/snapshot/devmapper/fstype`.
    - Parent inherits fs label; unlabeled legacy parent defaults to `ext4`.
    - `mkfs` supports `ext4`, `ext2`, `xfs`; xfs mount adds `nouuid`.
  - `AsyncRemove` support: mark `Removed` first, physical delete in `Cleanup`.
- **Dependencies**: containerd snapshot/storage/mount packages, `dmsetup`, `PoolDevice`, stdlib `os/exec`.
- **Integration role**: Main plugin-facing orchestration layer coordinating snapshot metadata transactions and device lifecycle.
- **Risks**:
  - `mkfs` shell command dependency; missing binaries fail prepare.
  - Remove path in non-async mode returns `ErrFailedPrecondition` on device-delete failure to avoid GC deadlock.
  - Lost+found removal ignores errors (intentional best effort).
- **Study notes**: Commit performs suspend+resume before deactivation to avoid IO-hang race (explicitly documented with upstream issue reference).

## `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/snapshotter_test.go`
- **Purpose**: Snapshotter conformance + behavior tests, including usage accounting and filesystem-type paths.
- **Important coverage**:
  - Runs containerd `testsuite.SnapshotterSuite`.
  - `testUsage` validates nonzero base usage and child delta >= 1MB.
  - `mkfs` tests assert command-path error text for ext4/xfs variants.
  - `TestMultipleXfsMounts` covers xfs config and multiple mounts.
  - `createSnapshotter` helper provisions loopback-backed thin pool and cleanup ordering.
- **Dependencies**: containerd testsuite, continuity `fstest`, dmsetup, root privileges.
- **Integration role**: High-level contract validation that this snapshotter behaves like other containerd snapshotters.
- **Risks**:
  - Strong host dependency (root, loop devices, xfs/ext tools, dm kernel support).
  - Assertions based on error strings can be fragile across tool versions.
- **Study notes**: XFS test uses `300Mb` base image due to minimum volume constraints in newer `xfsprogs`.

