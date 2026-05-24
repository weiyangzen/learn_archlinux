# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qtooltip/tst_qtooltip.cpp

Source group: `group-016768-73b69e81a891`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qtooltip/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qtooltip`.
- **Important symbols/config**: Single ignore entry: `tst_qtooltip`.
- **Dependencies**: None (git metadata only).
- **Integration role**: Keeps test build artifacts out of version control for this autotest directory.
- **Risks**: Minimal; if binary naming changes, stale artifacts may no longer be ignored.
- **Study notes**: Confirm generated binary name across platforms/build generators if cleanup issues appear.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qtooltip/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qtooltip` Qt autotest target.
- **Important symbols/config**:
  - Standalone gating: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ...`
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`
  - `qt_internal_add_test(tst_qtooltip ...)`
  - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`
- **Dependencies**: Qt test infrastructure + widgets internals (`Qt::WidgetsPrivate` indicates private API usage in tests).
- **Integration role**: Registers this test in QtBase’s `widgets/kernel` test suite.
- **Risks**: Private module linkage can break when internals refactor.
- **Study notes**: Check whether any assertions depend on private implementation details that could be migrated to public behavior checks.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qtooltip/tst_qtooltip.cpp`
- **Purpose**: Behavioral regression tests for tooltip/whatsthis visibility, styling, geometry handling, palette updates, and key-event interactions.
- **Important symbols/config**:
  - Test class: `tst_QToolTip` with slots:
    - `keyEvent` (+ data table with platform conditional for macOS)
    - `whatsThis`
    - `setPalette`
    - `qtbug64550_stylesheet`
    - `dontCrashOutsideScreenGeometry`
    - `marginSetWithStyleSheet`
  - Helper widget `Widget` with delayed tooltip via `QTimer::singleShot`.
  - Tooltip discovery helper `findToolTip()` relies on:
    - `windowType() == Qt::ToolTip`
    - `objectName() == "qtooltip_label"`
  - Uses async macros: `QTRY_VERIFY`, waits (`qWait`, delayed show).
- **Dependencies**:
  - Public: `QToolTip`, `QWhatsThis`, `QScreen`, `QFontMetrics`, Qt Test.
  - Private include: `QtWidgets/private/qapplication_p.h` (though not visibly used in test logic).
- **Integration role**: Protects known bug fixes (`QTBUG-2416`, tooltip stylesheet sizing behavior, crash prevention for off-screen coordinates) and cross-platform UX consistency.
- **Risks**:
  - **Flakiness/timing**: hardcoded waits (`100ms`, `1500ms`) and async visibility checks.
  - **Private/internal coupling**: object-name lookup (`qtooltip_label`) and private header include.
  - **Environment dependence**: requires active window/screen geometry; cursor position manipulation may vary under CI/headless setups.
  - **Platform divergence**: explicit macOS branch in key handling expectations.
- **Study notes**:
  - Map these tests to `QTipLabel`/`QToolTip` implementation paths for durability.
  - Validate whether object-name based tooltip lookup can be replaced with less brittle detection.
  - Revisit timer constants if CI instability appears.

