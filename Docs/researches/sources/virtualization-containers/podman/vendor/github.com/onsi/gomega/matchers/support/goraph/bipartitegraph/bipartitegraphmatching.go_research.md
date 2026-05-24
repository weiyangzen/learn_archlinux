# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/support/goraph/bipartitegraph/bipartitegraphmatching.go

Source group: `group-035408-b0d308a3624a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/support/goraph/bipartitegraph/bipartitegraph.go`

**Purpose**
Implements a bipartite graph container and constructor from raw left/right value lists plus an adjacency predicate; also exposes a helper to list unmatched node values.

**Important symbols / configuration**
- `type BipartiteGraph { Left NodeOrderedSet; Right NodeOrderedSet; Edges EdgeSet }`
- `NewBipartiteGraph(leftValues, rightValues []any, neighbours func(any, any) (bool, error))`
- `FreeLeftRight(edges EdgeSet) (leftValues, rightValues []any)`

**Behavior notes**
- Left node IDs are `0..len(left)-1`; right node IDs are offset by `len(left)`, ensuring global uniqueness across partitions.
- Constructor evaluates all `(left,right)` pairs and appends `Edge{Node1:leftID, Node2:rightID}` when predicate returns true.
- `FreeLeftRight` filters graph nodes by `edges.Free(node)` and returns values (not node structs).

**Dependencies**
- `node` package (dot-import): `Node`, `NodeOrderedSet`.
- `edge` package (dot-import): `Edge`, `EdgeSet`, `EdgeSet.Free`.
- `fmt` for wrapped adjacency errors.

**Integration role**
- Foundational data-builder used by matching logic in sibling file; gives matching algorithm canonical node sets and edge universe.

**Risks / caveats**
- Full bipartite scan is `O(|L|*|R|)` predicate calls; expensive predicates can dominate runtime.
- Local variable `neighbours` inside loop shadows function argument name; valid but mildly readability-hostile.
- Error message includes `%v` values directly; caller-provided values may produce noisy logs.
- Uses `any`; no compile-time type safety for node values.

**Study notes**
- ID offset design is key for edge/node operations that assume one shared ID space.
- `FreeLeftRight` semantics depend entirely on `EdgeSet.Free` correctness (single source of “matched/unmatched” truth).

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/support/goraph/bipartitegraph/bipartitegraphmatching.go`

**Purpose**
Implements maximum-cardinality bipartite matching using a Hopcroft–Karp style augmenting-path approach (layering + batch augmentation).

**Important symbols / configuration**
- `LargestMatching() EdgeSet`: main entry point.
- `maximalDisjointSLAPCollection(matching EdgeSet) []EdgeSet`: collects disjoint shortest-length augmenting paths.
- `createSLAPGuideLayers(matching EdgeSet) []NodeOrderedSet`: BFS-like alternating layers from free left nodes.
- `findDisjointSLAP` / `findDisjointSLAPHelper`: DFS-style recovery of one disjoint augmenting path from terminal layer.
- Uses `matching.SymmetricDifference(path)` to augment.
- Uses `util.Odd(level)` to enforce alternating matched/unmatched edge parity.
- Uses `slices.DeleteFunc` to prune final layer to free nodes only.

**Dependencies**
- `edge` package: `Edge`, `EdgeSet`, `Contains`, `FindByNodes`, `SymmetricDifference`, `Free`.
- `node` package: `Node`, `NodeOrderedSet`.
- `util` package: `Odd`.
- Go stdlib `slices`.

**Integration role**
- Core algorithmic engine likely consumed by higher-level Gomega matcher internals needing optimal pairing between expected/actual elements.

**Algorithm notes**
- Repeats: build guide layers from current matching, find maximal disjoint augmenting paths, flip path edges into matching.
- Layer construction alternates:
  - odd layer step: left→right via **non-matching** edges.
  - even layer step: right→left via **matching** edges.
- Stops when shortest augmenting paths reach free right nodes; then extracts disjoint paths restricted to those layers.

**Risks / caveats**
- `FindByNodes` lookups inside nested loops can be costly; worst-case behavior depends on `EdgeSet` implementation (could approach cubic-ish scans if linear lookup).
- Recursive DFS may deepen with path length; generally bounded by node count but still stack-based.
- Correctness relies on parity condition `matching.Contains(edge) == util.Odd(currentLevel)`; subtle and easy to regress if refactored.
- `used` map is shared during path extraction to enforce vertex-disjointness; mistakes here would silently reduce maximality/correctness.

**Study notes**
- “SLAP” here corresponds to shortest-length augmenting paths; mapping it mentally to standard Hopcroft–Karp terminology helps.
- Verify behavior with edge cases: no free left nodes, no augmenting path, multiple disjoint shortest paths, and dense complete bipartite graphs.

