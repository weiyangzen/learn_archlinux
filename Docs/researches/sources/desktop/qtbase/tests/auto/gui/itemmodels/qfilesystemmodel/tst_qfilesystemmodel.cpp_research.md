# Research: sources/desktop/qtbase/tests/auto/gui/itemmodels/qfilesystemmodel/tst_qfilesystemmodel.cpp

Source group: `group-016177-d67605ecab69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/itemmodels/qfilesystemmodel/.gitignore`
- **Purpose**: Ignore local build artifact `tst_qfilesystemmodel` (the test binary) so generated outputs are not committed.
- **Important config**: Single ignore rule, scoped to this test directory.
- **Integration role**: Keeps repo clean during `qtbase` test builds.
- **Risk/notes**: Minimal; if binary naming changes, ignore entry may need update.

## FILE: `sources/desktop/qtbase/tests/auto/gui/itemmodels/qfilesystemmodel/BLACKLIST`
- **Purpose**: Mark known platform-specific test exclusions.
- **Important config/symbols**:
  - `[sort:QFileDialog usage]` → `b2qt`
  - `[specialFiles]` → `b2qt`
- **Integration role**: CI stability control for environments where these test cases are unreliable/unsupported.
- **Risk/notes**:
  - Blacklists can hide regressions if left stale.
  - Review periodically when platform/runtime behavior changes.

## FILE: `sources/desktop/qtbase/tests/auto/gui/itemmodels/qfilesystemmodel/CMakeLists.txt`
- **Purpose**: Build definition for `tst_qfilesystemmodel`.
- **Important config**:
  - Standalone-test bootstrap when not building inside full Qt (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - `qt_internal_add_test(tst_qfilesystemmodel ...)` with source `tst_qfilesystemmodel.cpp`.
  - Links private/internal APIs: `Qt::CorePrivate`, `Qt::WidgetsPrivate`, `Qt::TestPrivate` plus `Qt::Gui`, `Qt::Widgets`.
- **Dependencies**: Qt internal test infra and private libs.
- **Integration role**: Registers this auto-test into Qt’s test pipeline.
- **Risk/notes**:
  - Use of private Qt targets means tighter coupling to internal API/layout changes.
  - CMake minimum/version logic matters for standalone runners.

## FILE: `sources/desktop/qtbase/tests/auto/gui/itemmodels/qfilesystemmodel/tst_qfilesystemmodel.cpp`
- **Purpose**: Comprehensive behavioral/regression test suite for `QFileSystemModel`, including async watcher updates, sorting, filtering, path normalization, permissions, and platform-specific edge cases.
- **Important symbols/configuration**:
  - Test class: `tst_QFileSystemModel` with many slots covering core model operations.
  - Helpers:
    - `TRY_WAIT(expr, timedOut)` polling loop with event processing.
    - `createFiles(...)`, `prepareTestModelRoot(...)`, `fileListUnderIndex(...)`, `flipCase(...)`.
  - Logging: `Q_LOGGING_CATEGORY(lcFileSystemModel, "qt.widgets.tests.qfilesystemmodel")`.
  - Asynchrony controls: heavy use of `QTRY_*`, `QSignalSpy`, `QAbstractItemModelTester`.
  - Platform guards:
    - Windows (`SetFileAttributes`, UNC tests, drive-root `fileInfo` checks).
    - Unix-only `specialFiles` (`/dev/null` visibility via `QDir::System`).
    - Linux permission-filter checks; macOS sort behavior exception.
  - Regression-focused cases explicitly tied to historical bugs:
    - `QTBUG-74471`, `QTBUG-65683`, `QTBUG-143775`, `QTBUG-133746`, `QTBUG-31103`, etc.
- **Key dependencies**:
  - Public Qt APIs: `QFileSystemModel`, `QFileIconProvider`, `QTreeView`, `QDir`, `QFileInfo`, `QStandardPaths`, Qt Test framework.
  - Private/internal headers: `qfilesystemmodel_p.h` (internal build), `qfileinfo_p.h`, `qfilesystemengine_p.h`, `qemulationdetector_p.h`.
  - OS APIs: Win32 file attributes for hidden-file behavior.
- **Integration role**:
  - Validates model correctness under real filesystem mutations and UI usage patterns (including file-dialog-like sorting mode).
  - Acts as guardrail against regressions in node bookkeeping, persistent indexes, watcher updates, and path canonicalization.
- **Primary risks/fragility**:
  - **Timing sensitivity**: async filesystem notifications can be flaky under slow CI/VMs.
  - **Environment assumptions**: Documents path existence, `/dev` accessibility, drive/UNC availability.
  - **Platform variance**: deliberate conditional expectations mean behavior differs by OS.
  - **Private API coupling**: internal/private includes increase maintenance burden with Qt internals churn.
- **Study notes**:
  - Focus first on `sort()`, `noCorruptionAddNoSortRemove()`, `noCorruptionAddNoSortHide()` for model integrity/persistent-index semantics.
  - `filters()` and `specialFiles()` show exact interplay between `QDir` flags and model visibility.
  - `pathWithTrailingSpace*` and `fileInfoPathNoDoubleSlash*` are good references for path normalization edge cases across Windows vs non-Windows.

