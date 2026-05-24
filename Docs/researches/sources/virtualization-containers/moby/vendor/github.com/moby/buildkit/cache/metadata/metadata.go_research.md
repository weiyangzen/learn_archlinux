# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/metadata/metadata.go

Source group: `group-033536-dde2258d5996`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/metadata/metadata.go`

### Purpose
Implements a BoltDB-backed metadata store for BuildKit cache records, with:
- per-record key/value metadata (`mainBucket`)
- secondary index entries for lookup (`indexBucket`)
- opaque external byte blobs (`externalBucket`)

It provides record lifecycle (`Get`, `All`, `Clear`, `Update`), indexed search (`Probe`, `Search`), and per-item mutation helpers (`SetValue`, `GetAndSetValue`, queued `Commit`).

### Important Symbols / Configuration
- Bucket constants: `mainBucket`, `indexBucket`, `externalBucket`.
- `NewStore(dbPath)`:
  - opens Bolt DB via `boltutil.Open`
  - blocks startup if legacy v1 metadata (`metadata.db`) exists and current DB path is absent, instructing downgrade to `v0.27.1` for migration.
- `Store` APIs:
  - `All()`, `Get(id)`, `View(id, fn)`, `Update(id, fn)`, `Clear(id)`, `Search(ctx, index, prefix)`, `Probe(index)`, `Close()`.
- `StorageItem`:
  - in-memory cache of decoded values: `map[string]*Value` guarded by `vmu`
  - deferred write queue (`Queue`, `Commit`) guarded by `qmu`
  - external blob access: `GetExternal`, `SetExternal`
  - index helpers: `Indexes`, `ClearIndex`, internal `setValue`.
- `Value`:
  - `Value json.RawMessage`
  - optional `Index` used to populate `indexBucket`.
- Sentinel errors:
  - `errNotFound`
  - `ErrSkipSetValue` (used by `GetAndSetValue` callback contract).

### Dependencies
- Storage engine and tx model: `go.etcd.io/bbolt`.
- BuildKit DB wrappers: `util/db`, `util/db/boltutil`.
- Logging: `util/bklog` (only for dangling index entry errors in `Search`).
- Error wrapping: `github.com/pkg/errors`.
- JSON encoding/decoding for metadata values.

### Integration Role
This file is the persistence/core metadata layer for cache objects:
- Other cache components can store structured metadata by JSON-marshalling into `Value`.
- Index strings enable reverse lookups (`Search`, `Probe`) without scanning all records.
- External blob bucket supports binary/large payloads decoupled from normal JSON value map.
- Designed around Bolt transaction closures so callers can compose mutations atomically.

### Risks / Edge Cases
- `Search` loop bug risk: if key lacks `"::"`, code `continue`s without advancing cursor (`c.Next()`), which can stall iteration.
- `setValue` clears old index with comment “ignore error”, so stale index entries can persist on clear path.
- `Get` swallows `newStorageItem` errors (`si, _ = ...`), returning best-effort object.
- `Clear` and search tolerate dangling/missing references; consistency relies on callers using APIs correctly.
- Locking is mixed with DB transactions; callback code in `GetAndSetValue` executes under item lock and write tx, so long callbacks can reduce concurrency.
- No explicit validation/namespace rules for index strings; collisions are caller-controlled.

### Study Notes
- Data model is “record bucket per `id` + JSON values + optional global index keys `index::id`”.
- `GetAndSetValue` is the safest mutation primitive when read-modify-write semantics are needed.
- `Queue`/`Commit` enables batching multiple bucket ops into one transaction for a single item.
- External data retrieval correctly copies bytes before tx closes (important BoltDB pattern).

