# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qfontcombobox/tst_qfontcombobox.cpp

Source group: `group-016805-7d7080bb83e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qfontcombobox/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qfontcombobox` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qfontcombobox`.
- **Dependencies:** None (Git ignore behavior only).
- **Integration role:** Keeps local/build artifacts out of version control for this Qt autotest target.
- **Risks:** If executable naming changes (platform suffixes, out-of-tree naming), ignore rule may miss new artifacts.
- **Study notes:** Minimal housekeeping file; useful for understanding expected local build output name.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qfontcombobox/CMakeLists.txt`
- **Purpose:** Declares and configures the `tst_qfontcombobox` Qt widget autotest target.
- **Important symbols/configuration:**
  - Standalone guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qfontcombobox ...)`
    - Source: `tst_qfontcombobox.cpp`
    - Linked libs: `Qt::Gui`, `Qt::Widgets`
- **Dependencies:** Qt internal test infrastructure (`Qt6BuildInternals`), GUI/widgets modules.
- **Integration role:** Hooks this test into Qt’s test build pipeline in both in-tree and standalone contexts.
- **Risks:** Uses internal Qt CMake API (`qt_internal_add_test`), so portability outside Qt’s build ecosystem is limited.
- **Study notes:** Good example of dual-mode (Qt in-tree vs standalone) test setup pattern in qtbase.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qfontcombobox/tst_qfontcombobox.cpp`
- **Purpose:** Verifies `QFontComboBox` behavior across default state, font selection, filtering, writing systems, sizing, signal emission, and edge cases (including empty-family font).
- **Important symbols/configuration:**
  - Test class: `tst_QFontComboBox` with slots:
    - `qfontcombobox`, `currentFont`, `fontFilters`, `sizeHint`, `writingSystem`, `currentFontChanged`, `emptyFont`.
  - Helper subclass: `SubQFontComboBox` exposes protected methods `currentFontChanged` and `event` for direct testing.
  - Data-driven tests via `QTest::addColumn` / `QTest::newRow`.
  - Wayland skip in `initTestCase()`:
    - skips when platform name starts with `"wayland"` due to freeze risk.
  - Uses `QSignalSpy` to assert `currentFontChanged(QFont)` emissions.
- **Dependencies:**
  - Qt Test (`QTest`, `QSignalSpy`), Qt GUI (`QFontDatabase`, `QFontInfo`, `QFontMetrics`), Qt Widgets (`QFontComboBox`, model/count behavior).
  - Runtime dependency on installed system fonts; optional font file load attempt (`ArianaVioleta-dz2K.ttf`) is non-fatal.
- **Integration role:** Regression/behavioral coverage for `QFontComboBox` in Qt Widgets autotest suite; guards known bug behavior (`QTBUG-98341`) in `emptyFont`.
- **Risks:**
  - Environment-sensitive outcomes (font inventory, private fonts, scalability/fixed-pitch metadata).
  - Platform instability explicitly noted on Wayland (test skipped).
  - Potential brittleness around foundry suffix normalization (`" [..]"`) and exact signal-count expectations.
- **Study notes:**
  - Test computes expected filtered row count manually using `QFontDatabase` predicates and compares with model row count.
  - Handles combined filter flags by neutralizing contradictory/all-inclusive masks before expectation checks.
  - `sizeHint` assertion documents intended width floor (`max(combo sizeHint, 14 * 'm' advance)`), useful for UI sizing semantics.


