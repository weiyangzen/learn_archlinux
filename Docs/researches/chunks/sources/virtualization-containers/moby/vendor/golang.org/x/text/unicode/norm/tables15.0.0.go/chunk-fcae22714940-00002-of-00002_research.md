### `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/norm/tables15.0.0.go` (chunk 2/2)

**Purpose**
- This chunk is a generated data tail for Unicode normalization (Unicode 15.0.0) in `golang.org/x/text/unicode/norm`.
- It provides compact lookup tables used by NFKC/NFC normalization and recomposition, not hand-written logic.

**Important symbols / configuration**
- `nfkcIndex [1408]uint16`
  - Block index table (comment: 22 blocks, 1408 entries).
  - Maps code point regions to compressed sparse-table segments.
- `nfkcSparseOffset []uint16`
  - Offset table into sparse value ranges (176 entries).
- `nfkcSparseValues [919]valueRange`
  - Compressed ranges for NFKC behavior/properties.
  - Uses packed numeric codes (`value`, `lo`, `hi`) interpreted by normalization runtime.
- `recompMap map[uint32]rune` + `recompMapOnce sync.Once`
  - Lazy-initialized recomposition map.
- `recompMapPacked` (string blob)
  - Packed key/value entries for canonical recomposition pairs (e.g., base+combining mark -> precomposed rune).
  - Includes many script-specific recomposition pairs (Latin, Greek, Cyrillic, Kana, etc.).
- Size comments indicate heavy table-driven design (e.g., `recompMap: 7528 bytes`, total tables around `56KB`).

**Dependencies**
- Depends on internal types/logic defined elsewhere in the same package:
  - `valueRange` encoding interpretation.
  - Table decode and normalization state machine.
- Uses `sync.Once` from stdlib for one-time recomposition map decode/build.

**Integration role**
- Vendor copy under Moby ties container/runtime text normalization behavior to this exact Unicode data snapshot.
- Normalization correctness across parsing, comparison, and canonicalization relies on these tables matching algorithm code in `unicode/norm`.

**Risks**
- High fragility: offsets and packed constants must stay perfectly aligned; manual edits are unsafe.
- Version drift risk: Unicode data update requires regenerating all related tables together, not partial patching.
- Behavioral/security risk: wrong normalization mappings can cause mismatched identity/comparison behavior across systems.
- Memory/startup tradeoff: packed tables reduce code complexity at runtime but still add static binary/data footprint.

**Study notes**
- Treat this file as generated artifact; trace behavior from lookup functions first, then map back to table use.
- For debugging:
  1. Identify target rune/block in `nfkcIndex`.
  2. Follow `nfkcSparseOffset` into `nfkcSparseValues`.
  3. If recomposition is involved, inspect decoded `recompMapPacked` entry path.
- Do not infer semantics from raw numeric tags alone (`0x8133`, `0xa000`, etc.) without the decoder logic from earlier package code.
