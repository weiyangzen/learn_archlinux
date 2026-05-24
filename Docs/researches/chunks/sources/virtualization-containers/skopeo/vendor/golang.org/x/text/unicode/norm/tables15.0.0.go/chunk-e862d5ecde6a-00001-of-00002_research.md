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
