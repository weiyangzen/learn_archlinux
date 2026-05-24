# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/etcdserver/api/snap/snapshotter.go

Source group: `group-034106-8e0b454ce26a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/etcdserver/api/snap/db.go`
- **Purpose:** Persists and locates v3 database snapshot payload files (`*.snap.db`) under a snapshot directory.
- **Important symbols/config:**
  - `ErrNoDBSnapshot`: sentinel when requested DB snapshot file is absent.
  - `Snapshotter.SaveDBFrom(r, id)`: atomic-ish write flow via temp file, `io.Copy`, `Fsync`, then `Rename` to `%016x.snap.db`.
  - `Snapshotter.DBFilePath(id)`: checks dir readability and existence of target file.
  - `dbFilePath(id)`: filename format is fixed-width hex index.
- **Dependencies:** `os`, `io`, `filepath`, `time`; etcd `fileutil` (`Exist`, `ReadDir`, `Fsync`); `zap` logging; `go-humanize` for log size formatting; Prometheus metrics (`snapDBSaveSec`, `snapDBFsyncSec`).
- **Integration role:** Used by snapshot lifecycle to store DB state separately from raft metadata snapshots; complements `.snap` handling in `snapshotter.go`.
- **Risks/edge cases:**
  - If destination already exists, function returns success without overwrite; callers must tolerate idempotent no-op.
  - `f.Close()` error is ignored after copy/fsync path.
  - Atomicity depends on same-filesystem rename semantics.
- **Study notes:** Distinguish `.snap` (raft snapshot protobuf+CRC) from `.snap.db` (database image stream).

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/etcdserver/api/snap/doc.go`
- **Purpose:** Package doc stub.
- **Important symbols/config:** Declares package intent: internal snapshot handling for etcd server + raft node state.
- **Dependencies:** None beyond package declaration.
- **Integration role:** Documentation anchor only.
- **Risks:** None operational.
- **Study notes:** Confirms this package is internal infrastructure, not public API surface.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/etcdserver/api/snap/message.go`
- **Purpose:** Wraps raft snapshot messages with streaming payload support to avoid large in-memory byte buffers.
- **Important symbols/config:**
  - `Message` struct embeds `raftpb.Message`, includes `ReadCloser`, `TotalSize`, `closeC`.
  - `NewMessage(rs, rc, rcSize)`: wraps reader with `ioutil.NewExactReadCloser` and computes total transfer size.
  - `CloseNotify()`: completion channel (`true` success, `false` failure).
  - `CloseWithError(err)`: closes stream, reports outcome on `closeC`.
- **Dependencies:** `raftpb`; etcd `pkg/v3/ioutil` exact-read wrapper; `io`.
- **Integration role:** Transport-layer helper for `MsgSnap` delivery where metadata is in raft message and data is streamed separately.
- **Risks/edge cases:**
  - `CloseNotify`/`CloseWithError` use value receiver; channel still shared (reference type), but semantics rely on callers using returned pointer consistently.
  - `closeC` is buffered size 1; multiple close attempts can block or mis-signal if misused.
- **Study notes:** Key design point is backpressure/memory safety for large snapshots.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/etcdserver/api/snap/metrics.go`
- **Purpose:** Defines and registers Prometheus histograms for snapshot save/marshal/fsync timing.
- **Important symbols/config:**
  - Histograms: `snapMarshallingSec`, `snapSaveSec`, `snapFsyncSec`, `snapDBSaveSec`, `snapDBFsyncSec`.
  - Namespaces/subsystems distinguish raft snapshot vs DB snapshot metrics (`etcd_debugging/snap`, `etcd/snap`, `etcd/snap_db`).
  - Buckets are exponential, tuned differently for DB total save (starts at 100ms).
  - `init()` registers all metrics via `prometheus.MustRegister`.
- **Dependencies:** `github.com/prometheus/client_golang/prometheus`.
- **Integration role:** Observability hooks consumed in `save` and `SaveDBFrom`.
- **Risks/edge cases:**
  - `MustRegister` panics on duplicate registration if package is linked unusually.
  - Mixed namespaces may affect dashboard/query consistency.
- **Study notes:** Timing instrumentation is built-in, not optional, so this package has metrics side effects at import time.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/etcdserver/api/snap/snapshotter.go`
- **Purpose:** Core raft snapshot file management: save, load, validate, list, cleanup, and old DB snapshot pruning.
- **Important symbols/config:**
  - Errors: `ErrNoSnapshot`, `ErrEmptySnapshot`, `ErrCRCMismatch`.
  - `Snapshotter{lg, dir}` and `New(...)` (defaults to `zap.NewNop` if nil logger).
  - `SaveSnap`/`save`: serialize `raftpb.Snapshot` into `snappb.Snapshot{Crc, Data}`, write+fsync file named `<term>-<index>.snap`.
  - `Load`, `LoadNewestAvailable(walSnaps)`, `loadMatching`: pick newest valid snapshot, optionally constrained to WAL snapshot metadata.
  - `Read(lg, snapname)`: file read, unmarshal, empty checks, CRC verification, raft snapshot unmarshal.
  - `snapNames`: enumerate dir, cleanup transient files, filter suffix, reverse-sort newest-first.
  - `cleanupSnapdir`: removes `db.tmp*` orphan files.
  - `ReleaseSnapDBs(snap)`: deletes `.snap.db` files with index older than given snapshot index.
  - `validFiles = {"db": true}` allows known non-`.snap` entry.
- **Dependencies:** raft (`raft`, `raftpb`), WAL snapshot type (`walpb`), protobuf utils (`pbutil`), snapshot proto (`snappb`), CRC32, file/path/os/sort/string/time, etcd verify/assert, ioutil write+sync, `zap`, metrics from `metrics.go`.
- **Integration role:** Central bridge between persisted snapshot artifacts and recovery logic; aligns snapshot selection with WAL state to avoid replay mismatch.
- **Risks/edge cases:**
  - Corrupt snap files are renamed to `.broken`; repeated corruption can accumulate artifacts.
  - Sort order relies on fixed-width hex naming; format changes would break newest-first logic.
  - Directory cleanup mutates filesystem during reads; failures can block snapshot listing.
  - `ReleaseSnapDBs` ignores parse failures per file (logs and continues), potentially leaving stale files.
- **Study notes:** Recovery safety comes from layered checks: non-empty, protobuf decode, CRC, then metadata matching against WAL when requested.

