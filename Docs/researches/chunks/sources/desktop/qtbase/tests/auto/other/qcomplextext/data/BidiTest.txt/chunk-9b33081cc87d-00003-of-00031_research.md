### CHUNK Notes: `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (bytes 524288–786432)

**Purpose**
- This chunk is conformance test data for the Unicode Bidirectional Algorithm (UAX #9), used by Qt’s complex text tests.
- It enumerates input bidi-class sequences and expected outcomes (embedding levels + visual reorder indices).

**Important symbols / configuration**
- Control/meta directives: `@Levels:`, `@Reorder:`, `#Count:`.
- Core bidi classes seen here: `L, R, AL, EN, AN, ES, ET, CS, NSM, ON, B, S, WS, BN`.
- Explicit formatting/isolation controls: `LRE, RLE, LRO, RLO, PDF, LRI, RLI, FSI, PDI`.
- `x` in `@Levels` means “don’t-care” positions for expected level assertions.
- Large combinatorial blocks (e.g. counts like `1708`, `1963`, `5328`) show exhaustive matrix coverage.

**Dependencies**
- Depends on Unicode bidi class semantics and rule ordering from UAX #9.
- Consumed by Qt autotest code in `qcomplextext` test suite (parser/executor not shown in this chunk).

**Integration role**
- Acts as a golden-data source for regression checking Qt text layout/reordering behavior.
- Covers interactions between legacy embeddings/overrides (`LRE/RLE/LRO/RLO/PDF`) and newer isolate controls (`LRI/RLI/FSI/PDI`), which is critical for modern bidi correctness.

**Risks**
- High fragility: small manual edits can silently invalidate expected counts/order.
- Version skew risk: if Unicode bidi rules/classes evolve but this dataset isn’t synced, tests can become misleading.
- Partial-chunk context risk: this section is mid-file; structural assumptions (global headers/format version) must be confirmed from earlier bytes.

**Study notes**
- This segment is dominated by systematic cartesian expansions of class/control combinations.
- Repeated level profiles (`0 0 0`, `0 1 0`, `0 2 0`, etc.) suggest grouped scenarios validating specific rule families rather than ad-hoc cases.
- Best way to study: map one block at a time (`@Levels` + `@Reorder` + cases + `#Count`) and verify how each control class changes expected levels/reorder behavior.
