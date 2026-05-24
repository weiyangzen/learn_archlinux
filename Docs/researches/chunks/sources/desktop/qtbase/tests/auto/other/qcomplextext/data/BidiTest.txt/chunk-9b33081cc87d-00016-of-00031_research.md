### `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `00016/00031`)

- **Purpose**
  - This chunk is part of a large, table-driven conformance corpus for bidirectional text handling in Qt’s complex text tests.
  - It enumerates thousands of token sequences using Unicode bidi classes (`R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `LRI`, `RLI`, `FSI`, `PDI`, `LRE`, `RLE`, `LRO`, `RLO`, `PDF`, `BN`, etc.) with expected outcomes.

- **Important symbols / configuration**
  - Structural directives in this chunk:
    - `@Levels: ...`
    - `@Reorder: ...`
    - `#Count: ...`
  - Test rows follow a compact pattern like:
    - `<class sequence>; <expected value>`
  - `x` in `@Levels` appears to mark positions that are intentionally ignored/removed (typically formatting/control effects), while numeric levels and reorder vectors define expected bidi resolution/reordering behavior for the section.

- **Dependencies**
  - Depends on Qt test code that parses this format and applies the Unicode Bidirectional Algorithm.
  - Semantics depend on Unicode bidi class definitions and version-aligned test expectations.

- **Integration role**
  - Serves as golden test data for `qcomplextext` auto-tests.
  - Validates edge cases around:
    - embedding/override controls (`LRE/RLE/LRO/RLO/PDF`)
    - isolates (`LRI/RLI/FSI/PDI`)
    - neutrals/separators and numeric interactions (`WS/ON/S/B/ES/ET/CS`, `EN/AN`)
  - The repeated section headers with different `@Levels/@Reorder` settings indicate batched expectation contexts reused across many permutations.

- **Risks**
  - Extremely large combinatorial coverage can make parser/runtime performance sensitive.
  - Easy to break if parser assumptions about directives (`@Levels`, `@Reorder`, `x`) are strict.
  - Unicode-version drift can cause widespread expectation mismatches.
  - Manual edits are high-risk due to dense, repetitive, non-self-describing rows.

- **Study notes**
  - Treat this as machine-generated/standard-derived data, not hand-authored logic.
  - For debugging, focus on one `@Levels/@Reorder` block at a time and trace a single failing sequence through the bidi resolver.
  - The chunk emphasizes high-complexity control-flow interactions (especially isolate + embedding mixes), which are typical regression hotspots in bidi engines.
