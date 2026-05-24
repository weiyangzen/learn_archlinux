## CHUNK Notes: `tables13.0.0.go` (bytes 262144-291091)

### Purpose
This chunk is the tail of the generated Unicode 13.0.0 IDNA trie data (`idnaSparseValues`) used to classify/map non-ASCII runes during IDNA processing. It defines sparse range blocks (`0xb9` through `0x123`) plus the table footer checksum.

### Important symbols/configuration
- `idnaSparseValues []valueRange`: core data in this chunk; each block starts with a header like `{value: 0x0000, lo: 0xNN}` where `lo` is the number of range entries in that block.
- `idnaSparseOffset []uint16`: this chunk’s offsets match entries like `0x58c ... 0x848`, aligning block-to-range lookup.
- Encoded `value` semantics (from `trieval.go` + `trie.go`):
- `0x0008`, `0x0018`, etc. encode category/flags for non-mapped runes (e.g., valid variants).
- `0x0040` encodes disallowed category.
- Values with low bits `01/10/11` (e.g., `0x06e1`, `0x0049`, `0x2211`) are mapped/deviation-style entries (index-based mapping payloads).
- High-bit-rich values (`0x3308`, `0x3b08`, `0x33c0`, `0x0340`) carry join/type/attribute/normalization flags in addition to category.
- Footer integrity marker: `Total table size 44953 bytes (43KiB); checksum: D51909DD`.

### Dependencies
- Read path: `idnaTrie.lookupValue` -> `idnaSparse.lookup` (binary-searches block ranges).
- Value interpretation: `info` bit layout in `trieval.go`.
- Mapping expansion: `info.appendMapping` in `trie13.0.0.go` uses `mappings`, `mappingIndex`, `xorData`.
- Build/runtime context: generated file for package `idna` with Unicode version `13.0.0`.

### Integration role
This chunk is on the hot path for `Profile` mapping/validation (`validateAndMap`, `validateRegistration`, label checks). It determines whether code points are accepted, rejected, ignored, or transformed, including joiner/virama/BiDi-relevant metadata.

### Risks
- High fragility: data is generated/bit-packed; manual edits are error-prone and can silently alter security-sensitive IDNA behavior.
- Sparse header/range coupling risk: wrong header count or offset breaks binary-search correctness.
- Subtle policy drift risk: changing these values without regenerating from Unicode/UTS#46 inputs can desync behavior from spec and from other versions in vendored `x/net/idna`.

### Study notes
- Treat this as data, not logic; inspect `trie.go` and `trieval.go` first, then decode ranges.
- Useful anchor in this chunk: block `0x119` shows mostly range categories with several single-point mapping overrides (`0x06e1`, `0x0049`, `0x0029`, ...), a good example of mixed policy encoding.
- For diff/research across Unicode versions, compare the same block IDs/offset patterns in `tables10.0.0.go`, `tables12.0.0.go`, `tables15.0.0.go`.
