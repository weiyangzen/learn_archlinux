### `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `9b33081cc87d-00010-of-00031`)

- **Purpose**
  - This chunk is conformance test data for bidirectional text behavior (Unicode bidi classes), used by Qt’s `qcomplextext` test suite.
  - It enumerates many class-sequence cases and expected outcomes compactly via shared `@Levels`/`@Reorder` blocks.

- **Important symbols / configuration in this chunk**
  - **Directives:** `@Levels: ...`, `@Reorder: ...`, `#Count: ...`.
  - **Data line shape:** `<class class ...>; <number>`.
  - **Bidi controls/classes seen heavily:** `LRE`, `LRO`, `RLE`, `RLO`, `PDF`, `BN`, `LRI`, `RLI`, `FSI`, `PDI`, plus `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `S`, `WS`, `ON`, `B`.
  - Large runs are grouped by reused expected level/reorder patterns such as `x x 1 2`, `x x 2 3`, ... up through `x x 6 6`, then a new block beginning `@Levels: 0 0 0 x`.

- **Dependencies**
  - Depends on the test harness parser understanding Unicode BidiTest-style directives and class tokens.
  - Semantics align with Unicode Bidirectional Algorithm expectations (embedding/override/isolate interactions).

- **Integration role**
  - Acts as a golden-data source: the Qt test code reads these groups and validates resolved levels and visual reordering against implementation output.
  - This slice is especially dense in nested embedding/override + isolate boundary cases (`LRI/RLI/FSI/PDI` with `PDF/BN`), which are common bidi regression hotspots.

- **Risks**
  - **Version drift:** behavior can diverge when Unicode bidi rules evolve but this data file is not updated in lockstep.
  - **Parser fragility:** incorrect handling of `@Levels`, `@Reorder`, `x` placeholders, or `#Count` group boundaries can silently invalidate test coverage.
  - **Maintenance risk:** very repetitive, high-volume tables are hard to review manually; accidental edits are difficult to spot.

- **Study notes**
  - Read per-group, not per-line: use `@Levels`/`@Reorder` headers + `#Count` to frame meaning.
  - Prioritize understanding transitions around `BN/PDF` and isolate controls; those carry most edge-case value.
  - For auditing, sample-check a few cases per block rather than scanning raw rows sequentially.
