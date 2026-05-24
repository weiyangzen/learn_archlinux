## CHUNK Research Notes: `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (bytes `786432-1048576`)

**Purpose**
- This chunk is conformance test data for bidirectional text resolution in Qt’s complex text tests.
- It enumerates many combinations of bidi classes and formatting/isolate controls with expected embedding levels and visual reorder outcomes.

**Important Symbols / Configuration**
- Block metadata:
  - `@Levels:` expected resolved levels (includes `x` placeholders for ignored/non-rendered positions).
  - `@Reorder:` expected visual-to-logical order mapping.
  - `#Count:` number of cases in the block.
- Data rows follow a pattern like `TOKEN TOKEN ...; 3`.
  - Tokens are bidi classes/control types: `L, R, AL, EN, AN, ES, ET, CS, NSM, ON, B, S, WS, BN, LRE, RLE, LRO, RLO, PDF, LRI, RLI, FSI, PDI`.
  - The trailing `; 3` is a test applicability flag/mask used by the parser (not the level vector itself in this chunk).
- This slice heavily stresses:
  - Isolates (`LRI/RLI/FSI/PDI`) + legacy embeddings/overrides (`LRE/RLE/LRO/RLO/PDF`).
  - `BN` and `PDF` interactions.
  - High combinatorial sections (`#Count` up to thousands).

**Dependencies**
- Consumed by the qcomplextext test harness parser (not executable alone).
- Semantics depend on Unicode Bidirectional Algorithm class behavior and Qt’s bidi implementation under test.

**Integration Role**
- Acts as an external oracle dataset: Qt computes levels/reordering, then compares to this file’s expected block definitions.
- Helps catch regressions in handling nested formatting controls and isolate boundaries.

**Risks**
- Parser fragility: variable token lengths, `x` placeholders, and dense generated matrices.
- Easy misinterpretation of control tokens (`PDF`, `BN`, isolate controls) leading to false failures.
- Data-version drift risk if implementation and test data are from different Unicode revisions.

**Study Notes**
- Read per-block (`@Levels/@Reorder` + cases), not line-by-line globally.
- Prioritize sections with `0 x x *` and large `#Count` values; they encode most edge-case complexity.
