# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextscriptengine/tst_qtextscriptengine.cpp

Source group: `group-016306-3b34214d8a9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextscriptengine/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qtextscriptengine` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qtextscriptengine`.
- **Dependencies:** None.
- **Integration role:** Keeps generated test binaries out of version control for this specific autotest.
- **Risks:** If build output name changes, ignore rule may become stale.
- **Study notes:** Minimal file; only relevant when tracking build artifacts.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextscriptengine/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qtextscriptengine` Qt autotest target.
- **Important symbols/configuration:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Standalone setup: `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qtextscriptengine ...)`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
- **Dependencies:** Qt internal test infrastructure and private Qt modules.
- **Integration role:** Registers this test in Qt’s test build graph, including standalone execution mode.
- **Risks:** Reliance on private libraries means tighter coupling to Qt internals and potential breakage on internal API shifts.
- **Study notes:** The private library linkage is intentional because the test directly inspects shaping internals.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextscriptengine/tst_qtextscriptengine.cpp`
- **Purpose:** Regression and correctness tests for text shaping/script handling in `QTextEngine`/`QTextLayout` across many scripts and edge cases.
- **Important symbols/configuration:**
  - Test class: `tst_QTextScriptEngine` with many `*_data()` / test slot pairs.
  - Font gate: `haveTestFonts` from env var `QT_HAVE_TEST_FONTS=1`.
  - Core helpers:
    - `ShapeTable` maps Unicode sequences to expected glyph IDs.
    - `prepareShapingTest()` creates data rows.
    - `doShapingTests()` itemizes/shapes and validates glyph output.
  - Uses private internals: `QTextEngine`, `QFontEngine`, `layoutData`, `logClusters`.
  - Script suites: Devanagari, Bengali, Gurmukhi, Oriya, Tamil, Telugu, Kannada, Malayalam, Sinhala, Khmer, Linear B, Greek.
  - Special regressions:
    - mirrored punctuation in RTL (`mirroredChars`),
    - ZWJ cluster handling (`controlInSyllable_qtbug14204`, `thaiWithZWJ`),
    - combining marks test intentionally skipped (`qtbug15675`) due to HarfBuzz differences,
    - stress/no-crash test (`thaiMultipleVowels`),
    - shaping disable behavior (`shapingDisabledLatin`, `shapingDisabledDevanagari`).
- **Dependencies:**
  - QtTest framework (`QTest`, `QTEST_MAIN`).
  - Qt GUI text stack plus private headers (`qtextengine_p.h`, `qfontengine_p.h`).
  - Specific installed fonts (some non-freely distributable or platform-dependent).
  - HarfBuzz behavior (including `QT_CONFIG(system_harfbuzz)` conditionals).
- **Integration role:** Serves as a low-level guardrail for script shaping behavior, glyph clustering, and regressions in Qt text rendering internals.
- **Risks:**
  - High brittleness: expected glyph IDs are font-specific and can change with font versions.
  - Environment sensitivity: many tests skip without required fonts or OpenType support.
  - Private API dependency: internal structure changes can require test rewrites.
  - Cross-backend variance: shaping engine differences cause disabled/skipped cases.
- **Study notes:**
  - Treat these as conformance/regression checks tied to known font baselines, not universal typography behavior.
  - Focus on `doShapingTests()` and cluster assertions to understand expected engine invariants.
  - Font availability and `QSKIP` paths are essential for interpreting CI pass/skip patterns.

