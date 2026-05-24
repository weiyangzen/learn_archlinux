## `tables11.0.0.go` (chunk `...00002-of-00002`)

- **Purpose**
  - This chunk is the tail of the generated Unicode 11 IDNA trie data, specifically the end of `idnaSparseValues` (blocks `0xd3` through `0x113`) plus the final table checksum comment.
  - It encodes compressed per-byte ranges for non-ASCII trie blocks used during IDNA rune classification/mapping.

- **Important symbols / configuration**
  - `UnicodeVersion = "11.0.0"` (file-level context).
  - `idnaSparseOffset []uint16`: block-to-offset index; this chunk aligns with late offsets (`0x66c` ... `0x7ca`).
  - `idnaSparseValues [1997]valueRange`: range-compressed data entries shown in this chunk.
  - `valueRange` layout (from `trie.go`): `value uint16`, `lo byte`, `hi byte`.
  - Sparse header convention in each block: first entry (`hi` omitted) is metadata; `header.lo` = number of following ranges, `header.value` = stride.
  - Build/data guardrails in file comments: generated file, total size comment, checksum `355A58A4`.

- **Dependencies**
  - `trie.go`:
    - `type valueRange`
    - `type sparseBlocks`
    - `func (t *sparseBlocks) lookup(n uint32, b byte) uint16`
  - `tables11.0.0.go` lookup path:
    - `idnaTrie.lookupValue` dispatches to dense `idnaValues` or sparse `idnaSparse.lookup`.
    - UTF-8 decoding in `idnaTrie.lookup` / `lookupStringUnsafe` ultimately consumes these sparse ranges.

- **Integration role**
  - This is vendored data (`golang.org/x/net/idna`) used by containerd’s dependency graph for IDNA/domain processing.
  - The chunk covers high Unicode regions and many exception-heavy ranges where sparse encoding reduces table size versus dense blocks.

- **Risks**
  - Semantics are data-driven and opaque; incorrect regeneration or manual edits can silently change IDNA behavior.
  - Checksum is informational in comments, not a runtime integrity check.
  - Unicode-version skew risk: behavior reflects Unicode 11.0.0 only.
  - Sparse lookup correctness depends on strict invariants (sorted non-overlapping ranges, correct header counts/stride).

- **Study notes**
  - Read this chunk together with `trie.go` to understand decoding: match range by binary search, then compute `r.value + (b-r.lo)*header.value`.
  - Repeated literals (`0x0008`, `0x0018`, `0x0040`, `0x3308`, etc.) are encoded trie values/strides; exact semantic meaning is defined elsewhere in IDNA logic, not directly in this chunk.
  - `// Block 0xNN, offset 0x...` comments line up with `idnaSparseOffset` entries and are useful for cross-checking regeneration diffs.
