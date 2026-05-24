# Research: sources/desktop/qtbase/tests/baseline/text/tst_baseline_text.cpp

Source group: `group-016867-50adbead9fb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/baseline/text/CMakeLists.txt`

- **Purpose:** Defines the `tst_baseline_text` baseline-rendering test target for Qt text/HTML rendering in the `qtbase` test suite.
- **Important symbols/configuration:**
  - `test_data` includes `./data` as test assets.
  - Standalone guard: if not inside full Qt build, sets `cmake_minimum_required(3.16)`, declares project, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_baseline_text ...)` wires sources, include path `../shared`, Qt libs, and `TESTDATA`.
- **Dependencies:**
  - Shared baseline infra from `../shared` (`qbaselinetest`, `qwidgetbaselinetest`, protocol/hash helpers).
  - Qt modules: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`, `Qt::Network`.
- **Integration role:** Build-system entrypoint connecting this test implementation to Qt’s baseline test framework and data packaging.
- **Risks/notes:**
  - Uses `Qt::WidgetsPrivate`, so internal API changes can break build/test.
  - Test behavior depends on checked-in baseline data and runtime font/rendering stack.

## FILE: `sources/desktop/qtbase/tests/baseline/text/tst_baseline_text.cpp`

- **Purpose:** Implements visual baseline tests for `QTextDocument`/text rendering paths (HTML layout, script rendering, emoji parsing option, font metrics bounding boxes).
- **Important symbols/configuration:**
  - `class tst_Text : QWidgetBaselineTest` with Qt test slots.
  - `htmlDir` initialized via `QFINDTESTDATA("data/empty.html")`.
  - `loadTestFiles()` collects generic `*.html` plus per-test subdirectory files (`currentTestFunction`-derived).
  - Data-driven tests: `tst_render_data`, `tst_disableEmojiParsing_data`, `tst_tightBoundingRect_data`.
  - Baseline assertions: `QBASELINE_TEST(image)` and `QBASELINE_CHECK(image, "...")`.
  - Fixed render surface sizes (`800x600`, `440x400`) and mostly deterministic painter setup.
- **Dependencies:**
  - Baseline framework headers: `qbaselinetest.h`, `qwidgetbaselinetest.h`.
  - Qt Widgets/text stack: `QTextDocument`, `QAbstractTextDocumentLayout`, `QPainter`, `QFont`, `QFontMetricsF`, `QTextOption`.
- **Integration role:** Regression guard for rendering correctness; catches subtle visual changes in text shaping/layout/painting across Qt updates and platform/font backends.
- **Risks:**
  - Font availability sensitivity (`"Abyssinica SIL"`, `"Arial"`); missing/substituted fonts may cause baseline drift.
  - Platform-dependent rasterization/hinting can produce false positives despite fixed sizes/options.
  - `tightBoundingRect` expectations may vary with font engine behavior, especially for italic/underline/Arabic shaping.
- **Study notes:**
  - Good example of Qt’s baseline-test pattern: generate image via painter, then compare with stored baseline.
  - `DisableEmojiParsing` path explicitly validates text option effect on rendering.
  - Per-test subdirectory loading convention enables targeted fixtures without changing core loader logic.

