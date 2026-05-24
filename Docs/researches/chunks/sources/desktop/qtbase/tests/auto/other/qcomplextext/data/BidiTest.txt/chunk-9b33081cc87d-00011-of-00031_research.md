## `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `00011/00031`)

### Purpose
This chunk is conformance test data for the Unicode Bidirectional Algorithm, not executable code.  
It enumerates large class-sequence matrices and expected outcomes used by Qt’s complex text tests.

### Important symbols / configuration observed
- **Bidi classes**: `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `S`, `WS`, `ON`, `BN`, `B`.
- **Directional controls / isolates**: `LRE`, `RLE`, `LRO`, `RLO`, `PDF`, `LRI`, `RLI`, `FSI`, `PDI`.
- **Block directives**:
  - `#Count: ...` size of the current block
  - `@Levels: ...` expected embedding-level template (includes `x` placeholders)
  - `@Reorder: ...` expected visual reorder mapping
- **Data-line format**: token sequence + `; <number>` (here mostly `2`/`3`), indicating which paragraph-level modes that test line applies to.

### Dependencies
- Depends on Unicode bidi class semantics and control-character behavior (UAX #9 model).
- Consumed by Qt test harness logic in `qcomplextext` tests (parser/executor is outside this chunk).

### Integration role
- Acts as a canonical fixture corpus for validating Qt bidi resolution and reordering behavior across:
  - neutral/separator interactions (`ES/ET/CS/ON/WS/S`)
  - combining marks (`NSM`)
  - explicit embeddings/overrides (`LRE/RLE/LRO/RLO/PDF`)
  - isolate handling (`LRI/RLI/FSI/PDI`)
- The grouped `@Levels/@Reorder` sections compress many cases under shared expected results.

### Risks
- **High fragility**: tiny edits can invalidate many conformance cases.
- **Parser sensitivity**: directives, token order, and separators must stay exact.
- **Version drift risk**: if Unicode test definitions evolve, this file can become stale relative to expected engine behavior.
- **Chunk boundary caveat**: this is a partial view; trailing lines are truncated mid-series, so local interpretation must not assume section completion.

### Study notes
- Read this file as **data grammar + matrix coverage**, not as line-by-line unique logic.
- Start from each `@Levels/@Reorder` block, then sample representative rows instead of reading every permutation.
- Focus on transitions where expected selector changes (`; 2` vs `; 3`) and where isolate/control tokens appear, since those tend to reveal edge-case bidi behavior.
