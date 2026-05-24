# Research: sources/virtualization-containers/buildah/vendor/github.com/tchap/go-patricia/v2/patricia/children.go

Source group: `group-027847-f17362e6ba59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/tchap/go-patricia/v2/patricia/children.go`

**Purpose**
- Implements child-node storage strategies behind `childList` for trie nodes.
- Provides two representations:
  - `sparseChildList`: compact slice for low fan-out.
  - `denseChildList`: indexed byte-range array for faster lookup at higher fan-out.
- Handles traversal (`walk`), mutation (`add/remove/replace`), cloning, printing, and subtree counting.

**Important symbols / configuration**
- `childList` interface: abstraction used by `Trie.children`.
- `newSparseChildList(maxChildrenPerSparseNode int)`: capacity threshold for sparse mode.
- `sparseChildList.add`: auto-upgrades to dense via `newDenseChildList` when capacity is full.
- `denseChildList` fields:
  - `min/max`: byte bounds of represented first-byte prefixes.
  - `children`: contiguous array indexed by `b-min`.
  - `numChildren`, `headIndex`: count and quick access for single-child operations/compaction.
- `tries` type implements `sort.Interface`; sparse traversal sorts lexicographically by `child.prefix`.

**Dependencies**
- Internal type coupling to `Trie`, `Prefix`, `VisitorFunc`, `SkipSubtree`.
- Standard library: `fmt`, `io`, `sort`.

**Integration role**
- This file is the core performance/memory tradeoff layer for trie branching.
- Used by insertion/deletion/search in `patricia.go` through `next/add/remove/replace/head/length`.
- Traversal ordering behavior is partly defined here:
  - Sparse lists sort children before visiting.
  - Dense lists naturally iterate index order.

**Risks / edge cases**
- Methods assume children exist and have non-empty `prefix`; many invalid states panic (`remove` missing child, dense collision, prefix mismatch).
- `sparseChildList.walk` sorts in place every traversal; repeated visits mutate slice order and add overhead.
- Dense `remove` updates `headIndex` only when removing current head; correctness relies on invariants elsewhere.
- Transition sparse→dense has no reverse dense→sparse; memory may remain higher after deletions.

**Study notes**
- Understand invariants: sibling uniqueness by first byte (`prefix[0]`), non-empty child prefixes.
- Track mutation paths in `patricia.go` (`put`, `delete`, `compact`) to see why `head()`/`headIndex` matter.
- Compare traversal guarantees between sparse and dense implementations if deterministic ordering is important.

---

### `sources/virtualization-containers/buildah/vendor/github.com/tchap/go-patricia/v2/patricia/patricia.go`

**Purpose**
- Implements a configurable Patricia trie for prefix-keyed storage and traversal.
- Exposes public API for insert/set/get/match/visit/delete/clone.
- Manages path compression, node splitting, and limited compaction.

**Important symbols / configuration**
- Core types: `Prefix []byte`, `Item interface{}`, `VisitorFunc`.
- Defaults:
  - `DefaultMaxPrefixPerNode = 10`
  - `DefaultMaxChildrenPerSparseNode = 8`
- Options:
  - `MaxPrefixPerNode(int)`
  - `MaxChildrenPerSparseNode(int)`
- Public ops:
  - Write: `Insert`, `Set`, `Delete`, `DeleteSubtree`
  - Read/match: `Get`, `Match`, `MatchSubtree`
  - Traversal: `Visit`, `VisitSubtree`, `VisitPrefixes`
  - Copy/debug: `Clone`, `dump`
- Control-flow helpers:
  - `put` (insert with split/append logic),
  - `compact` (merge single-child non-item nodes when prefix length allows),
  - `findSubtree`, `findSubtreePath`, `walk`.
- Sentinel errors:
  - `SkipSubtree` for traversal pruning
  - `ErrNilPrefix` for API input validation.

**Dependencies**
- Depends on `childList` implementations in `children.go`.
- Standard library: `bytes`, `errors`, `fmt`, `io`, `strings`.

**Integration role**
- Primary package API surface consumed by vendored upstream callers.
- Delegates branching performance details to `childList`, while owning trie structural invariants.
- Traversal semantics (`SkipSubtree`, lexical visitation behavior) are central for prefix queries and iteration consumers.

**Risks / edge cases**
- Not thread-safe (explicitly documented).
- `Get`/`Match` ambiguity when stored item is `nil` (documented footgun).
- Heavy use of panic for programmer errors (`nil` prefix inputs, invariant violations in child lists).
- `reset()` uses `newSparseChildList(trie.maxPrefixPerNode)` instead of `maxChildrenPerSparseNode`; this appears inconsistent with constructor behavior and may misconfigure sparse capacity after resets.
- `compact` intentionally avoids merging when either node has item, trading memory efficiency for key-search correctness.

**Study notes**
- Read `put` with its `goto` labels (`SplitPrefix`, `AppendChild`, `InsertItem`) to understand exact mutation flow.
- Validate deletion behavior by tracing `Delete` path compaction and ancestor pruning rules.
- If auditing behavior, prioritize tests around:
  - reset-after-delete capacity behavior,
  - nil-item semantics,
  - ordering consistency between sparse and dense traversal.

