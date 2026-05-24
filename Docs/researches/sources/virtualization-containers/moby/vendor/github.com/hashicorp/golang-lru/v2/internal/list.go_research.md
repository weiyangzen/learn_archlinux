# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/v2/internal/list.go

Source group: `group-033492-2169a60a2e0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/v2/internal/list.go`

**Purpose**
Implements a generic, intrusive doubly-linked LRU list (`LruList[K,V]`) with O(1) insert/remove/move operations, including optional per-entry expiration metadata.

**Important symbols / behavior**
- `Entry[K,V]`: node type with `Key`, `Value`, linkage (`next`, `prev`, `list`), and expiration fields (`ExpiresAt`, `ExpireBucket`).
- `LruList[K,V]`: list container using a sentinel `root` node in a circular ring; `len` excludes sentinel.
- `Init`, `NewList`, `lazyInit`: ensure zero-value list can be used safely.
- `PushFront` / `PushFrontExpirable`: insert newest/recent entries at front.
- `Back`: returns least-recent end (tail).
- `MoveToFront`: marks entry as recently used.
- `Remove`: detaches entry, clears pointers to help GC, returns stored value.
- `PrevEntry`: safe previous-node accessor that hides sentinel.

**Dependencies**
- Standard library only: `time` for `ExpiresAt`.
- No external synchronization primitives.

**Integration role**
Internal core data structure for `golang-lru/v2`: higher cache layers can map keys to `Entry` pointers and use this list to maintain recency order and expiration bookkeeping.

**Risks / edge cases**
- Not thread-safe; callers must provide locking if shared across goroutines.
- `Remove` assumes valid membership; removing an invalid/nil entry can panic.
- `MoveToFront` guards list ownership but still assumes non-nil entry.
- Expiration semantics are storage-only here; cleanup policy must be enforced by higher layers.
- `ExpireBucket` lifecycle is external; stale bucket metadata is possible if callers mismanage updates.

**Study notes**
- Core invariant: when initialized, `root.next`/`root.prev` always form a ring; empty list points both to `&root`.
- Recency policy mapping: front = MRU, back = LRU.
- This is intrusive list design (entry stores links), optimized for cache operations and stable O(1) moves.

