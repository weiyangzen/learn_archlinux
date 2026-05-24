# Research: sources/virtualization-containers/containerd/vendor/github.com/tchap/go-patricia/v2/patricia/patricia.go

Source group: `group-028983-90ef2dbd1acf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tchap/go-patricia/v2/patricia/children.go`

### Purpose
Implements the `childList` abstraction used by trie nodes to store/look up children by first byte of each child prefix, with two storage modes:
- `sparseChildList`: compact for few children.
- `denseChildList`: array-indexed by byte range for faster lookup when child fanout grows.

### Important symbols / configuration
- `type childList interface`: required operations (`add`, `remove`, `next`, `walk`, `clone`, etc.).
- `newSparseChildList(maxChildrenPerSparseNode int)`: capacity threshold for sparse nodes.
- `newDenseChildList(list *sparseChildList, child *Trie)`: conversion path when sparse capacity is exceeded.
- `tries` + `sort.Interface`: alphabetical traversal support in sparse mode.
- `denseChildList.{min,max,headIndex,numChildren}`: byte-range indexing and compact head access for single-child operations.

### Dependencies
- Standard lib: `fmt`, `io`, `sort`.
- Internal dependency on `Trie`, `Prefix`, `VisitorFunc`, `SkipSubtree` from the same package.

### Integration role
This is the performance-critical child-storage backend for `Trie` operations in `patricia.go`:
- `put/find/delete` use `next/add/remove/replace`.
- traversal APIs (`Visit*`) use `walk`.
- compaction uses `head()`/`length()`.

### Risks / edge cases
- Multiple methods panic on structural inconsistency (`remove` missing child, dense collision, prefix mismatch in `replace`).
- `sparseChildList.walk` sorts children on every walk (deterministic order, but repeated O(k log k) work and mutates ordering).
- `denseChildList` can allocate large slices when byte range is wide but sparse in occupancy.
- Assumes non-empty `child.prefix` (uses `prefix[0]` frequently).

### Study notes
- Sparse mode optimizes memory for low fanout; dense mode optimizes lookup speed.
- Traversal order differs by representation internals but is normalized to lexicographic child prefix order.
- Clone is deep for trie structure, shallow for stored `Item` payloads (by design in caller).

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tchap/go-patricia/v2/patricia/patricia.go`

### Purpose
Core Patricia trie implementation with configurable node-splitting and child-storage behavior. Supports insert/set/get/match, prefix/subtree visits, and deletion with post-delete compaction.

### Important symbols / configuration
- `Trie` fields:
  - `prefix Prefix`, `item Item`
  - `maxPrefixPerNode` (node chunk size)
  - `maxChildrenPerSparseNode` (sparse→dense threshold)
  - `children childList`
- Defaults:
  - `DefaultMaxPrefixPerNode = 10`
  - `DefaultMaxChildrenPerSparseNode = 8`
- Options:
  - `MaxPrefixPerNode(int)`
  - `MaxChildrenPerSparseNode(int)`
- APIs:
  - mutation: `Insert`, `Set`, `Delete`, `DeleteSubtree`
  - query: `Get`, `Match`, `MatchSubtree`, `Visit`, `VisitSubtree`, `VisitPrefixes`
  - copy/debug: `Clone`, `dump`, `print`
- Sentinels/errors:
  - `SkipSubtree`
  - `ErrNilPrefix`

### Dependencies
- Standard lib: `bytes`, `errors`, `fmt`, `io`, `strings`.
- Internal dependency on `childList` implementations in `children.go`.

### Integration role
Provides the package’s public trie behavior; `children.go` is its storage engine. In this vendored context, this module is a reusable prefix-index primitive likely consumed by higher-level containerd/vendor components needing prefix matching/traversal.

### Risks / edge cases
- Not thread-safe (explicitly documented).
- `Get`/`Match` ambiguity when stored item can be `nil` (documented caveat).
- Many methods panic on `nil` key/prefix (`ErrNilPrefix`) instead of returning errors.
- `Delete`/compaction logic is subtle; correctness depends on path tracking and child invariants.
- `reset()` uses `newSparseChildList(trie.maxPrefixPerNode)` instead of `maxChildrenPerSparseNode`; this looks inconsistent with constructor behavior and may be a bug/typo affecting child-capacity policy after reset.
- `VisitSubtree` appends `leftover` to input prefix before walking; relies on `findSubtree` contract and can be non-obvious when subtree root only partially matches target node prefix.

### Study notes
- `put` has three key control paths: exact insert, split existing node, append chained children.
- `compact` only merges parent+single-child when both items are nil and combined prefix length fits limit.
- `findSubtree` vs `findSubtreePath`: path version exists specifically to support delete/ancestor rewiring.
- Traversal is pre-order for item-bearing nodes, with subtree skipping via `SkipSubtree`.

