## `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/tables15.0.0.go` (chunk 2/2)

### Purpose
This chunk is generated Unicode normalization data (Unicode 15.0.0) for `golang.org/x/text/unicode/norm`, focused on NFKC/NFC lookup and recomposition. It is data-only infrastructure, not business logic.

### Important symbols / configuration
- `nfkcIndex [1408]uint16`
  - Block-index table for NFKC lookups (comment says 22 blocks, block 0 is zero block).
  - Maps code point blocks to compact table segments.
- `nfkcSparseOffset []uint16` (176 entries)
  - Per-block offsets into sparse value ranges.
- `nfkcSparseValues [919]valueRange`
  - Sparse ranges carrying packed normalization metadata (`value`, `lo`, optional `hi`).
  - Many `value` constants are opaque encoded flags/indices (e.g., `0x8133`, `0xa000`, `0x9900`), interpreted by package logic elsewhere.
- `recompMap map[uint32]rune`, `recompMapOnce sync.Once`
  - Lazy-built recomposition map for canonical composition.
- `recompMapPacked string`
  - Packed triples/pairs for recomposition entries (`base+combining mark -> composed rune`), with inline comments showing decoded mappings.
- Large preceding block-indexed numeric table content (start of chunk)
  - Continuation of other normalization tables (likely decomposition/quick-check/ccc related), heavily block-compressed.

### Dependencies
- Standard lib: `sync.Once`.
- Package-local types and decoders (e.g., `valueRange`, packed value decoding, recomposition map loader) defined elsewhere in `norm` package.
- Generated from Unicode data tooling; this file is vendor-imported under containerd.

### Integration role
- Core runtime data backing normalization operations used transitively by containerd through `x/text/unicode/norm`.
- Enables fast per-rune lookup and composition/decomposition decisions across many scripts without dynamic Unicode parsing.

### Risks
- Manual edits are high risk: small numeric corruption can cause silent normalization errors.
- Unicode-version pinning (`15.0.0`) may diverge from upstream/security/compat expectations.
- Packed/opaque encoding reduces readability; debugging requires decoder context from other files.
- Binary/data size impact (comment notes total tables ~56KB).

### Study notes
- Treat as generated artifact; investigate generator and decoder logic rather than table contents first.
- For correctness auditing, focus on:
  1. lookup path from rune -> block index -> sparse value decode,
  2. recomposition loader from `recompMapPacked`,
  3. Unicode-version update workflow and test coverage around normalization conformance.
