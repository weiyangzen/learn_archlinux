## `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `00005/00031`)

### Purpose
This chunk is conformance test data for the Unicode Bidirectional Algorithm, used by Qt’s complex-text tests (`qcomplextext`) to verify resolved embedding levels and visual reorder output across many bidi-class combinations.

### Important symbols and configuration in this chunk
- Data lines follow the pattern: `<bidi classes...>; <bitset>`, where classes include strong/weak/neutral types and control/isolate codes (`L/R/AL/EN/AN/ES/ET/CS/NSM/ON`, `LRE/RLE/LRO/RLO/PDF/BN`, `LRI/RLI/FSI/PDI`).
- Group directives define expected outcomes for all following lines until the next group:
  - `@Levels:` expected resolved levels per codepoint (`x` = skipped/ignored position).
  - `@Reorder:` expected visual index order.
  - `#Count:` expected number of test lines in the group.
- This chunk heavily exercises:
  - Isolate interactions (`LRI/RLI/FSI/PDI`) with explicit embeddings/overrides.
  - Deep/nested cases (`@Levels` patterns like `0 x x 4` through `0 x x 8`, and many `1 ...` patterns).
  - Broad paragraph-level masks (values like `2/3/4/5/7`).

### Dependencies
- Semantic dependency on Unicode UAX #9 bidi class behavior and `BidiTest.txt` format conventions.
- Runtime dependency on Qt test parser/runner that interprets `@Levels`, `@Reorder`, and bitset masks.

### Integration role
- Pure data asset (no executable logic) feeding exhaustive matrix-style tests.
- Validates Qt text layout/reordering correctness against normative bidi expectations, especially for tricky explicit-formatting + isolate boundaries.

### Risks / maintenance concerns
- High fragility: a small parser bug (tokenization, `x` handling, mask handling) can invalidate many cases.
- Very large combinatorial surface increases runtime and debugging cost.
- Chunk is partial: it starts/ends mid-stream (including a truncated tail line), so local interpretation must avoid assuming complete group boundaries.

### Study notes
- Read this file group-by-group, not line-by-line: `@Levels`/`@Reorder` provide the meaning context.
- Prioritize understanding cases mixing `RLE/RLO/PDF/BN` with `LRI/RLI/FSI/PDI`; that is where most subtle regressions typically surface.
- Use `#Count` as a quick sanity check when validating parser completeness for each group.
