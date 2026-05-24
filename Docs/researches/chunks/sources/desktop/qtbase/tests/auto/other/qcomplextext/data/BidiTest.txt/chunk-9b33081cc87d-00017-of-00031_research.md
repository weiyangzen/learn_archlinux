## Chunk Notes: `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (bytes 4194304–4456448)

- **Purpose**
  - This chunk is conformance test data for bidirectional text behavior (Unicode UAX #9 style `BidiTest` format), not executable code.
  - It enumerates many bidi-class token sequences and expected outcomes used by Qt’s complex text test suite.

- **Important symbols / configuration observed**
  - Bidi classes in sequences: `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `BN`, `B`, `S`, `WS`, `ON`, `LRI`, `RLI`, `FSI`, `PDI`, plus explicit formatting controls `LRE`, `RLE`, `LRO`, `RLO`, `PDF`.
  - Data-line shape: `<class sequence>; <number>`, e.g. `R L LRE L; 5`.
  - Group directives:
    - `#Count: ...`
    - `@Levels: ...`
    - `@Reorder: ...`
  - Multiple group blocks are present, including dense sections like `@Levels: 1 2 x 2`, `... x 3`, up through `... x 8`, and later `@Levels: 1 x 0 0`, `1 x 1 1`, etc.

- **Dependencies**
  - Depends on a parser/runner in the Qt test code that understands `BidiTest` grouping semantics (`@Levels`, `@Reorder`, and case lines).
  - Depends on Unicode bidi class definitions and algorithm behavior expected by the version of test data bundled in this repo.

- **Integration role**
  - Acts as a golden corpus for `qtbase/tests/auto/other/qcomplextext` bidi verification.
  - Validates text layout/reordering correctness across a very broad combinatorial space, including isolate controls (`LRI/RLI/FSI/PDI`) and explicit embeddings/overrides.

- **Risks / maintenance concerns**
  - Extremely large, repetitive corpus: easy to break with accidental whitespace/line edits.
  - Parser fragility risk if code assumes fixed token forms or misses less-common group patterns.
  - Potential Unicode-version drift: engine updates without synchronized test-data expectations can cause mass failures.
  - This is a partial chunk view (starts/ends mid-stream), so block boundaries and file-header format rules are not fully visible here.

- **Study notes**
  - Treat this file as **spec data**, not hand-maintained logic.
  - Read by block: `@Levels` + `@Reorder` establish expected outputs for following cases until next directive block.
  - The trailing numeric field is consistent with standard `BidiTest` paragraph-level case encoding patterns (values like `2/4/5/7` appear frequently in this chunk).
