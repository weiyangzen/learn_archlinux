# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/cimfs/cim_writer_windows.go

Source group: `group-028688-e8d9e5d99f9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/cimfs/cim_writer_windows.go`
- **Purpose:** Implements Windows-only write-side CIM lifecycle: create CIMs (classic/block), add content/links/tombstones, commit/close, destroy, usage accounting, merge block CIMs, seal/get verification hash.
- **Important symbols/config:** `CimFsWriter` (stateful, not thread-safe), `blockCIMConfig` + `BlockCIMOpt` (`WithConsistentCIM`, `WithDataIntegrity`), `CreateBlockCIMWithOptions`, `MergeBlockCIMsWithOpts`, `sealBlockCIM`, `GetVerificationInfo`.
- **Key behavior:** Tracks one active stream (`activeStream`, `activeLeft`) and forces `closeStream()` before path-level ops; validates incomplete writes on close because underlying API does not.
- **Security/integrity detail:** `AddFile` substitutes empty SD with `nullSd` to avoid malformed CIM state; verified mode sets `sealOnClose` and calls `CimSealImage` on `Close`.
- **Dependencies:** Heavy use of `internal/winapi` CIM APIs (`CimCreateImage*`, `CimCreateFile`, `CimWriteStream`, merge/mount helpers), Windows UTF-16 conversion, `winio.FileBasicInfo`, custom errors from `common.go`.
- **Integration role:** Core writer used by container layer import/build paths; block-CIM and merged-CIM functionality is the bridge to remote/multi-layer mount workflows.
- **Risks/gotchas:** `Write([]byte{})` can panic (`&p[0]` on empty slice); `GetCimUsage` sums region/object files but not the `.cim` file itself (possible undercount); support gates rely on OS/version helpers and feature availability.
- **Study notes:** Track call sites that depend on strict source order for merge; verify whether zero-length writes are ever emitted by upper layers; confirm expected disk-usage definition in callers.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/cimfs/cimfs.go`
- **Purpose:** Central feature gating and type/flag definitions for CIMFS, block CIM, verified CIM, and merged CIM support.
- **Important symbols/config:** `IsCimFSSupported`, `IsBlockCim*Supported`, `IsVerifiedCim*Supported`, `IsMergedCim*Supported`; enums/constants for `BlockCIMType`, mount/create/merge flags.
- **Support model:** Uses `osversion.Build()`/revision thresholds plus runtime DLL probes (`cimfs.Supported()`, `cimwriter.Supported()`); write support is broader than mount support due to `cimwriter`.
- **Dependencies:** `internal/winapi/cimfs`, `internal/winapi/cimwriter`, `osversion`, `logrus`.
- **Integration role:** Single source of truth used by writer/mount code to decide capability and construct flags for Win32 CIM APIs.
- **Risks/gotchas:** Hardcoded preview-like build numbers with TODO comments can drift from actual platform rollout; write-vs-mount asymmetry can surprise callers if not checked carefully.
- **Study notes:** Review all callers for correct `*WriteSupported` vs `*MountSupported` usage and whether they degrade gracefully when only writer DLL support exists.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/cimfs/common.go`
- **Purpose:** Shared utilities and error types for CIM file metadata parsing and companion-file discovery.
- **Important symbols/config:** `cimHashSize=32`, `nullSd`, error wrappers (`OpError`, `PathError`, `LinkError`), header validation (`validateHeader`, `readFilesystemHeader`), path discovery (`getObjectIDFilePaths`, `getRegionFilePaths`).
- **Dependencies:** `pkg/cimfs/format` for on-disk header/magic/version/file-name conventions; `internal/log` for warnings.
- **Integration role:** Used by deletion/usage paths and writer error reporting; establishes consistent error strings and basic on-disk sanity checks.
- **Risks/gotchas:** Header validation checks major-version range only; discovery functions warn and skip missing files (partial results), which may hide corruption/incomplete layers until later.
- **Study notes:** Confirm whether partial companion-file tolerance is intentional for best-effort cleanup, and whether stronger validation is needed in read/mount paths.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/cimfs/doc.go`
- **Purpose:** High-level package documentation: CIM concepts, classic vs block CIM, verified CIM integrity model, forking vs merging semantics, and merge-order requirements.
- **Important content:** Explains tombstones (`CimTombstoneFile`) and merge links (`CimCreateMergeLink`) as merged-layer equivalents of whiteout/cross-layer link semantics.
- **Dependencies/integration role:** Pure docs, but anchors implementation intent for APIs in `cim_writer_windows.go` and `mount_cim.go`.
- **Risks/gotchas:** Documentation drift is visible (example `CreateBlockCIM` signature text doesn’t match current function signature); wording typos suggest it may lag code changes.
- **Study notes:** Treat as architectural intent, but verify exact API shapes and guarantees from current source before relying on doc examples.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/cimfs/mount_cim.go`
- **Purpose:** Windows mount/unmount helpers for classic CIM, merged block CIM, and verified variants.
- **Important symbols/config:** `MountError`, `VolumePathFormat`, `Mount`, `Unmount`, `MountMergedBlockCIMs`, `MountVerifiedBlockCIM`, `MountMergedVerifiedBlockCIMs`.
- **Key behavior:** Validates merged source count/type/order assumptions; builds `[]CimFsImagePath` with merged CIM at index 0; trims trailing `\` for block paths before UTF-16 conversion.
- **Dependencies:** `internal/winapi` mount APIs (`CimMountImage`, `CimDismountImage`, `CimMergeMountImage`, verified variants), `guid`, Windows UTF-16 helpers.
- **Integration role:** Runtime attach point for built layers into volumes consumed by container runtime plumbing.
- **Risks/gotchas:** `Unmount` indexes `volumePath[len-1]` without empty-string guard (panic risk); `MountVerifiedBlockCIM` checks hash length but not explicit OS support gate; correctness depends on exact source ordering parity with merge creation.
- **Study notes:** Audit callers for empty-path safety and ensure persisted metadata captures merge source order so mount reconstruction is deterministic.

