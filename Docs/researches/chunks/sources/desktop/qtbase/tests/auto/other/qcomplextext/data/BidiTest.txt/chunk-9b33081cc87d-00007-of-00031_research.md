## CHUNK Notes — `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk-9b33081cc87d-00007-of-00031)

### Purpose
This chunk is conformance test data for Unicode Bidirectional Algorithm behavior used by Qt’s `qcomplextext` tests.  
It enumerates exhaustive bidi-class sequences and expected outcomes (resolved levels + visual reorder) for explicit-formatting/isolate-heavy cases.

### Important symbols / configuration
- Data line shape: `<class tokens>; <bitset>`
  - Example tokens here: `L, R, AL, EN, AN, NSM, ES, ET, CS, B, S, WS, ON, LRE, LRO, RLE, RLO, PDF, BN, LRI, RLI, FSI, PDI`.
- `@Levels:` expected resolved embedding levels per logical position.
  - `x` means “not participating / skipped” (commonly formatting/BN-elided positions).
- `@Reorder:` expected visual ordering indexes.
- `#Count:` number of cases in the current block.
- Bitset field uses paragraph-level applicability flags (seen values like `4`, `5`, `7`).

### Dependencies
- Semantic dependency on Unicode UAX #9 bidi rules and the BidiTest format conventions.
- Consumed by Qt’s bidi test parser/harness (no runtime production dependency).

### Integration role
- Acts as authoritative fixture input for regression/conformance checks in Qt text layout.
- This specific chunk stresses:
  - explicit embeddings/overrides (`LRE/LRO/RLE/RLO/PDF/BN`)
  - isolate controls (`LRI/RLI/FSI/PDI`)
  - neutral/number interactions (`ES/ET/CS/WS/ON`, `EN/AN/NSM`)
  - multiple grouped expectation regimes via repeated `@Levels/@Reorder` headers.

### Risks / pitfalls
- Parser correctness risk: `@Levels/@Reorder` are stateful across many following lines.
- Indexing risk: `x` entries and format controls can desync reorder/level indexing if filtering is wrong.
- Maintenance risk: highly repetitive matrix; manual edits are error-prone.
- Drift risk: Unicode version updates can legitimately change expectations.
- Chunk is mid-file; first lines likely inherit headers from earlier content not shown here.

### Study notes
- Treat this as generated canonical data; prefer regeneration over hand-editing.
- Validate parser behavior around:
  - bitset interpretation,
  - `x` handling,
  - reorder index mapping after ignored chars.
- The `AN`/`EN` blocks show frequent level shifts (`2/3/4/5/7`) that are useful for catching subtle embedding/isolation bugs.
