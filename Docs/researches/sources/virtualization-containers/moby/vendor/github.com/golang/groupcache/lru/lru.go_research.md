# Research: sources/virtualization-containers/moby/vendor/github.com/golang/groupcache/lru/lru.go

Source group: `group-033403-69603cfc45fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/golang/groupcache/lru/lru.go`

### Purpose
Implements a small, generic in-memory LRU cache for Go (`groupcache/lru`), with optional eviction callback support. It is explicitly **not concurrency-safe**.

### Important symbols / configuration
- `type Cache`
  - `MaxEntries int`: capacity limit; `0` means unbounded (caller-managed eviction).
  - `OnEvicted func(key Key, value interface{})`: optional hook when an item is removed.
  - Internal state:
    - `ll *list.List`: recency ordering (`Front` = newest, `Back` = oldest).
    - `cache map[interface{}]*list.Element`: key → list node.
- `type Key interface{}`
  - Must be usable as a Go map key (comparable), or map operations will fail.
- `type entry { key Key; value interface{} }`
  - Payload stored in list nodes.

### Core behavior
- `New(maxEntries)` initializes list+map.
- `Add(key, value)`
  - Update existing key: move to front + replace value.
  - New key: push front; evict oldest if over `MaxEntries`.
- `Get(key)` returns value and marks as most-recently-used.
- `Remove(key)`, `RemoveOldest()`, `Len()`, `Clear()`.
- `Clear()` triggers `OnEvicted` for all entries, then nils internal structures.
- Zero-value resilience: `Add` lazily initializes `ll`/`cache` if nil.

### Dependencies
- Only Go stdlib `container/list`.

### Integration role
Vendored utility likely used by higher-level caching paths in Moby/groupcache-related code where lightweight O(1) LRU behavior is needed without external dependencies.

### Risks / caveats
- No locking: unsafe for concurrent goroutines without external synchronization.
- `MaxEntries == 0` can cause unbounded growth if caller never evicts.
- `OnEvicted` runs inline during mutation; slow/reentrant callbacks can affect latency or behavior.
- `Clear()` iteration uses map order (non-deterministic callback order).

### Study notes
- Typical LRU design: hashmap + doubly linked list gives near O(1) add/get/remove/evict.
- `Get` mutates recency state (not read-only semantically).
- API is intentionally minimal; no TTL/size-bytes logic, only entry-count policy.

