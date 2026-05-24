# Research: sources/virtualization-containers/moby/daemon/graphdriver/btrfs/dummy_unsupported.go

Source group: `group-032421-463518b0dc90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/graphdriver/btrfs/btrfs.go`

- **Purpose**
  - Linux+cgo Btrfs graphdriver implementation for Moby: layer create/snapshot/delete, per-layer quota handling, and driver registration (`init -> graphdriver.Register("btrfs", Init)`).

- **Important symbols / configuration**
  - `Init(home, options, idMap)` validates Btrfs backing FS (`fstype.GetFSMagic`), ensures driver home dir ownership, parses `btrfs.min_space`, bind-mounts home (`mount.MakeMount`), optionally enables quota.
  - `Driver` fields: `home`, `idMap`, `options` (`minSpace`, runtime `size`), `quotaEnabled`, `once`.
  - Cgo + ioctl wrappers: `subvolCreate`, `subvolSnapshot`, `subvolDelete`, `subvolLimitQgroup`, `subvolLookupQgroup`, `qgroupStatus`, plus directory FD helpers.
  - Storage opts:
    - Daemon-level: `btrfs.min_space`
    - Per-create: `"size"` in `CreateOpts.StorageOpt`, parsed by `parseStorageOpt`, enforced in `setStorageSize`.
  - Build-time kernel gate in C preamble: requires Linux headers `>= 4.12`.

- **Dependencies**
  - Internal: `graphdriver`, `containerfs`, `fstype`.
  - Sys/OS: `golang.org/x/sys/unix`, cgo (`linux/btrfs*.h`), `moby/sys/mount`, `moby/sys/user`, `moby/sys/userns`.
  - Utilities: `go-units`, `selinux/label`, `pkg/errors`, `containerd/log`.

- **Integration role**
  - Implements graphdriver contract methods (`Create`, `CreateReadWrite`, `Remove`, `Get`, `Put`, `Exists`, `Status`, `Cleanup`).
  - Returns wrapped diff driver via `graphdriver.NewNaiveDiffDriver(driver, driver.idMap)`.
  - Persists quota metadata under `home/quotas/<id>` and subvolumes under `home/subvolumes/<id>`.

- **Risks / edge cases**
  - Heavy reliance on raw ioctls and kernel behavior; error strings are sometimes matched with `strings.Contains` (non-typed errors).
  - Recursive delete walks nested subvolumes; race/missing-path handling is partial (explicitly tolerated for disappearing children).
  - Quota state is cached with `sync.Once`; stale state risk if quota status changes externally after first check.
  - User namespace deletion behavior differs by kernel/mount options; fallback path depends on quota-disabled condition.

- **Study notes**
  - Trace lifecycle path: `Create` (new subvol or snapshot) -> optional qgroup limit -> `Get` reapplies saved quota -> `Remove` qgroup cleanup + subvol destruction.
  - Compare Btrfs qgroup management here against other drivers’ quota mechanisms to understand portability/behavior gaps.
  - Useful deep-dive points: `BTRFS_IOC_*` calls, expected kernel return codes, and remapped-root ownership handling.

## `sources/virtualization-containers/moby/daemon/graphdriver/btrfs/btrfs_test.go`

- **Purpose**
  - Linux-only integration-style tests for Btrfs driver behavior via shared `graphtest` harness.

- **Important symbols / configuration**
  - Setup/teardown pattern: `TestBtrfsSetup` and `TestBtrfsTeardown` reuse one driver instance.
  - Standard driver behavior coverage: `DriverTestCreateEmpty`, `DriverTestCreateBase`, `DriverTestCreateSnap`.
  - Custom test `TestBtrfsSubvolDelete` validates recursive nested subvolume deletion during `d.Remove("test")`.

- **Dependencies**
  - `graphtest` package for common graphdriver test routines.
  - Direct call into internal helper `subvolCreate` to create nested subvolume fixture.

- **Integration role**
  - Confirms Btrfs driver satisfies generic graphdriver expectations and a Btrfs-specific nested-subvolume cleanup path.

- **Risks / gaps**
  - Tests are environment-dependent (require functional Btrfs backend + kernel features).
  - Coverage is focused; quota behaviors, userns-specific failures, and ioctl error branches are not exercised here.

- **Study notes**
  - `TestBtrfsSubvolDelete` is the key regression guard for recursive delete logic in `subvolDelete`.
  - Investigate `graphtest.GetDriver/PutDriver` semantics to understand shared-state assumptions across test cases.

## `sources/virtualization-containers/moby/daemon/graphdriver/btrfs/dummy_unsupported.go`

- **Purpose**
  - Stub package file for unsupported build targets.

- **Important symbols / configuration**
  - Build tag: `//go:build !linux || !cgo`.
  - Contains only `package btrfs` to keep package resolution valid when real implementation is excluded.

- **Dependencies**
  - None beyond Go build constraints.

- **Integration role**
  - Prevents build breaks on non-Linux or no-cgo environments by excluding `btrfs.go` and leaving an empty package placeholder.

- **Risks / study notes**
  - No runtime behavior; purely compile-time gating.
  - Confirms Btrfs driver availability is intentionally platform/toolchain constrained.

