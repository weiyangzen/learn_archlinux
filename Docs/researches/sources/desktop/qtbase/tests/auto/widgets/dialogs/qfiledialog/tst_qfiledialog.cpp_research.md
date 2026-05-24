# Research: sources/desktop/qtbase/tests/auto/widgets/dialogs/qfiledialog/tst_qfiledialog.cpp

Source group: `group-016702-c5ab5d7b112a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/dialogs/qfiledialog/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qfiledialog` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qfiledialog`.
- **Dependencies**: None directly; relies on local build output naming convention.
- **Integration role**: Keeps repo clean when building/running this Qt autotest locally.
- **Risks**: If build artifact naming changes, stale binaries may stop being ignored.
- **Study notes**: Confirms target/binary name alignment with `CMakeLists.txt` test target.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/dialogs/qfiledialog/BLACKLIST`
- **Purpose**: Marks known-failing test functions on specific platform(s).
- **Important symbols/config**:
  - `[completer_data]`, `[completer]`, `[clearLineEdit]`
  - Platform condition: `vxworks`
  - Bug references: `QTBUG-135963`, `QTBUG-135966`
- **Dependencies**: Qt test blacklist mechanism (platform-aware test suppression).
- **Integration role**: Stabilizes CI by skipping known regressions on VxWorks while preserving coverage elsewhere.
- **Risks**: Blacklist entries can become stale and hide fixed behavior if not periodically revalidated.
- **Study notes**: Good pointers for platform-specific fragility around completion and line-edit behavior.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/dialogs/qfiledialog/CMakeLists.txt`
- **Purpose**: Defines build logic for `tst_qfiledialog` autotest.
- **Important symbols/config**:
  - Standalone test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test target: `qt_internal_add_test(tst_qfiledialog ...)`
  - Source: `tst_qfiledialog.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`
- **Dependencies**: Qt internal/private modules; test is not purely public-API-only.
- **Integration role**: Registers this dialog test in QtBase’s widgets/dialogs autotest suite.
- **Risks**: Private API dependency can break with internal refactors; portability tied to Qt internal test infra.
- **Study notes**: Private linkage explains why test covers internals like sidebar/model behavior and native/widget backend distinctions.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/dialogs/qfiledialog/tst_qfiledialog.cpp`
- **Purpose**: Comprehensive GUI/regression autotest suite for `QFileDialog` behavior across modes, filters, signals, history, native/widget backends, and platform bugs.
- **Important symbols/config**:
  - Test class: `tst_QFiledialog` with many `private slots` test cases.
  - Setup/teardown:
    - `initTestCase()` enables `QStandardPaths::setTestModeEnabled(true)`.
    - `init()` forces non-native dialogs via `Qt::AA_DontUseNativeDialogs` (except specific native tests).
    - `cleanupSettingsFile()` clears persistent `QSettings` groups (`FileDialog`, compatibility `Qt/filedialog`).
  - Helper utilities:
    - `isCaseSensitiveFileSystem()`
    - `MyAbstractItemDelegate`
    - predicates `DirPopulatedPredicate`, `SelectDirTestPredicate`
    - dialog reject helpers `DialogRejecter`, `qtbug57193DialogRejecter`
  - Data-driven tests via `_data()` functions (`filesSelectedSignal_data`, `completer_data`, `setMimeTypeFilters_data`, `setNameFilter_data`, etc.).
  - Platform/internal guards:
    - `#ifdef QT_BUILD_INTERNAL` for private internals (`QSidebar`, `qt_tildeExpansion`).
    - OS branches for Windows/macOS/Unix/Android/OHOS/Wayland/VxWorks-relevant behavior.
  - Native-dialog edge tests intentionally kept last (`widgetlessNativeDialog`, `hideNativeByDestruction`) due GTK historical crash note.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QTRY_*`, `QSignalSpy`).
  - Widgets internals (private headers, object-name-based child lookups like `listView`, `fileNameEdit`, `buttonBox`, `backButton`).
  - Filesystem/runtime environment (`QTemporaryDir`, `QTemporaryFile`, home/temp/current dirs).
  - Platform windowing capabilities (`QPlatformIntegration`, `QPlatformTheme`).
- **Integration role**:
  - Acts as regression safety net for many historical bugs (e.g., QTBUG-38162, QTBUG-59401, QTBUG-71415, QTBUG-57193, QTBUG-49600).
  - Verifies both API contract (modes/options/selected files) and UI wiring/signals.
- **Risks**:
  - **Flakiness potential**: heavy async/event-loop dependence (`QTRY_*`, waits, window activation), platform timing differences.
  - **Brittleness**: relies on internal object names and private APIs; UI refactors may break tests without behavior regressions.
  - **Environment sensitivity**: filesystem case sensitivity, native dialog support, Wayland freezes, Android input restrictions.
  - **State leakage risk**: mitigated via QSettings cleanup, but persistent/global app attributes can still be fragile.
- **Study notes**:
  - Read in clusters: signal semantics, mode/options, selection/history, native-dialog regressions.
  - Treat `_data()` rows as behavior matrix and platform expectation documentation.
  - Comments capture historical rationale; especially native test ordering and known platform caveats.

