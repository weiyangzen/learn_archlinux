# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/vfs/copy_unsupported.go

Source group: `group-028016-08981bbeb235`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/vfs/copy_linux.go`
- **Purpose:** Linux-specific implementation of `dirCopy` for the VFS storage driver.
- **Important symbols/config:**
  - `dirCopy(srcDir, dstDir string) error`
  - Calls `copy.DirCopy(srcDir, dstDir, copy.Content, true)`.
  - Uses `copy.Content` mode and `true` flag (preserve behavior determined by `copy` package API).
- **Dependencies:** `go.podman.io/storage/drivers/copy`.
- **Integration role:** Used by `driver.go` during layer creation when copying parent layer content into a new layer (`create()` path). On Linux, this file is selected instead of the unsupported variant.
- **Risks:** Copy semantics are delegated entirely to `drivers/copy`; behavior/perf/correctness depends on that package’s handling of metadata, links, and errors.
- **Study notes:** Compare with non-Linux variant to understand portability strategy and why Linux uses a different copy path.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/vfs/copy_unsupported.go`
- **Purpose:** Non-Linux fallback implementation of `dirCopy`.
- **Important symbols/config:**
  - Build tag: `//go:build !linux`.
  - `dirCopy(srcDir, dstDir string) error`
  - Uses `chrootarchive.NewArchiver(nil).CopyWithTar(srcDir, dstDir)`.
- **Dependencies:** `go.podman.io/storage/pkg/chrootarchive`.
- **Integration role:** Ensures `driver.go` can call `dirCopy` cross-platform without conditional logic in the caller.
- **Risks:** Tar-based copy path may have different performance and metadata behavior versus Linux path; platform differences can cause subtle behavior drift.
- **Study notes:** Useful example of Go build-tag split for OS-specific behavior behind a stable internal function signature.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/vfs/driver.go`
- **Purpose:** Core VFS graphdriver implementation for Podman storage. Provides layer lifecycle, diff plumbing, ID-map updates, and optional dedup integration.
- **Important symbols/config:**
  - `init()` registers driver name `"vfs"` via `graphdriver.MustRegister`.
  - `Init(home, options)` builds `Driver`, parses options:
    - `imagestore` (additional homes),
    - rejects `mountopt`,
    - `ignore_chown_errors` (bool),
    - `vfs.sync` / `.sync` (only `SyncModeNone` and `SyncModeFilesystem` accepted).
  - `Driver` fields: `home`, `imageStore`, `additionalHomes`, `syncMode`, `ignoreChownErrors`, `naiveDiff`, `updater`.
  - Layer creation path: `Create`, `CreateReadWrite`, `create`.
  - Copy-on-parent logic: if `parent != ""`, calls `dirCopy(parentDir, dir)`.
  - Storage path resolution: `dir2` supports `imageStore` and read-only `additionalHomes`.
  - Deferred deletion: `DeferredRemove` + tempdir staging.
  - Diff APIs delegate to `naiveDiff` (`ApplyDiff`, `Changes`, `Diff`, `DiffSize`).
  - ID-map mutation: `UpdateLayerIDMap` then `os.Chown` root dir.
  - Dedup: `Dedup` -> `dedup.DedupDirs`.
- **Dependencies:**
  - External: SELinux label package, logrus, tar-split storage.
  - Internal storage packages: graphdriver, dedup, tempdir, archive, directory, fileutils, idtools, system, etc.
- **Integration role:**
  - Acts as `graphdriver.ProtoDriver` backend with no CoW; new layers are full directory copies of parent.
  - Wrapped by `NaiveDiffDriver` for diff/import/export behavior.
  - Integrates image-store and additional-image-store lookup logic for multi-store deployments.
- **Risks:**
  - No CoW means heavy space/time overhead for deep layer chains.
  - Option parsing is strict; unknown keys fail init.
  - `Create` copy path can be expensive and failure-prone on large layers.
  - Cross-store path resolution (`dir2`) depends on existence checks; unexpected directory layout can alter lookup target.
  - SELinux labeling failure is logged (debug) and not fatal, which may hide labeling issues in permissive workflows.
- **Study notes:**
  - Key architectural point: VFS correctness is simple but performance is bounded by full copies.
  - Read with `naiveDiff` and `dedup` implementations to understand where content-addressed behavior ends and filesystem behavior begins.
  - The `imageStore` vs `additionalHomes` split matters: writable layers are only in primary home/imageStore; additional homes are effectively read-only lookup sources.

