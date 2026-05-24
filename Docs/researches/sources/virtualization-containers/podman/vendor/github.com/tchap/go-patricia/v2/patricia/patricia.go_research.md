# Research: sources/virtualization-containers/podman/vendor/github.com/tchap/go-patricia/v2/patricia/patricia.go

Source group: `group-035504-6c2753cfb65b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/tchap/go-patricia/v2/patricia/children.go`

### Purpose
Implements the child-node storage layer for Patricia trie nodes, abstracted behind `childList`. It provides two representations:
- `sparseChildList`: compact slice-backed storage for low branching factors.
- `denseChildList`: byte-range indexed array for faster lookup when branching grows.

### Important Symbols / Configuration
- `type childList interface`: contract used by `Trie` for child operations (`add/remove/next/walk/clone/...`).
- `newSparseChildList(maxChildrenPerSparseNode int)`: initial representation tuned by capacity.
- `newDenseChildList(list *sparseChildList, child *Trie)`: one-way conversion when sparse capacity is exceeded.
- `tries` + `sort.Interface`: supports deterministic lexical traversal order in sparse mode.
- `headIndex` in `denseChildList`: tracks first non-nil child for fast `head()` / clone scanning.

### Dependencies
- Internal dependency on `Trie`, `Prefix`, `VisitorFunc`, and `SkipSubtree`.
- Standard libs: `sort` (ordered walk for sparse), `fmt` (panic mismatch errors), `io` (debug print).

### Integration Role
This file is a performance-critical backend for traversal and lookup behavior used by higher-level trie operations in `patricia.go` (`put`, `findSubtree`, `walk`, deletion compaction paths). It hides representation switching from the rest of the trie logic.

### Risks / Edge Cases
- `sparseChildList.walk()` sorts `children` in place each traversal; deterministic but adds repeated sort overhead.
- `remove/replace` rely on `prefix[0]` invariants; invalid or empty prefixes would panic upstream.
- `denseChildList.remove()` does not shrink range; repeated sparse removals can leave wide, mostly-empty arrays.
- `denseChildList.clone()` uses `make(tries, cap(list.children))`; if `len != cap`, structure may be reshaped unexpectedly (likely harmless here because slices are usually full-length, but worth auditing).

### Study Notes
- The sparse→dense threshold is capacity-driven, not adaptive back to sparse.
- Traversal order differs by representation implementation detail, but both produce lexical visit order effectively (`sparse` via sort, `dense` via byte index order).
- Mutation methods are defensive and panic on impossible states, implying callers must preserve structural invariants.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/tchap/go-patricia/v2/patricia/patricia.go`

### Purpose
Defines the public Patricia trie API and core algorithms: insert/set/get/match, subtree/prefix visiting, delete/delete-subtree, node splitting/compaction, and cloning.

### Important Symbols / Configuration
- Core types: `Prefix []byte`, `Item interface{}`, `VisitorFunc`.
- Tuning constants:
  - `DefaultMaxPrefixPerNode = 10`
  - `DefaultMaxChildrenPerSparseNode = 8`
- Options:
  - `MaxPrefixPerNode(int)`
  - `MaxChildrenPerSparseNode(int)`
- Error sentinels:
  - `SkipSubtree`
  - `ErrNilPrefix`
- Internal algorithmic methods:
  - `put` (insert/set engine with split/append logic)
  - `compact` (single-child path compression with safety constraints)
  - `findSubtree` / `findSubtreePath`
  - `walk`

### Dependencies
- Uses `childList` abstraction from `children.go`.
- Standard libs: `bytes`, `errors`, `fmt`, `io`, `strings` (mostly for dump/printing and sentinel errors).

### Integration Role
This is the main library surface consumed by callers. In Podman context (vendored), it likely underpins fast prefix-based indexing/search structures where predictable traversal and efficient prefix matching matter.

### Risks / Edge Cases
- Explicitly **not thread-safe**; concurrent access requires external synchronization.
- `Get`/`Match` semantics are ambiguous if `nil` is a valid stored value (documented caveat).
- `VisitSubtree` and `VisitPrefixes` panic on `nil` prefix/key.
- `reset()` initializes children with `newSparseChildList(trie.maxPrefixPerNode)` (likely should use `maxChildrenPerSparseNode`); this may misconfigure child capacity after reset.
- Compaction intentionally avoids merging when either node has an item, preserving key-search semantics but reducing compression opportunities.

### Study Notes
- Insert path uses bounded prefix chunks (`maxPrefixPerNode`) and dynamic node splitting on partial matches.
- Delete logic combines subtree removal + upward compaction; correctness depends on `findSubtreePath` and child invariants.
- Traversal API supports short-circuiting and subtree pruning via `SkipSubtree`, useful for selective scans.

