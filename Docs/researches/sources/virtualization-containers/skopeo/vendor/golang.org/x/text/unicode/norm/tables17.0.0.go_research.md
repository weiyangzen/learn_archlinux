# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go/chunk-9fc97d542abf-00001-of-00002_research.md` |
| 2 | 262144-402801 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go/chunk-9fc97d542abf-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9fc97d542abf-00001-of-00002`

## `tables17.0.0.go` (chunk `00001/00002`) — research notes

- **Purpose**
  - Generated Unicode normalization data and lookup code for `golang.org/x/text/unicode/norm`, pinned to **Unicode 17.0.0** (`Version = "17.0.0"`).
  - Provides fast trie-based rune-property lookup used by normalization forms, especially NFC/NFKC paths shown in this chunk.

- **Important symbols / configuration**
  - `//go:build go1.27`: this table set is gated to Go 1.27 builds.
  - `MaxTransformChunkSize = 35 + maxNonStarters*4`: sizing contract for `Transform` callers to avoid `ErrShortDst` stalls.
  - `ccc` and constants (`firstMulti`, `firstCCC`, `firstLeadingCCC`, etc.): compact indices/thresholds for canonical combining class and decomposition metadata encoding.
  - `decomps` (`~19.6KB`): large packed decomposition payload.
  - `nfcTrie` and `nfkcTrie`:
    - `lookup`, `lookupString`: checked UTF-8 decoding with partial/illegal handling.
    - `lookupUnsafe`, `lookupStringUnsafe`: fast path assuming valid/full UTF-8.
    - `lookupValue`: dispatches dense-block (`*_Values`) vs sparse-block (`*_Sparse.lookup`) access.
  - Table families shown: `nfcValues`, `nfcIndex`, `nfcSparseOffset`, `nfcSparseValues`, and corresponding NFKC sections beginning (`nfkc*`).

- **Dependencies**
  - Internal dependency on package-local types/helpers (for example `valueRange`, sparse lookup helpers, `maxNonStarters`, likely defined elsewhere in `norm` package).
  - UTF-8 decoding is implemented locally in these trie methods; no external decoder dependency here.
  - `sync` is imported in this file; visible chunk does not yet show usage (likely in unseen lazy-init/table wiring later in file).

- **Integration role**
  - Core data plane for normalization transforms in this vendored `norm` package.
  - Used transitively by consumers like `skopeo` through vendored text handling; this file is foundational and not business-logic-specific.

- **Risks / maintenance concerns**
  - **Generated binary table file**: manual edits are unsafe and non-reviewable at semantic level.
  - **Version coupling**: behavior tied to Unicode 17.0.0; upstream/vendor drift can change normalization results.
  - **Build-tag gating**: `go1.27` constraint may select different table files across toolchains.
  - **Subtle API contract**: `lookup*` return `(value, size)` with special `size=0/1/2/3` invalid/incomplete semantics; misuse can cause parser edge bugs.

- **Study notes / next checks**
  - Confirm where packed `uint16` value bits are decoded into normalization actions (flags/class/decomp indexes).
  - Read remaining chunk for:
    - completion of `nfkcValues` and sparse tables,
    - any `sync.Once` or lazy init paths,
    - form wiring (`newNfcTrie/newNfkcTrie`) and cross-form sharing.
  - Cross-reference generator in upstream `golang.org/x/text` to understand table format evolution.

### Chunk 2: `chunk-9fc97d542abf-00002-of-00002`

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
