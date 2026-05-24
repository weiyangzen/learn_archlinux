# Research: sources/virtualization-containers/containerd/vendor/github.com/golang/groupcache/lru/lru.go

Source group: `group-028874-f21e40f69971`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/golang/groupcache/lru/lru.go`

### Purpose
Implements a minimal in-memory LRU cache used by vendored `groupcache` code: fixed-capacity (or unbounded) key/value storage with recency tracking and oldest-entry eviction.

### Important symbols and configuration
- `type Cache struct`
  - `MaxEntries int`: capacity limit; `0` means unbounded/no automatic eviction.
  - `OnEvicted func(key Key, value interface{})`: optional callback on removals and clear.
  - `ll *list.List`: doubly-linked list for recency ordering (front = most recent, back = oldest).
  - `cache map[interface{}]*list.Element`: O(1) key lookup to list node.
- `type Key interface{}`: keys must be comparable at runtime because they are map keys.
- `New(maxEntries int) *Cache`: constructor.
- `Add(key, value)`: insert/update, move hit to front, evict oldest if over `MaxEntries`.
- `Get(key)`: lookup and refresh recency on hit.
- `Remove(key)`, `RemoveOldest()`, `Len()`, `Clear()`: cache management ops.
- Internal `removeElement`: single path for deletion + callback invocation.

### Dependencies
- Standard library only: `container/list`.
- No external runtime dependencies in this file.

### Integration role
- Vendored utility inside containerd’s dependency tree (`groupcache/lru`).
- Provides a reusable eviction primitive likely consumed by higher-level caches in groupcache-adjacent code.
- Explicitly **not concurrency-safe**; callers must add synchronization if shared across goroutines.

### Risks and edge cases
- Thread safety: unsynchronized concurrent access can corrupt map/list state.
- `Key` comparability is unchecked at compile time; non-comparable keys panic when used in map operations.
- `OnEvicted` callback runs inline during mutation; slow or re-entrant callbacks can impact latency or cause subtle behavior if they touch the same cache externally.
- `Clear()` sets `ll` and `cache` to `nil`; methods defensively reinitialize (`Add`) or return empty (`Get`, `Len`), so lifecycle is intentional but may surprise callers expecting persistent struct internals.
- `MaxEntries == 0` can grow without bound if caller does not manually evict.

### Study notes
- Data-structure pattern is canonical Go LRU: hashmap for addressability + linked list for recency order.
- Recency updates happen on both `Get` and existing-key `Add`.
- Eviction order is strictly least-recently-used via list tail (`Back()`).
- Good candidate to wrap with `sync.Mutex` in consumers needing concurrent use.

