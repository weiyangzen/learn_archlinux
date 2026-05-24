### `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `00030/00031`)

**Purpose**
- This chunk is conformance-style bidi test data: dense permutations of bidi classes and isolate controls used to validate text reordering behavior in Qt’s complex text tests.
- It is data-only (no executable logic), but it defines expected outcomes for the test harness.

**Important symbols / configuration seen**
- **Bidi classes/tokens:** `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `WS`, `ON`, `B`, `S`.
- **Isolate controls:** `LRI`, `RLI`, `FSI`, `PDI` appear heavily, including nested combinations.
- **Block metadata:**
  - `#Count:` size of cases in the block.
  - `@Levels:` expected embedding-level pattern for the block.
  - `@Reorder:` expected visual reorder index pattern.
- **Per-case suffix** like `; 4`, `; 3`, `; 5`, `; 7` indicates per-case mode/expectation selector used by the harness (exact semantic is defined by the bidi test format, not by this chunk alone).

**Dependencies**
- Depends on a parser in the Qt test suite that understands BidiTest format (`@Levels`, `@Reorder`, token sequences, counts, and trailing selectors).
- Semantically depends on Unicode Bidirectional Algorithm class definitions and isolate behavior.

**Integration role**
- Feeds `qcomplextext`/bidi auto-tests in `qtbase`.
- Acts as an authoritative expected-results matrix for isolate-heavy and Arabic-number-heavy edge cases.

**Risks / maintenance concerns**
- Very high combinatorial volume: easy to break if parser/token handling changes.
- Subtle regressions likely if isolate handling (`RLI/LRI/FSI/PDI`) or numeric class interactions (`EN/AN` with separators/NSM) are altered.
- Mixed selectors (`3/4/5/7`) in nearby regions increase risk of false failures if mode interpretation is wrong.
- Manual edits are risky; this appears generated/standardized and should be treated as fixture data.

**Study notes**
- Read by `@Levels`/`@Reorder` block, not line-by-line.
- Focus first on transitions between isolate-heavy sections and `AN/EN` sections; this chunk shows many such boundary cases.
- Use `#Count` as a quick integrity check when regenerating or diffing fixtures.
- Pay extra attention to nested isolate patterns (`... LRI/RLI/FSI ... PDI ...`) since they dominate this chunk and are frequent bidi bug sources.
