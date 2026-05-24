# Research: sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/tst_qiconhighdpi.cpp

Source group: `group-016140-134f89736750`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/CMakeLists.txt`

- **Purpose**: Defines and packages the `tst_qiconhighdpi` Qt auto-test, including runtime test data and embedded resources for high-DPI icon selection behavior.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps minimal project + `Qt6BuildInternals`.
  - `file(GLOB_RECURSE ... icons/*)` collects filesystem test data for `TESTDATA`.
  - `qt_internal_add_test(...)` registers test target with `tst_qiconhighdpi.cpp` and `Qt::Gui`.
  - `qt_internal_add_resource(...)` embeds a curated subset of icon/theme files under resource prefix `/`.
- **Dependencies**:
  - CMake (>=3.16 in standalone path).
  - Qt internal test macros (`qt_internal_add_test`, `qt_internal_add_resource`).
  - `Qt::Gui` and Qt build internals component `STANDALONE_TEST`.
- **Integration role**: Connects source test logic with both disk-based `TESTDATA` and `qrc`-embedded icon assets, enabling deterministic icon loading paths used by test cases.
- **Risks**:
  - `GLOB_RECURSE` can silently pick up unintended files or miss expected behavior when files are renamed without rerun awareness.
  - Resource list is manual; mismatch between `TESTDATA` and embedded files can cause confusing pass/fail differences across environments.
- **Study notes**:
  - Distinguish when test reads from `:/` resources vs filesystem test data.
  - Verify whether icon theme resolution in this test relies primarily on embedded `:/icons/...` paths.

### `sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/tst_qiconhighdpi.cpp`

- **Purpose**: Validates high-DPI `QIcon` pixmap selection/scaling across theme-based loading and manual pixmap injection, including nine-patch handling and upscale preference.
- **Important symbols/configuration**:
  - Test class: `tst_QIconHighDpi` with slots:
    - `fromTheme_data()/fromTheme()`: data-driven matrix of requested size/DPR vs expected output.
    - `addPixmap_data()/addPixmap()`: mirrors `fromTheme` expectations against `QPixmapIconEngine`.
    - `ninePatch()`: checks `.9.png` available sizes by app DPR.
    - `preferUpscale()`: asserts DPR preservation (`1.25f`) when choosing source.
  - Theme setup: `QIcon::setThemeSearchPaths(":/icons")`, `QIcon::setThemeName("testtheme")`.
  - Entry point uses `QGuiApplication` + `QTest::qExec`.
- **Dependencies**:
  - Qt Test (`QTest`), GUI/image stack (`QIcon`, `QPixmap`, `QImage`, `QGuiApplication`).
  - Embedded assets from qrc (`:/icons/...`).
- **Integration role**:
  - Acts as regression coverage for icon engine behavior versus freedesktop-like matching logic (size/scale distance tradeoffs).
  - Cross-checks consistency between theme loader backend and direct pixmap backend.
- **Risks**:
  - Contains a known skipped corner case (`"44x44,dpr=1"` in `addPixmap`) marked broken; leaves behavior gap.
  - Expectations depend on nuanced DPR math and backend internals; minor algorithm changes may cause broad data-row churn.
  - `ninePatch()` switch only handles DPR 1/2 explicitly; other DPR environments may reduce assertion coverage.
- **Study notes**:
  - The inline delta tables are the key to understanding expected pick/downscale behavior.
  - Pay attention to when expected `devicePixelRatio` differs from requested DPR (resource availability constraints).
  - Good candidate file for tracing `QIcon` selection policy changes over Qt versions.

### `sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/tst_qiconhighdpi.qrc`

- **Purpose**: Declares the embedded resource bundle used by the high-DPI icon test.
- **Important symbols/configuration**:
  - Single `<qresource prefix="/">` exposing:
    - Theme icons: `16x16`, `22x22`, `22x22@2`
    - Theme metadata: `index.theme`
    - Nine-patch assets: `button.9.png`, `button@2x.9.png`
- **Dependencies**:
  - Qt Resource System (RCC).
  - Paths must align with lookups in `tst_qiconhighdpi.cpp`.
- **Integration role**:
  - Makes tests self-contained by serving icons/theme from `:/icons/...` rather than external filesystem state.
- **Risks**:
  - Any path drift between qrc entries and hardcoded test paths will fail at runtime with null/missing pixmaps.
  - Resource ordering is usually irrelevant, but missing `index.theme` would invalidate theme resolution tests.
- **Study notes**:
  - Resource set intentionally mirrors only assets needed for deterministic high-DPI selection scenarios.

