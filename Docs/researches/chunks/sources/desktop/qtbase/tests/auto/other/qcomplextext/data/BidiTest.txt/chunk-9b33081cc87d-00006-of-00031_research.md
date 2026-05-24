### `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `00006/00031`)

- **Purpose**
  - This chunk is conformance-style test data for the Unicode Bidirectional Algorithm (UBA), used by Qt’s complex text tests.
  - It enumerates many bidi-class sequences and expected outcomes (embedding levels and visual reorder), especially for explicit formatting and isolate behavior.

- **Important symbols / configuration visible in this chunk**
  - Bidi classes include strong/weak/neutral and controls: `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `S`, `WS`, `ON`, `BN`, `LRE`, `RLE`, `LRO`, `RLO`, `PDF`, `LRI`, `RLI`, `FSI`, `PDI`, `B`.
  - Block headers configure expected behavior for following cases:
    - `@Levels:` patterns like `1 x 2 x`, `1 x x 0`, `2 0 0`, etc.
    - `@Reorder:` vectors like `2 0`, `3 0`, `0 1 2`.
    - `#Count:` gives number of cases in each block.
  - Case line format is `class class ...; expected-level` (with expected level or outcome tied to the active `@Levels/@Reorder` block).

- **Dependencies**
  - Depends on UBA class semantics and control behavior (UAX #9 rules).
  - Depends on Qt test harness parser assumptions for this text format (headers, semicolons, token spacing, block scoping).

- **Integration role**
  - Acts as a high-volume golden dataset for regression testing bidi resolution in `qcomplextext`-related tests.
  - Verifies difficult interactions: explicit embeddings/overrides (`LRE/RLE/LRO/RLO/PDF`), removed boundary neutral (`BN`), isolates (`LRI/RLI/FSI/PDI`), and Arabic-number (`AN`) paths.

- **Risks**
  - Format fragility: parser breakage if whitespace/header syntax changes.
  - Unicode-version drift: expectations may become stale if engine rules/data update but test vectors are not synchronized.
  - Large combinatorial sections can hide targeted intent, making failures hard to triage quickly.

- **Study notes**
  - This chunk is dominated by exhaustive matrix expansions rather than hand-authored edge cases.
  - Useful approach: read by block (`@Levels/@Reorder`) and class-family focus (e.g., all `AN` sections), not line-by-line.
  - The transition from broad `R/AL/...` combinations into dense `AN`-focused blocks suggests staged coverage of specific UBA rule groups.
