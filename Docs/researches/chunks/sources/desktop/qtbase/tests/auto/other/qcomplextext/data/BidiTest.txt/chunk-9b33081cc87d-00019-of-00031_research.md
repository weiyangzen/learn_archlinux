## `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `chunk-9b33081cc87d-00019-of-00031`)

- **Purpose**
  - This chunk is conformance test data for bidirectional text resolution/reordering, not executable code.
  - It enumerates many bidi-class sequences (especially around `AN`, `EN`, isolates, and explicit embedding controls) with expected outcomes.

- **Important symbols / configuration**
  - **Bidi classes and controls** used heavily: `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `S`, `WS`, `ON`, `BN`, `LRE`, `RLE`, `LRO`, `RLO`, `PDF`, `LRI`, `RLI`, `FSI`, `PDI`, `B`.
  - **Block metadata**:
    - `@Levels:` expected resolved embedding levels template for following cases.
    - `@Reorder:` expected visual reorder indices.
    - `#Count:` number of cases in that block.
  - **Per-line suffix** like `; 2`, `; 3`, `; 4`, `; 5`, `; 7` is the test-mode bitset/paragraph-level selection field used by BidiTest-format consumers (inferred from standard BidiTest structure).

- **Dependencies**
  - Consumed by Qt’s complex text/bidi test harness (`qcomplextext` auto tests).
  - Semantics depend on Unicode Bidirectional Algorithm test-file conventions (UAX #9 / UCD BidiTest format).

- **Integration role**
  - Acts as a golden corpus for regression and conformance checks of Qt bidi behavior.
  - This chunk specifically stresses interactions between:
    - Arabic/European numbers (`AN`/`EN`)
    - weak/neutral classes (`ES`/`ET`/`CS`/`NSM`/`ON`/`WS`/`S`)
    - explicit embeddings/overrides and isolate controls (`LRE`/`RLE`/`LRO`/`RLO`/`PDF`, `LRI`/`RLI`/`FSI`/`PDI`).

- **Risks**
  - Manual edits are high-risk: one token/spacing/count mismatch can invalidate large test regions.
  - Version drift risk if Unicode bidi rules/data version changes while this file stays pinned.
  - This chunk ends mid-stream (`AN LRO CS CS;`), so local interpretation must be treated as partial.

- **Study notes**
  - Analyze by `@Levels`/`@Reorder` block, not individual lines.
  - Use `#Count` to sanity-check parser/generator behavior.
  - Focus on why the mode bitset changes across similar patterns (e.g., when strong `R/AL` context appears).
