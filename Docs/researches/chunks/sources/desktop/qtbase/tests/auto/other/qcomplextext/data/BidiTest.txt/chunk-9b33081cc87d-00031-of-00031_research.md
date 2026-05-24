## `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `00031/00031`)

### Purpose
- This chunk is the tail of a **Unicode Bidirectional Algorithm conformance dataset** used by Qt’s complex text test suite (`qcomplextext`).
- It enumerates expected embedding levels and visual reorder results for many bidi class sequences, including modern isolate controls and legacy formatting controls.

### Important symbols / configuration in this chunk
- `@Levels:` expected resolved bidi levels per token position (`x` marks positions excluded from level comparison, typically explicit formatting controls).
- `@Reorder:` expected visual index order after bidi reordering.
- Test rows like `L EN R AL; 4`:
  - Left side: sequence of bidi classes (`L`, `R`, `AL`, `EN`, `AN`, `NSM`, `ES`, `ET`, `CS`, `ON`, `WS`, `B`, `S`, `LRI`, `RLI`, `FSI`, `PDI`, `LRE`, `RLE`, `LRO`, `RLO`, `PDF`).
  - Right side (`; 4` etc.): expected paragraph/base level or scenario marker used by the parser.
- `#Count:` per block case count; file ends with `#Total Count: 490846`.

### Dependencies
- Depends on bidi class definitions and algorithm behavior from Unicode UAX #9 semantics.
- Consumed by Qt test code that parses this textual format and validates engine output against `@Levels`/`@Reorder` expectations.

### Integration role
- Acts as golden reference input for regression/conformance tests in `qtbase` text shaping/layout logic.
- This final chunk especially stresses:
  - numeric interactions (`EN`/`AN` with separators/terminators),
  - isolates (`LRI/RLI/FSI/PDI`),
  - explicit embeddings/overrides (`LRE/RLE/LRO/RLO/PDF`),
  - deeply nested/high-level edge cases (very large level values near file end).

### Risks / maintenance concerns
- Extremely large, dense matrix data: easy to corrupt with whitespace/order edits.
- Parser sensitivity: token spacing, delimiters, and control symbol spelling must remain exact.
- Mixed legacy formatting controls and isolate controls can hide subtle regressions if updates are partial.
- High-count corpus can increase test runtime and make debugging failures noisy without block-level filtering.

### Study notes
- Read by block: `@Levels` + `@Reorder` define oracle; subsequent lines are the cases covered by that oracle.
- Focus on anomalous transitions in this chunk:
  - shifts between expected outcomes `4/5/7`,
  - `x` placeholders around formatting controls,
  - mirrored case-pairs with opposite paragraph direction (e.g., low-level vs high-level `@Levels` variants).
- For debugging failures, first map failing sequence back to its nearest `@Levels/@Reorder` header and `#Count` block to understand intended directional context.
