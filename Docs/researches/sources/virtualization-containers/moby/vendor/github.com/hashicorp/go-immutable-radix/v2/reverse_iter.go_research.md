# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/reverse_iter.go

Source group: `group-033480-e1cdfe9cee15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/.gitignore`
- **Purpose:** Standard Go ignore rules for compiled artifacts, test binaries, profiling output, cgo-generated files, and temporary build dirs.
- **Important config:** Patterns like `*.o`, `*.a`, `*.so`, `_obj`, `_test`, `*.test`, `*.prof`, `_cgo_*`.
- **Dependencies:** None (repo hygiene only).
- **Integration role:** Keeps upstream vendored module clean; irrelevant to runtime behavior.
- **Risks:** No product/runtime risk; only impacts development cleanliness.
- **Study notes:** Confirms this vendor subtree is maintained as a normal Go module upstream.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/CHANGELOG.md`
- **Purpose:** Version history for API/features.
- **Important symbols/config:** `2.0.0` introduces generics; `1.3.0` reverse traversal; `1.2.0` `Txn.Clone`; `1.1.0` `SeekLowerBound`.
- **Dependencies:** None directly.
- **Integration role:** Explains why this vendored path is `/v2` and what iterator/txn features are expected in code.
- **Risks:** “UNRELEASED” header exists but no entries; date/history must be validated against upstream if behavior mismatches appear.
- **Study notes:** Good map for feature provenance when debugging behavior differences across versions.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/LICENSE`
- **Purpose:** Legal terms (MPL-2.0) for this vendored dependency.
- **Important symbols/config:** File-level copyleft obligations, source availability conditions, patent grant/termination clauses.
- **Dependencies:** Legal/compliance process, not code.
- **Integration role:** Governs redistribution/modification of this vendored subtree in Moby builds/releases.
- **Risks:** Compliance risk if modified vendor files are redistributed without MPL notice/source obligations.
- **Study notes:** MPL-2.0 is generally compatible with larger mixed-license works but requires preserving notices and source terms for covered files.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/README.md`
- **Purpose:** High-level behavior and usage examples of immutable radix tree API.
- **Important symbols/config:** `Tree`, `Txn`, `LongestPrefix`, ordered iteration, range scans via `Iterator.SeekLowerBound`, module path `/v2`.
- **Dependencies:** References GoDoc and mutable sibling `go-radix`.
- **Integration role:** Developer-facing contract for expected complexity/semantics (`O(k)` operations, immutable snapshots).
- **Risks:** README examples may lag implementation details in vendored snapshot.
- **Study notes:** Useful quick mental model: immutable snapshots + transactional batch updates + lexicographic traversal.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/edges.go`
- **Purpose:** Defines sortable edge slice type used in node adjacency ordering.
- **Important symbols/config:** `type edges[T any] []edge[T]`, `Len/Less/Swap/Sort`.
- **Dependencies:** `sort` stdlib.
- **Integration role:** Enforces deterministic edge order, enabling ordered traversal and binary-search edge lookup assumptions.
- **Risks:** If edge order invariants break elsewhere, iterators and lookup correctness degrade.
- **Study notes:** Central low-level helper; simple but critical for ordering guarantees.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/iradix.go`
- **Purpose:** Core immutable tree + transaction mutation engine + commit/notification logic.
- **Important symbols/config:**  
  - `Tree[T]` with `root`, `size`.  
  - `Txn[T]` with copy-on-write state, mutation tracking, `TrackMutate`, `Notify`, `Commit/CommitOnly`, `Clone`.  
  - `defaultModifiedCache = 8192` bounds writable-node LRU and mutation-channel tracking maps.  
  - Recursive mutation paths: `insert`, `delete`, `deletePrefix`, node splitting/merging.
- **Dependencies:** `bytes`, `strings`, external `github.com/hashicorp/golang-lru/v2/simplelru`.
- **Integration role:** Defines consistency and performance semantics consumed by all read/query/iterator APIs.
- **Risks:**  
  - Subtle copy-on-write invariants (`writeNode(..., forLeafUpdate)`) can cause incorrect mutation-channel closure if altered.  
  - `trackOverflow` flips to expensive full-tree diff (`slowNotify`) under large mutation sets.  
  - `Txn` explicitly single-goroutine mutable; misuse is race-prone.
- **Study notes:** Most important file for correctness; read alongside `node.go` and iterators to understand structural invariants and notification behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/iter.go`
- **Purpose:** Forward iterator and lower-bound/prefix seek traversal.
- **Important symbols/config:** `Iterator[T]`, `SeekPrefixWatch`, `SeekPrefix`, `SeekLowerBound`, `Next`, helper `recurseMin`.
- **Dependencies:** `bytes` stdlib; relies on ordered `edges`.
- **Integration role:** Powers ordered scans and range-query workflows over immutable snapshots.
- **Risks:** Lower-bound logic is complex; incorrect stack setup would skip or duplicate keys.
- **Study notes:** Stack stores frontier edge slices; `SeekLowerBound` builds partial frontier instead of full traversal for efficiency.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/node.go`
- **Purpose:** Node/leaf/edge structures plus lookup, walk, min/max, and iterator factory APIs.
- **Important symbols/config:**  
  - Data types: `Node`, `leafNode`, `edge`, `WalkFn`.  
  - Edge ops: `addEdge`, `replaceEdge`, `getEdge`, `getLowerBoundEdge`, `delEdge`.  
  - Query ops: `GetWatch`, `Get`, `LongestPrefix`, `Minimum`, `Maximum`.  
  - Traversal ops: `Walk`, `WalkBackwards`, `WalkPrefix`, `WalkPath`.
- **Dependencies:** `bytes`, `sort`.
- **Integration role:** Shared primitives used by txn logic and all iterator variants.
- **Risks:**  
  - `Maximum` contains comment `// bug?`; indicates historical concern and a spot to verify with tests.  
  - `replaceEdge` panics if invariant violated (missing edge), so caller correctness is mandatory.
- **Study notes:** This file encodes key radix invariants: sorted edges + compressed prefixes + optional internal leaf values.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/path_iter.go`
- **Purpose:** Incremental iterator over nodes along root→target path (`WalkPath` asynchronous form).
- **Important symbols/config:** `PathIterator[T]` with `Next()` and internal `iterate()`.
- **Dependencies:** `bytes`.
- **Integration role:** Efficiently yields ancestor-key matches for a specific path.
- **Risks:** `done` field exists but is unused (minor maintainability smell).
- **Study notes:** Behavior intentionally mirrors `WalkPath`; stops cleanly when prefix mismatch occurs.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/raw_iter.go`
- **Purpose:** Internal iterator over all nodes (including non-leaf) while tracking effective path string.
- **Important symbols/config:** `rawIterator`, `rawStackEntry`, `Front`, `Path`, `Next`.
- **Dependencies:** None beyond local types.
- **Integration role:** Used by `Txn.slowNotify()` to diff old/new trees when mutation tracking overflows.
- **Risks:** Path materialization uses `string(elem.prefix)` concatenations; can be costly in huge trees but only used in slow path.
- **Study notes:** Critical for correctness fallback of mutation notifications, not for normal user-facing scans.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-immutable-radix/v2/reverse_iter.go`
- **Purpose:** Reverse-order traversal and reverse lower-bound seek.
- **Important symbols/config:** `ReverseIterator[T]`, `SeekReverseLowerBound`, `Previous`, `expandedParents` state map.
- **Dependencies:** `bytes`; embeds/uses forward `Iterator`.
- **Integration role:** Enables descending scans and predecessor queries, complementing forward iterators.
- **Risks:**  
  - Internal-leaf + child expansion ordering is subtle; `expandedParents` bookkeeping errors would break ordering or duplicate returns.  
  - Stack setup in reverse lower-bound has many branch cases and is regression-prone.
- **Study notes:** Read with `iter.go` to compare symmetric logic; tests around boundary keys/prefix exhaustion are especially important.

