# Research: sources/virtualization-containers/moby/daemon/libnetwork/datastore/datastore_test.go

Source group: `group-032517-253a095a9e7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `cache.go`
- **Purpose**: In-memory, per-prefix object cache over `store.Store`, with lazy hydration from persistent KV and basic optimistic checks for skip-persistence objects.
- **Important symbols/config**:
  - `type cache { mu, kmm, ds }`: `kmm` is `map[prefix]map[fullKey]KVObject`.
  - `kmap(kvObject)`: lazy-loads one prefix from `ds.List`, converts KV pairs via `New()+SetValue()`, sets `LastIndex`, then publishes map with race-winner logic.
  - `add/del(..., atomic bool)`: optional index check/increment path used when `Skip()==true`.
  - `get`: reads cached object then `CopyTo` caller object.
  - `list`: returns slice of cached `KVObject` values.
- **Dependencies**: `internal/kvstore.Store` (`List`, errors), `datastore.Key`, `KVObject` contract (`New`, `SetValue`, `SetIndex`, `CopyTo`, etc.).
- **Integration role**: Shared by `Store` methods in `datastore.go` to avoid repeated backend reads and keep a coherent in-process view.
- **Risks**:
  - `list()` returns underlying object references (no deep copy), so callers can mutate cached state outside lock.
  - Cache is never invalidated from external writers; assumes single-writer domain or higher-level coordination.
  - `kmap` lock choreography is correct for race-fill, but loading occurs outside lock; stale read window is expected design.
- **Study notes**:
  - `ErrKeyNotFound` on initial `List` is treated as empty prefix, not failure.
  - For persisted objects (`Skip()==false`), index authority is backend (`AtomicPut/Delete`); for skipped objects, cache emulates sequencing.

## `datastore.go`
- **Purpose**: Public datastore facade combining backend KV store and in-memory cache; defines object interface and atomic CRUD semantics.
- **Important symbols/config**:
  - `KVObject` interface: keying, serialization, index/version tracking, skip-persist flag, cloning/copying.
  - `rootChain = ["docker","network","v1.0"]` and `Key(...)`: canonical path builder with trailing slash.
  - `New(dir,bucket)`: initializes BoltDB-backed store (`local-kv.db`) and cache.
  - `PutObjectAtomic`: validates object/value, uses backend `AtomicPut` when not skipped, updates index, then updates cache.
  - `DeleteObject` vs `DeleteObjectAtomic`: non-atomic vs optimistic-lock delete.
  - `Map`/`iterateKVPairsFromStore`: direct backend iteration helper (with `ensureParent`).
- **Dependencies**: `internal/kvstore` abstractions/errors, `boltdb` backend, `types.InvalidParameterErrorf`, `cache` module.
- **Integration role**: Core libnetwork persistence layer for network/endpoint-like objects, bridging object models to KV primitives.
- **Risks**:
  - Coarse `Store.mu` serializes most operations; simple correctness, but potential contention under high concurrency.
  - Error mapping only translates `store.ErrKeyExists` to `ErrKeyModified`; backend implementations returning different conflict errors may leak inconsistent behavior.
  - `Key` trailing slash convention must match all producers/consumers; mismatch can create duplicate logical paths.
- **Study notes**:
  - `kvObject.Value()==nil` is rejected for `PutObjectAtomic`; object implementations must return bytes when persistable.
  - `Skip()==true` still participates in cache and optimistic checks, enabling non-persistent but versioned state.

## `datastore_test.go`
- **Purpose**: Unit tests and fixtures for key format, atomic update flow, and `KVObject` behavior through the cache/store facade.
- **Important symbols/config**:
  - `NewTestDataStore()` wires `Store` to `NewMockStore()` + `newCache`.
  - `TestKey` validates exact key string (`docker/network/v1.0/.../`).
  - `TestKVObjectFlatKey` and `TestAtomicKVObjectFlatKey` validate put/get/update/index progression for `dummyObject`.
  - `dummyObject` implements full `KVObject` surface; `ReturnValue` gates `Value()` nil vs JSON.
  - `CopyTo` path uses serialized value + index transfer (mirrors real cache `get` behavior).
- **Dependencies**: `gotest.tools/assert`, `options.Generic`, local `MockStore`.
- **Integration role**: Documents expected datastore contract for object authors (keying, exists/index semantics, value serialization).
- **Risks/gaps**:
  - Conflict/error-path tests are thin (stale index failures, delete conflict mapping, list/map behaviors not deeply covered).
  - `dummyObject` custom JSON excludes some fields; useful for test focus but can hide interface misuse in richer objects.
- **Study notes**:
  - Commented intent clarifies that `GetObject` lookup depends strictly on `KVObject.Key()`.
  - `SetIndex` doubles as “mark exists”; this is an implicit contract across implementation and tests.

## `mockstore_test.go`
- **Purpose**: In-memory `store.Store` test double for datastore tests, with simple index increments and prefix listing.
- **Important symbols/config**:
  - `MockStore.db map[string]*MockData` (`Data`, `Index`).
  - `Put`: upsert + index increment.
  - `List(prefix)`: prefix scan; empty result returns `store.ErrKeyNotFound`.
  - `AtomicPut/AtomicDelete`: checks expected previous index and mutates/deletes.
- **Dependencies**: `internal/kvstore` types/errors, `types.InvalidParameterErrorf`, `strings.HasPrefix`.
- **Integration role**: Enables deterministic unit tests without BoltDB or external KV backend.
- **Risks**:
  - Conflict failures use `types.InvalidParameterErrorf`, not `store.ErrKeyExists`; this diverges from datastore’s conflict translation path and can mask mapping regressions.
  - No locking; unsafe for concurrent test usage.
  - Simplified semantics (no backend-specific guarantees, ordering, transactions).
- **Study notes**:
  - Useful for happy-path and basic optimistic-version logic, but not authoritative for backend error taxonomy/comparative behavior.

