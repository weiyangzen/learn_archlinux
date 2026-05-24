## Chunk Notes: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go` (chunk-9fc97d542abf-00002-of-00002)

### Purpose
This chunk is auto-generated Unicode normalization data (Unicode 17.0.0) for `golang.org/x/text/unicode/norm`, focused on NFKC lookup tables and recomposition mappings. It encodes normalization behavior as compact static tables rather than logic-heavy code.

### Important symbols / configuration
- `nfkcIndex [1472]uint16`: block index table for fast coarse lookup by code point block.
- `nfkcSparseOffset []uint16`: per-block offsets into sparse value ranges.
- `nfkcSparseValues [980]valueRange`: compressed ranges (`lo/hi`) with encoded `value` payloads used by NFKC mapping.
- `recompMap map[uint32]rune` + `recompMapOnce sync.Once`: lazily built recomposition map.
- `recompMapPacked string`: packed key/value pairs for canonical composition (base+combining mark → precomposed rune).
- Large preceding numeric arrays (e.g., many `0x81xx`, `0xa000`, etc.) are encoded normalization metadata/indirections used by the same lookup pipeline.

### Dependencies
- Internal package types/functions: `valueRange`, map decode/build helpers, and normalization routines consuming these tables.
- `sync.Once` from stdlib for one-time initialization of recomposition data.
- No runtime external I/O; this is pure in-memory static data.

### Integration role
- Serves as core data backend for normalization forms (especially NFKC and recomposition paths).
- Algorithm pattern implied by tables:
  1. Find block in `nfkcIndex`.
  2. Use `nfkcSparseOffset` to locate relevant sparse entries.
  3. Apply `nfkcSparseValues` mapping/flags.
  4. Use recomposition pairs from `recompMapPacked` when composing canonical sequences.

### Risks
- High fragility: any manual edit can silently break normalization correctness.
- Dense encoded constants reduce readability/debuggability.
- Off-by-one/index corruption risk across `index -> offset -> sparse values`.
- Unicode-version drift risk if upstream tables are updated but vendored copy is stale.
- Recomposition initialization bugs could surface only on specific scripts/combining sequences.

### Study notes
- Treat as generated artifact; prefer regenerating from upstream tools over hand edits.
- For debugging a code point, trace through block index and sparse range rather than scanning raw hex tables.
- `recompMapPacked` clearly includes many script-specific compositions (Latin, Greek, Cyrillic, Arabic, Indic, Kana), confirming broad canonical composition coverage.
