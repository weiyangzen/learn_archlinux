# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/kvstore/boltdb/boltdb.go

Source group: `group-032553-545f1fc361da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/internal/kvstore/boltdb/boltdb.go`

- **Purpose**
  - Implements a BoltDB-backed `store.Store` for libnetwork KV operations (`Put`, `List`, `Exists`, `Delete`, `AtomicPut`, `AtomicDelete`, `Close`).
  - Stores each value with an 8-byte metadata prefix (`LastIndex`) to support optimistic concurrency checks.

- **Important symbols / configuration**
  - `type BoltDB`: holds `client *bolt.DB`, bucket name, DB path, mutex, and `dbIndex atomic.Uint64`.
  - `const libkvmetadatalen = 8`: fixed metadata prefix length (uint64 LE).
  - `const filePerm = 0o644`: DB file permission.
  - `New(path, bucket)`: creates parent dir (`0o750`), opens bbolt with `Timeout: time.Nanosecond` to fail fast on file lock contention; maps bbolt timeout to clearer “already open” error text.
  - `Put`/`AtomicPut`: prepend incremented `dbIndex` to value via `binary.LittleEndian.AppendUint64`.
  - `List`: prefix scan via cursor and `bytes.HasPrefix`, reconstructs `KVPair.LastIndex` from metadata prefix.

- **Dependencies**
  - Internal interface/errors: `github.com/moby/moby/v2/daemon/libnetwork/internal/kvstore`.
  - Storage engine: `go.etcd.io/bbolt` and `go.etcd.io/bbolt/errors`.
  - Stdlib: `sync`, `sync/atomic`, `encoding/binary`, `bytes`, filesystem/time utilities.

- **Integration role**
  - Acts as one concrete KV backend for libnetwork internals, preserving libkv-style semantics:
    - key existence/not-found signaling via `store.ErrKeyNotFound`
    - CAS-like updates/deletes via `LastIndex` (`ErrKeyModified`, `ErrKeyExists`, `ErrPreviousNotSpecified`).

- **Risks / edge cases**
  - `dbIndex` is in-memory only; after restart it resets to zero, so `LastIndex` monotonicity is process-local, not durable across daemon restarts.
  - Multiple methods assume stored values are at least 8 bytes; corrupted/legacy short values could panic on slicing (`v[:8]`).
  - Global `mu` serializes all operations; simple and safe but limits concurrency.
  - `Close()` ignores close errors.
  - Comment typo in `AtomicPut` (“Ky”) indicates minor doc drift, not behavioral.

- **Study notes**
  - `AtomicPut` behavior is dual-mode:
    - `previous == nil`: create-only semantics (`ErrKeyExists` if key already present).
    - `previous != nil`: compare-and-swap by `LastIndex`.
  - Bucket creation policy differs:
    - `Put` uses `CreateBucketIfNotExists`.
    - `AtomicPut` only creates bucket when `previous == nil`; otherwise missing bucket is treated as not found.
  - Error model intentionally mirrors distributed KV semantics even though backend is local BoltDB.

