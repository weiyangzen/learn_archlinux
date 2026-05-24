## CHUNK Notes — `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go` (bytes `0-262144`)

### Purpose
Generated Unicode normalization data/runtime for `golang.org/x/text/unicode/norm` (build tag `go1.27`), specifically Unicode `Version = "17.0.0"`.  
This chunk contains large precomputed tables and trie lookup code used by normalization forms (at least NFC and NFKC in this view).

### Important symbols and configuration
- `Version`, `MaxTransformChunkSize`: normalization metadata and buffer-progress guarantee constant.
- `ccc`, `firstMulti`, `firstCCC`, `endMulti`, `firstLeadingCCC`, etc.: compact encoding boundaries for canonical combining class and decomposition metadata.
- `decomps [...]byte` (`19650 bytes`): packed decomposition payloads used by normalization logic.
- `nfcTrie` / `nfkcTrie`:
  - `lookup`, `lookupString`: safe UTF-8 decode + trie lookup with length/continuation checks.
  - `lookupUnsafe`, `lookupStringUnsafe`: no safety checks; expects full valid UTF-8 rune.
  - `lookupValue`: dispatches dense vs sparse block lookup.
- Dense/sparse table structures:
  - NFC: `nfcValues`, `nfcIndex`, `nfcSparseOffset`, `nfcSparseValues`.
  - NFKC: analogous structures begin in this chunk (`nfkcValues` shown partially).
- `newNfcTrie(i int)` / `newNfkcTrie(i int)`: constructors returning stateless trie objects (input arg appears API-shape related in this chunk).

### Dependencies
- Package-local dependencies: relies on types/functions not shown in this chunk (`valueRange`, sparse lookup object/methods, normalization engine code).
- Standard lib: imports `sync` (usage not visible in this chunk; likely used later in file/other chunk).
- Build constraint: `//go:build go1.27`.

### Integration role
This file is the data/lookup backbone for normalization transforms:
- Fast rune classification via trie index/value tables.
- Mapping from rune properties to decomposition/composition behavior.
- Shared by higher-level NFC/NFKC transform pipelines elsewhere in `norm` package.

### Risks and caveats
- Generated/vendor file: manual edits are unsafe and will diverge from generator output.
- Huge static tables: binary size and memory footprint impact.
- `unsafe` lookup methods can panic or misbehave if caller violates preconditions.
- Error signaling in safe lookups is subtle (`v=0` with varying `sz`), so callers must interpret `sz` correctly.
- Unicode-version pinning (`17.0.0`) may diverge from other components expecting different normalization data.
- Chunk is partial (starts mid-file context and ends mid-`nfkcValues`), so full init/usage paths are not fully visible here.

### Study notes
- To understand value semantics (`0xa000`, `0x81xx`, etc.), trace decoding logic in other `norm` source files that interpret trie values and decomposition indices.
- Verify where `decomps` offsets are consumed and how `maxNonStarters` participates in `MaxTransformChunkSize`.
- Compare with upstream `golang.org/x/text` generator outputs when auditing correctness/regressions.
