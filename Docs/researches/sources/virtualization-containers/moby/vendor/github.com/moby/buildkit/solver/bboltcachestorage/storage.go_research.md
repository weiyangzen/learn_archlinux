# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/bboltcachestorage/storage.go

Source group: `group-033612-9eecd2871099`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/bboltcachestorage/storage.go`

**Purpose**
- Implements a BoltDB-backed cache metadata store for BuildKit solver state.
- Persists cache results, forward links, reverse links, and reverse index by `resultID`.
- Supports lookup/walk operations plus garbage-collection-style cleanup when results are released.

**Important symbols / configuration**
- Buckets:
- `_result`: `id -> (resultID -> JSON solver.CacheResult)`
- `_links`: `id -> (JSON(link)+"@"+target -> empty value)`
- `_byresult`: `resultID -> (id -> empty value)`
- `_backlinks`: `target -> (sourceID -> empty value)`
- `NewStore` uses `boltutil.SafeOpen(..., 0600, &bolt.Options{NoSync: true})` and eagerly creates top-level buckets.
- `AddResult` ensures `_links/id` exists even before any links are added.
- Link key encoding is delimiter-based (`@`) over concatenated bytes.
- `WalkLinksAll` / `WalkBacklinks` rewrite `link.Digest` to include output (`digest@output`), and backlinks also normalize `Output = 0`.

**Dependencies**
- BuildKit types/interfaces: `solver.CacheResult`, `solver.CacheInfoLink`, `solver.ErrNotFound`.
- DB abstraction + Bolt helpers: `db.DB`, `boltutil.SafeOpen`, `go.etcd.io/bbolt`.
- Serialization + IDs: `encoding/json`, `opencontainers/go-digest`, `pkg/errors`.

**Integration role**
- Acts as the solver cache graph persistence layer: nodes (`id`), attached results, directed links, reverse traversal, and release-time pruning.
- `Release` and `emptyBranchWithParents` coordinate structural cleanup across `_result`, `_links`, `_byresult`, `_backlinks`.
- Read APIs snapshot data in-memory first, then invoke callbacks outside transactions (reduces lock duration and reentrancy issues).

**Risks / edge cases**
- `NoSync: true` improves speed but increases crash/power-loss durability risk.
- Link key parsing assumes exactly one `@`; if serialized link bytes or target IDs contain `@`, parsing fails (`invalid key`).
- Recursive cleanup (`emptyBranchWithParents`) can be deep on large graphs.
- Some deletions intentionally ignore errors (final bucket deletes), which can hide cleanup failures.
- `WalkIDsByResult` iterates a map, so callback order is nondeterministic.
- `Exists` checks only `_links/id` bucket presence, not whether `_result/id` has entries.

**Study notes**
- Data model is a bidirectional graph index optimized for traversal and pruning, not just key-value result storage.
- The code avoids mutating Bolt buckets while iterating by collecting keys first in at least one hot path (bbolt safety pattern).
- Digest/output normalization indicates backend-compat concerns where output index may not be stored separately.

