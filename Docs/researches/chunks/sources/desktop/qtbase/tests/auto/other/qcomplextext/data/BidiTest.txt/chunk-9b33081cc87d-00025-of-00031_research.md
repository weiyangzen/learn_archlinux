### `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `9b33081cc87d-00025-of-00031`)

**Purpose**
- Data-only test corpus for Unicode Bidirectional Algorithm behavior, used by Qt complex-text tests.
- This chunk is a dense matrix of bidi-class sequences focused on isolate/control interactions and Arabic-number contexts.

**Important symbols/configuration in this chunk**
- Bidi classes appearing heavily: `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `B`, `S`, `WS`, `ON`, plus isolate controls `LRI`, `RLI`, `FSI`, `PDI`.
- Block metadata markers:
  - `#Count: ...` gives case count per block.
  - `@Levels: ...` and `@Reorder: ...` define expected resolved embedding levels/reordering for subsequent cases.
- Test case line shape: `<class sequence>; 3` (the `3` is a per-case flag/value in BidiTest format; exact semantics are format-defined, not redefined here).

**Dependencies**
- Depends on Unicode Bidi test-file conventions and class abbreviations (UAX #9 ecosystem).
- Consumed by Qt test code that parses BidiTest-format files (outside this chunk).

**Integration role**
- Provides expected outcomes for data-driven auto tests in `qcomplextext`.
- This chunk specifically stress-tests:
  - Isolate nesting (`LRI/RLI/FSI ... PDI`)
  - Number-class transitions (`EN`/`AN` with separators)
  - Neutral/whitespace/sentence-break behavior under multiple level/reorder expectations.

**Risks / maintenance concerns**
- Very high combinatorial density; parser or generator mistakes can silently skew coverage.
- Easy to misread due to repetitive near-duplicates across `@Levels` blocks.
- Unicode-version drift risk: expected levels/reorder may need synchronized updates with algorithm/version changes.
- Chunk ends mid-line (`WS AN FSI...`), so this is a partial view and should not be validated in isolation.

**Study notes**
- Read by `@Levels/@Reorder` block, not line-by-line globally.
- Track isolate-control families (`LRI/RLI/FSI/PDI`) separately from numeric families (`EN/AN/ES/ET/CS`) to reduce cognitive load.
- Use `#Count` checkpoints to verify no accidental omissions when diffing or regenerating test data.
