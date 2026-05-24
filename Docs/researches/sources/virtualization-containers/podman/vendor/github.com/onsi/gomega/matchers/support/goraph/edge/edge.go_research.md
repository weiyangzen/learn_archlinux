# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/support/goraph/edge/edge.go

Source group: `group-035409-3b210d381958`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/support/goraph/edge/edge.go`

### Purpose
Defines a minimal edge model (`Edge`) and collection helpers (`EdgeSet`) for graph-style matching utilities in vendored Gomega support code. It provides basic membership, lookup, node-availability, and set-difference behavior over edges.

### Important symbols / behavior
- `type Edge struct { Node1 int; Node2 int }`
  - Edge endpoints are stored as node IDs (`int`), not `Node` objects.
- `type EdgeSet []Edge`
  - Slice-backed collection; no uniqueness guarantees by type.
- `Free(node Node) bool`
  - Returns `false` if any edge in set touches `node.ID`; otherwise `true`.
- `Contains(edge Edge) bool`
  - Uses `slices.Contains`; exact struct equality (endpoint order matters).
- `FindByNodes(node1, node2 Node) (Edge, bool)`
  - Treats lookup as undirected (`(a,b)` or `(b,a)` both match).
- `SymmetricDifference(ec2 EdgeSet) EdgeSet`
  - Builds XOR-like set via `map[Edge]bool` toggle logic.
  - Returns edges appearing in exactly one set (by exact `Edge` equality).

### Dependencies
- Dot-import of `github.com/onsi/gomega/matchers/support/goraph/node`
  - Brings `Node` type directly into scope (`Node.ID` used).
- Standard library `slices`
  - Required for `slices.Contains` (Go 1.21+ style API).

### Integration role
Acts as foundational utility for graph operations in matcher support layers: tracking which nodes are already connected, checking edge presence, and comparing edge collections during matching/diff logic.

### Risks / edge cases
- **Semantic inconsistency**: `FindByNodes` is order-insensitive, but `Contains` and `SymmetricDifference` are order-sensitive (`Edge{1,2}` != `Edge{2,1}`).
- **Duplicate handling**: `EdgeSet` allows duplicates; operations do not normalize or deduplicate globally.
- **Output order nondeterminism**: `SymmetricDifference` iterates a map, so result order is not stable.
- Dot-import reduces clarity and can obscure symbol origins.

### Study notes
- Treat this as a lightweight utility, not a full graph abstraction.
- If callers expect undirected graph semantics everywhere, they must normalize edge endpoint ordering before `Contains`/set ops.

