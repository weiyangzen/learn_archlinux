# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/v1/cachestorage.go

Source group: `group-033543-ee53bc35d891`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/v1/cachestorage.go`

- **Purpose**
  - Builds immutable in-memory storage views (`solver.CacheKeyStorage`, `solver.CacheResultStorage`) from `CacheChains` for remote cache import.
  - Indexes by cache key ID, by `*item`, and by computed remote-result ID.

- **Important symbols / behavior**
  - `NewCacheKeyStorage`: computes item IDs, walks leaves, populates link/result indexes.
  - `addItemToStorage`: recursive graph load with loop guard (`visited`) and per-item dedupe.
  - `cacheKeyStorage` methods: traversal/query (`Walk`, `WalkResults`, `WalkLinks*`, `WalkIDsByResult`, `HasLink`).
  - `cacheResultStorage` methods: load materialized worker refs via `worker.Worker.FromRemote`.
  - `remoteID(*solver.Remote)`: unstable hash over descriptor digests (explicitly documented as not stable).

- **Dependencies**
  - BuildKit solver/session/worker types, compression filtering (`util/compression`), OCI digest package.
  - Relies on `item`, `nlink`, `outputKey`, `isSubRemote`, `walkAllResults` from sibling files.

- **Integration role**
  - Bridge between parsed cache graph and solver runtime lookup/loading.
  - `LoadWithParents` reconstructs a result set for the selected remote plus compatible parent/sub-remotes.

- **Risks / edge cases**
  - `Load` dereferences `item.results` without nil-check after `byResultID`; potential panic if result missing.
  - `WalkBacklinks` is full scan (`O(nodes*links)`), may be expensive on large graphs.
  - `AddResult`, `Release`, `AddLink` are no-ops (import side is immutable), so callers must not expect mutation.

- **Study notes**
  - Understand link key normalization: `WalkLinks`/`HasLink` use `outputKey(link.Digest, int(link.Output))`.
  - Distinguish “result ID” (remote-derived hash) vs cache key ID (`item.computeID`).

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/v1/chains.go`

- **Purpose**
  - Defines cache-chain graph model (`CacheChains`, `item`) and implements `solver.CacheExporterTarget`.
  - Handles adding records/dependencies, deduping/merging nodes, and marshalling entry points.

- **Important symbols / behavior**
  - `CacheChains.Add`: core graph insertion; validates deps, intersects candidate children, merges duplicate matches.
  - `item.addChild`: stores forward child edges and reverse parent links.
  - `item.computeID`: derives deterministic-ish ID from digest + parent links.
  - `item.bestResult`: picks newest (`CreatedAt`) result.
  - `Marshal`: traverses leaves, marshals graph into typed cache config + descriptor provider.

- **Dependencies**
  - Uses `cache/remotecache/v1/types` schema, containerd content interfaces, `xxhash`, Go `unique` handles for link keys.
  - Cooperates with `marshalItem/sortConfig` in `utils.go`.

- **Integration role**
  - Primary mutable builder during import parsing/export assembly.
  - Produces normalized graph consumed by storage layer (`cachestorage.go`).

- **Risks / edge cases**
  - `item.computeID` iterates maps (`parents` link maps) without explicit sort; claimed deterministic ID may depend on Go map iteration order.
  - `item.addResult` dedupe logic appears weak: same `CreatedAt` and descriptor count can be treated as duplicate even when descriptor digests differ.
  - Merge path rewrites parent pointers across nodes; correctness depends on careful pointer graph consistency.

- **Study notes**
  - `children` keyed by `unique.Make(linkv2{selector,index,digest})` encodes edge semantics compactly.
  - `walkChildren` vs `walkAllResults`: opposite traversal directions (down children vs up parents).

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/v1/parse.go`

- **Purpose**
  - Parses serialized cache config JSON into graph records and pushes them into a `solver.CacheExporterTarget` (typically `CacheChains`).

- **Important symbols / behavior**
  - `Parse`/`ParseConfig`: JSON decode + iterative record reconstruction.
  - `parseRecord`: recursive record load with loop sentinel (`cache[idx]=nil`), reconstructs links/results/chained results.
  - `getRemoteChain`: recursively rebuilds layer parent chain into `solver.Remote` descriptors/provider.

- **Dependencies**
  - Cache config schema (`types`), solver types, `contentutil.NewMultiProvider`, OCI descriptors.

- **Integration role**
  - Import entrypoint: converts on-disk/registry cache config into in-memory chain graph.
  - Best-effort behavior for missing blobs/provider entries (drops specific results instead of hard-failing in some paths).

- **Risks / edge cases**
  - Strict failures for structural corruption (invalid indexes, empty inputs, loops).
  - Missing provider data can silently remove results (`remote=nil` paths), reducing hit rate without explicit warning.

- **Study notes**
  - Two result encodings are supported: single `LayerIndex` chain and `ChainedResults.LayerIndexes`.
  - Recursive cache map doubles as cycle detection and memoization.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/v1/utils.go`

- **Purpose**
  - Utility layer for deterministic config ordering, record/layer marshaling, link key helpers, and remote prefix matching.

- **Important symbols / behavior**
  - `sortConfig`: reorders layers/records deterministically, remaps all cross-index references.
  - `marshalState`: accumulates layers, records, descriptors, and index maps.
  - `marshalRemote`: recursively interns remote descriptor chains into `CacheLayer` list.
  - `marshalItem`: recursively emits `CacheRecord`; includes only `bestResult`.
  - `isSubRemote`: checks descriptor-prefix relation.

- **Dependencies**
  - `cmp/slices/sort`, containerd errdefs, cache config schema, solver remote types.

- **Integration role**
  - Canonicalization path before export (stable digest/content-addressable storage behavior).
  - Shared helpers used by both storage lookup (`outputKey`, `nlink` users) and marshal flow.

- **Risks / edge cases**
  - `marshalRemote` returns empty string on provider `Info` errors (except `NotImplemented`), which can silently omit results.
  - Descriptor provider map keyed only by descriptor digest; multiple providers for same digest collapse to last write.
  - `marshalItem` exports only one chosen result (`bestResult`), potentially discarding older alternatives.

- **Study notes**
  - `outputKey(digest, idx)` encodes output slot into digest-space; this is central to link lookup compatibility.
  - `sortConfig` is critical for reproducible cache manifests across runs.

