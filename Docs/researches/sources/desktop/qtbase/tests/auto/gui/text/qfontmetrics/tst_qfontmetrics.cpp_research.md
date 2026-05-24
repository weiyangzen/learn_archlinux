# Research: sources/desktop/qtbase/tests/auto/gui/text/qfontmetrics/tst_qfontmetrics.cpp

Source group: `group-016283-f5293fda3035`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/text/qfontmetrics/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qfontmetrics` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qfontmetrics`.
- **Dependencies:** Git ignore behavior only.
- **Integration role:** Keeps build artifacts out of source control for this Qt auto-test.
- **Risks:** Minimal; if binary name changes, stale artifacts may stop being ignored.
- **Study notes:** Confirms local in-tree build pattern where test binary lands beside sources.

## `sources/desktop/qtbase/tests/auto/gui/text/qfontmetrics/CMakeLists.txt`
- **Purpose:** Declares and wires the `tst_qfontmetrics` Qt auto-test and its font resources.
- **Important symbols/config:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qfontmetrics ...)`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
  - Resource aliases and bundle under prefix `"/fonts"` via `qt_internal_add_resource`.
  - Resource files include shared test fonts plus local `ucs4font.ttf`.
- **Dependencies:** Qt build internals, private Qt modules, shared test resources at `../../../shared/resources/...`.
- **Integration role:** Ensures runtime availability of deterministic font fixtures used by metric and glyph-mapping assertions.
- **Risks:** Relative resource paths are fragile to directory reshuffles; private-module linkage can break with internal API changes.
- **Study notes:** Resource aliasing makes tests use stable in-resource paths (e.g., `:/fonts/ucs4font.ttf`) independent of source tree layout.

## `sources/desktop/qtbase/tests/auto/gui/text/qfontmetrics/tst_qfontmetrics.cpp`
- **Purpose:** Regression/behavior test suite for `QFontMetrics`/`QFontMetricsF` across sizing, bounds, elision, shaping, glyph support, and extreme sizes.
- **Important symbols/config:**
  - Test class `tst_QFontMetrics` with many `private slots`.
  - Data-driven tests: `elidedText_data`, `verticalMetrics_data`, `largeText_data`, `defaultIgnorableHorizontalAdvance_data`.
  - Key APIs exercised: `boundingRect`, `tightBoundingRect`, `horizontalAdvance`, `elidedText`, `inFontUcs4`, `lineWidth`, mnemonic flags, typo line metrics strategy.
  - Internal/private API usage: `QFontPrivate::get(...)->engineForScript(...)`, `QFontEngine::stringToCMap(...)`.
  - Resource loading via `QFINDTESTDATA(...)` and `QFontDatabase::addApplicationFont(...)`.
  - Cleanup safety with `qScopeGuard`.
- **Dependencies:** Qt Test framework (`QTest`), Qt GUI/Core font stack, private font engine headers, packaged font fixtures.
- **Integration role:** Acts as a correctness net for Qt text layout/metrics behavior and guards known bug regressions (`QTBUG-*` markers).
- **Risks:**
  - Environment sensitivity: system font inventory affects `QFontDatabase` iteration tests.
  - Private API coupling increases maintenance risk across Qt internals refactors.
  - Precision/rounding assertions (especially metrics scaling) may be platform/backend-sensitive.
- **Study notes:**
  - `elidedMultiLength_helper` verifies multi-length string fallback semantics using `\x9c` separators.
  - `defaultIgnorableHorizontalAdvance` explicitly checks behavior with/without shaping and with/without glyph support for bidi marks.
  - `hugeFontMetrics` and `largeText` cover overflow/regression boundaries.

## `sources/desktop/qtbase/tests/auto/gui/text/qfontmetrics/ucs4font.ttf`
- **Purpose:** Binary test fixture font used for UCS-4 glyph coverage checks.
- **Important symbols/config:**
  - Embedded naming data indicates family/style around `QtTestUcs4` / `QtTestUcs4Regular`.
  - Referenced in tests as resource path `:/fonts/ucs4font.ttf`.
- **Dependencies:** Loaded through `QFontDatabase::addApplicationFont` in `inFontUcs4()`.
- **Integration role:** Provides deterministic glyph mapping for supplementary-plane code point tests (notably `U+1D7FF` path in test logic).
- **Risks:** Binary corruption or accidental replacement would silently invalidate assumptions about glyph IDs/coverage; difficult to review in plain diff.
- **Study notes:** Treat as immutable fixture; behavioral intent is defined by assertions in `inFontUcs4()` rather than by human-readable font source.

