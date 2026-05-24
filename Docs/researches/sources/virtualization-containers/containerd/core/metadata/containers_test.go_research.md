# Research: sources/virtualization-containers/containerd/core/metadata/containers_test.go

Source group: `group-028386-27ca12c4587c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/metadata/adaptors.go`
- **Purpose:** Converts metadata objects (`images.Image`, `containers.Container`, `content.Status`, `leases.Lease`, `snapshots.Info`, `sandbox.Sandbox`) into `filters.Adaptor` views used by list/filter APIs.
- **Important symbols:** `adaptImage`, `adaptContainer`, `adaptContentStatus`, `adaptLease`, `adaptSnapshot`, `adaptSandbox`, `checkMap`.
- **Dependencies:** `pkg/filters`, core object packages, `strings.Join` for map-key paths.
- **Integration role:** Shared filter bridge for store `List`/`Walk` methods across metadata resources.
- **Risks:** `o.(T)` type assertions panic on wrong caller type; dotted label keys rely joined path semantics and can be ambiguous.
- **Study notes:** Snapshot `kind` is normalized to strings (`active/view/committed`), and unsupported fields quietly return `( "", false )`.

### `sources/virtualization-containers/containerd/core/metadata/bolt.go`
- **Purpose:** Transaction adapter layer that reuses a tx from context when present, otherwise opens a DB transaction.
- **Important symbols:** `Transactor`, `view`, `update`.
- **Dependencies:** `boltutil.Transaction(ctx)`, `bbolt`, `errbolt.ErrTxNotWritable`.
- **Integration role:** Core transaction entrypoint used by all stores for consistent nested-tx behavior.
- **Risks:** `update` fails if contextual tx is read-only; callers must propagate context correctly.
- **Study notes:** This pattern avoids opening nested Bolt tx and enables tests/compound ops via injected tx.

### `sources/virtualization-containers/containerd/core/metadata/buckets.go`
- **Purpose:** Declares bucket keys, schema layout docs, and helper functions for bucket path creation/get.
- **Important symbols:** `bucketKey*` constants, `getBucket`, `createBucketIfNotExists`, per-resource path helpers.
- **Dependencies:** `bbolt`, `go-digest`.
- **Integration role:** Single source of truth for metadata DB key paths and object storage locations.
- **Risks:** Any key mismatch breaks persistence compatibility; `createBlobBucket` intentionally errors on duplicate digest bucket.
- **Study notes:** Schema doc is extensive and should be kept aligned with migrations and runtime helpers.

### `sources/virtualization-containers/containerd/core/metadata/compare_test.go`
- **Purpose:** Test comparison helpers for complex structs containing typed nils, timestamps, and protobuf `Any`.
- **Important symbols:** `isNil`, `compareNil`, `ignoreTime`, `compareAny`.
- **Dependencies:** `go-cmp`, `typeurl.Any`, `reflect`, `bytes`.
- **Integration role:** Reused in metadata tests to avoid false negatives from timestamp churn/typed-nil mismatch.
- **Risks:** `compareAny` compares raw bytes + type URL only; semantic equivalence beyond bytes is not considered.
- **Study notes:** `ignoreTime` is defined but only useful where explicitly passed to `cmp.Equal`.

### `sources/virtualization-containers/containerd/core/metadata/containers.go`
- **Purpose:** Bolt-backed `containers.Store` implementation (CRUD, filtered list, validation, serialization).
- **Important symbols:** `containerStore`, `NewContainerStore`, `Get/List/Create/Update/Delete`, `validateContainer`, `readContainer`, `writeContainer`.
- **Dependencies:** namespaces, filters, boltutil (labels/timestamps/extensions/Any), tracing, errdefs.
- **Integration role:** Persists container metadata and links to snapshot metadata (`Snapshotter/SnapshotKey`), contributes GC dirty flag on delete.
- **Risks:** Field-mask behavior is strict and easy to misuse (`snapshotkey` lowercase path); runtime bucket missing is tolerated in read path; immutable enforcement differs between full replace vs fieldpath update.
- **Study notes:** Full replace only allows mutable subset; `CreatedAt` is preserved on updates, `UpdatedAt` bumped to UTC now.

### `sources/virtualization-containers/containerd/core/metadata/containers_test.go`
- **Purpose:** Validates container list filtering, create/update/delete semantics, field mask behavior, and timestamp invariants.
- **Important symbols:** `TestContainersList`, `TestContainersCreateUpdateDelete`, helpers `checkContainerTimestamps`, `checkContainersEqual`, `testEnv`.
- **Dependencies:** container store, filters parser, typeurl/spec marshaling, cmp options.
- **Integration role:** Regression coverage for mutability rules, per-field updates, label/extension patch semantics.
- **Risks:** Limited concurrency/race coverage; behavior around missing runtime bucket not directly tested.
- **Study notes:** Includes Windows timestamp-resolution exception logic and many negative-path cases.

### `sources/virtualization-containers/containerd/core/metadata/content.go`
- **Purpose:** Namespaced metadata wrapper for content store, including ingest lifecycle, shared/isolated policy, leasing, and content GC.
- **Important symbols:** `contentStore`, `namespacedWriter`, `Writer`, `Commit`, `Abort`, `ListStatuses`, `isSharedContent`, `garbageCollect`.
- **Dependencies:** backend `content.Store`, namespaces, labels, filters, boltutil, lease helpers, event publisher.
- **Integration role:** Coordinates metadata references with backend blob/ingest storage and DB GC marking (`dirty`, `dirtyCS`).
- **Risks:** `isSharedContent` scans all namespaces (scales with namespace count); complex commit path and dual-mode writer (`w==nil` shared shortcut) is subtle; lock/tx interplay is easy to regress.
- **Study notes:** Pre-commit `Sync()` is a lock-hold optimization; ingest expiration defaults to 24h when not leased.

### `sources/virtualization-containers/containerd/core/metadata/content_test.go`
- **Purpose:** End-to-end content behavior tests, including cross-namespace policy suites and lease linkage.
- **Important symbols:** `createContentStore`, `createContentStoreWithPolicy`, `TestContent`, `TestContentLeased`, `TestIngestLeased`.
- **Dependencies:** content testsuite, local content plugin, Bolt DB, lease manager helpers.
- **Integration role:** Verifies metadata wrapper compatibility with standard content tests and policy modes (`shared` vs `isolated`).
- **Risks:** Heavy integration tests, but limited direct stress/concurrency scenarios.
- **Study notes:** Shared-namespace behavior is enabled via namespace label `containerd.io/namespace.shared=true`.

### `sources/virtualization-containers/containerd/core/metadata/db.go`
- **Purpose:** Central metadata DB coordinator: initialization/migrations, store wiring, transactions, GC orchestration, callbacks/events.
- **Important symbols:** `DB`, `NewDB`, `Init`, `Update/View`, `GarbageCollect`, `RegisterCollectibleResource`, `Publisher`.
- **Dependencies:** Bolt transactor, gc package, content/snapshot wrappers, boltutil tx context, events publisher.
- **Integration role:** Owns global write/GC synchronization (`wlock`), dirty tracking, and post-commit cleanup scheduling.
- **Risks:** GC holds write lock through mark/sweep metadata phase; async cleanup/event failures are logged but not surfaced as hard failures.
- **Study notes:** `Init` scans migration list by schema/version and writes `bucketKeyDBVersion` under `v1/version`.

### `sources/virtualization-containers/containerd/core/metadata/db_test.go`
- **Purpose:** Tests DB init, migration correctness, GC collector integration, close behavior, and GC benchmark scaffolding.
- **Important symbols:** `testDB`, `TestInit`, `TestMigrations`, `TestMetadataCollector`, `BenchmarkGarbageCollect`, object creation helpers.
- **Dependencies:** local content store, native snapshotter, boltutil tx injection, gc nodes.
- **Integration role:** Ensures migration array/test parity and verifies end-to-end mark/sweep with real stores.
- **Risks:** Benchmark currently lacks removal phase (not a full realistic GC workload).
- **Study notes:** `TestMigrations` enforces “one test per migration” via length equality check.

### `sources/virtualization-containers/containerd/core/metadata/gc.go`
- **Purpose:** GC graph model and traversal/removal logic for metadata resources, label-based references, backrefs, and conditional refs.
- **Important symbols:** `Resource*` enums, label constants (`gc.root`, `gc.ref.*`, `gc.bref.*`, `gc.expire`, `gc.flat`, conditional labels), `gcContext`, `scanRoots`, `references`, `scanAll`, `remove`, `sendLabelRefs`.
- **Dependencies:** Bolt buckets, `pkg/gc` tricolor reachability, optional external `Collector`s.
- **Integration role:** Core of metadata mark-and-sweep used by `DB.GarbageCollect`.
- **Risks:** High complexity in label parsing and conditional handling; malformed labels are often ignored; in-memory backref/conditional maps can grow with dataset size.
- **Study notes:** Flat leases map to special resource types that suppress deep label-reference traversal.

### `sources/virtualization-containers/containerd/core/metadata/gc_test.go`
- **Purpose:** Unit tests for GC roots, references, removal, flat leases, backrefs, conditional refs, and collectible resources.
- **Important symbols:** `TestGCRoots`, `TestGCRemove`, `TestGCRefs`, `TestCollectibleResources`, `testCollector`, bucket mutation helpers.
- **Dependencies:** raw Bolt bucket setup + gc context APIs.
- **Integration role:** Protects intricate GC semantics and label interpretation behavior.
- **Risks:** Synthetic fixtures are broad but still may not reflect production cardinalities/perf edge cases.
- **Study notes:** Node comparisons are sorted and type-aware; helper functions directly model schema writes.

### `sources/virtualization-containers/containerd/core/metadata/images.go`
- **Purpose:** Bolt-backed `images.Store` with filtering, validation, field-mask updates, deletion guards, and event publishing.
- **Important symbols:** `imageStore`, `Get/List/Create/Update/Delete`, `validateImage`, `validateTarget`, `readImage`, `writeImage`, `encodeInt`.
- **Dependencies:** namespaces, filters, labels, ocispec descriptor, epoch context, boltutil, errdefs/events.
- **Integration role:** Persists image objects and target descriptor metadata used by GC graph and consumers.
- **Risks:** Full update with empty `fieldpaths` replaces entire struct (easy to drop fields unintentionally); partial annotation/label updates depend on map-key presence semantics.
- **Study notes:** Target digest/size/mediaType are strictly validated; create/update timestamps can be deterministic via epoch context.

### `sources/virtualization-containers/containerd/core/metadata/images_test.go`
- **Purpose:** Covers image listing filters and detailed create/update/delete field-mask behaviors.
- **Important symbols:** `TestImagesList`, `TestImagesCreateUpdateDelete`, `imageBase`, timestamp/equality helpers.
- **Dependencies:** image store, filters parser, ocispec descriptors, digest generation.
- **Integration role:** Regression net for mutation semantics (`labels.*`, `annotations.*`, `target` as atomic field).
- **Risks:** Uses `reflect.DeepEqual` (strict); no concurrent mutation coverage.
- **Study notes:** Delete tests include target-digest precondition path via `images.DeleteTarget`.

### `sources/virtualization-containers/containerd/core/metadata/leases.go`
- **Purpose:** Lease lifecycle manager and resource membership tracking in metadata DB.
- **Important symbols:** `leaseManager`, `Create/Delete/List`, `AddResource/DeleteResource/ListResources`, lease helper funcs (`addContentLease`, etc.), `parseLeaseResource`.
- **Dependencies:** namespaces, filters, boltutil labels, digest parse/normalize, errdefs.
- **Integration role:** Protects resources from GC through lease references and mediates lease-scoped automatic links from store operations.
- **Risks:** Resource type parsing intentionally limited; unsupported types return `ErrNotImplemented`; lease-in-context helpers fail if lease bucket missing.
- **Study notes:** Image auto-leasing only applies to expirable images (has `containerd.io/gc.expire` label).

### `sources/virtualization-containers/containerd/core/metadata/leases_test.go`
- **Purpose:** Tests lease CRUD, filter listing, and resource add/list/delete validation.
- **Important symbols:** `TestLeases`, `TestLeasesList`, `TestLeaseResource`.
- **Dependencies:** lease manager, boltutil tx context, errdefs matching.
- **Integration role:** Confirms resource-type parsing contract and lease bucket content layout behavior.
- **Risks:** No stress tests for large lease/resource sets or concurrent updates.
- **Study notes:** Snapshot resource type must be exactly `snapshots/<snapshotter>`.

### `sources/virtualization-containers/containerd/core/metadata/migrations.go`
- **Purpose:** Defines ordered DB migrations and migration functions from older layout revisions.
- **Important symbols:** `migration` struct, `migrations` array, `addChildLinks`, `migrateIngests`, `migrateSandboxes`, `noOpMigration`.
- **Dependencies:** Bolt cursor/bucket APIs.
- **Integration role:** Used by `DB.Init` to upgrade metadata schema incrementally.
- **Risks:** `migrateSandboxes` deletes old root buckets after copy; safe only for expected legacy layout.
- **Study notes:** Latest declared migration is `v1.4`, aligned with `dbVersion = 4`.

### `sources/virtualization-containers/containerd/core/metadata/namespaces.go`
- **Purpose:** Namespace store implementation on a provided tx (create/list/labels/setlabel/delete).
- **Important symbols:** `namespaceStore`, `Create`, `Labels`, `SetLabel`, `List`, `Delete`, `listNs`, `isBucketEmpty`.
- **Dependencies:** identifier validation, label validation, Bolt helpers.
- **Integration role:** Manages namespace buckets under schema root and enforces “delete only when empty.”
- **Risks:** Emptiness check focuses on selected object groups (images/blobs/containers/snapshots); consumers should verify this matches lifecycle expectations.
- **Study notes:** `Labels` on missing namespace returns empty map (not not-found error).

### `sources/virtualization-containers/containerd/core/metadata/namespaces_test.go`
- **Purpose:** Verifies namespace create/delete behavior for empty vs non-empty namespaces.
- **Important symbols:** `TestCreateDelete`.
- **Dependencies:** `testDB`, container store, manual snapshot bucket insertion.
- **Integration role:** Guards delete precondition error messaging and object-type detection path.
- **Risks:** Narrow coverage; only container and snapshot occupancy explicitly tested.
- **Study notes:** Non-empty delete error reports summarized object classes, not concrete object IDs.

### `sources/virtualization-containers/containerd/core/metadata/sandbox.go`
- **Purpose:** Metadata store for sandbox objects (`core/sandbox.Store`) with CRUD, field-mask updates, filtering.
- **Important symbols:** `sandboxStore`, `Create/Update/Get/List/Delete`, `write`, `read`, `validate`.
- **Dependencies:** namespaces, filters, identifiers, tracing, boltutil for labels/extensions/Any/timestamps.
- **Integration role:** Persists sandbox runtime/spec/extensions metadata and exposes it to higher-level sandbox workflows.
- **Risks:** Update overwrite path (`CreateBucketIfNotExists`) may preserve stale subkeys unless boltutil writers clear them; delete does not mark DB dirty (sandboxs are metadata-only, but this assumption should remain explicit).
- **Study notes:** Full update enforces runtime name immutability only in no-fieldpath mode; partial `labels.*` / `extensions.*` patching is supported.

