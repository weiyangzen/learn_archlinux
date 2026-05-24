### Chunk Notes: `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk-9b33081cc87d-00014-of-00031)

**Purpose**
- This chunk is conformance test data for bidirectional (BiDi) text handling, not executable code.
- It encodes many BiDi class sequences and expected outcomes, used as golden vectors for Qt complex-text tests.

**Important symbols / format**
- Test case line pattern: `<token classes...>; <expected value>` (for example level/reorder expectation encoded as an integer).
- Section metadata appears as:
  - `#Count:` number of cases in the section.
  - `@Levels:` expected embedding-level template (with `x` as “don’t care” positions).
  - `@Reorder:` expected visual reordering pattern.
- Tokens include Unicode BiDi classes and controls:
  - Strong/weak/neutral classes: `L, R, AL, EN, AN, ES, ET, CS, NSM, BN, WS, S, ON, B`
  - Formatting/isolation controls: `LRE, RLE, LRO, RLO, PDF, LRI, RLI, FSI, PDI`

**Dependencies**
- Conceptually depends on Unicode Bidirectional Algorithm semantics (UAX #9 class/control behavior).
- Operationally depends on the Qt test harness parser that reads this data file and checks engine output against expected levels/reorder.

**Integration role**
- Acts as a large static oracle for `qcomplextext` autotests.
- This chunk heavily stresses interactions among embeddings/overrides/isolates and boundary controls, with near-cartesian coverage in multiple `@Levels` groups.

**Risks**
- High fragility to parser assumptions (whitespace/tokenization/section parsing).
- Spec/version drift risk: if Qt BiDi behavior tracks a newer Unicode revision but data format/cases lag, false failures or missed regressions can occur.
- Large volume (`#Count` blocks in hundreds/thousands) can mask targeted debugging unless filtered by section metadata.

**Study notes**
- Read by section (`@Levels` + `@Reorder`) first; those headers define the semantic expectation class.
- Controls (`LRE/RLE/LRO/RLO/PDF` and isolates `LRI/RLI/FSI/PDI`) are the key complexity axis in this chunk.
- The repeated combinatoric patterns suggest this is generated/curated conformance data rather than handwritten cases.
