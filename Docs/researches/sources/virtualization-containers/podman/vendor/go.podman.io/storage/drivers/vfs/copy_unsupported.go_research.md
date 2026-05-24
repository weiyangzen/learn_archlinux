# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/vfs/copy_unsupported.go

Source group: `group-035745-bccd033f1b56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/vfs/copy_linux.go`
- **Purpose**: Linux-specific `dirCopy` implementation for VFS layer copy operations.
- **Important symbols/config**:
  - `dirCopy(srcDir, dstDir string) error`
  - Uses `copy.DirCopy(srcDir, dstDir, copy.Content, true)`.
- **Dependencies**:
  - `go.podman.io/storage/drivers/copy`
  - Behavior is controlled by `copy.Content` mode and final `true` flag (preserve/copy behavior delegated to that package).
- **Integration role**:
  - Called by VFS layer creation in `driver.go` when cloning a parent layer into a new layer.
  - Selected only on Linux (paired with non-Linux fallback file).
- **Risks**:
  - Copy semantics are fully delegated; any subtle metadata/xattr/ownership behavior depends on `drivers/copy` implementation.
- **Study notes**:
  - To understand exact copy guarantees, inspect `drivers/copy.DirCopy` contract and how it handles permissions, links, and special files.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/vfs/copy_unsupported.go`
- **Purpose**: Non-Linux fallback for `dirCopy`.
- **Important symbols/config**:
  - Build tag: `//go:build !linux`
  - `dirCopy(srcDir, dstDir string) error` via tar-based archive copy.
- **Dependencies**:
  - `go.podman.io/storage/pkg/chrootarchive`
  - Uses `chrootarchive.NewArchiver(nil).CopyWithTar(srcDir, dstDir)`.
- **Integration role**:
  - Same call site as Linux version, but selected by build constraints for non-Linux targets.
- **Risks**:
  - Tar-based copy may differ from Linux path in metadata fidelity/performance characteristics.
  - Cross-platform behavior parity depends on `chrootarchive` implementation details.
- **Study notes**:
  - Compare `CopyWithTar` semantics against `drivers/copy.DirCopy` if debugging platform-specific layer copy differences.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/vfs/driver.go`
- **Purpose**: Core VFS graphdriver implementation: layer lifecycle, path resolution, diff plumbing, and storage utilities.
- **Important symbols/config**:
  - Registration: `init() -> graphdriver.MustRegister("vfs", Init)`.
  - `Init(home, options)` parses driver options:
    - `imagestore` (comma-split into `additionalHomes`)
    - `ignore_chown_errors` (bool)
    - `vfs.sync` / `.sync` (`SyncModeNone` or `SyncModeFilesystem` only)
    - rejects `mountopt` and unknown keys.
  - `Driver` fields: `home`, `imageStore`, `additionalHomes`, `ignoreChownErrors`, `syncMode`, `naiveDiff`, `updater`.
  - Layer creation path:
    - `Create`/`CreateReadWrite` -> `create(...)`
    - ownership from ID mappings (`idtools.GetRootUIDGID`)
    - parent inheritance (`system.Stat` + `dirCopy`)
    - SELinux labeling attempt (`label.InitLabels`, `label.SetFileLabel`).
  - Path lookup:
    - `dir2` prefers configured location, falls back to `additionalHomes`/`imageStore` if target exists.
  - Temp/deferred delete:
    - `GetTempDirRootDirs`, `getTempDirRoot`, `DeferredRemove`.
  - Diff/change APIs delegated to `naiveDiff`; ID shifting delegated to `updater`.
  - Dedup path list built from existing layers then `dedup.DedupDirs`.
- **Dependencies**:
  - Podman storage internals: `graphdriver`, `idtools`, `archive`, `directory`, `tempdir`, `dedup`, `system`, `fileutils`.
  - External libs: SELinux label package, `logrus`, tar-split `storage`.
- **Integration role**:
  - Implements `graphdriver.ProtoDriver` surface for VFS backend.
  - Relies on naive diff/updater wrappers for diffing and UID/GID remapping rather than CoW filesystem features.
  - Supports multi-store lookup (`home`, `imageStore`, `additionalHomes`) for layer discovery.
- **Risks**:
  - No CoW: parent cloning is full directory copy, impacting performance/storage on deep layer trees.
  - Option handling is strict; unsupported keys fail init.
  - `dir2` fallback search can resolve to alternate stores; operational debugging must account for non-primary paths.
  - SELinux label set is best-effort (debug-log on failure), so labeling issues may be silent at normal log levels.
  - `ignore_chown_errors` can mask ownership-application failures during diff/apply paths.
- **Study notes**:
  - For behavior debugging, follow `create()` + `dirCopy()` first, then `naiveDiff` calls.
  - For store-resolution issues, trace `dir2()` decision path and existence checks.
  - For user namespace remap issues, inspect `UpdateLayerIDMap` and updater implementation.

