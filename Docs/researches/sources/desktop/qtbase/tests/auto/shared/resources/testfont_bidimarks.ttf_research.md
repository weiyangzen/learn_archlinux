# Research: sources/desktop/qtbase/tests/auto/shared/resources/testfont_bidimarks.ttf

Source group: `group-016459-0e41417b7613`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/shared/resources/test.ttf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/shared/resources/test.ttf)
- **Purpose:** Small TrueType test fixture for Qt auto tests; appears to be a specialized synthetic font (`QtsSpecialTestFont`) rather than a user-facing asset.
- **Important symbols/config:** Standard TrueType tables are present (`cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, `OS/2`, plus hinting tables `cvt `, `fpgm`, `prep`). Embedded names include `Dotty`, `uni200D`, `uniFFFC`.
- **Dependencies:** Consumed through Qt’s font loading/shaping path (font parser + glyph mapping); tests rely on exact table content and glyph metrics.
- **Integration role:** Shared binary fixture under `tests/auto/shared/resources`; likely used when tests need deterministic glyph coverage/metrics for edge cases.
- **Risks:** Binary blob is hard to diff; accidental re-export can change checksums/metrics and break tests silently. Limited charset can trigger fallback fonts if loading fails.
- **Study notes:** Validate with `ttx -l`, `ttx -t name -t cmap`, and compare glyph/advance changes before and after edits.

## [sources/desktop/qtbase/tests/auto/shared/resources/testfont.ttf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/shared/resources/testfont.ttf)
- **Purpose:** Main bidi-focused Qt test font (`QtBidiTestFont`) with broad scripted coverage for layout/shaping tests.
- **Important symbols/config:** Contains OpenType layout tables (`GDEF`, `GPOS`, `GSUB`) and `kern`, plus TrueType hinting/program tables. Name metadata shows version `1.00` and historical test-font provenance. `cmap` includes Hebrew block glyph names (`uni05D0`…`uni05EA`) and supplementary-plane entries (`u10330`…).
- **Dependencies:** Depends on stable behavior of OpenType shaping and bidi processing in Qt’s text stack.
- **Integration role:** Foundational fixture for tests asserting bidi order, shaping, positioning, and script mixing behavior.
- **Risks:** Any table change (especially `GSUB/GPOS/cmap/hmtx`) can regress expected visual order/advances. Renderer/version differences may expose flaky expectations.
- **Study notes:** Inspect lookup coverage (`ttx -t GSUB -t GPOS`), then correlate with expected test strings and fallback behavior.

## [sources/desktop/qtbase/tests/auto/shared/resources/testfont_bidimarks.ttf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/shared/resources/testfont_bidimarks.ttf)
- **Purpose:** Variant of the bidi test font explicitly including bidi marks (`QtBidiTestFontWithMarks`) for directional-mark handling tests.
- **Important symbols/config:** Same shaping-heavy structure (`GDEF/GPOS/GSUB`) with added mark-related glyph coverage; name table indicates FontForge regeneration date (`12-7-2024`). Glyph list includes `uni200E`/`uni200F` alongside Hebrew and supplementary-plane entries.
- **Dependencies:** Tests rely on precise handling of invisible directional controls in shaping and reordering logic.
- **Integration role:** Specialized fixture for asserting behavior with LRM/RLM and mixed-direction text.
- **Risks:** Invisible marks are easy to mishandle in test data and review. Small normalization/export changes can alter mark attachment/ordering behavior unexpectedly.
- **Study notes:** Compare against `testfont.ttf` table-by-table (`ttx` diff) to isolate mark-specific deltas before modifying tests.

## [sources/desktop/qtbase/tests/auto/shared/resources/testfont_condensed.ttf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/shared/resources/testfont_condensed.ttf)
- **Purpose:** Condensed-width variant (`QtBidiTestFont Condensed`) used to test bidi/shaping with non-default width metrics.
- **Important symbols/config:** Includes same layout/hinting table families as the base bidi font, but with altered horizontal metrics and naming (`QtBidiTestFontCondensed`, style `Condensed`, FontForge date `8-8-2016`).
- **Dependencies:** Depends on text layout code paths where glyph advances/cluster widths affect line breaking, cursor movement, and selection geometry.
- **Integration role:** Fixture for width-sensitive regressions where bidi correctness must hold under condensed metrics.
- **Risks:** Metric drift (`hmtx`, `OS/2`, `head` bbox changes) can break geometry assertions even if shaping still “looks” correct.
- **Study notes:** When debugging failures, diff `hmtx`, `OS/2`, and `name` versus `testfont.ttf` first; then confirm lookup parity in `GSUB/GPOS`.

