# Research: sources/virtualization-containers/containerd/plugins/snapshots/windows/windows_test.go

Source group: `group-028621-3004ffaf92de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/snapshots/windows/block_cimfs.go`
- **Purpose:** Implements the Windows `blockcim` snapshotter plugin (`snapshots.Snapshotter`) using block-based CIM layers plus scratch VHDs.
- **Important symbols/configuration:** `BlockCIMSnapshotterConfig` (`enable_layer_integrity`, `append_vhd_footer`, `unformatted_scratch`), `minimumUnformattedScratchSizeInBytes` (40 GiB), `createSnapshot`, `mounts`, `prepareMergedCIM`, `createScratchLayer`.
- **Dependencies:** `hcsshim`, `cimfs`, `ociwclayer/cim` merge APIs, containerd snapshot storage/metastore, `kmutex` keyed lock, mount flag constants.
- **Integration role:** Registered as snapshot plugin ID `blockcim`; only loads when `cimfs.IsBlockCimSupported()`. Shares lifecycle/metadata logic via `windowsBaseSnapshotter`; interoperates with mount consumers through `BlockCIM`-specific mount options.
- **Risks/edge cases:** commit restricted to unpack-key snapshots; scratch-without-parent unsupported; merged CIM creation is expensive and guarded by per-parent lock; unformatted scratch enforces minimum size and prevents host-side process-isolated formatting path; `os.RemoveAll` failures on remove are logged but non-fatal.
- **Study notes:** Good file to trace end-to-end “prepare -> mount options -> merge optimization” behavior for multi-layer WCOW starts.

### `sources/virtualization-containers/containerd/plugins/snapshots/windows/cimfs.go`
- **Purpose:** Implements `cimfs` snapshotter plugin using CimFS for read-only image layers plus VHD scratch for writable layers.
- **Important symbols/configuration:** plugin ID `cimfs`; constants `baseVHDName`, `templateVHDName`, default scratch size 10 GiB; scratch option pattern (`WithNTFSFormat`, `WithSize`); `createDifferencingScratchVHDs`; `createScratchVHD`; `mounts`.
- **Dependencies:** `hcsshim`, `computestorage`, `go-winio/vhd`, `go-winio/security`, `cimfs`, containerd snapshot APIs.
- **Integration role:** Registered snapshotter for Windows default platform; checks `cimfs.IsCimFSSupported()`, initializes shared VHD templates and global `cim-layers` directory, then emits mount options containing both parent filesystem paths and CIM paths.
- **Risks/edge cases:** global cim layer directory requirement couples snapshots across images; VHD create/format/handle-close sequence must succeed cleanly; commit disallows scratch-to-readonly conversion except unpack flow; remove does best-effort cleanup and may leave `rm-*` artifacts when lower-layer cleanup fails.
- **Study notes:** Key implementation for understanding template/differencing VHD caching and CIM-path-based mount contract.

### `sources/virtualization-containers/containerd/plugins/snapshots/windows/cimfs_test.go`
- **Purpose:** Unit test for CIM mount option parsing.
- **Important symbols/configuration:** `TestGetOptionByPrefix`, `mount.LayerCimPathFlag`, `mount.ParentLayerCimPathsFlag`, `mount.GetCimPath`, `mount.GetParentCimPaths`.
- **Dependencies:** containerd `mount` package, JSON encoding.
- **Integration role:** Validates encoding/decoding contract used by snapshotter `mounts()` option assembly.
- **Risks/edge cases:** narrow coverage (happy-path parsing only); no malformed JSON/flag-missing/error-path assertions.
- **Study notes:** Useful for quickly confirming expected option wire format.

### `sources/virtualization-containers/containerd/plugins/snapshots/windows/common.go`
- **Purpose:** Shared base implementation for Windows-family snapshotters (windows/cimfs/blockcim): metastore setup, common CRUD helpers, removal preflight, scratch utilities.
- **Important symbols/configuration:** `windowsBaseSnapshotter`, `newBaseSnapshotter`, `preRemove`, `createUVMScratchLayer`, `copyScratchDisk`, `getRequestedScratchSize`.
- **Dependencies:** containerd storage/metastore, `hcsshim` layer deactivate path, `continuity/fs` disk usage.
- **Integration role:** Centralizes transaction patterns and filesystem layout (`root/snapshots/<id>`), reducing duplication across plugin variants.
- **Risks/edge cases:** `preRemove` rename/deactivate/restore logic is failure-sensitive; partial rollback can leave disk/database inconsistency warnings; deprecated GB label still accepted and may mask newer bytes label intent if misunderstood.
- **Study notes:** Start here to understand lifecycle invariants before reading per-snapshotter specializations.

### `sources/virtualization-containers/containerd/plugins/snapshots/windows/windows.go`
- **Purpose:** Legacy WCOW `windows` snapshotter plugin using standard Windows layer format (`windows-layer` mounts), not CimFS/BlockCIM.
- **Important symbols/configuration:** plugin ID `windows`; labels `uvmScratchLabel`, deprecated `rootfs.size-gb`, preferred `rootfs.sizebytes`; `createSnapshot`, `createScratchLayer`, `convertScratchToReadOnlyLayer`, `mounts`.
- **Dependencies:** `hcsshim`, `go-winio` privileges, `ociwclayer` import/export tar path, containerd snapshot APIs.
- **Integration role:** Baseline Windows snapshotter path; enforces NTFS root volume; handles both base-layer creation (`Files/`) and scratch layer construction from parent `blank.vhdx`.
- **Risks/edge cases:** conversion path duplicates data (sandbox.vhdx + on-disk files) by design/TODO; privilege-dependent operations may fail in constrained environments; unpack-key special behavior skips certain filesystem prep.
- **Study notes:** Compare with CimFS/BlockCIM to understand why newer snapshotters optimize read-only layer representation and merge behavior.

### `sources/virtualization-containers/containerd/plugins/snapshots/windows/windows_test.go`
- **Purpose:** Runs containerd snapshotter conformance suite for Windows snapshotter.
- **Important symbols/configuration:** `newSnapshotter`, `TestWindows`, `testsuite.SnapshotterSuite`, `testutil.RequiresRoot`.
- **Dependencies:** containerd snapshot test suite and root-required test utility.
- **Integration role:** High-level behavioral regression check for the `windows` plugin implementation.
- **Risks/edge cases:** root/admin requirement limits CI portability; only covers `windows` snapshotter in this file (not cimfs/blockcim).
- **Study notes:** Good entry for expected Snapshotter contract behaviors under containerd’s canonical suite.

