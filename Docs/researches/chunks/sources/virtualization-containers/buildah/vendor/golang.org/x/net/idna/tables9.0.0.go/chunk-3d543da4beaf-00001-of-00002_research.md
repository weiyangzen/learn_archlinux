## CHUNK Research Notes — `sources/virtualization-containers/buildah/vendor/golang.org/x/net/idna/tables9.0.0.go` (bytes 0–262144)

### Purpose
This chunk is a generated IDNA Unicode table implementation for `golang.org/x/net/idna`, specifically for `UnicodeVersion = "9.0.0"` and guarded by `//go:build !go1.10`.  
It provides fast rune classification/mapping lookup data and trie traversal helpers used by IDNA processing.

### Important symbols and configuration
- `const UnicodeVersion = "9.0.0"`: hard-pins table semantics to Unicode 9.0.0.
- Build tag `!go1.10`: this file is a compatibility variant selected only for older Go toolchains.
- Large generated data blobs:
  - `mappings string` (commented size ~8175 bytes): normalization/remap payload.
  - `xorData string` (commented size ~4855 bytes): compressed transform payload.
- Trie API:
  - `type idnaTrie struct{}`
  - `newIdnaTrie(i int) *idnaTrie`
  - `lookup`, `lookupUnsafe` for `[]byte`
  - `lookupString`, `lookupStringUnsafe` for `string`
  - `lookupValue(n uint32, b byte) uint16`
- Core tables:
  - `idnaValues [8064]uint16` (dense blocks)
  - `idnaIndex [2240]uint16` (multi-byte UTF-8 trie index)
  - `idnaSparseOffset []uint16`
  - `idnaSparseValues [1869]valueRange` (sparse compressed ranges; chunk cuts off mid-table)

### Dependencies
- Internal package dependencies (not fully shown in chunk):
  - `idnaSparse.lookup(...)` is called by `lookupValue`, so `idnaSparse` must be defined elsewhere in package.
  - `valueRange` type is used for sparse entries and defined outside this snippet.
- No external runtime calls; this is table-driven logic plus UTF-8 byte checks.

### Integration role
- This file is a low-level data+lookup backend for higher-level IDNA validation/mapping logic in `x/net/idna`.
- Callers feed UTF-8 input; these functions return compact `uint16` classification values used by upper layers to decide validity, mapping, and normalization behavior.

### Risks and caveats
- Generated file: manual edits are unsafe and likely overwritten (`DO NOT EDIT` header).
- Unicode data is fixed at 9.0.0; behavior may differ from newer Unicode/IDNA expectations.
- UTF-8 error behavior is encoded as `(0, sz)` with varying `sz` (1/2/3/0); callers must interpret correctly to avoid desync/incorrect fallback.
- `lookupUnsafe`/`lookupStringUnsafe` assume valid/full UTF-8 rune at start; misuse can produce wrong classification.
- Large static tables increase binary/data footprint but trade for speed.

### Study notes
- Read flow in this order:
  1. `lookup*` functions for UTF-8 decoding and validation branches.
  2. `lookupValue` for dense-vs-sparse dispatch (`n < 124` fast path).
  3. Table comments (sizes/checksum) to understand memory layout expectations.
- The `uint16` values appear to encode category/action flags and mapping references, but exact bit layout is not in this chunk; confirm in companion IDNA logic files before deriving semantics.
