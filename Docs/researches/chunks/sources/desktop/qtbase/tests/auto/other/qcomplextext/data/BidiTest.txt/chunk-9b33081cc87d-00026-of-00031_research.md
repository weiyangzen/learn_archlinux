### `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `chunk-9b33081cc87d-00026-of-00031`)

**Purpose**
- This chunk is conformance test data for Unicode Bidirectional (BiDi) behavior, used by Qt’s complex text test suite.
- It encodes expected embedding levels and visual reorder results for many BiDi class sequences, especially around isolate controls and Arabic-number contexts.

**Important symbols / configuration in this chunk**
- Structural directives:
- `@Levels:` expected resolved levels per input position.
- `@Reorder:` expected visual reordering indices.
- `#Count:` expected number of following test lines for the block.
- Data line shape:
- `<bidi classes...> ; <bitset>` (the trailing value is a paragraph-level selection mask used by the runner).
- Frequently used BiDi classes here:
- Strong/number: `L`, `R`, `AL`, `EN`, `AN`
- Separators/neutral/modifier: `ES`, `ET`, `CS`, `NSM`, `ON`, `WS`, `S`, `B`
- Isolates: `LRI`, `RLI`, `FSI`, `PDI`

**What this chunk emphasizes**
- Heavy combinatorial coverage of sequences involving `AN` plus neutrals/separators.
- Extensive isolate nesting patterns (`LRI/RLI/FSI ... PDI`) and transitions across nesting depths (seen in `@Levels` like `0 2 4 6`, `0 2 4 8`, etc.).
- Multiple reorder patterns (`0 1 2 3`, `0 3 2 1`, `0 2 1 3`), indicating different resolved direction outcomes.

**Dependencies**
- Depends on Unicode BiDi class semantics and BiDi algorithm expectations.
- Depends on a parser in Qt test code that understands this file format (`@Levels`, `@Reorder`, `#Count`, class tokens, and mask field).

**Integration role**
- Acts as authoritative expected-output input for automated BiDi regression/conformance checks in `qcomplextext`.
- Helps detect regressions in shaping/layout logic when handling RTL/LTR mixing, Arabic numbers, and isolate controls.

**Risks**
- Very high-volume, generated-style data: manual edits are error-prone.
- Any mismatch between Unicode version assumptions and this file can create false failures.
- Parser fragility risk if formatting assumptions change (block boundaries, counts, or token handling).
- Deep isolate cases are easy places for engine regressions; this chunk is specifically sensitive there.

**Study notes**
- Read block-by-block: `@Levels/@Reorder` apply to following lines until next directive block.
- Use `#Count` as a quick integrity check after modifications.
- For debugging failures, reduce failing lines to minimal class sequences first (`RLI/FSI/PDI` + `AN/EN/NSM` combos are dominant here).
- Since this is a partial chunk, header-level format definitions are not visible here; verify against file header when implementing/adjusting parser logic.
