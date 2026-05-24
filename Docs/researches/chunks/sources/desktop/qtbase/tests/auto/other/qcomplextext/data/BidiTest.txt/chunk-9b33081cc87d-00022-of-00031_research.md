### `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `chunk-9b33081cc87d-00022-of-00031`)

**Purpose**
- Data-only conformance corpus for bidi behavior in Qt complex text tests.
- This chunk is a dense matrix of bidi-class sequences and expected outcomes, focused on explicit formatting controls (`LRE/LRO/RLE/RLO/PDF`) plus isolate controls (`LRI/RLI/FSI/PDI`).

**Important symbols / configuration seen**
- Bidi classes: `L, R, AL, EN, AN, ES, ET, CS, NSM, WS, ON, B, S, BN`.
- Control classes heavily exercised: `LRE, RLE, LRO, RLO, PDF, LRI, RLI, FSI, PDI`.
- Block directives:
  - `@Levels:` expected resolved embedding levels (`x` appears as a skip/ignore marker).
  - `@Reorder:` expected visual reorder index mapping.
  - `#Count:` number of test rows in each block.
- Data-row shape in this chunk: `<class sequence>; <number>` (number behaves like a mode/selector field per file format).

**Dependencies**
- Depends on Unicode Bidirectional Algorithm semantics and class definitions.
- Depends on the test harness parser in `qcomplextext` tests understanding `@Levels/@Reorder/#Count` sections and class-token rows.

**Integration role**
- Serves as ground-truth input for regression/conformance tests of Qt’s bidi resolution and reordering logic.
- This region specifically stress-tests interactions between embeddings/overrides and isolate boundaries across many paragraph-level scenarios (`x 2 2 1` through `x 4 1 1` in this chunk).

**Risks / maintenance concerns**
- Extremely high combinatorial volume: small parser or tokenizer regressions can invalidate many cases at once.
- Manual edits are risky; repetitive patterns make accidental corruption hard to spot.
- Version drift risk if Unicode bidi test format/expectations change but this dataset or parser logic is not updated in lockstep.

**Study notes**
- Strong patterning suggests generated/exhaustive coverage rather than hand-authored cases.
- Repeated paired sections (`PDF` vs `BN`, multiple `@Reorder` variants) are useful anchors for checking normalization of formatting/boundary behavior.
- Rare high resolved levels (`7`) and deep isolate/override combinations indicate this chunk targets edge behavior, not just common text flows.
