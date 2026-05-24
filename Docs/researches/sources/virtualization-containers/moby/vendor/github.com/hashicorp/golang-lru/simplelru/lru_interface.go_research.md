# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/simplelru/lru_interface.go

Source group: `group-033490-3f5e6288e3a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/simplelru/lru.go`

### Purpose
Implements a fixed-capacity, **non-thread-safe** LRU cache using a hash map plus doubly-linked list. Supports O(1)-style add/get/remove/contains with eviction of least-recently-used entries.

### Important symbols / configuration
- `type LRU`: core cache state
  - `size int`: max entries target
  - `evictList *list.List`: recency ordering (front=newest, back=oldest)
  - `items map[interface{}]*list.Element`: key -> list node index
  - `onEvict EvictCallback`: optional eviction hook
- `type entry { key, value interface{} }`: payload in each list element.
- `NewLRU(size, onEvict)`: validates `size > 0`, initializes map/list.
- Mutating ops:
  - `Add`: updates existing entries and bumps recency; evicts oldest when over capacity.
  - `Remove`, `RemoveOldest`, `Purge`, `Resize`.
- Read-ish ops:
  - `Get` (bumps recency), `Contains` (no bump), `Peek` (no bump), `GetOldest`, `Keys`, `Len`.
- Internal eviction helpers:
  - `removeOldest`, `removeElement` (also triggers callback).

### Dependencies
- Go stdlib only:
  - `container/list` for recency queue
  - `errors` for constructor validation
- No external synchronization primitives.

### Integration role
Vendored low-level cache primitive likely used by higher-level cache wrappers in `golang-lru` and then by Moby code paths needing bounded in-memory memoization with predictable eviction behavior and optional eviction side effects.

### Risks / edge cases
- **Not thread-safe**: concurrent access needs external locking.
- `Resize(int)` does not validate positive size; allows `size <= 0`, causing immediate eviction on future `Add` and potentially surprising behavior.
- `Get` has a defensive `if ent.Value.(*entry) == nil` branch that should be unreachable under normal invariants; indicates reliance on internal consistency.
- Callback reentrancy risk: `onEvict` executes during mutation; callback side effects must avoid unsafe recursive/cache-cross access patterns unless caller manages it.

### Study notes
- Data structure invariant: every key in `items` must map to exactly one list element whose `entry.key` matches map key.
- Recency semantics:
  - `Get`/`Add(existing)` move to front.
  - Oldest element is always at list back.
- Eviction callback fires for all removal paths (`Purge`, `Remove`, `RemoveOldest`, automatic overflow eviction, shrink via `Resize`).

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/simplelru/lru_interface.go`

### Purpose
Defines `LRUCache` interface contract for the simple LRU implementation, enabling interchangeability/mocking of cache implementations with consistent semantics.

### Important symbols / configuration
- `type LRUCache interface` methods:
  - Core ops: `Add`, `Get`, `Contains`, `Peek`, `Remove`
  - Age-based ops: `RemoveOldest`, `GetOldest`, `Keys`
  - Lifecycle/capacity: `Len`, `Purge`, `Resize`
- Method comments define behavioral guarantees (especially whether recency is updated).

### Dependencies
- No imports; pure interface declaration in same package.

### Integration role
Provides abstraction boundary so callers can depend on behavior, not concrete `LRU` struct. Supports tests and potential alternative backends while preserving API expected by vendored `golang-lru` consumers.

### Risks / edge cases
- Interface itself does not express thread-safety; users may incorrectly assume safe concurrent access if implementation details are hidden.
- Key/value typed as `interface{}`: type assertions are caller responsibility; runtime type errors possible in usage layers.

### Study notes
- Recency contract is explicit:
  - `Get` and `Add` update recency.
  - `Contains` and `Peek` do not.
- This interface mirrors methods in `lru.go`, so `*LRU` is intended to satisfy it directly.

