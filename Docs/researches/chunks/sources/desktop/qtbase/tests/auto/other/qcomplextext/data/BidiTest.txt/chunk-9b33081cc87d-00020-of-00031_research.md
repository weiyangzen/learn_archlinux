## CHUNK: `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk-9b33081cc87d-00020-of-00031)

**Purpose**
- This chunk is conformance test data for Unicode bidirectional (BiDi) behavior, not executable code.
- It enumerates many BiDi class/control-sequence combinations and expected outcomes used by Qt’s complex text tests.

**Important symbols/configuration in this chunk**
- BiDi classes seen heavily: `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `WS`, `ON`, `S`, `B`, `BN`.
- Formatting/embedding/isolate controls: `LRE`, `RLE`, `LRO`, `RLO`, `PDF`, `LRI`, `RLI`, `FSI`, `PDI`.
- Block metadata patterns:
  - `@Levels: ...` expected embedding levels for following test lines.
  - `@Reorder: ...` expected visual reorder mapping.
  - `#Count: ...` expected number of cases in the current block.
- Per-case line shape is consistent with test-vector grammar: token sequence + semicolon + paragraph-level bitset/selector value (e.g., `...; 7`, `...; 3`).

**Dependencies**
- Depends on Unicode BiDi algorithm semantics and BiDi class taxonomy.
- Consumed by Qt test harness/parser in `qcomplextext` tests (path context only; parser code not shown in this chunk).

**Integration role**
- Acts as an oracle dataset for regression/conformance checks in Qt text layout/shaping tests.
- This specific slice stresses interactions among embeddings/overrides (`LRE/RLE/LRO/RLO`), isolate controls (`LRI/RLI/FSI/PDI`), and boundary/neutral behavior (`PDF`, `BN`, `WS`, `S`, `ON`).

**Risks**
- High parser fragility risk if whitespace/semicolon/block-state handling is imperfect due to very large, repetitive tables.
- Unicode-version drift risk: expected results can become stale if algorithm revisions or test-suite updates occur.
- Block-state interpretation risk: wrong carryover of `@Levels`/`@Reorder` across sections can silently invalidate many cases.
- Performance risk in test execution due to combinatorial volume (counts in hundreds/thousands per section).

**Study notes**
- This chunk is a mid-file exhaustive matrix segment, not a self-contained logical module.
- Strong symmetry appears between `PDF` and `BN` sections, likely validating equivalent resolution treatment in many contexts.
- Sections like `@Levels: x 0 0 0`, `x 0 1 1`, `x 1 0 1` indicate systematic sweep over paragraph-level modes and embedding contexts.
- To fully interpret expected semantics, the file header/spec comments (outside this chunk) are required.
