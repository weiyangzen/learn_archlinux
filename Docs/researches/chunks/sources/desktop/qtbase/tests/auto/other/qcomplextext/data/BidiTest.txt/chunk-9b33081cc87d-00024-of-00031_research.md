## `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk-9b33081cc87d-00024-of-00031)

**Purpose**
- This chunk is a large data matrix of Unicode Bidirectional Algorithm test cases (not code), focused on isolate controls and neutral/number classes.
- It provides expected outcomes for bidi level resolution/reordering via `@Levels` / `@Reorder` blocks plus many token sequences.

**Important symbols/configuration**
- Test tokens are bidi classes: `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `S`, `WS`, `ON`, `B`, plus isolate controls `LRI`, `RLI`, `FSI`, `PDI`.
- Line format is `token token ...; 3` in this chunk; the trailing value is a per-case mode/bitmask field used by the test parser.
- Control directives present:
  - `#Count:` case counts per block
  - `@Levels:` expected resolved levels for the block
  - `@Reorder:` expected visual order
- This chunk includes transitions across multiple blocks such as `@Levels: 0 0 0 1`, `...2`, `...3`, `...4`, `...5`, `...6`, then into `@Levels: 0 0 1 0`, `0 0 1 1`, `0 0 1 2`, etc.

**Dependencies / integration role**
- Consumed by Qt’s complex-text bidi test harness in the same test suite (`qcomplextext`) as authoritative expected data.
- Depends on parser support for symbolic bidi classes, directives, and block-scoped expected values.

**Risks**
- High-volume generated data: easy to break with formatting/order edits.
- Mis-parsing isolate tokens (`LRI/RLI/FSI/PDI`) can cause broad false failures.
- Unicode-version drift can invalidate expected matrices.

**Study notes**
- Treat as generated conformance data; avoid manual edits.
- When debugging failures, isolate by `@Levels` block and `#Count` segment boundaries first.
