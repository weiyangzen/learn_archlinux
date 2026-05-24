# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/storage/snapwrap.go

Source group: `group-033826-a87f481c1b1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/storage/snapwrap.go`

**Purpose**
- Wraps etcd `snap.Snapshotter` so raft snapshot payload bytes are encrypted on write and decrypted on read.
- Provides migration and listing helpers for snapshot directories/files.

**Important symbols / configuration**
- `Snapshotter` interface: local abstraction over `SaveSnap`/`Load`.
- `SnapFactory` interface + implementations:
- `snapCryptor` from `NewSnapFactory(encrypter, decrypter)` for encrypted snapshotter creation.
- `OriginalSnap` for plain etcd snapshotter behavior.
- `wrappedSnap.SaveSnap` / `wrappedSnap.Load`: encryption/decryption boundary.
- `MigrateSnapshot(oldDir, newDir, oldFactory, newFactory)`: one-shot snapshot re-encode into new dir via `newDir.tmp` + rename.
- `ListSnapshots(dirpath)`: returns `*.snap` sorted reverse-lexical (newest first by naming convention).

**Dependencies**
- SwarmKit encryption package (`Encrypt`, `Decrypt`, encrypter/decrypter interfaces).
- etcd snapshot package (`snap.New`, `snap.ErrNoSnapshot`).
- Filesystem ops (`os`, `filepath`, directory rename strategy).

**Integration role**
- Used by raft storage bootstrap/rotation flows to transparently handle encrypted snapshots and legacy snapshot migration.
- Sorting behavior is relied on by GC logic in `storage.go`.

**Risks**
- `MigrateSnapshot` lacks deferred cleanup on failed rename/write, so `*.tmp` may remain.
- Atomicity depends on same-filesystem `os.Rename`.
- Correctness assumes etcd filename ordering semantics map to recency.

**Study notes**
- Encryption is applied only to `snapshot.Data`, not metadata fields.
- Nil/no-op encrypter/decrypter behavior is delegated to encryption package contracts.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/storage/storage.go`

**Purpose**
- Main raft persistence manager (`EncryptedRaftLogger`) coordinating encrypted WAL + snapshot lifecycle: bootstrap, writes, key rotation, GC, close/clear.

**Important symbols / configuration**
- `versionedWALSnapDirs`: preferred-to-legacy directory mapping:
- current: `wal-v3-encrypted` / `snap-v3-encrypted`
- legacy fallbacks: `wal-v3`/`snap-v3`, then `wal`/`snap`
- `ErrNoWAL`: bootstrap signal when no WAL is present anywhere.
- `EncryptedRaftLogger` fields:
- `StateDir`, `EncryptionKey`, `FIPS`
- `encoderMu` (`RWMutex`) protects pointer swaps and write/read access to WAL/snapshotter objects.
- `BootstrapFromDisk(...)`:
- builds encrypt/decrypt stack; supports key rotation fallback via `MultiDecrypter`.
- migrates legacy snapshots/WALs into encrypted v3 dirs.
- loads snapshot and WAL via factories + `ReadRepairWAL`.
- `BootstrapNew(metadata)`: creates fresh encrypted dirs/WAL/snapshotter.
- `RotateEncryptionKey(newKey)`: swaps encrypter/decrypter in live wrapped WAL and rebuilds snapshotter.
- `SaveSnapshot`: writes snapshot marker to WAL, then snapshot file, then releases WAL lock.
- `GC(index, term, keepOldSnapshots)`: prunes old snapshots then WAL files older than oldest retained snapshot.
- `SaveEntries`, `Close`, `Clear`: normal write/shutdown/reset primitives.

**Dependencies**
- Internal wrappers: `NewWALFactory`, `NewSnapFactory`, `MigrateWALs`, `MigrateSnapshot`, `ListWALs`, `ListSnapshots`.
- etcd WAL/snapshot/fileutil packages.
- SwarmKit logging + encryption defaults (including FIPS mode).
- Raft protobuf types (`raftpb`, `walpb`).

**Integration role**
- Central entry point for SwarmKit raft disk state durability and compatibility migration across storage versions/encryption states.
- Bridges runtime raft operations (entries/snapshots) with on-disk encrypted formats.

**Risks**
- `RotateEncryptionKey` panics if `e.wal` is not `*wrappedWAL` (strong type assumption).
- `Clear` ignores `RemoveAll` errors; potential silent partial cleanup.
- GC behavior depends on filename parse/order; malformed names or missing current snapshot can prevent/prune unexpectedly (safe bias is “don’t delete” in some branches).
- Snapshot save sequence can leave WAL snapshot marker persisted even if snapshot file write fails (possible recovery complexity).

**Study notes**
- Locking model is deliberate: write lock only for encoder/object replacement; read lock for normal writes.
- Legacy migration intentionally isolates new encrypted dirs from older etcd/swarmkit layouts to avoid downgrade cross-contamination.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/storage/walwrap.go`

**Purpose**
- Wraps etcd WAL read/write so raft entry payload bytes are encrypted at rest and decrypted on load.
- Provides WAL migration, listing, and read-with-repair helper.

**Important symbols / configuration**
- `WAL` interface abstraction (`ReadAll`, `Save`, `SaveSnapshot`, `ReleaseLockTo`, `Close`).
- `WALFactory` interface + implementations:
- `walCryptor` from `NewWALFactory(encrypter, decrypter)` for encrypted WAL instances.
- `OriginalWAL` for plain etcd WAL behavior.
- `wrappedWAL.ReadAll`: decrypts each entry `Data`; returns decryption error as hard failure.
- `wrappedWAL.Save`: encrypts each entry payload before delegating to etcd WAL.
- `WALData`: container for metadata/hardstate/entries.
- `ReadRepairWAL(...)`:
- open + read loop; one repair attempt only.
- repairs only `io.ErrUnexpectedEOF` via `wal.Repair`.
- explicitly surfaces decryption failures (`ErrCannotDecrypt`) without repair.
- `MigrateWALs(...)`: reads old WAL set, writes re-encoded WAL set into `newDir.tmp`, then rename.
- `ListWALs(dirpath)`: returns `*.wal` in lexical order (oldest first).

**Dependencies**
- etcd WAL stack (`wal`, `walpb`) and raft protobuf types.
- SwarmKit encryption and logger.
- Filesystem ops for temp-dir migration and rename.

**Integration role**
- Supplies encrypted WAL behavior used by `EncryptedRaftLogger` bootstrap, append, snapshot marker write, and migration paths.
- Error classification in `ReadRepairWAL` directly controls bootstrap recovery behavior.

**Risks**
- `wrappedWAL.Save` rebuilds entries with selected fields; any future raft entry fields must be copied to avoid data loss on upgrades.
- Repair path is intentionally narrow (single attempt, specific error type), so some recoverable corruption patterns may still fail hard.
- Temp-dir migration cleanup is deferred, but final rename failure still leaves migration incomplete.

**Study notes**
- Encryption/decryption is entry-level (`raftpb.Entry.Data`), not WAL file-level.
- Listing order contract (oldest-first) is consumed by GC pruning logic in `storage.go`.

