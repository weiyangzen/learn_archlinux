# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/storage/wal/file_pipeline.go

Source group: `group-034108-f990ec935299`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `decoder.go`
- **Purpose:** WAL record reader that walks one or more segment files, decodes framed protobuf records, validates CRC chain, and tracks last valid byte offset.
- **Important symbols/config:** `Decoder` interface; `decoder` struct (`brs`, `lastValidOff`, `crc`, `continueOnCrcError`); `frameSizeBytes=8`; `minSectorSize=512`; `decodeFrameSize` packed-length logic (56-bit data length + MSB pad bits).
- **Dependencies:** `fileutil.FileBufReader/FileReader`, `walpb.Record`, `crc` package, `pbutil`, raft types for helpers.
- **Integration role:** Core read path used by `WAL.ReadAll`, `Verify`, `Repair`, and snapshot scanning; bridges segment boundaries and exposes CRC/offset state to callers.
- **Risks/edge cases:** Recursive `decodeRecord` across many empty/preallocated files; strict max-entry check relies on file size and offset math; torn-write detection only on final segment (`len(brs)==1`), so earlier-file corruption is treated differently; optional `continueOnCrcError` can preserve corrupted data for tooling and must not be used for normal recovery.
- **Study notes:** Understand frame packing (`encodeFrameSize` peer in `encoder.go`) and how `lastValidOff` is used later for truncation/zeroing.

### `doc.go`
- **Purpose:** Package contract and operational model for etcd WAL.
- **Important symbols/config:** Record format (length + protobuf), CRC chaining, 8-byte alignment, segmented naming `$seq-$index.wal`, 64MB cut behavior, snapshot/read-before-append requirement.
- **Dependencies:** Documentation references `walpb.Snapshot`, raft state/entries, `Create/Open/Save/ReadAll`.
- **Integration role:** Defines invariants that code in `wal.go`, `encoder.go`, `decoder.go`, and `repair.go` enforce.
- **Risks/edge cases:** Consumers that skip `ReadAll` before appending or misuse snapshot index/term will violate WAL mode assumptions.
- **Study notes:** Treat this as authoritative for on-disk semantics and restart workflow expectations.

### `encoder.go`
- **Purpose:** WAL writer-side framing + CRC update + paged buffering for durable aligned writes.
- **Important symbols/config:** `walPageBytes = 8 * minSectorSize`; `encoder` (`PageWriter`, rolling CRC, reusable buffers); `encodeFrameSize` and `prepareDataWithPadding`; `flush`.
- **Dependencies:** `ioutil.PageWriter`, `walpb.Record` marshal APIs, `crc` package, Prometheus metrics (`walWriteSec`, `walWriteBytes`).
- **Integration role:** Used by `WAL.Save`, `SaveSnapshot`, `saveCrc`, and cut initialization; output format must match `decoder.go`.
- **Risks/edge cases:** `e.crc.Write` error ignored (hash implementations normally nil); large records fallback to allocate-and-marshal path; metrics “bytes total” is a gauge (not monotonic counter semantics).
- **Study notes:** Verify padding and len-field bit layout against `decodeFrameSize` when auditing corruption behavior.

### `file_pipeline.go`
- **Purpose:** Background preallocation pipeline for next WAL temp files, reducing cut latency.
- **Important symbols/config:** `filePipeline` with `filec/errc/donec`; alternating temp names `0.tmp`/`1.tmp`; `Preallocate` with configured segment size.
- **Dependencies:** zap logging, `fileutil.LockedFile`, `createNewWALFile` from `wal.go`.
- **Integration role:** Owned by `WAL` in write mode (`newFilePipeline`), consumed by `cut()` to obtain ready temp segment files.
- **Risks/edge cases:** Caller must rename temp file before next `Open` to avoid collisions; allocation errors terminate pipeline and propagate through `errc`.
- **Study notes:** Important for throughput behavior during frequent segment cuts.

### `metrics.go`
- **Purpose:** Declares and registers WAL disk I/O metrics.
- **Important symbols/config:** `wal_fsync_duration_seconds`, `wal_write_duration_seconds` histograms; `wal_write_bytes_total` gauge.
- **Dependencies:** Prometheus client library.
- **Integration role:** Observed in `encoder.write`, `WAL.sync`, `Repair` fsync path.
- **Risks/edge cases:** Byte-total metric is implemented as `Gauge`, so semantics differ from strict counter expectations.
- **Study notes:** Useful for diagnosing slow fsync/write and WAL pressure.

### `repair.go`
- **Purpose:** Best-effort recovery for final WAL segment truncated by unexpected EOF.
- **Important symbols/config:** `Repair` loop with decoder; backup file suffix `.broken`; truncates to `decoder.LastOffset()` then fsyncs.
- **Dependencies:** `openLast`, decoder, `fileutil.Fsync`, `createNewWALFile`, zap logging.
- **Integration role:** Offline recovery tool when startup/read hits `io.ErrUnexpectedEOF`.
- **Risks/edge cases:** Only repairs last file; any non-EOF/non-unexpected-EOF corruption aborts; backup creation/copy failures leave WAL unchanged.
- **Study notes:** CRC record handling mirrors `ReadAll`/`Verify` logic; compare behavior with decoder torn-entry detection.

### `util.go`
- **Purpose:** WAL filename discovery/validation/parsing helpers.
- **Important symbols/config:** `Exist`, `readWALNames`, `checkWALNames`, `parseWALName`, `walName`, `searchIndex`, `isValidSeq`.
- **Dependencies:** `fileutil.ReadDir`, zap logging, filename format `%016x-%016x.wal`.
- **Integration role:** File selection and sequence sanity checks for open/verify/repair flows.
- **Risks/edge cases:** Parse errors in supposedly valid lists trigger `lg.Panic`; `.tmp` files are intentionally ignored.
- **Study notes:** Sequence/index invariants here are prerequisite to understanding `openAtIndex` correctness.

### `version.go`
- **Purpose:** Computes minimal etcd version required to interpret WAL entries by inspecting protobuf descriptors/annotations and entry payload types.
- **Important symbols/config:** `Version` interface; `ReadWALVersion`; `MinimalEtcdVersion`; descriptor visitors (`VisitFileDescriptor`, `visitMessage`, `visitEntryData`); annotation parser `etcdVersionFromOptionsString`.
- **Dependencies:** semver, protobuf reflection APIs, etcd API protobufs, raftpb entries, `pbutil`.
- **Integration role:** Compatibility gate/tooling for upgrade/downgrade safety based on actual log content.
- **Risks/edge cases:** Panics on `visitEntry` errors and unknown entry types; enum value lookup uses `int(enumNumber)` as positional index, which can mis-handle sparse/non-zero-based enum numeric values.
- **Study notes:** Annotation parsing is string-based workaround (`TODO` notes extension API gap), so descriptor-format changes could break detection.

### `wal.go`
- **Purpose:** Main WAL lifecycle and persistence engine (create/open/read/append/cut/sync/verify/lock management).
- **Important symbols/config:** Record type constants (`MetadataType`, `EntryType`, `StateType`, `CrcType`, `SnapshotType`); `SegmentSizeBytes` default 64MB; exported errors (`ErrCRCMismatch`, `ErrSnapshotNotFound`, etc.); `WAL` struct fields (`decoder`, `encoder`, `locks`, `fp`, `dirFile`, `state`, `enti`).
- **Dependencies:** `fileutil` locking/fsync/preallocate/zeroing, `walpb` record/snapshot types, raft/raftpb, `encoder`/`decoder`, helpers in `util.go`, metrics.
- **Integration role:** Orchestrates all WAL operations, enforces read-mode-to-append-mode transition via `ReadAll`, performs segment rotation with atomic rename + directory fsync, exposes validation helpers (`Verify`, `ValidSnapshotEntries`).
- **Risks/edge cases:** `ReadAll` handles overridden/uncommitted entries and guards against huge slice offsets; write-mode requires full EOF read and then zeroes tail to avoid latent CRC faults from torn writes; lock release policy intentionally keeps one older lock; `Close` returns `w.dirFile.Close()` directly, so callers using paths where `dirFile` may be unset must be cautious.
- **Study notes:** Critical flow to internalize: `Open`/`ReadAll`/encoder reinit with chained CRC, then `Save` with `raft.MustSync`, then `cut` when segment threshold exceeded.

