# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/dedup/dedup_unsupported.go

Source group: `group-037555-b30eb8619119`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/dedup/dedup.go`

- **Purpose**
  - Implements directory-level file dedup orchestration: walk files, group likely-equal files by hash, then attempt reflink-based dedup via platform-specific backend.
- **Important symbols / config**
  - `DedupHashMethod` enum: `DedupHashInvalid`, `DedupHashCRC`, `DedupHashFileSize`, `DedupHashSHA256`.
  - `DedupOptions.HashMethod` controls candidate grouping quality/speed tradeoff.
  - `DedupResult.Deduped` accumulates bytes reported as deduplicated.
  - `getFileChecksum(...)` chooses hash strategy; `FileSize` is weakest (high collision rate), `SHA256` strongest.
  - `DedupDirs(...)` is the main entrypoint.
- **Dependencies**
  - `pwalkdir.Walk` for filesystem traversal.
  - `logrus` debug logs.
  - Internal platform hooks: `newDedupFiles`, `isFirstVisitOf`, `dedup`, `readAllFile`.
- **Integration role**
  - Acts as OS-agnostic controller; delegates actual dedup syscall behavior to `dedup_*` files.
  - Uses inode visit tracking to avoid reprocessing hard-linked files.
- **Risks / edge cases**
  - If `HashMethod` left at zero (`DedupHashInvalid`), run fails early.
  - `DedupHashFileSize` can create many false candidates (extra syscall/hash work later).
  - Hash values are stored as raw-byte `string` (works for map keys but not human-readable).
  - Global stop-on-`errNotSupported` behavior: silently returns partial/no dedup as non-error.
- **Study notes**
  - Locking model is two-level: global map lock + per-hash bucket lock (`pathsLocked`) to reduce contention.
  - Dedup only attempts against prior paths in same hash bucket; first successful dedup stops further comparisons.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/dedup/dedup_linux.go`

- **Purpose**
  - Linux implementation of inode tracking, dedup syscall execution, and efficient file reading for hashing.
- **Important symbols / config**
  - `dedupFiles.visitedInodes map[deviceInodePair]struct{}` avoids duplicate work on same inode.
  - `isFirstVisitOf(fi)` extracts `syscall.Stat_t` and keys by `(Dev, Ino)`.
  - `dedup(src,dst,fiDst)` uses `unix.IoctlFileDedupeRange` (`FIDEDUPERANGE` path).
  - `readAllFile(...)`: small files via `io.ReadFull`; large files via `mmap` + `Madvise(..., MADV_SEQUENTIAL)`.
- **Dependencies**
  - `golang.org/x/sys/unix` for ioctl/mmap/madvise.
  - `os`, `syscall`, `io`, `fs`, `sync`.
- **Integration role**
  - Concrete backend used by `dedup.go` on Linux builds.
  - Converts kernel `ENOTSUP` into package-level `errNotSupported` for graceful fallback.
- **Risks / edge cases**
  - Relies on `fi.Sys().(*syscall.Stat_t)` type assertion; non-standard `FileInfo` providers could fail.
  - `readAllFile` maps entire large file; very large files can increase virtual memory pressure.
  - Uses destination `FileInfo` captured earlier; TOCTOU possible if file changes between walk and ioctl.
  - On ioctl success, code returns `Bytes_deduped` but does not inspect per-target status field explicitly.
- **Study notes**
  - Hard-link check (`same Dev+Ino`) prevents pointless self-dedup.
  - Backend is single-destination per call, matching controller loop semantics.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/dedup/dedup_unsupported.go`

- **Purpose**
  - Non-Linux stub implementation (`//go:build !linux`) that reports dedup as unsupported.
- **Important symbols / config**
  - `newDedupFiles`, `isFirstVisitOf`, `dedup`, `readAllFile` all return `errNotSupported`.
- **Dependencies**
  - Minimal: `io/fs` only.
- **Integration role**
  - Enables cross-platform compilation while centralizing unsupported behavior.
  - Causes `DedupDirs` to return unsupported immediately on non-Linux.
- **Risks / edge cases**
  - No fallback dedup strategy outside Linux; feature is effectively disabled.
- **Study notes**
  - Build-tag split keeps main logic portable while isolating syscall-specific code.

