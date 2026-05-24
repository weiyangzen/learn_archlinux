# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/directory/directory_windows.go

Source group: `group-028033-3ac487d0d5ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/directory/directory.go`

**Purpose**
- Defines shared directory utilities and common data model for disk usage.
- Provides `MoveToSubdir(oldpath, subdir)` to relocate all entries under `oldpath` into `oldpath/subdir` (except the subdir itself).

**Important symbols / configuration**
- `type DiskUsage struct { Size int64; InodeCount int64 }`: cross-platform result container used by OS-specific implementations.
- `MoveToSubdir`:
  - Uses `os.ReadDir` to list top-level entries.
  - Uses `os.Rename` per entry for move semantics (same filesystem assumptions apply).

**Dependencies**
- Standard library only: `os`, `path/filepath`.

**Integration role**
- Base file shared by both Unix and Windows variants.
- `DiskUsage` is consumed by `Usage`/`Size` in platform-specific files.
- `MoveToSubdir` is a utility likely used during storage layout migrations or directory reshaping in container/storage flows.

**Risks**
- `MoveToSubdir` does not create `oldpath/subdir`; caller must ensure it exists.
- Fails fast on first `os.Rename` error (partial moves possible).
- Cross-device rename behavior depends on filesystem (rename may fail with EXDEV-like conditions).

**Study notes**
- This file is intentionally minimal; most logic is in OS-specific `Usage` implementations.


### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/directory/directory_unix.go`

**Purpose**
- Unix implementation of recursive directory usage accounting.
- Computes total file size and unique inode count, deduplicating hard-linked files by inode.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `Size(dir string)`: wrapper over `Usage`, returns `usage.Size`.
- `Usage(dir string)`:
  - Walks with `filepath.WalkDir`.
  - Tracks seen inode numbers in `map[uint64]struct{}`.
  - Reads inode via `fileInfo.Sys().(*syscall.Stat_t).Ino`.
  - Skips directory size accumulation.
  - Tolerates transient disappearance (`fs.ErrNotExist`) for non-root walked paths.

**Dependencies**
- Standard library: `errors`, `io/fs`, `path/filepath`, `syscall`.

**Integration role**
- Provides storage-accurate accounting for Unix container layers where hard links are common.
- The inode dedupe behavior is important for avoiding overcounted layer/storage usage.

**Risks**
- Type assertion `fileInfo.Sys().(*syscall.Stat_t)` assumes Unix stat payload shape; valid under this build target but still a panic point if assumptions break.
- Inode dedupe map grows with unique inodes; memory cost can be large on very big trees.
- Ignores directory sizes by design (may differ from some “du-like” expectations).

**Study notes**
- Error policy is nuanced: missing root dir returns error; missing entries mid-walk are ignored to improve resilience under concurrent mutation.


### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/directory/directory_windows.go`

**Purpose**
- Windows implementation of recursive directory usage accounting without inode-level hard-link dedupe.

**Important symbols / configuration**
- Build tag: `//go:build windows`.
- `Usage(dir string)`:
  - Walks via `filepath.WalkDir`.
  - Increments `InodeCount` per visited entry.
  - Skips directory size accumulation.
  - Ignores non-root `fs.ErrNotExist` during walk.
- `Size(dir string)` calls `Usage`.

**Dependencies**
- Standard library: `errors`, `io/fs`, `path/filepath`.

**Integration role**
- Supplies the Windows-specific fallback semantics where Unix inode extraction is unavailable in this package path.
- Keeps API parity (`Size`, `Usage`, `DiskUsage`) with Unix implementation.

**Risks**
- In `Size`, on `Usage` error it returns `(0, nil)` instead of propagating the error; this can mask failures.
- `InodeCount` here is effectively “entries visited,” not unique filesystem inode identity; cross-platform interpretation differs.
- No hard-link dedupe means size can be overstated relative to Unix behavior in link-heavy trees.

**Study notes**
- Cross-platform consumers should treat `InodeCount` semantics as platform-dependent.
- The `Size` error handling behavior is a key point to verify against upstream expectations.

