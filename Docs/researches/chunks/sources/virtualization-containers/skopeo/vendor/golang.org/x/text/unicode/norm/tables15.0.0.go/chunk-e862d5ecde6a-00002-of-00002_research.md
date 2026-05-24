## `tables15.0.0.go` (chunk `e862d5ecde6a-00002-of-00002`)

### Purpose
This chunk is data-only infrastructure for Unicode normalization (Unicode 15.0 tables) in `golang.org/x/text/unicode/norm`, focused on NFKC lookup and canonical recomposition. It provides precomputed, compressed tables so normalization runs without expensive runtime rule evaluation.

### Important symbols / configuration
- `nfkcIndex [1408]uint16`
- `nfkcSparseOffset []uint16` (176 entries)
- `nfkcSparseValues [919]valueRange`
- `recompMap map[uint32]rune`, `recompMapOnce sync.Once`
- `recompMapPacked` (packed key/value bytes for recomposition pairs)
- Large block-indexed arrays (`// Block 0x.., offset 0x..`) indicating two-level table addressing and sparse compression.
- Commented size metadata (e.g., “Total size of tables: 56KB”) acts as a generated-table sanity signal.

### Dependencies
- Go stdlib: `sync` (`sync.Once`), rune/uint types.
- Internal `norm` package types/functions not shown here, especially `valueRange` decoding and routines that interpret encoded values (`0x81xx`, `0x99xx`, `0xa000`, etc.).
- Unicode version lock-in: this file is specifically for 15.0.0.

### Integration role
- Feeds NFKC normalization path with fast codepoint-to-normalization metadata.
- Supplies recomposition mappings (base + combining mark → precomposed rune) via packed data expanded lazily into `recompMap`.
- Used by higher-level normalization APIs; correctness here directly determines normalized output across scripts (Latin, Greek, Cyrillic, Indic, Kana, etc.).

### Risks
- High fragility: hand edits can silently corrupt normalization behavior.
- Cross-table coupling risk: `nfkcIndex`, sparse offsets, sparse ranges, and packed recomposition data must stay mutually consistent.
- Security/canonicalization risk: any bad mapping can affect identifier comparison, text matching, and policy checks.
- Version drift risk: mixing Unicode data from different versions can create inconsistent normalization outcomes.

### Study notes
- Treat as generated artifacts, not business logic.
- To understand behavior, trace the decode pipeline: index block → sparse offset → `valueRange` resolution → decomposition/composition action.
- `recompMapPacked` entries are 8-byte tuples (packed composite key + resulting rune); comments already decode each tuple and are useful for spot validation.
- For debugging, prefer round-trip tests over reading literals directly (NFC/NFD/NFKC/NFKD equivalence cases across scripts).
