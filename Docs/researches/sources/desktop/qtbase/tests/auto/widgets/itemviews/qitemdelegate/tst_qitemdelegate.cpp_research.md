# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qitemdelegate/tst_qitemdelegate.cpp

Source group: `group-016741-2d59133c54c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.gitignore` (`sources/desktop/qtbase/tests/auto/widgets/itemviews/qitemdelegate/.gitignore`)
- **Purpose**: Ignores the built test binary `tst_qitemdelegate` in this test directory.
- **Important config/symbols**: Single entry `tst_qitemdelegate`.
- **Dependencies**: None directly; tied to local build artifact naming from Qt test build system.
- **Integration role**: Keeps source tree clean when building/running this auto test in-place.
- **Risks**: If binary naming changes, stale artifacts may stop being ignored.
- **Study notes**: Confirms this folder is intended to build one executable test target.

### `CMakeLists.txt` (`sources/desktop/qtbase/tests/auto/widgets/itemviews/qitemdelegate/CMakeLists.txt`)
- **Purpose**: Defines and configures the `tst_qitemdelegate` autotest target.
- **Important config/symbols**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qitemdelegate ...)`.
  - Source: `tst_qitemdelegate.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
  - Windows extension: links `user32` under `WIN32`.
- **Dependencies**: Qt internal test macros/infrastructure and private Widgets API.
- **Integration role**: Hooks this test into Qt’s internal/standalone test pipeline with platform-specific linkage.
- **Risks**: Use of `Qt::WidgetsPrivate` and internal build macros means tighter coupling to Qt internals and potential fragility across refactors.
- **Study notes**: The explicit `WIN32 -> user32` aligns with paint/desktop behavior checks in test code.

### `tst_qitemdelegate.cpp` (`sources/desktop/qtbase/tests/auto/widgets/itemviews/qitemdelegate/tst_qitemdelegate.cpp`)
- **Purpose**: Comprehensive regression/behavior test suite for `QItemDelegate` editing, layout geometry, data conversion, and event handling in item views.
- **Important symbols/configuration**:
  - `TestItemDelegate`: exposes/proxies protected delegate methods (`textRectangle`, `doLayout`, `rect`, `eventFilter`, `editorEvent`) and captures paint inputs (`displayText`, `displayFont`, decoration info).
  - `TestItemModel`: minimal table model providing role-specific payloads (`PixmapTestRole`, `ImageTestRole`, `IconTestRole`, `ColorTestRole`, `DoubleTestRole`) for geometry tests.
  - `tst_QItemDelegate`: QtTest QObject with data-driven slots for many scenarios.
  - Internal-only helper `RoleDelegate` (guarded by `QT_BUILD_INTERNAL`) accesses `QAbstractItemDelegatePrivate::textForRole`.
  - Windows paint guard macro `Q_CHECK_PAINTEVENTS` skips tests when desktop switching prevents paint events.
  - High-DPI tolerance via `m_fuzz = int(QGuiApplication::primaryScreen()->devicePixelRatio())` and `HighDpi::fuzzyCompare`.
- **Dependencies**:
  - Public Qt test/UI stack: `QTest`, `QSignalSpy`, model/view widgets, editors (`QLineEdit`, `QSpinBox`, `QDateTimeEdit`, `QComboBox`, etc.).
  - Private Qt headers: `qabstractitemdelegate_p.h`, `qapplication_p.h`.
  - Shared test helper: `../../../shared/highdpi.h`.
  - Platform dependency on Windows APIs when `Q_OS_WIN`.
- **Integration role**:
  - Validates delegate behavior used broadly by Qt item views (`QListView`, `QTableView`, `QTreeView`, `QTableWidget`/`QTreeWidget`).
  - Includes regression tests tied to historical issues (`task257859`, `QTBUG4435`, `QTBUG16469`).
  - Ensures editor lifecycle, commit/close semantics, check-state toggling, and data type preservation (`UInt`, `QDate`, `QTime`, `QDateTime`, `Bool`).
- **Key tested areas**:
  - Delegate properties (`itemEditorFactory`, clipping).
  - Geometry/layout (`textRectangle`, `sizeHint`, `doLayout`, `rect`, decoration sizing).
  - Editor interactions (Enter/Return/Tab/Backtab/Escape behavior, validation blocking, negative doubles, uint editing).
  - Event filter and editor event signal/state effects.
  - Date/time editor type-selection correctness and model round-trip typing.
  - Selection stability when clicking check indicators.
  - Editor reuse/destroy customization edge behavior.
- **Risks / fragility points**:
  - GUI timing/focus sensitivity (`qWaitForWindowExposed/Active`, `QTRY_*`, event-loop delays) can cause flaky CI behavior.
  - Platform variance: explicit skip on Wayland for `task257859_finalizeEdit`; Windows paint-event environment dependence.
  - Internal API reliance under `QT_BUILD_INTERNAL` can break with private API refactors.
  - Some behaviors depend on style metrics (`PM_FocusFrameHMargin`, icon size), so style/theme differences can affect expectations.
- **Study notes**:
  - Good reference for how `QItemDelegate` handles commit/close logic across editor widget types.
  - The file itself documents coverage gaps at the end (custom editor factory editing path, several painting scenarios, additional rect variants), which are useful targets for future test expansion.

