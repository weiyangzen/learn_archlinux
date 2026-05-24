## `sources/virtualization-containers/moby/vendor/golang.org/x/net/idna/tables15.0.0.go` (chunk 1/2)

**Purpose**
- Generated Unicode/IDNA data table file for `golang.org/x/net/idna`, pinned to `UnicodeVersion = "15.0.0"`.
- Implements fast rune classification/lookup for IDNA processing via compressed trie/table structures.

**Important symbols and configuration**
- Build tag: `//go:build !go1.27`  
  - This table variant is selected for Go toolchains where `go1.27` is not true.
- `UnicodeVersion`: declares table source Unicode revision.
- Compression/data blobs:
  - `mappings` (string), `mappingIndex` (`[]uint16`), `xorData` (string).
  - Large dense tables: `idnaValues` (`[8640]uint16`), `idnaIndex` (`[2496]uint16`), `idnaSparseOffset`, `idnaSparseValues`.
- Trie API:
  - `lookup`, `lookupString`: validated UTF-8 decode + lookup, returns `(value, width)`.
  - `lookupUnsafe`, `lookupStringUnsafe`: no UTF-8 safety checks; caller must guarantee valid/full rune.
  - `lookupValue`: two-tier dispatch (`idnaValues` direct blocks for `n < 133`, else sparse lookup).

**Dependencies**
- Internal dependency on `idnaSparse.lookup(...)` and `valueRange` definitions (not fully shown in this chunk).
- Depends on Go UTF-8 byte pattern handling logic implemented manually in this file (no external decoder call in hot path).

**Integration role**
- Core data backend for higher-level IDNA normalization/validation in the `idna` package.
- Converts leading UTF-8 sequence into compact table codes used by mapping/validity logic elsewhere in package.

**Risks / maintenance concerns**
- Generated file: manual edits are fragile and will be overwritten.
- Opaque encoded constants (`0xe105`, `0x3308`, etc.) are hard to reason about without generator/spec context.
- `unsafe` lookup variants are correctness-sensitive if caller passes malformed/incomplete UTF-8.
- Unicode/version drift risk if surrounding package logic updates but this vendored table is not regenerated consistently.

**Study notes**
- Safe lookup semantics:
  - Invalid starter/continuation returns `value=0` with nonzero consumed width.
  - Incomplete multibyte sequence returns `size=0`.
- Data path to trace next:
  - How returned `uint16` codes are interpreted (status bits vs mapping indexes).
  - How `mappings` + `mappingIndex` + `xorData` reconstruct final mapped strings.
- Chunk ends mid-table data; full sparse-lookup behavior and final decode usage require chunk 2.
