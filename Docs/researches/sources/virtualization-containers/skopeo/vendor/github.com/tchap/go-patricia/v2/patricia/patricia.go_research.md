# Research: sources/virtualization-containers/skopeo/vendor/github.com/tchap/go-patricia/v2/patricia/patricia.go

Source group: `group-037422-094ebcfc32ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/tchap/go-patricia/v2/patricia/children.go`

- **Purpose:** Implements `childList`, the internal child-node container abstraction for trie nodes, with two concrete strategies:
  - `sparseChildList` for small child counts (slice-backed, compact memory)
  - `denseChildList` for wider byte ranges (indexed array for faster lookup)
- **Important symbols/configuration:**
  - `childList` interface: `add/remove/replace/next/walk/clone/total` plus structural helpers.
  - `tries` type + `sort.Interface` methods (`Len/Less/Swap`) to order children lexicographically during traversal.
  - `newSparseChildList(maxChildrenPerSparseNode int)` sets sparse capacity threshold.
  - `newDenseChildList(list *sparseChildList, child *Trie)` migrates sparse -> dense when sparse capacity is full.
  - `denseChildList` fields `min/max/headIndex/numChildren` maintain byte-range indexing and quick head access.
- **Dependencies:**
  - Standard library: `fmt` (panic messages), `io` (printing), `sort` (ordered walk for sparse).
  - Internal: relies on `Trie`, `Prefix`, `VisitorFunc`, `SkipSubtree`, and recursive `Trie.Clone()/total()/print()`.
- **Integration role:**
  - Called by trie mutation/search paths in `patricia.go` (`put`, `findSubtree`, delete/compaction, walk).
  - `next(b)` is performance-critical for traversal.
  - `walk` is traversal backbone used by `Visit`/`VisitSubtree`; sparse version sorts each call, dense preserves byte order via indexed iteration.
- **Risks / edge cases:**
  - Heavy traversal cost for sparse nodes due to `sort.Sort` on every `walk`.
  - Multiple panic paths (`remove` missing child, dense collision, prefix mismatch) assume strict internal consistency.
  - `denseChildList.remove` does not shrink range; memory can remain large after deletions.
  - `headIndex` maintenance in dense list is delicate; correctness depends on invariants across add/remove.
- **Study notes:**
  - Design trades memory vs lookup speed by auto-promoting sparse to dense.
  - Dense layout is by first-byte range only; Patricia compression still lives in `Trie.prefix`.
  - Cloning is deep for structure, shallow for `item` payload references.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/tchap/go-patricia/v2/patricia/patricia.go`

- **Purpose:** Core Patricia trie implementation with configurable node-prefix chunking and child-list behavior; supports insert/set/get/match, subtree/prefix visiting, delete, clone, and debug dump.
- **Important symbols/configuration:**
  - Types: `Prefix []byte`, `Item interface{}`, `VisitorFunc`.
  - Defaults: `DefaultMaxPrefixPerNode = 10`, `DefaultMaxChildrenPerSparseNode = 8`.
  - `Trie` fields: `prefix`, `item`, config knobs, and `children childList`.
  - Options: `MaxPrefixPerNode(int)`, `MaxChildrenPerSparseNode(int)`.
  - Special errors: `SkipSubtree`, `ErrNilPrefix`.
  - Core internals:
    - `put(...)` with labeled flow (`SplitPrefix`, `AppendChild`, `InsertItem`)
    - `compact()` merges single-child internal nodes when safe
    - `findSubtree` / `findSubtreePath` for targeted lookups/deletes
    - `walk` for ordered visitor traversal
- **Dependencies:**
  - Standard library: `bytes`, `errors`, `fmt`, `io`, `strings`.
  - Internal: tightly coupled with `childList` implementations from `children.go`.
- **Integration role:**
  - Acts as embedded vendor library API for prefix-indexed storage/retrieval.
  - Exposes user-facing methods (`Insert`, `Set`, `Get`, `Visit*`, `Delete*`) while hiding structural optimizations in `put/compact/childList`.
  - Traversal order behavior depends on child-list implementation (sparse sorted per walk, dense byte-order).
- **Risks / edge cases:**
  - Documented ambiguity: `Get`/`Match` cannot distinguish missing vs stored `nil` item.
  - Not thread-safe; concurrent mutation/read can corrupt invariants.
  - Panic-on-nil-prefix API contract (`ErrNilPrefix`) may be unsafe for untrusted callers unless prevalidated.
  - **Potential configuration bug:** `reset()` recreates children with `newSparseChildList(trie.maxPrefixPerNode)` (prefix limit), not `maxChildrenPerSparseNode`; this can alter post-reset sparse/dense behavior unexpectedly.
  - Delete/compaction logic is complex (`goto Compact`, parent replacement) and sensitive to invariants.
- **Study notes:**
  - Patricia compression here is explicit via variable-length `Trie.prefix` segments and split/compact operations.
  - `Clone()` is structural copy; `item` values remain shared references.
  - `VisitPrefixes` is useful for longest-prefix style workflows; `VisitSubtree` uses leftover handling when match ends inside a node prefix.

