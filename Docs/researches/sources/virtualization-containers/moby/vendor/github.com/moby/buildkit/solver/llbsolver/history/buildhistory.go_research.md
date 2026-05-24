# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/history/buildhistory.go

Source group: `group-033620-6277204b2c34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `buildhistory.go`
**Purpose**
- Implements the core build history queue: ingesting build lifecycle events, persisting completed records, storing/replaying status/error blobs, lease/resource tracking, deletion, and background cleanup/migration hooks.

**Important symbols/configuration**
- `QueueOpt`: injected dependencies (`DB`, `LeaseManager`, `ContentStore`, `HistoryConfig`, `GarbageCollect`, `GracefulStop`).
- `Queue`: central state (`active`, `finalizers`, `refs`, `deleted`, namespaced history content/lease managers, pubsub).
- Defaults in `NewQueue`: `MaxAge=48h`, `MaxEntries=50` when `CleanConfig` absent.
- Bucket constants: `recordsBucket`, `versionBucket`.
- `AcquireFinalizer` / `Finalize`: controls when a record is immutable/finalized.
- `ImportStatus` and `Status`: custom length-prefixed status stream serialization/deserialization.
- `ImportError`: serializes gRPC status proto into history blob.
- `gc`: deletes only records that exceed both entry-count and age thresholds.
- `clearOrphans`: removes DB records with missing lease resources.

**Dependencies**
- Bolt DB (`go.etcd.io/bbolt`) for record persistence.
- containerd content + leases APIs (via `containerdsnapshot.Store`, `leaseutil.Manager`).
- BuildKit API types (`controlapi`), client status (`client.SolveStatus`), gRPC status/error conversion.
- OCI descriptor/digest types for content addressing.

**Integration role**
- Acts as the history subsystem boundary for solver/daemon code:
  - Receives `STARTED/COMPLETE` events (`Update`).
  - Serves query/listen/status replay (`Listen`, `Status`).
  - Coordinates cleanup with daemon GC (`Delete` triggers `GarbageCollect`).
  - Uses isolated `*_history` namespaces for content/leases.

**Risks / edge cases**
- `pubsub.Send` is async per subscriber (goroutines), so listener ordering/timing across subscribers is not deterministic.
- `Listen` increments ref counters and defers deletion; prolonged listeners can delay actual delete.
- Background GC loop sleeps forever; no explicit stop path except process exit.
- `ImportError` media type string has typo (`googeapis`), potentially impacting strict consumers.
- `migrateBlobV2` recursion errors are intentionally ignored in some paths; partial migration is tolerated.

**Study notes**
- Read alongside `filter.go` for query semantics and `migrate.go` for v2 namespace migration behavior.
- Key invariants: ref immutability on update, lease creation/add-resource before DB put, deferred lease cleanup on failures.

---

### `filter.go`
**Purpose**
- Parses and applies history filters/limits over `BuildHistoryEvent` slices (used by `Listen` historical query path).

**Important symbols/configuration**
- Status constants: `running`, `completed`, `error`, `canceled`.
- `filterHistoryEvents`:
  - OR across top-level filter strings.
  - AND within a single parsed filter expression.
  - Optional sort by `CreatedAt` desc and truncate by `limit`.
- `timeBasedFilter`:
  - Supports `startedAt`, `completedAt`, `duration` with operators `>=`, `<=`, `>`, `<`.
  - Accepts duration-relative values (e.g., `1h`) or RFC3339 timestamps.
- `adaptHistoryRecord` exposes filterable fields: `ref`, `status`, `repository`.

**Dependencies**
- containerd filter parser (`filters.ParseAll`) for static expressions.
- CSV parsing (`go-csvvalue`) for multi-term filter input.
- `gitutil.ParseURL` to derive repository from `FrontendAttrs["context"]`.

**Integration role**
- Called by `Queue.Listen` to filter persisted history results before streaming to clients.

**Risks / edge cases**
- Unknown time keys silently return `nil` filter (treated as static filter term).
- `duration` and `completedAt` evaluate as zero-like when `CompletedAt` is nil (running records may behave unexpectedly with numeric comparisons).
- `status=canceled` detection depends on substring `"context canceled"` in error message (string-fragile heuristic).

**Study notes**
- Semantics are not pure SQL-like: top-level list is OR, each entry’s clauses are AND.
- Repository resolution prefers explicit `vcs:source`, then parsed `context` URL.

---

### `migrate.go`
**Purpose**
- Implements history storage migration to v2: move history-referenced content from main namespace to isolated history namespace and stamp DB version.

**Important symbols/configuration**
- `migrateV2`:
  - Iterates records, copies lease resources to `h.hLeaseManager`, deletes old leases, then writes `version=2`.
- `blobRefs`:
  - Reads content labels `containerd.io/gc.ref.content.*`.
  - Optional `detectSkipLayer` parses OCI manifest layers and excludes direct layers from recursive ref copy.
- `migrateBlobV2`:
  - Opens writer in history content store with fixed descriptor digest.
  - Copies blob from old content store, preserving synthesized gc ref labels.
  - Recursively migrates referenced blobs.

**Dependencies**
- containerd content/leases.
- OCI manifest JSON and digest parsing.
- Bolt DB version bucket writes.

**Integration role**
- Invoked from `NewQueue` when version missing/<=1; one-time startup migration gate before queue operation.

**Risks / edge cases**
- Missing source blobs are tolerated (`return false, nil`), allowing incomplete migration by design.
- Recursive migration ignores returned errors in recursive call path (`h.migrateBlobV2(...)` without handling), so deep failures can be silent.
- In `migrateV2`, fallback lease assignment on already-exists uses `ID: string(key)` (not `h.leaseID(...)`), worth checking for consistency.

**Study notes**
- Migration prioritizes service continuity over strict completeness; orphan cleanup in `buildhistory.go` later removes unusable records.
- Versioning is DB-local (`_version` bucket), not external schema manager.

---

### `pubsub.go`
**Purpose**
- Minimal generic in-process pub/sub utility used by history queue listeners.

**Important symbols/configuration**
- `pubsub[T]`: subscriber set map with mutex.
- `Subscribe`: creates buffered channel (`32`) plus `done` signal.
- `Send`: fan-out by spawning `go c.send(v)` for each subscriber.
- `Close`: snapshots subscribers then closes each.
- `channel[T].close`: idempotent via `sync.Once`, removes itself from parent map and closes `done`.

**Dependencies**
- Standard library `sync` only.

**Integration role**
- Backing event broadcast mechanism for `Queue.Listen` live updates and graceful shutdown behavior.

**Risks / edge cases**
- One goroutine per message per subscriber can spike goroutine count under high event throughput.
- No strict delivery guarantees beyond best-effort send unless subscriber channel open and not full at send time.
- Buffer size fixed at 32; slow consumers can apply backpressure only at per-channel send select point.

**Study notes**
- Simplicity is intentional; correctness relies on higher-level queue locking/deletion semantics in `buildhistory.go`.

