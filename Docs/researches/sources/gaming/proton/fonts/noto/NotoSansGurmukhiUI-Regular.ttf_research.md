# Research: sources/gaming/proton/fonts/noto/NotoSansGurmukhiUI-Regular.ttf

Source group: `group-017931-bea3aa6d8c4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/fonts/noto/NotoSansGurmukhiUI-Regular.ttf`
- **Purpose**: TrueType UI font asset for Gurmukhi (Punjabi script) in the Proton Noto bundle.
- **Important technical contents**: Standard TTF outline/hint tables (`glyf`, `loca`, `cvt `, `fpgm`, `prep`) plus OpenType layout tables (`GDEF`, `GPOS`, `GSUB`). Script/features visible for Indic shaping include `gur2` and features such as `abvm`, `mark`, `dist`, and GSUB Indic features (`abvs`, `blwf`, `blws`, `half`, `haln`, `nukt`, etc.).
- **Metadata/config**: Name table shows **Noto Sans Gurmukhi UI Regular**, version **2.002**, Google/Monotype credits, and OFL 1.1 licensing text.
- **Dependencies**: Requires a shaping engine (e.g., HarfBuzz/DirectWrite) that applies Indic GSUB/GPOS logic; plain rasterization alone is insufficient for correct clusters.
- **Integration role**: Provides script coverage and UI-oriented glyph forms (many `...UI...`, subscript/virama/vowel combinations) for Punjabi text rendering in Proton apps/games.
- **Risks / study notes**: Replacing/editing can break conjunct/vowel mark positioning; test shaping sequences (repha, nukta, addak, subscript forms) with `hb-shape` before/after changes.

### `sources/gaming/proton/fonts/noto/NotoSansHebrew-Regular.ttf`
- **Purpose**: TrueType Hebrew font asset in the same Proton Noto pack.
- **Important technical contents**: `GDEF/GPOS/GSUB` with Hebrew-oriented shaping; visible tags include `DFLT`, `hebr`, and features including `kern`, `mark`, `ccmp`, `dlig`.
- **Metadata/config**: Name table identifies **Noto Sans Hebrew Regular**, version **3.000**, vendor **GOOG**, Ben Nathan attribution, OFL 1.1.
- **Dependencies**: BiDi + mark shaping support in text stack is required for correct niqqud/cantillation placement and contextual substitutions.
- **Integration role**: Supplies Hebrew base letters, combining marks, punctuation/forms used by UI/game text where fallback coverage is needed.
- **Risks / study notes**: Rendering regressions are most likely in combining-mark stacks and RTL contexts; validate with mixed RTL/LTR strings and heavy mark sequences.

### `sources/gaming/proton/fonts/noto/NotoSansKannadaUI-Regular.ttf`
- **Purpose**: TrueType UI font asset for Kannada script in Proton’s Noto font set.
- **Important technical contents**: Large Indic shaping program across `GDEF/GPOS/GSUB`; visible script tags include `knd2` (and `DFLT`), with feature sets such as `abvs`, `akhn`, `blwf`, `blws`, `half`, `haln`, `nukt`, `psts`, `rphf`, plus mark/kerning/cursive positioning in GPOS.
- **Metadata/config**: Name table shows **Noto Sans Kannada UI Regular**, version **2.002**, Google/Monotype credits, OFL 1.1.
- **Dependencies**: Correct rendering depends on Indic v2 shaping support (GSUB + GPOS + mark attachment), not just codepoint-to-glyph mapping.
- **Integration role**: Handles complex Kannada conjuncts/ottu and UI-specific alternates (`...UI...`, `...alt...`, `...right...`, many subscript variants) for small-size readability.
- **Risks / study notes**: Highest complexity among the three; change risk is high for conjunct decomposition/reordering paths. Keep binary diffs minimal and run script-specific regression strings with HarfBuzz.

