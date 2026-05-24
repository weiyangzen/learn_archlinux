# Research: sources/virtualization-containers/moby/vendor/github.com/transparency-dev/merkle/proof/verify.go

Source group: `group-034049-462077585e21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/transparency-dev/merkle/proof/proof.go`

- **Purpose**: Builds Merkle proof *node-selection plans* (not hashes) for RFC6962-style log trees, including inclusion and consistency proofs, with support for at most one ephemeral (recomputed) node.
- **Key symbols**:
  - `type Nodes`: carries `IDs []compact.NodeID` plus ephemeral metadata (`begin`, `end`, `ephem`) describing which `IDs` slice must be rehashed to reconstruct the ephemeral sibling.
  - `Inclusion(index, size)`: validates bounds, derives proof nodes via `nodes(...).skipFirst()` (drops seed leaf node from fetch list).
  - `Consistency(size1, size2)`: handles edge cases (`size1==size2`, `size1==0`), computes perfect-subtree anchor using trailing zeros, then reuses `nodes`.
  - `nodes(index, level, size)`: core planner; computes fork point with bit ops, appends sibling path + right-range + left-range nodes in a specific order, and marks ephemeral span.
  - `Rehash(h, hc)`: in-place compaction; merges `h[begin:end]` into one hash via `hc`, returns shortened proof-hash list.
- **Important configuration/invariants**:
  - Inputs require `0 <= index < size` and `0 <= size1 <= size2`.
  - Node ordering is deliberate for downstream hash chaining.
  - `Rehash` requires `len(h) == len(n.IDs)` and may mutate `h`.
- **Dependencies**:
  - `github.com/transparency-dev/merkle/compact` for `NodeID`, tree coverage math, and range decomposition.
  - `math/bits` for fork/perfect-subtree calculations.
- **Integration role**:
  - Upstream components use `Nodes.IDs` to fetch stored subtree hashes, then call `Rehash` to normalize ephemeral regions before verification (`verify.go` helpers).
- **Risks / sharp edges**:
  - In-place mutation in `Rehash` can surprise callers if slices are reused.
  - Correctness is highly sensitive to node ordering and `begin/end` indexing.
  - Assumes single-ephemeral-node proof shape; other proof formats are out of scope.
- **Study notes**:
  - Trace one non-perfect-tree inclusion example to see `inner/right/left` segments.
  - Verify why `skipFirst()` applies to inclusion and power-of-two consistency cases.

## `sources/virtualization-containers/moby/vendor/github.com/transparency-dev/merkle/proof/verify.go`

- **Purpose**: Verifies inclusion and consistency proofs by recomputing candidate roots from leaf/subtree seeds and proof hashes.
- **Key symbols**:
  - `RootMismatchError` + `verifyMatch`: typed mismatch reporting for root comparison.
  - `VerifyInclusion` / `RootFromInclusionProof`: validate bounds and hash size, enforce expected proof length via `decompInclProof`, then reconstruct root using `chainInner` + `chainBorderRight`.
  - `VerifyConsistency`: checks tree-size relations and edge cases, interprets consistency proof as suffix of inclusion proof for `size1-1` in tree `size2`, validates both `root1` and `root2`.
  - `decompInclProof`, `innerProofSize`: bitwise proof-length decomposition.
  - `chainInner`, `chainInnerRight`, `chainBorderRight`: ordered hash combiners for different path semantics.
- **Important configuration/invariants**:
  - Requires `hasher merkle.LogHasher`; all hashing logic is delegated to `HashChildren`.
  - Inclusion proof length must equal `inner+border`.
  - Consistency proof has special handling when `size1` is a power of two (seed/root reuse).
- **Dependencies**:
  - `github.com/transparency-dev/merkle` for `LogHasher` interface.
  - `math/bits` for path/shift computations.
  - `bytes.Equal` for root equality.
- **Integration role**:
  - Consumer-facing verification layer for proofs produced/fetched elsewhere (including plans from `proof.go` + storage backends).
- **Risks / sharp edges**:
  - No explicit validation of each proof element length against `hasher.Size()`; malformed components depend on hasher behavior.
  - Bit-level proof decomposition is compact but easy to misuse if caller passes wrong index/size pairing.
  - Error string in `VerifyConsistency` first case appears to format values in swapped argument order (`size2 < size1` branch message arguments).
- **Study notes**:
  - Compare `chainInner` vs `chainInnerRight` with a small binary tree to internalize consistency semantics.
  - Re-derive `inner/border` split from path divergence between `index` and `size-1` for intuition.

