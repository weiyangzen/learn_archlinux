# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/dedup/dedup_unsupported.go

Source group: `group-035747-68e44faa066c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/dedup/dedup.go`

- **Purpose**
  - Platform-agnostic orchestration for directory-level file deduplication.
  - Walks input dirs, groups candidate files by checksum, then tries reflink-style dedup via platform backend (`dedupFiles`).

- **Important symbols / configuration**
  - `DedupHashMethod`: `DedupHashInvalid`, `DedupHashCRC`, `DedupHashFileSize`, `DedupHashSHA256`.
  - `DedupOptions{HashMethod}` controls candidate grouping strategy.
  - `DedupResult{Deduped}` accumulates bytes reported by kernel dedupe.
  - `getFileChecksum(...)`:
    - `FileSize`: fast but very collision-prone.
    - `CRC`: faster than SHA but collision risk.
    - `SHA256`: strongest identity check among options.
  - `DedupDirs(...)`:
    - Uses `hashToPaths` (`map[string]*pathsLocked`) + global lock + per-hash lock to coordinate concurrent walk callbacks.
    - Skips non-regular and zero-byte files.
    - Calls `dedup.isFirstVisitOf(info)` to avoid re-processing already-seen inode targets.

- **Dependencies**
  - `github.com/opencontainers/selinux/pkg/pwalkdir` for recursive walking.
  - `github.com/sirupsen/logrus` for debug logging.
  - Standard crypto/checksum + sync/fs packages.

- **Integration role**
  - Entry point used by storage layer to reclaim space across content-identical files.
  - Delegates OS-specific mechanics to `newDedupFiles`, `isFirstVisitOf`, and `dedup`.

- **Risks / caveats**
  - Collision/false-match risk with weak hash modes (`FileSize`, `CRC`) can cause wasted dedupe attempts.
  - Hash outputs are stored as raw binary `string`; valid for map keys but opaque in logs/debugging.
  - On first `errNotSupported`, run exits gracefully with current result (by design), so dedupe silently becomes a no-op on unsupported filesystems/platforms.

- **Study notes**
  - Read this file first for control flow, then Linux backend for syscall behavior.
  - Confirm walker callback concurrency assumptions in `pwalkdir` when reasoning about lock design.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/dedup/dedup_linux.go`

- **Purpose**
  - Linux implementation for inode tracking and in-kernel extent dedupe using `FIDEDUPERANGE` (`unix.IoctlFileDedupeRange`).
  - Provides file-content reading helper used by hash computation.

- **Important symbols / configuration**
  - `dedupFiles{visitedInodes}` keyed by `(dev, ino)` (`deviceInodePair`) to avoid duplicate work/hardlink loops.
  - `isFirstVisitOf(fi)` extracts `*syscall.Stat_t`; records inode visit.
  - `dedup(src,dst,fiDst)`:
    - Opens src readonly, dst writeonly.
    - Skips when src/dst are same inode (hardlink).
    - Executes `unix.FileDedupeRange{Src_length: full file}` against dst fd.
    - Maps `unix.ENOTSUP` to package-level `errNotSupported`.
  - `readAllFile(...)`:
    - `<4096` bytes: `io.ReadFull`.
    - otherwise: `unix.Mmap` + `unix.Madvise(...MADV_SEQUENTIAL)` + callback.

- **Dependencies**
  - `golang.org/x/sys/unix` for ioctl/mmap/madvise.
  - `syscall.Stat_t`, `os`, `io`, `sync`.

- **Integration role**
  - Concrete backend behind interfaces implied in `dedup.go`.
  - Supplies both dedupe syscall path and efficient-ish file loading for hash generation.

- **Risks / caveats**
  - `ioctl` dedupe support depends on filesystem/kernel; frequent `ENOTSUP` on unsupported FS.
  - `readAllFile` mmaps full file size; very large files may stress virtual memory/address space.
  - `int(size)` conversion for `Mmap` can overflow on narrow architectures.
  - No pre-check that src/dst sizes match before ioctl attempt; relies on kernel response.

- **Study notes**
  - Verify exact semantics of `FIDEDUPERANGE` result fields (`Bytes_deduped`, status codes) when auditing accounting accuracy.
  - If investigating performance, focus on hash method choice + mmap threshold (`4096`) as key tunables.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/dedup/dedup_unsupported.go`

- **Purpose**
  - Non-Linux stub selected by build tag `//go:build !linux`.

- **Important symbols / configuration**
  - `newDedupFiles`, `isFirstVisitOf`, `dedup`, `readAllFile` all return `errNotSupported`.

- **Dependencies**
  - Minimal: only `io/fs`.

- **Integration role**
  - Keeps API surface identical across platforms while forcing graceful no-op behavior in caller (`DedupDirs` handles `errNotSupported`).

- **Risks / caveats**
  - Feature unavailable outside Linux by definition; callers must tolerate zero dedupe results.

- **Study notes**
  - Cross-platform behavior is intentionally asymmetric: compile succeeds everywhere, functionality exists only on Linux.

