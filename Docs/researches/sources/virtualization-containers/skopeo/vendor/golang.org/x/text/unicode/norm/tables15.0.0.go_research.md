# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables15.0.0.go

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables15.0.0.go`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables15.0.0.go/chunk-e862d5ecde6a-00001-of-00002_research.md` |
| 2 | 262144-395028 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables15.0.0.go/chunk-e862d5ecde6a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e862d5ecde6a-00001-of-00002`

## CHUNK Notes — `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/tables15.0.0.go` (bytes 0–262144)

### Purpose
- Generated Unicode normalization table code (`go generate`) for `golang.org/x/text/unicode/norm`, build-tagged for `!go1.27`.
- Provides core lookup data + trie lookup routines for normalization processing, especially NFC and NFKC paths.
- Encodes large decomposition and property datasets in compact table/trie form for fast runtime lookups.

### Important symbols / configuration
- `Version = "15.0.0"`: Unicode data version baked into this table set.
- `MaxTransformChunkSize = 35 + maxNonStarters*4`: transform buffer sizing contract (depends on symbols outside this chunk).
- Canonical combining class support:
  - `ccc [56]uint8`
  - range constants like `firstCCC`, `firstLeadingCCC`, `firstCCCZeroExcept`, etc.
- Decomposition data:
  - `decomps` byte array (`// decomps: 19426 bytes`) containing encoded decomposition mappings/expansions.
- NFC trie implementation:
  - `type nfcTrie struct{}`
  - `lookup`, `lookupUnsafe`, `lookupString`, `lookupStringUnsafe`
  - `lookupValue` dispatching dense (`nfcValues`) vs sparse (`nfcSparse`) blocks.
  - table metadata comments include size + checksum (`721e0f15a4524bda`).
- NFKC trie implementation (same method pattern):
  - `type nfkcTrie struct{}`
  - method set mirrors NFC for `[]byte` and `string`, safe/unsafe variants.
  - table metadata shows larger footprint + checksum (`4d294206c9ae0ba8`).
- Dense/sparse table components shown:
  - `nfcValues`, `nfcIndex`, `nfcSparseOffset`, `nfcSparseValues`
  - `nfkcValues`, `nfkcIndex` (chunk ends while still inside `nfkcValues` dump).

### Dependencies
- Imports `sync` (not yet used within visible lines; likely used later in file or related lazy init sections).
- Relies on types/symbols defined elsewhere in package:
  - e.g., `maxNonStarters`, `valueRange`, sparse lookup helpers (`nfcSparse`, `nfkcSparse`), transform logic.

### Integration role
- Acts as foundational data layer used by higher-level normalization algorithms in `norm` package.
- Higher-level transform/decompose/compose code can call trie lookups to classify runes and fetch decomposition behavior efficiently.
- Safe/unsafe lookup split supports both validated and fast-path call sites.

### Risks / caveats
- Generated file: manual edits are fragile and likely overwritten.
- Very large static tables increase source size and can affect binary/data footprint.
- `lookupUnsafe*` methods require fully valid UTF-8 rune at start; misuse can yield incorrect behavior.
- Invalid UTF-8 handling is deliberate (returns fallback value and byte width); callers must respect width semantics.
- This chunk is partial for NFKC table data; full interpretation requires remaining file bytes.

### Study notes
- To understand value encoding (`0xa000`, `0x81xx`, etc.), trace consumers in non-generated `norm` package files.
- Compare NFC vs NFKC table density/sparse distribution to understand compatibility vs canonical complexity.
- Follow `lookupValue` + sparse structures first; they explain most runtime behavior without decoding full `decomps` blob.
- Confirm where `sync` is applied and how tables are initialized/cached in the unseen remainder.

### Chunk 2: `chunk-e862d5ecde6a-00002-of-00002`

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
