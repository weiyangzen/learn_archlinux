# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/directory/directory_windows.go

Source group: `group-037570-2ec925d6946b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/directory/directory.go`

**Purpose**
- Defines shared directory utilities and the `DiskUsage` data model (`Size`, `InodeCount`).
- Implements `MoveToSubdir(oldpath, subdir)` to move all entries under `oldpath` into `oldpath/subdir`, excluding the subdir itself.

**Important symbols / configuration**
- `type DiskUsage struct { Size int64; InodeCount int64 }`
- `MoveToSubdir`: loops over `os.ReadDir(oldpath)`, uses `os.Rename` per entry.

**Dependencies**
- Standard library only: `os`, `path/filepath`.

**Integration role**
- Base file for OS-specific usage accounting (`Usage`/`Size` in unix/windows files) and shared move helper likely used by storage-layer migration/relayout code.

**Risks**
- `MoveToSubdir` assumes destination subdir already exists; no `Mkdir` here.
- `os.Rename` fails across filesystems/devices and is non-atomic across the whole batch (partial move possible on first error).
- Stops at first failure; caller must handle potentially partially moved state.

**Study notes**
- This file is intentionally minimal/shared; platform behavior differences are in sibling build-tagged files.


## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/directory/directory_unix.go`

**Purpose**
- Unix implementation of recursive disk usage accounting.
- `Size(dir)` is a thin wrapper over `Usage(dir)`.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `Usage(dir)`:
  - Walks with `filepath.WalkDir`.
  - Tracks seen inode numbers via `map[uint64]struct{}` using `syscall.Stat_t.Ino`.
  - Deduplicates hard-linked files by inode.
  - Ignores directory byte sizes.

**Dependencies**
- `errors`, `io/fs`, `path/filepath`, `syscall`.

**Integration role**
- Provides accurate size counting for Unix-like filesystems where hard links matter; exported API shape matches Windows version.

**Risks**
- Uses `fileInfo.Sys().(*syscall.Stat_t)` type assertion; expected on Unix, but this is a hard assumption.
- `InodeCount` is “unique inode numbers seen,” not “file count”; includes directory inodes because inode is recorded before `entry.IsDir()` check.
- Memory grows with unique inode count (`data` map) on very large trees.

**Study notes**
- Error policy is resilient to races: missing descendants during walk/info are ignored, missing root returns error.


## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/directory/directory_windows.go`

**Purpose**
- Windows implementation of recursive disk usage accounting without inode-based deduplication.

**Important symbols / configuration**
- Build tag: `//go:build windows`.
- `Usage(dir)`:
  - Walks with `filepath.WalkDir`.
  - Increments `usage.InodeCount` per visited entry.
  - Ignores directory byte sizes; sums file sizes from `d.Info()`.

**Dependencies**
- `errors`, `io/fs`, `path/filepath`.

**Integration role**
- API-compatible Windows fallback where Unix inode semantics are not used in this codepath.

**Risks**
- `Size(dir)` error handling appears incorrect:
  - On `Usage` error, it returns `(0, nil)` instead of propagating error.
  - This can silently mask failures.
- `InodeCount` is effectively entry count (includes directories), not true inode cardinality.
- No hard-link deduplication; size may differ from Unix behavior for linked files.

**Study notes**
- Error comments and behavior are slightly inconsistent (`Size()` comment references error return, but code suppresses it).

