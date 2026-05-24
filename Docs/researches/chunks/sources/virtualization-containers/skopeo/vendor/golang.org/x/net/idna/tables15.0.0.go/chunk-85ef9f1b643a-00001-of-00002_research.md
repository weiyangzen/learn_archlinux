### `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/idna/tables15.0.0.go` (chunk 1/2)

**Purpose**
- Generated Unicode/IDNA lookup tables and trie logic for `golang.org/x/net/idna`.
- Encodes Unicode 15.0.0 normalization/mapping/status data used during domain label processing.

**Important symbols / configuration**
- `//go:build !go1.27`: this table set is selected for Go versions below 1.27.
- `const UnicodeVersion = "15.0.0"`: explicit data version pin.
- Compressed table blobs: `mappings`, `mappingIndex`, `xorData`.
- Trie API on `idnaTrie`:
  - `lookup([]byte) (uint16, int)`
  - `lookupUnsafe([]byte) uint16`
  - `lookupString(string) (uint16, int)`
  - `lookupStringUnsafe(string) uint16`
  - `lookupValue(uint32, byte) uint16`
- Large generated data arrays:
  - `idnaValues` (dense blocks)
  - `idnaIndex` (UTF-8 trie index)
  - `idnaSparseOffset`, `idnaSparseValues` (sparse blocks)

**Dependencies**
- Internal package types/data not fully shown in this chunk, notably `valueRange` and `idnaSparse.lookup`.
- Consumed by higher-level IDNA processing code in the same package (label mapping/validation/path to punycode flow).

**Integration role**
- Acts as the low-level rune classifier/mapping backend: given first UTF-8 rune, returns compact `uint16` classification/mapping token plus byte width.
- Higher layers interpret those tokens to apply IDNA mapping rules and validity checks.

**Risks / caveats**
- `lookupUnsafe`/`lookupStringUnsafe` assume valid, complete UTF-8; misuse can cause incorrect indexing behavior.
- Malformed UTF-8 handling in safe lookups returns sentinel-like `0` with varying consumed width; callers must treat this contract correctly.
- Extremely large generated tables are hard to review manually; correctness depends on generator/toolchain consistency.
- Version drift risk: behavior is fixed to Unicode 15.0.0 until regenerated.
- Build-tag split (`!go1.27`) implies alternate generated tables exist; mixed-version behavior needs awareness.

**Study notes**
- The `uint16` values appear to encode multiple semantics (status + mapping reference); decoding logic should be traced in caller code.
- This chunk is partial (1/2): sparse table tail and potentially related helpers are not fully visible here.
