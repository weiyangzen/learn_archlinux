# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/dedup/dedup_unsupported.go

Source group: `group-028018-6510354849a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/dedup/dedup.go`
- **Purpose**: Cross-platform orchestration for directory-level file deduplication using hash bucketing plus platform-specific dedupe backend (`dedupFiles`).
- **Important symbols/config**
- `DedupHashMethod`: `Invalid`, `CRC`, `FileSize`, `SHA256`.
- `DedupOptions.HashMethod`: required selector for candidate matching.
- `DedupResult.Deduped`: cumulative bytes reported deduped.
- `DedupDirs(dirs, options)`: main API; walks files, hashes, matches, and attempts dedupe.
- `getFileChecksum(...)`: hash/key generation; uses `readAllFile` callback.
- `pathsLocked`: per-hash path list + mutex to serialize modifications and dedupe attempts per bucket.
- **Dependencies**
- `pwalkdir.Walk` for directory traversal.
- `logrus` debug logging.
- `crypto/sha256`, `hash/crc64`, `encoding/binary` for hash modes.
- Platform hooks: `newDedupFiles`, `isFirstVisitOf`, `dedup`, `readAllFile`.
- **Integration role**
- Sits between filesystem walk and Linux ioctl dedupe implementation.
- Uses global lock for map/result and per-hash lock for bucket-local coordination, enabling concurrent walk workers safely.
- Early-exits cleanly when reflink/dedupe unsupported (`errNotSupported` treated as non-fatal overall).
- **Risks / edge cases**
- Default enum value is `DedupHashInvalid`; caller must set `HashMethod` explicitly or run fails.
- `DedupHashFileSize` has high collision risk; can trigger many failed dedupe ioctl calls.
- No content revalidation between hash and dedupe attempt; concurrent file mutation can cause false matches/failed dedupe.
- Hash key is raw bytes cast to string (safe for map keys, but non-human-readable and easy to misuse in logs/debug).
- **Study notes**
- Confirm `pwalkdir.Walk` concurrency model to quantify lock contention behavior.
- Check upstream callers to see which hash mode is actually configured in production paths.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/dedup/dedup_linux.go`
- **Purpose**: Linux implementation of inode tracking, file-content reading, and kernel-assisted block dedup (`FIDEDUPERANGE` via `IoctlFileDedupeRange`).
- **Important symbols/config**
- `dedupFiles.visitedInodes`: `(dev, ino)` set to avoid reprocessing same inode/hardlink targets.
- `isFirstVisitOf(fi)`: reads `syscall.Stat_t`; returns whether inode was already seen.
- `dedup(src, dst, fiDst)`: opens files, skips same inode, calls `unix.IoctlFileDedupeRange`.
- `readAllFile(...)`: small files read fully; large files hashed via `mmap` + `MADV_SEQUENTIAL`.
- **Dependencies**
- `golang.org/x/sys/unix` for mmap/madvise/ioctl and errno checks.
- `syscall.Stat_t` metadata extraction.
- `os`, `io`, `sync`.
- **Integration role**
- Provides concrete backend used by `DedupDirs` on Linux only.
- Converts kernel `ENOTSUP` into package-level `errNotSupported` so upper layer can degrade gracefully.
- **Risks / edge cases**
- `fi.Sys().(*syscall.Stat_t)` assumptions can fail on unusual filesystems/adapters.
- `readAllFile` uses prior `Size()`; concurrent truncation/growth around mmap/read can cause read errors or undefined behavior risk.
- Destination opened `O_WRONLY`; if permission differs from readable source set, dedupe may fail even for identical content.
- Error text says “failed to clone file” though operation is dedupe/reflink-like sharing; can mislead diagnostics.
- **Study notes**
- Validate filesystem support matrix for `IoctlFileDedupeRange` (btrfs, XFS, etc.) in target deployments.
- Benchmark hash modes plus mmap threshold (`4096`) under typical layer-file distributions.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/dedup/dedup_unsupported.go`
- **Purpose**: Non-Linux stub implementation gated by `//go:build !linux`.
- **Important symbols/config**
- `newDedupFiles`, `isFirstVisitOf`, `dedup`, `readAllFile` all return `errNotSupported`.
- **Dependencies**
- Only `io/fs` for signature compatibility.
- **Integration role**
- Ensures package compiles cross-platform while making behavior explicitly unavailable.
- Works with `DedupDirs` logic that treats `errNotSupported` as non-fatal and returns zero dedupe.
- **Risks / edge cases**
- Any non-Linux caller gets silent no-op dedupe outcome (successful return with `Deduped=0`), which may hide expectation mismatch unless logs/metrics are checked.
- **Study notes**
- Verify higher-level UX/messages clearly indicate dedupe is Linux-only to avoid operator confusion.

