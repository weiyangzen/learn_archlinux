# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/plugins/content/local/writer_windows.go

Source group: `group-033201-e7b233049288`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `locks.go`
- **Purpose:** In-memory per-`ref` writer lock table for the local content store to enforce single active writer per ingest reference.
- **Important symbols/config:** `type lock{ since time.Time }`, `store.locksMu`, `store.locks`, `tryLock(ref)`, `unlock(ref)`.
- **Dependencies:** `sync.Mutex` fields on `store`, `time.Now`, `fmt.Errorf`, `errdefs.ErrUnavailable`.
- **Integration role:** Called by `store.Writer` before creating/resuming an ingest writer; lock is released by `writer.Close`/`writer.Commit` or on writer creation failure.
- **Risks:** Lock state is process-local only (no cross-process coordination); if a code path forgets unlock, ref remains blocked until process restart. Error message exposes lock age (useful for debugging contention vs stale lock).
- **Study notes:** Trace all unlock paths (`Commit`, `Close`, writer creation failure) to confirm no leak across exceptional paths.

### `readerat.go`
- **Purpose:** Creates `content.ReaderAt` over blob files with size metadata and close support.
- **Important symbols/config:** `sizeReaderAt{size, fp}`, `OpenReader(path)`, methods `ReadAt`, `Size`, `Close`, `Reader`.
- **Dependencies:** `os.Stat`, `os.Open`, `io.LimitReader`, `content.ReaderAt`, `errdefs.ErrNotFound`.
- **Integration role:** Used by `store.ReaderAt` for read access to committed blob content.
- **Risks:** Top comment says “open per ReadAt call,” but implementation keeps one open file handle (doc drift). `Reader()` uses current file offset of shared `fp`; after `ReadAt` calls it still works (ReadAt is offset-based) but sequential `Reader()` usage depends on file offset state.
- **Study notes:** Verify `content.ReaderAt` contract in containerd core to ensure `Reader()` semantics are acceptable with shared `*os.File`.

### `store.go`
- **Purpose:** Core filesystem-backed content store implementation (blob info/read/delete, ingest lifecycle, status enumeration, metadata labels).
- **Important symbols/config:**  
  - `store{root, ls, integritySupported, locks...}`  
  - constructors `NewStore`, `NewLabeledStore` (enables fs-verity detection)  
  - blob ops: `Info`, `ReaderAt`, `Delete`, `Walk`, `Update`  
  - ingest ops: `Writer`, `Status`, `ListStatuses`, `WalkStatusRefs`, `Abort`, `writer(...)`, `resumeStatus(...)`  
  - path helpers: `blobPath`, `ingestRoot`, `ingestPaths`.
- **Dependencies:** `content` interfaces, `errdefs`, `filters.ParseAll`, `digest`, OCI descriptor, `fsverity.IsSupported`, filesystem APIs (`os`, `filepath`), logging.
- **Integration role:** Main plugin storage backend under containerd content subsystem; coordinates with `writer.go` for transactional ingest and with optional `LabelStore` for mutable labels.
- **Risks:**  
  - `Delete`/`Abort` do not use a store-global filesystem lock; comments acknowledge race windows with concurrent operations.  
  - Resume path re-hashes entire partial ingest (`io.CopyBuffer`) which is expensive for large files.  
  - `ingestRoot(ref)` uses digest of `ref`; collision is improbable but treated as catastrophic in `resumeStatus`.  
  - Best-effort metadata updates (`Chtimes`, label writes) are logged, not hard-failed.
- **Study notes:** Follow ingest directory layout (`ref`, `data`, `startedat`, `updatedat`, optional `total`) and atomic write helper `writeToCompletion` for crash consistency guarantees.

### `store_bsd.go`
- **Purpose:** BSD/macOS-specific `getATime` implementation for content info timestamps.
- **Important symbols/config:** Build tag `darwin || freebsd || netbsd`; reads `syscall.Stat_t.Atimespec`.
- **Dependencies:** `os.FileInfo.Sys()`, `syscall.Stat_t`, `time.Unix`.
- **Integration role:** Supplies platform-specific `UpdatedAt` source used by `store.info`.
- **Risks:** Falls back to `ModTime` if syscall cast fails, potentially reducing access-time fidelity.
- **Study notes:** Compare with other platform variants to understand timestamp portability constraints.

### `store_openbsd.go`
- **Purpose:** OpenBSD-specific `getATime`.
- **Important symbols/config:** Build tag `openbsd`; uses `Stat_t.Atim`.
- **Dependencies:** `syscall.Stat_t`, `time.Unix`.
- **Integration role:** Same abstraction point as other `getATime` variants.
- **Risks:** Same fallback-to-`ModTime` behavior on unexpected `FileInfo.Sys()` type.
- **Study notes:** Separate file exists due to struct field differences (`Atim` vs `Atimespec`) across BSD flavors.

### `store_unix.go`
- **Purpose:** Linux/Solaris-specific `getATime`.
- **Important symbols/config:** Build tag `linux || solaris`; reads `Stat_t.Atim`.
- **Dependencies:** `syscall.Stat_t`, `time.Unix`.
- **Integration role:** Provides access-time value for `content.Info.UpdatedAt` on supported Unix systems.
- **Risks:** On filesystems with noatime/relatime, atime semantics may be less intuitive for “updated” meaning.
- **Study notes:** `UpdatedAt` here is metadata/access-time based, while ingest status uses explicit `updatedat` file and file modtime fallback.

### `store_windows.go`
- **Purpose:** Windows fallback `getATime`.
- **Important symbols/config:** Always returns `fi.ModTime()`.
- **Dependencies:** `os.FileInfo`.
- **Integration role:** Keeps `store.info` portable when atime extraction is unavailable/undesired on Windows.
- **Risks:** `UpdatedAt` loses access-time distinction on Windows, so behavior differs from Unix/BSD.
- **Study notes:** Timestamp semantics for clients should be treated as “best available platform value,” not strict atime.

### `writer.go`
- **Purpose:** Implements transactional ingest writer: write stream, digest tracking, commit-to-blob, resume support via shared store logic.
- **Important symbols/config:** `writer` struct (`fp`, `offset`, `digester`, timestamps, `ref/path`), methods `Write`, `Digest`, `Status`, `Commit`, `Close`, `Truncate`, `Sync`.
- **Dependencies:** `content.Writer` expectations, `digest`, filesystem ops (`Sync`, `Rename`, `Chtimes`, `Chmod`), `fsverity.Enable`, `errdefs`, `syncDir`.
- **Integration role:** Returned by `store.Writer`; owns lock lifecycle (`unlock` on commit/close) and final promotion from ingest file to immutable blob path.
- **Risks:**  
  - `Write` increments `offset` by `len(p)` instead of actual `n`; short-write edge case can desync offset/status.  
  - `Close` ignores errors from `Sync` and timestamp write; only close error is returned.  
  - Post-rename metadata/label failures are non-fatal, so committed blob may exist with partial metadata updates.
- **Study notes:** Commit ordering is durability-oriented (`fp.Sync` -> close -> rename -> parent dir sync -> optional fs-verity -> cleanup). This is the key integrity path.

### `writer_unix.go`
- **Purpose:** Unix implementation of directory fsync helper.
- **Important symbols/config:** Build tag `!windows`; `syncDir(dir)` opens directory and calls `Sync`.
- **Dependencies:** `os.Open`, `File.Sync`.
- **Integration role:** Used after `os.Rename` in `Commit` to persist directory entry changes.
- **Risks:** If directory sync fails, commit returns error even after blob rename; caller sees failure though data may already be present.
- **Study notes:** Important for crash-consistency model on POSIX filesystems.

### `writer_windows.go`
- **Purpose:** Windows `syncDir` stub.
- **Important symbols/config:** `syncDir` returns `nil` unconditionally.
- **Dependencies:** none.
- **Integration role:** Keeps cross-platform `Commit` flow compiling while skipping unsupported directory sync.
- **Risks:** Weaker durability guarantees on Windows versus Unix path.
- **Study notes:** Cross-platform behavior differs materially at durability boundary; worth documenting for reliability expectations.

