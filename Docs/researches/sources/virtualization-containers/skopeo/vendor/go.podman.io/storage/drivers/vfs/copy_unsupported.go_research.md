# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/vfs/copy_unsupported.go

Source group: `group-037553-55defc6b73df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/vfs/copy_linux.go`

- **Purpose**: Linux-specific directory copy helper for VFS layer creation (used when cloning parent layer contents).
- **Important symbols/configuration**:
  - `dirCopy(srcDir, dstDir string) error`
  - Calls `copy.DirCopy(srcDir, dstDir, copy.Content, true)`:
    - `copy.Content` indicates content-only copy semantics from the `drivers/copy` package.
    - trailing `true` is an explicit behavior flag (exact semantics defined in that package).
- **Dependencies**:
  - `go.podman.io/storage/drivers/copy`
- **Integration role**:
  - Selected via Go build constraints on Linux; used by `driver.go` `create()` path when `parent != ""`.
- **Risks**:
  - Behavior is fully delegated to `copy.DirCopy`; any metadata/ownership/xattr handling depends on that implementation.
- **Study notes**:
  - Compare against non-Linux implementation to understand portability and metadata differences.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/vfs/copy_unsupported.go`

- **Purpose**: Non-Linux fallback implementation of `dirCopy`.
- **Important symbols/configuration**:
  - Build tag: `//go:build !linux`
  - `dirCopy(srcDir, dstDir string) error`
  - Uses `chrootarchive.NewArchiver(nil).CopyWithTar(srcDir, dstDir)`.
- **Dependencies**:
  - `go.podman.io/storage/pkg/chrootarchive`
- **Integration role**:
  - Provides same function signature as Linux file so `driver.go` can call `dirCopy` platform-independently.
- **Risks**:
  - Tar-stream copy may differ from Linux path in performance and metadata fidelity.
  - Archiver behavior may vary by platform capabilities.
- **Study notes**:
  - Review `CopyWithTar` semantics (links, xattrs, permissions) when debugging cross-platform layer mismatch.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/vfs/driver.go`

- **Purpose**: Full VFS graphdriver implementation (no CoW): layers are plain directories; child layers are made by copying parent files.
- **Important symbols/configuration**:
  - Registration: `init()` → `graphdriver.MustRegister("vfs", Init)`.
  - Constructor: `Init(home, options)` parses driver options and initializes:
    - `imagestore` (comma-separated additional homes),
    - `ignore_chown_errors` (bool),
    - `vfs.sync` / `.sync` (only `None` and `Filesystem` accepted),
    - rejects `mountopt` and unknown keys.
  - Core struct: `Driver` fields (`home`, `imageStore`, `additionalHomes`, `ignoreChownErrors`, `syncMode`, `naiveDiff`, `updater`).
  - Layer creation path:
    - `Create` / `CreateReadWrite` → `create(id,parent,opts,ro)`.
    - validates `StorageOpt` unsupported.
    - resolves ID mappings, root UID/GID, parent mode/ownership inheritance.
    - applies SELinux label attempt.
    - copies parent via `dirCopy` when present.
  - Path resolution:
    - `dir2(id,useImageStore)` chooses path in `home`/`imageStore`, falls back to `additionalHomes` and `imageStore` if existing.
  - Diff/change APIs are delegated to `naiveDiff`.
  - ID-map shifting delegated to `updater`; final root `chown` in `UpdateLayerIDMap`.
  - Deferred deletion support with temp staging (`tempdir`).
- **Dependencies**:
  - Graphdriver APIs (`go.podman.io/storage/drivers`) and helper components (`naiveDiff`, layer ID map updater).
  - Filesystem/system helpers (`idtools`, `fileutils`, `directory`, `system`, `tempdir`).
  - SELinux labeling (`github.com/opencontainers/selinux/go-selinux/label`).
  - Dedup support (`internal/dedup`).
- **Integration role**:
  - Serves as storage backend for vendored containers/storage in this repository.
  - Exposes `ProtoDriver` + diff interfaces expected by higher layer/image management.
  - Handles both writable local store and read-only additional image stores lookup.
- **Risks**:
  - **Performance/scalability**: no CoW; parent copy can be expensive in time and disk.
  - **Ownership/mapping correctness**: `ignore_chown_errors` can mask permission issues.
  - **Path collisions**: `filepath.Base(id)` strips path components; relies on caller ID hygiene.
  - **Store selection subtlety**: `dir2` fallback across homes/imageStore can make layer source location non-obvious.
  - **Platform variance**: SELinux labeling is best-effort; copy implementation differs by OS.
- **Study notes**:
  - Trace lifecycle: `Create*` → `Get/Put` → `Diff*`/`ApplyDiff` → `Remove`/`DeferredRemove`.
  - Verify option parsing behavior and failure modes around sync/mount/storage-opt.
  - For debugging missing layers, inspect `dir2` resolution order and `additionalHomes`/`imageStore` interactions.

