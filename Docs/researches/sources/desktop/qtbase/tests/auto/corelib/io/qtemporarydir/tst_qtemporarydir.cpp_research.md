# Research: sources/desktop/qtbase/tests/auto/corelib/io/qtemporarydir/tst_qtemporarydir.cpp

Source group: `group-015236-66c71a988c25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/io/qtemporarydir/BLACKLIST`
- **Purpose:** Declares a platform-specific expected failure/skip for test case `QTBUG43352_failedSetPermissions`.
- **Important configuration:**  
  - Entry maps test function tag to environment: `macos-14 arm ci`.
- **Dependencies:** Qt test blacklist mechanism (consumed by Qt test runner/CI tooling).
- **Integration role:** Prevents this known-broken scenario from failing CI on macOS 14 ARM runners.
- **Risks:**  
  - Single-line blacklist can become stale if bug is fixed, silently reducing coverage.  
  - If environment labels drift (runner rename), blacklist may stop matching.
- **Study notes:** Check whether `QTBUG43352_failedSetPermissions` still exists in current test sources and whether upstream bug state changed.

### `sources/desktop/qtbase/tests/auto/corelib/io/qtemporarydir/CMakeLists.txt`
- **Purpose:** Build definition for `tst_qtemporarydir` auto-test.
- **Important symbols/configuration:**  
  - Standalone bootstrap guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.  
  - Test target: `qt_internal_add_test(tst_qtemporarydir ...)`.  
  - Source list: `tst_qtemporarydir.cpp`.  
  - Libraries: `Qt::TestPrivate`; plus `shlwapi` on `WIN32`.
- **Dependencies:** Qt internal CMake API, Qt Test internals, Windows `shlwapi` for drive/UNC helpers used in test data.
- **Integration role:** Registers the test into QtBase’s auto-test suite with cross-platform conditional linkage.
- **Risks:**  
  - Reliance on `Qt::TestPrivate` couples test to private APIs.  
  - Windows-only link dependency can fail if toolchain/environment lacks expected SDK components.
- **Study notes:** `shlwapi` inclusion matches `PathGetDriveNumber` usage in test data generation.

### `sources/desktop/qtbase/tests/auto/corelib/io/qtemporarydir/tst_qtemporarydir.cpp`
- **Purpose:** Comprehensive behavioral test suite for `QTemporaryDir` covering creation, naming/template handling, path composition, cleanup semantics, platform edge cases, and regressions.
- **Important symbols/configuration:**  
  - Test class: `tst_QTemporaryDir` with slots such as `construction`, `moveSemantics`, `fileTemplate`, `autoRemove`, `stressTest`, `QTBUG_4796`, `nestedTempDirs`.  
  - Lifecycle setup: `initTestCase()` switches CWD to temp path, creates `test-XXXXXX`, sets app name used in default temp dir prefix checks.  
  - Data-driven tests: `fileTemplate_data`, `filePath_data`, `QTBUG_4796_data`.  
  - Platform guards: `Q_OS_WIN`, `Q_OS_UNIX`, `Q_OS_ANDROID`, `Q_OS_OHOS`, `Q_OS_INTEGRITY`.
- **Dependencies:**  
  - Qt Core/IO: `QTemporaryDir`, `QDir`, `QFile`, `QFileInfo`, `QStandardPaths`, `QString`.  
  - Qt Test: `QTest`, `QTRY_VERIFY`, data tables, `QTestPrivate::canHandleUnicodeFileNames`.  
  - OS APIs: Windows `PathGetDriveNumber`, `SetErrorMode`; Unix `geteuid`.
- **Integration role:** Acts as regression and portability safety net for temp directory behavior in Qt Core across file systems and OS path formats.
- **Risks:**  
  - **Flakiness/timing:** Windows deletions checked with `QTRY_VERIFY`/`qWait(20)` indicate async filesystem behavior sensitivity.  
  - **Environment assumptions:** `nonWritableCurrentDir` assumes `/home` or `/data` non-writable and skips root; can vary in containers/CI images.  
  - **Coverage gaps by platform:** Several branches are OS-conditional; behavior may be under-tested on less common targets.  
  - **Potential stale expectations:** test names in blacklist and source can diverge over time.
- **Study notes:**  
  - `moveSemantics` verifies ownership transfer and deletion behavior after move construction/assignment.  
  - `rename` explicitly documents and validates that auto-remove cannot track external renames.  
  - `stressTest` validates uniqueness under repeated creation using a shared pattern root.  
  - `QTBUG_4796` focuses on Unicode/prefix/suffix template correctness and existence checks, including invalid parent path scenario.

