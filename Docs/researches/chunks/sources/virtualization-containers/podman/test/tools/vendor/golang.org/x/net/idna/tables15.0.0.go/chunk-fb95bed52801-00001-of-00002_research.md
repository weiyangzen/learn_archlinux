## Chunk Notes — `tables15.0.0.go` (bytes 0–262144, part 1/2)

### Purpose
Generated Unicode IDNA table implementation (`// Code generated ... DO NOT EDIT`) for `golang.org/x/net/idna`, gated by `//go:build go1.21`.  
This chunk provides Unicode 15.0.0-derived trie/table data plus UTF-8 lookup routines used to classify/map code points during IDNA processing.

### Important symbols/configuration
- `const UnicodeVersion = "15.0.0"`
- Large generated table payloads:
  - `mappings` (string blob, 6704 bytes)
  - `mappingIndex` (`[]uint16`, 1729 entries)
  - `xorData` (string blob, 4907 bytes)
  - `idnaValues` (`[8640]uint16`, dense trie blocks; comment says 135 blocks)
  - `idnaIndex` (`[2496]uint16`, trie transition index)
  - `idnaSparseOffset` (`[]uint16`) and `idnaSparseValues` (`[2180]valueRange`) for sparse blocks
- Trie API:
  - `type idnaTrie struct{}`
  - `newIdnaTrie(i int) *idnaTrie` (parameter unused in this chunk)
  - `lookup`, `lookupString` (validated UTF-8 path)
  - `lookupUnsafe`, `lookupStringUnsafe` (assume valid/full rune)
  - `lookupValue(n, b)` chooses dense (`idnaValues`) vs sparse (`idnaSparse.lookup`) path
- Decode behavior in safe lookups:
  - Illegal leading/continuation byte returns `(0, 1)` (or `(0,2)/(0,3)` depending failure point)
  - Incomplete multi-byte sequence returns `(0, 0)`

### Dependencies visible in this chunk
- Internal symbols expected elsewhere in package:
  - `idnaSparse.lookup(...)`
  - `valueRange` type
- Standard UTF-8 byte pattern logic is implemented directly (no external utf8 package call in hot path).

### Integration role
This file is the core generated data+decoder backend for IDNA code point classification/mapping in the vendored `x/net/idna` package. Other package logic likely interprets returned `uint16` values/flags to enforce IDNA rules and produce normalized output.

### Risks / maintenance concerns
- Generated table + packed values (`0xe105`, `0x3308`, etc.) are opaque and unsafe to hand-edit.
- Vendored snapshot risk: Unicode/version drift if upstream `x/text`/`x/net` tables update.
- `lookupUnsafe`/`lookupStringUnsafe` can read out of bounds if caller violates precondition (must start at full valid rune).
- Any mismatch between dense/sparse tables and decoder logic can cause subtle domain-processing errors.

### Study notes
- Compression strategy is mixed dense+sparse trie:
  - Dense for `n < 133` (`idnaValues[n<<6 + b]`)
  - Sparse fallback via `idnaSparseOffset`/`idnaSparseValues`
- Safe and unsafe lookup variants are duplicated for `[]byte` and `string` to avoid conversions.
- This is only part 1/2; sparse table/value definitions are still ongoing at chunk end, so full semantic mapping details require chunk 2.
