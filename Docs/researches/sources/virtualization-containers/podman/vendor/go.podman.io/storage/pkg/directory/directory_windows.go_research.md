# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/directory/directory_windows.go

Source group: `group-035762-d73a5e5b88b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/directory/directory.go`

**Purpose**
- Defines shared directory utilities and the cross-platform `DiskUsage` data model.
- Implements `MoveToSubdir(oldpath, subdir)` for in-place reorganization of directory contents.

**Important symbols / configuration**
- `type DiskUsage struct { Size int64; InodeCount int64 }`
  - `Size`: total file bytes (directory sizes excluded by platform-specific walkers).
  - `InodeCount`: semantics differ by platform implementation (see below).
- `MoveToSubdir(oldpath, subdir string) error`
  - Reads `oldpath` entries, skips `subdir` itself, renames each entry into `oldpath/subdir/<entry>`.

**Dependencies**
- Standard library only: `os`, `path/filepath`.

**Integration role**
- Base package API for consumers needing storage accounting (`DiskUsage`) and migration-style directory reshaping (`MoveToSubdir`).
- Used alongside platform-specific `Usage`/`Size` implementations selected by build tags.

**Risks**
- `MoveToSubdir` assumes destination subdirectory exists and is writable; otherwise first failing `os.Rename` aborts.
- Non-atomic batch move: partial moves possible on mid-loop failure.
- No explicit handling for cross-device rename failures (`EXDEV`), though current paths imply same parent.

**Study notes**
- `MoveToSubdir` is intentionally minimal and fail-fast; callers should pre-create/validate `subdir` and handle rollback/retry strategy if needed.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/directory/directory_unix.go`

**Purpose**
- Unix (`//go:build !windows`) implementation of disk usage traversal with hard-link deduplication.

**Important symbols / configuration**
- `Size(dir string) (int64, error)`: thin wrapper returning `Usage(dir).Size`.
- `Usage(dir string) (*DiskUsage, error)`:
  - Walks tree via `filepath.WalkDir`.
  - Tracks seen inode numbers in `map[uint64]struct{}`.
  - Uses `fileInfo.Sys().(*syscall.Stat_t).Ino` to deduplicate hard-linked files.
  - Excludes directory byte sizes.
  - `InodeCount = len(unique inodes seen)` (includes directories and files encountered).

**Dependencies**
- `errors`, `io/fs`, `path/filepath`, `syscall`.

**Integration role**
- Provides accurate-ish storage accounting for Unix filesystems where hard links are common, preventing size overcount.

**Risks**
- Type assertion `fileInfo.Sys().(*syscall.Stat_t)` assumes compatible `Sys()` payload; expected on Unix but still a hard assertion point.
- Inode uniqueness is tracked by inode number only, not `(dev,inode)` pair; cross-device trees could theoretically collide.
- Memory scales with number of unique inodes (`map` growth).

**Study notes**
- Error policy is resilient to concurrent deletions (`fs.ErrNotExist` ignored for non-root paths and vanished entries).
- Directory inodes are counted even though directory bytes are not; `InodeCount` is “unique visited inodes,” not “file count.”

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/directory/directory_windows.go`

**Purpose**
- Windows (`//go:build windows`) implementation of directory traversal without Unix inode semantics.

**Important symbols / configuration**
- `Size(dir string) (int64, error)`: delegates to `Usage`.
- `Usage(dir string) (*DiskUsage, error)`:
  - Walks with `filepath.WalkDir`.
  - Increments `InodeCount` per visited entry.
  - Excludes directory byte sizes; sums file sizes from `d.Info().Size()`.
  - Ignores non-root `fs.ErrNotExist` during traversal.

**Dependencies**
- `errors`, `io/fs`, `path/filepath`.

**Integration role**
- Cross-platform counterpart to Unix usage accounting, enabling same API on Windows with simpler counting semantics.

**Risks**
- `Size` error handling appears incorrect:
  - On `Usage` error, it returns `(0, nil)` instead of propagating error.
  - This can mask real failures and produce false-success zero sizes.
- `InodeCount` meaning diverges from Unix version (entry count vs unique inode count), reducing cross-OS comparability.

**Study notes**
- Compared to Unix path, no hard-link deduplication; potential overcount for linked data scenarios.
- Same concurrent-deletion tolerance pattern as Unix implementation.

