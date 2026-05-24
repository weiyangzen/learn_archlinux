# Research: sources/desktop/qtbase/tests/auto/widgets/dialogs/qfiledialog2/tst_qfiledialog2.cpp

Source group: `group-016704-75fad8cc6068`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/dialogs/qfiledialog2/BLACKLIST`

- Purpose: Platform skip list for known-failing `tst_qfiledialog2` cases.
- Important entries:
  - `QTBUG4419_lineEditSelectAll` is blacklisted on `macos`.
  - `task227930_correctNavigationKeyboardBehavior` is blacklisted on `android` (comment references `QTBUG-87393`).
  - `QTBUG4419_lineEditSelectAll` is also blacklisted on `android`.
- Integration role: Consumed by Qt test infrastructure to suppress expected failures on specific platforms in CI.
- Risks:
  - Duplicate test section name (`QTBUG4419_lineEditSelectAll`) appears twice; this is usually intentional for multi-platform coverage, but can be misread during maintenance.
  - Blacklists can hide regressions if not revisited when upstream bugs are fixed.
- Study notes: Track the linked bug IDs and periodically validate whether blacklist lines can be removed.

## `sources/desktop/qtbase/tests/auto/widgets/dialogs/qfiledialog2/CMakeLists.txt`

- Purpose: Defines the `tst_qfiledialog2` auto-test target.
- Important configuration:
  - Standalone-test bootstrap path when not building inside full Qt (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - `qt_internal_add_test(tst_qfiledialog2 ...)` with source `tst_qfiledialog2.cpp`.
  - Links both public and private Qt libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- Dependencies: Requires Qt internal test macros and private module symbols.
- Integration role: Build-system entrypoint wiring this test into Qt’s auto-test suite.
- Risks:
  - Private library linkage means tighter coupling to Qt internals and higher churn risk across refactors.
- Study notes: If porting outside Qt’s internal tree, private API dependencies are the main blocker.

## `sources/desktop/qtbase/tests/auto/widgets/dialogs/qfiledialog2/tst_qfiledialog2.cpp`

- Purpose: Large regression suite for non-native `QFileDialog` behavior (`Qt::AA_DontUseNativeDialogs`) covering historical bugs, keyboard navigation, filters, sidebar behavior, settings compatibility, and crash-safety.
- Important symbols/configuration:
  - Main test class: `tst_QFileDialog2` with many `private slots` mapped to bug/task IDs.
  - Lifecycle: `initTestCase()`, `init()`, `cleanup()`, plus `cleanupSettingsFile()` to reset user-scope dialog settings.
  - Helper/test-only types: `FriendlyQFileDialog`, `FilterDirModel`, `sortProxy`, `CrashDialog`, `MenuCloser`, `MyQSideBar`.
  - Heavy compile-time gating:
    - `QT_BUILD_INTERNAL` gates tests using private internals (`QFileDialogPrivate`, `QSidebar`, internal gatherer behavior).
    - OS/platform guards (`Q_OS_WIN`, `Q_OS_ANDROID`, `Q_OS_MACOS`).
    - Feature guards (`QT_CONFIG(settings)`, menu/context-menu availability).
  - Test harness entry: `QTEST_MAIN(tst_QFileDialog2)`.
- Dependencies:
  - Qt Test/UI stack (`QTest`, `QSignalSpy`, widgets/views/models).
  - Private headers: `qsidebar_p.h`, `qfilesystemmodel_p.h`, `qfiledialog_p.h`, `qguiapplication_p.h`, `qapplication_p.h`.
  - QPA interfaces (`QPlatformIntegration`, `QPlatformFileDialogHelper`) for capability checks and filter parsing.
  - Filesystem and settings side effects (`QTemporaryDir`, `QTemporaryFile`, `QSettings`, live directory/file creation/removal).
- Integration role:
  - Acts as regression coverage for Qt Widgets file dialog internals and behavior consistency across platforms.
  - Verifies persistence compatibility (`treeViewHeader` state across data stream versions) and UI interaction correctness (selection, completer, shortcut/sidebar, hide-on-escape semantics).
- Risks:
  - Flakiness potential from timing-based waits (`qWait`, `qWaitForWindowExposed`, activation/focus assumptions).
  - Private API/object-name coupling (`"qt_filesystem_model"`, `"fileNameEdit"`, `"listView"`) can break on internal UI refactors.
  - Platform/environment assumptions (UNC share availability, root/`/etc` presence, window activation capability).
  - Tests mutate current directory/settings; cleanup exists but failures mid-test can leave residue.
- Study notes:
  - Bug/task-named tests are historical behavior contracts; treat them as spec anchors.
  - Differentiate internal-only tests from public-behavior tests when evaluating portability.
  - Review all `QSKIP`/blacklist interactions together to understand true per-platform coverage gaps.

