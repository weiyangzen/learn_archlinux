## CHUNK Research Notes: `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/norm/tables15.0.0.go` (bytes 0–262144)

### Purpose
This is a generated Unicode normalization data file for `golang.org/x/text/unicode/norm` (vendored into Moby).  
It provides versioned lookup tables and trie logic used by normalization forms (notably NFC and NFKC in this chunk) to map UTF-8 runes to normalization properties/decomposition behavior.

### Important symbols/configuration
- Build/config:
  - `//go:build !go1.27`
  - `Version = "15.0.0"`
  - `MaxTransformChunkSize = 35 + maxNonStarters*4` (depends on symbol defined elsewhere).
- Core data:
  - `ccc` table and constants (`firstMulti`, `firstCCC`, `firstLeadingCCC`, etc.) for canonical combining class/decomposition indexing boundaries.
  - Massive `decomps` byte blob (commented as 19426 bytes) encoding decomposition payloads.
- Trie implementations:
  - `nfcTrie` and `nfkcTrie` with:
    - `lookup([]byte)` / `lookupString(string)` (safe; validates UTF-8 starter/continuation, handles short input with `sz=0`).
    - `lookupUnsafe` variants (assume full valid UTF-8 and enough bytes).
    - `lookupValue` dispatching between dense block tables and sparse tables.
- Table sets shown:
  - NFC: `nfcValues`, `nfcIndex`, `nfcSparseOffset`, `nfcSparseValues`.
  - NFKC: parallel structures (`nfkcValues`, `nfkcIndex`, etc.; chunk ends mid-NFKC data).

### Dependencies (from/into this chunk)
- External symbols/types used but defined elsewhere in `norm` package:
  - `maxNonStarters`, `valueRange`, sparse lookup helpers (`nfcSparse`, `nfkcSparse`), and transform/composition logic consuming trie values.
- Standard library:
  - `sync` is imported; likely used for lazy init paths later in file/other chunk.

### Integration role
- This file is the data/lookup backbone for normalization operations in vendored `x/text`.
- Callers in normalization pipelines use trie values to decide decomposition/reordering/composition behavior.
- The explicit UTF-8 validation behavior here affects how malformed input is handled across higher-level `Transform`/normalization APIs.

### Risks and pitfalls
- Generated artifact: manual edits are brittle and will be overwritten by `go generate`.
- Unsafe lookup functions can panic on short/invalid byte sequences if callers violate preconditions.
- Semantics are tightly coupled to Unicode version 15.0.0; mixed-version tables/code can produce subtle normalization mismatches.
- Large static tables increase binary size and make code review difficult; correctness depends on generator integrity.

### Study notes
- For understanding value encoding (`0xa000`, `0x81xx`, etc.), inspect companion decoder logic in other `norm` files.
- The safe lookup methods are a good entry point to understand error/partial-input behavior.
- This chunk is partial (ends inside `nfkcValues`), so full NFKC table coverage and any late-file init/use paths require chunk 2.
