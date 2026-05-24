# Research: sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/QtTestFallbackFont-Regular.ttf

Source group: `group-016281-e13cec53a588`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/.gitignore`
- **Purpose**: Ignores `tst_qfontdatabase` test executable when builds happen in or near the source tree.
- **Key config**: Single entry `tst_qfontdatabase`.
- **Integration role**: Keeps test artifact noise out of VCS for this test directory.
- **Risk**: Minimal; if target name changes, stale binaries may stop being ignored.

### `sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/BLACKLIST`
- **Purpose**: Platform-specific suppression list for known-failing test cases.
- **Key config/symbols**:
  - Section `[systemFixedFont]`
  - Blacklisted on `b2qt` and `qnx`
  - Comment references `QTBUG-100948`
- **Integration role**: Stabilizes CI by masking expected platform breakage.
- **Risk**: Can hide regressions if entries are not revisited after fixes.

### `sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/CMakeLists.txt`
- **Purpose**: Builds and packages `tst_qfontdatabase` and its font test assets.
- **Important symbols/config**:
  - `qt_internal_add_test(tst_qfontdatabase ...)`
  - Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`
  - `TESTDATA` includes `LED_REAL.TTF`
  - `qt_internal_add_resource(... "testdata")` bundles test fonts into resources
  - `QT_RESOURCE_ALIAS` normalizes resource names (e.g. `testfont.ttf`)
- **Dependencies**: Qt build internals, Qt GUI/private APIs, shared resource fonts from `../../../shared/resources`.
- **Integration role**: Ensures runtime test data is discoverable via `QFINDTESTDATA` and resources.
- **Risk**: Path/alias drift can silently break tests that rely on exact font names.

### `sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/LED_REAL.TTF`
- **Purpose**: Third-party LED-style font fixture used in application-font and fallback behavior tests.
- **Observed metadata (from binary dump)**:
  - Name strings include **“LED Real”**, **“NewLEDRealRegular”**, version **1.00**
  - Contains standard TrueType tables (`OS/2`, `cmap`, `glyf`, etc.)
- **Integration role**: Loaded in tests via `addApplicationFont` / `addApplicationFontFromData`; referenced by family name `"LED Real"`.
- **Risk**: Binary fixture is opaque in review; family-name or glyph coverage changes would break assertions.

### `sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/LED_REAL_readme.txt`
- **Purpose**: License/usage notice and provenance for `LED_REAL.TTF`.
- **Important content**:
  - Author: Matthew Welch
  - Free use with redistribution constraints (no selling font/collections; include readme)
  - Notes monospaced LED design and ambiguous glyph shapes
- **Integration role**: Documents legal and technical expectations of the fixture.
- **Risk**: Non-standard licensing terms require care in redistribution contexts.

### `sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/QtEmojiTestFont-Regular.ttf`
- **Purpose**: Qt-provided emoji test font fixture for emoji-family/fallback shaping tests.
- **Observed metadata**:
  - Family: `QtEmojiTestFont`, version `1.000` (Nov 13, 2024)
  - Includes color/emoji-relevant tables: `COLR`, `CPAL`, `SVG`, plus `GSUB`
- **Integration role**: Used by `addApplicationEmojiFontFamily()` tests expecting specific glyph indexes for airplane+VS16 and keycap sequences.
- **Risk**: Glyph-index-based assertions are brittle if font compilation changes mapping/substitution.

### `sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/QtTestFallbackFont-Regular.ttf`
- **Purpose**: Controlled fallback font fixture for script fallback tests.
- **Observed metadata**:
  - Family: `QtTestFallbackFont`, version `1.000` (May 10, 2024)
- **Integration role**: Added as app font and registered via `addApplicationFallbackFontFamily()` for `Common`, `Latin`, and `Cyrillic` script scenarios.
- **Risk**: Behavior depends on exact glyph coverage and shaping tables; binary updates can alter fallback-run segmentation.

### `sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/QtTestLimitedFont-Regular.ttf`
- **Purpose**: Intentionally limited-coverage font fixture to force fallback paths.
- **Observed metadata**:
  - Family: `QtTestLimitedFont`, version `1.000` (May 2, 2024)
- **Integration role**: Base font in fallback tests (`A'B,`, `"',"` , `A'Б,`) to verify script-sensitive fallback application.
- **Risk**: If coverage expands, fallback tests may stop exercising intended paths.

### `sources/desktop/qtbase/tests/auto/gui/text/qfontdatabase/tst_qfontdatabase.cpp`
- **Purpose**: Comprehensive auto-test suite for `QFontDatabase` behavior across style lookup, fixed-pitch detection, app-font loading, fallback routing, variable fonts, and emoji support.
- **Important symbols/configuration**:
  - Test class: `tst_QFontDatabase`
  - Fixture paths loaded in `initTestCase()` via `QFINDTESTDATA`
  - Logging category: `lcTests`
  - Uses private APIs: `qrawfont_p.h`, `qfont_p.h`, `qfontengine_p.h`, `QGuiApplicationPrivate`, `QPlatformFontDatabase`
  - Platform guards: `Q_OS_MACOS`, `Q_OS_WIN`, `Q_OS_VXWORKS`, `Q_OS_OHOS`, HP-UX/fontconfig condition
- **Key test coverage**:
  - Family/style normalization and fixed-pitch checks
  - App font add/remove (file/data) and font DB change signaling
  - Alias registration via `QPlatformFontDatabase::registerAliasToFontFamily`
  - Font fallback resolution with `QTextLayout` + `QGlyphRun`/`QRawFont`
  - Condensed matching via style name/stretch/subfamily
  - Variable font axis behavior (`"wght"`)
  - Application fallback families by script (Common/Latin/Cyrillic/Hebrew)
  - Emoji family registration and GSUB expectations (specific glyph IDs)
- **Dependencies**: Qt Test framework, Qt GUI stack, platform font backend capabilities (`supportsVariableApplicationFonts`, `supportsColrv0Fonts`).
- **Integration role**: Regression net for font selection/shaping policy across platform integrations.
- **Risks**:
  - High platform sensitivity (installed fonts, backend differences, script support).
  - Some assertions rely on glyph IDs and specific fixture internals.
  - Private API usage increases coupling to Qt internals and potential churn.
- **Study notes**:
  - Many tests deliberately `QSKIP` on unsupported environments; read skips as capability probes.
  - `addApplicationFontFallback()` is the densest behavior test and best entry point for understanding script fallback policy in practice.

