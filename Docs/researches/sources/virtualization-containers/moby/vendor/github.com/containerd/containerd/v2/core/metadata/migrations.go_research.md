# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/migrations.go

Source group: `group-033150-ab3ceecf3f9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/adaptors.go`
- **Purpose:** Defines `filters.Adaptor` mappers so metadata objects (images, containers, leases, snapshots, sandboxes, content status) can be queried via string field paths.
- **Important symbols/config:** `adaptImage`, `adaptContainer`, `adaptContentStatus`, `adaptLease`, `adaptSnapshot`, `adaptSandbox`, and `checkMap` (joins remaining field path with `"."` for map lookups).
- **Dependencies:** containerd core types (`images`, `containers`, `content`, `leases`, `snapshots`, `sandbox`) and `pkg/filters`.
- **Integration role:** Used by `List`/`Walk` methods across stores (`images`, `containers`, `leases`, etc.) to evaluate parsed filter expressions.
- **Risks/study notes:** Type assertions (`o.(images.Image)` etc.) panic if misused; map key joining means label keys containing dots are treated as flat string keys, not nested maps.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/bolt.go`
- **Purpose:** Transaction helper layer that reuses a bolt transaction from `context` when present, otherwise opens one via DB.
- **Important symbols/config:** `Transactor` interface; `view`; `update`; writable enforcement in `update` (`ErrTxNotWritable` wrap).
- **Dependencies:** bbolt, `boltutil.Transaction(ctx)`.
- **Integration role:** Central entry for all metadata read/write methods, enabling transaction composition across nested calls.
- **Risks/study notes:** Passing a read-only tx in context to a write path fails late at runtime; callers must ensure context transaction mode matches operation.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/buckets.go`
- **Purpose:** Declares schema keys and bucket-path helpers for all metadata objects.
- **Important symbols/config:** Key constants (`bucketKeyVersion`, object buckets, field keys), helpers `getBucket`, `createBucketIfNotExists`, and per-object path getters/creators.
- **Dependencies:** bbolt and OCI digest type.
- **Integration role:** Shared schema contract for all store implementations and migrations.
- **Risks/study notes:** Schema/key drift is high-impact; any key rename requires migration + cross-file update. `createBlobBucket` uses `CreateBucket` (not IfNotExists), so duplicate digest creates become explicit errors.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/containers.go`
- **Purpose:** Implements `containers.Store` over metadata DB.
- **Important symbols/config:** `containerStore`; CRUD methods; field-mask update behavior (`labels.*`, `extensions.*`, full-replace defaults); `validateContainer`; `readContainer`/`writeContainer`.
- **Dependencies:** namespaces, labels, identifiers, `boltutil`, tracing, protobuf `types.Any`, errdefs.
- **Integration role:** Persists container metadata and links to snapshot metadata (`snapshotter`, `snapshotKey`), participates in GC via bucket contents and dirty flag on delete.
- **Risks/study notes:** Runtime name and snapshotter immutability enforced only in no-fieldpaths mode; comment in `readContainer` notes missing runtime bucket “should be an error?” (potential silent partial reads).

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/content.go`
- **Purpose:** Namespaced metadata wrapper around backend `content.Store`, including ingest lifecycle, sharing policy, leases, and content GC.
- **Important symbols/config:** `contentStore{shared bool}`; `Writer` path (shared-vs-isolated); `namespacedWriter` with lazy copy-on-write for shared blobs; `validateInfo`, `readInfo/writeInfo`, ingest `expireat`.
- **Dependencies:** backend content interfaces, leases helpers, namespaces, filters, labels, events, bbolt, OCI descriptors/digests.
- **Integration role:** Bridges logical namespace ownership (bolt metadata) with physical blob store; drives content events and marks DB dirty for GC.
- **Risks/study notes:** Concurrency relies on RW lock + DB transactions; commit path does backend+metadata coordination where partial failures can leave cleanup work; shared mode behavior depends on cross-namespace label `containerd.io/namespace.shareable` semantics via `isSharedContent`.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/db.go`
- **Purpose:** Core metadata DB orchestrator: initialization/migrations, store wiring, mutation callbacks, and global GC lifecycle.
- **Important symbols/config:** `schemaVersion="v1"`, `dbVersion=4`; `DB` fields (`wlock`, `dirty`, `dirtySS`, `dirtyCS`, collectors); `Init`, `Update`, `GarbageCollect`.
- **Dependencies:** content/snapshot abstractions, events publisher, `gc` package, boltutil transaction-in-context helper.
- **Integration role:** Root coordinator for all metadata components; serializes write-vs-GC behavior and triggers backend cleanup/event publish after commit.
- **Risks/study notes:** GC has multi-phase async cleanup; metadata removal commits before backend cleanup completion. Locking strategy is subtle (`wlock` + internal component locks) and critical for consistency/performance.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/gc.go`
- **Purpose:** Defines metadata GC graph model, root/reference discovery, and removal behavior.
- **Important symbols/config:** Resource enums (`ResourceContent`, `ResourceSnapshot`, etc.); GC labels (`containerd.io/gc.*`); `gcContext` with `scanRoots`, `references`, `scanAll`, `remove`; flat-lease resource variants.
- **Dependencies:** `pkg/gc` tricolor traversal, bbolt, logging, events types.
- **Integration role:** Supplies mark/sweep primitives used by `DB.GarbageCollect`; also supports custom collectible resource collectors.
- **Risks/study notes:** Label parsing drives reachability, so malformed/incorrect labels can retain or collect unexpectedly; back-reference handling adds complexity and deserves focused tests.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/images.go`
- **Purpose:** Implements `images.Store` in bolt metadata with filtering, validation, optional target-checked delete, and events.
- **Important symbols/config:** `imageStore`; `validateImage/validateTarget`; fieldpath update support (`labels.*`, `annotations.*`, `target` as unit); `encodeInt`.
- **Dependencies:** OCI descriptor/digest, namespaces, labels, filters, epoch override, lease helpers, errdefs.
- **Integration role:** Maintains image records that reference content digests (via `target`) and are GC roots unless expired/leased rules say otherwise.
- **Risks/study notes:** Create discards caller-provided `CreatedAt`; update without fieldpaths replaces full object (except preserved `CreatedAt`) which can unintentionally drop fields if caller sends partial data.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/leases.go`
- **Purpose:** Implements `leases.Manager` plus internal helpers for attaching snapshots/content/ingests/images to contextual leases.
- **Important symbols/config:** `leaseManager` CRUD; `AddResource/DeleteResource/ListResources`; helper funcs `add/remove{Snapshot,Content,Ingest,Image}Lease`; `parseLeaseResource`.
- **Dependencies:** leases API, namespaces, bbolt, digest parsing, filters.
- **Integration role:** Lease links are key GC roots and protect resources during operations (pull/commit/snapshot workflows).
- **Risks/study notes:** Helper funcs panic if namespace missing (assumes upstream `NamespaceRequired` already called); image leasing only auto-applies when image has GC-expire label.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/migrations.go`
- **Purpose:** Defines ordered DB migrations to reach current schema/db version.
- **Important symbols/config:** `migrations` list (`v1.1` add child links, `v1.2` ingest migration, `v1.3` no-op, `v1.4` sandbox migration); migration helpers.
- **Dependencies:** bbolt and bucket constants.
- **Integration role:** Executed by `DB.Init` to safely evolve persisted metadata layout.
- **Risks/study notes:** Ordering is mandatory; `migrateSandboxes` deletes old root buckets after copy, so interruption/failure handling is critical (transactional, but still high-impact logic).

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/namespaces.go`
- **Purpose:** Bolt-backed `namespaces.Store` for namespace CRUD and labels.
- **Important symbols/config:** `namespaceStore` bound to a tx; `Create`, `Labels`, `SetLabel`, `List`, `Delete`; emptiness check via `listNs`.
- **Dependencies:** identifiers and label validation packages, bbolt, errdefs.
- **Integration role:** Manages top-level namespace buckets under `v1`, enforcing “namespace must be empty” before delete.
- **Risks/study notes:** `Delete` emptiness check currently covers images/blobs/containers/snapshots, not all object kinds (leases/sandboxes), so “empty” definition is intentionally scoped by this implementation.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/sandbox.go`
- **Purpose:** Implements sandbox metadata store (`api.Store`) with CRUD, field-mask updates, validation, and tracing spans.
- **Important symbols/config:** `sandboxStore`; `write/read/validate`; default mutable fields on full update: `labels`, `extensions`, `spec`, `runtime`; runtime name immutable on full replace.
- **Dependencies:** sandbox API, `boltutil`, namespaces, identifiers, filters, typeurl Any, bbolt/errdefs/tracing.
- **Integration role:** Persists sandbox records in `sandboxes` bucket; participates in filtering and GC label-ref scanning via labels.
- **Risks/study notes:** Validation only checks ID and non-zero timestamps (not spec/runtime completeness), so semantic validation may be deferred to higher layers.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/metadata/snapshot.go`
- **Purpose:** Namespaced metadata proxy for backend snapshotter with key indirection, metadata persistence, lease linkage, and snapshot GC.
- **Important symbols/config:** `snapshotter` wrapper; `createKey/getKey/resolveKey`; `createSnapshot`, `Commit`, `Remove`, `Walk`, `garbageCollect`; inherited label handling (`containerd.io/snapshot/`), target-ref label.
- **Dependencies:** snapshots API, mounts, `boltutil`, namespaces, labels, filters, events, errdefs/logging.
- **Integration role:** Keeps metadata and backend snapshot state aligned; maps user keys to backend unique keys and feeds DB dirty flags for later cleanup.
- **Risks/study notes:** Several operations call backend inside DB transaction to reduce divergence but increase lock hold time; if tx fails after backend success, code logs inconsistency and may require manual cleanup.

