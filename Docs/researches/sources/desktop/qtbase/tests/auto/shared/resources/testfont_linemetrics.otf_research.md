# Research: sources/desktop/qtbase/tests/auto/shared/resources/testfont_linemetrics.otf

Source group: `group-016460-7f0e7a47b020`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/shared/resources/testfont_italic.ttf`

- **Purpose:** Test font asset for italic/bidi shaping scenarios (name table: `QtBidiTestFont Italic`, Version `1.00`, dated `November 30, 2018`).
- **Important symbols/config:** TrueType outlines (`glyf`) with shaping/layout tables `GSUB`, `GPOS`, `GDEF`; includes `kern`; script coverage visible for Latin + Hebrew (`U+05D0..U+05EA`) + supplementary characters (`U+10330..U+1034A`).
- **Dependencies:** Requires OpenType shaping support (substitution/positioning) and TrueType table parsing (`cmap`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, hint tables).
- **Integration role:** Shared binary test fixture in Qt auto tests; likely loaded by font/shaping tests to validate bidi + italic behavior deterministically.
- **Risks:** Binary diffs are hard to review; behavior can vary if platform stack handles legacy `kern` vs `GPOS` differently; hinted rasterization (`fpgm`/`prep`/`cvt`) may introduce platform render variance.
- **Study notes:** Inspect with `ttx -l` / `otfinfo -i`; verify expected substitutions/positions with HarfBuzz (`hb-shape`) on representative Hebrew/Latin strings.

---

### FILE: `sources/desktop/qtbase/tests/auto/shared/resources/testfont_linemetrics.otf`

- **Purpose:** Line-metrics-focused test font (name table: `QtBidiTestFontLineMetrics`, Version `1.000`, dated `May 31, 2024`).
- **Important symbols/config:** Contains `hhea`, `OS/2`, `hmtx` plus `GDEF`/`GPOS`; notably uses `glyf` outlines despite `.otf` extension (OpenType container with TrueType outlines).
- **Dependencies:** Engine must read OpenType + TrueType-outline tables and honor metric fields used for ascent/descent/line gap computations.
- **Integration role:** Provides deterministic vertical metrics for tests that validate line spacing/baseline behavior in Qt text layout.
- **Risks:** `.otf` extension may mislead tooling expecting CFF; metric interpretation differences (`OS/2` vs `hhea` precedence) can cause cross-platform test instability.
- **Study notes:** Compare `OS/2` and `hhea` values explicitly; test with mixed scripts/combining marks to validate line box calculations.

---

### FILE: `sources/desktop/qtbase/tests/auto/shared/resources/testfont_open.otf`

- **Purpose:** OpenType/CFF test asset (`QtBidiTestFont Open`, Version `1.00`, dated `December 4, 2018`) for parser/shaper coverage.
- **Important symbols/config:** Uses `CFF ` table (no `glyf`); includes `GDEF`, `cmap`, `OS/2`, `head`, `hhea`, `hmtx`, `maxp`, `name`, `post`.
- **Dependencies:** Requires CFF outline support in addition to OpenType text metrics/mapping handling.
- **Integration role:** Complements TTF fixtures by ensuring Qt test coverage includes CFF-backed OpenType fonts.
- **Risks:** Different hinting/render paths vs TrueType assets; missing advanced layout tables (`GSUB`/`GPOS` not visible here) means unsuitable for substitution/positioning-specific assertions.
- **Study notes:** Use this fixture for “font open/load/parsing” and outline-path correctness, not for advanced shaping expectations.

---

### FILE: `sources/desktop/qtbase/tests/auto/shared/resources/testfont_variable.ttf`

- **Purpose:** Variable-font test fixture (`QtTestVariableFont`, style indicates `QtExtraBold`) for axis/instance/metric interpolation behavior.
- **Important symbols/config:** Has variable tables `fvar`, `gvar`, `HVAR`, `STAT`; axis tag `wght` present in metadata; plus standard TrueType tables and hint programs.
- **Dependencies:** Requires full variable-font support (axis selection + glyph variation + horizontal metrics variation).
- **Integration role:** Used to validate Qt handling of variable instances, weight axis application, and metrics/glyph interpolation in text rendering/layout.
- **Risks:** Cross-platform backend differences in variable-font implementation can produce subtle glyph/advance mismatches; tests must avoid pixel-fragile assertions.
- **Study notes:** Validate both default and non-default axis values; check advances (`HVAR`) and outlines (`gvar`) separately to isolate failures.

