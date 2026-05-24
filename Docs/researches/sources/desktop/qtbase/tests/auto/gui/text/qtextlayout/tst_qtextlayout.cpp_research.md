# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextlayout/tst_qtextlayout.cpp

Source group: `group-016297-53c167cbd5dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/text/qtextlayout/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qtextlayout`.
- **Important symbols/config:** Single entry `tst_qtextlayout`; keeps build artifacts out of version control.
- **Dependencies/integration:** Matches the target name defined in CMake; standard Qt test repo hygiene.
- **Risks:** Low; if target name changes and ignore entry is not updated, binaries may be accidentally tracked.
- **Study notes:** Verify consistency with build dir conventions if test naming/layout changes.

## `sources/desktop/qtbase/tests/auto/gui/text/qtextlayout/CMakeLists.txt`
- **Purpose:** Declares and wires the `tst_qtextlayout` autotest.
- **Important symbols/config:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qtextlayout ...)`.
  - Source: `tst_qtextlayout.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
- **Dependencies/integration role:** Integrates into Qt’s internal test framework; private libs indicate coverage of internals, not only public API behavior.
- **Risks:** Private API linkage can break with internal refactors; standalone-vs-in-tree config paths can diverge.
- **Study notes:** If build failures occur, first check private target exports and `Qt6BuildInternals` availability.

## `sources/desktop/qtbase/tests/auto/gui/text/qtextlayout/tst_qtextlayout.cpp`
- **Purpose:** Comprehensive regression and behavior test suite for `QTextLayout`/`QTextLine`/text shaping/wrapping/cursor mapping, including many historical bug cases.
- **Important symbols/config:**
  - `TESTFONT_SIZE 12`; many expected metrics depend on this.
  - `Q_DECLARE_METATYPE` for data-driven test params (`WrapMode`, `LayoutDirection`, `AlignmentFlag`).
  - `QT_BUILD_INTERNAL` gates a large set of tests using internals/private hooks.
  - Constructor enables deterministic test font via `qt_setQtEnableTestFont(true)` (internal).
  - `init()` sets `__Qt__Box__Engine__` font (internal path) and validates fixed glyph advance.
  - Helper for inline objects: `setupStandaloneLayoutWithObjects(...)`.
  - Entrypoint: `QTEST_MAIN(tst_QTextLayout)`.
- **Dependencies:**
  - Public: `QTextLayout`, `QTextLine`, `QTextOption`, `QTextDocument`, `QPainter`, `QImage`, `QFontMetrics`.
  - Private/internal: `<private/qtextengine_p.h>`, `QFontPrivate`, `QStackTextEngine`, `QScriptAnalysis` flags, `QFIXED_MAX`, `qt_defaultDpiY()`.
- **Integration role:**
  - Acts as protection against regressions in Qt text layout engine internals and public behavior.
  - Covers line breaking, bidi, grapheme boundaries, surrogate pairs, tabs, alignment, width/min-max behavior, cursor mapping, eliding, inline object geometry, and crash/non-regression scenarios (`QTBUG-*` tests).
- **Risks / fragility points:**
  - Metric-sensitive assertions depend on deterministic font behavior; can vary by platform/renderer.
  - Some tests explicitly skip on DPI-scaling or font right-bearing anomalies.
  - Heavy internal coupling means refactors in text engine internals can require broad test updates.
  - Large-string stress tests may impact runtime/resource usage.
- **Study notes:**
  - For failures, classify first by domain: wrapping, bidi, tabs, shaping, or inline object layout.
  - Pay attention to tests converting `\n` to `QChar::LineSeparator`; behavior differs from plain LF handling.
  - `cursorToX`/`xToCursor` tests are strong signals for visual caret regressions; inspect glyph run ordering and run boundaries when broken.
  - Inline object tests are a useful map for object replacement character behavior in standalone `QTextLayout` (not just `QTextDocument`).

