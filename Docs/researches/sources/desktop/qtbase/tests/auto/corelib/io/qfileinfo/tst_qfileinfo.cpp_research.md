# Research: sources/desktop/qtbase/tests/auto/corelib/io/qfileinfo/tst_qfileinfo.cpp

Source group: `group-015138-af1d8190600b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/io/qfileinfo/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qfileinfo`.
- **Important symbols/configuration**: Single entry `tst_qfileinfo`.
- **Dependencies**: None.
- **Integration role**: Keeps local build artifacts out of VCS for this autotest directory.
- **Risks**: Minimal; if binary naming changes, ignore rule may become stale.
- **Study notes**: Confirms expected test target name used by CMake.

## `sources/desktop/qtbase/tests/auto/corelib/io/qfileinfo/CMakeLists.txt`
- **Purpose**: Defines and configures the `tst_qfileinfo` Qt autotest target.
- **Important symbols/configuration**:
  - `qt_internal_add_test(tst_qfileinfo ...)` with source `tst_qfileinfo.cpp`.
  - Links `Qt::CorePrivate` and `Qt::TestPrivate`.
  - Adds two Qt resources:
    - Prefix `"/tst_qfileinfo/"` for `resources/`.
    - Prefix `"/testdata"` for `resources/file1*` plus `tst_qfileinfo.cpp`.
  - Windows extension links `advapi32`, `netapi32`.
  - Apple extension enables `OBJCXX` and marks `tst_qfileinfo.cpp` as Objective-C++.
- **Dependencies**:
  - Qt internal CMake API (`qt_internal_add_test`, `qt_internal_add_resource`, `qt_internal_extend_target`).
  - Optional standalone test bootstrap via `Qt6BuildInternals`.
- **Integration role**: Wires test data/resource availability and platform-specific link/language requirements so the C++ test can run uniformly across CI environments.
- **Risks**:
  - Resource prefix/path mismatches can silently break tests expecting `:/...` and `/testdata`.
  - Platform-specific link or language flags can fail on misconfigured toolchains.
- **Study notes**:
  - Map resource prefixes directly to usages in `initTestCase()` (`QEXTRACTTESTDATA("/testdata")`) and qrc path checks in test rows.

## `sources/desktop/qtbase/tests/auto/corelib/io/qfileinfo/tst_qfileinfo.cpp`
- **Purpose**: Comprehensive cross-platform behavioral test suite for `QFileInfo`, including path parsing, metadata, symlink/junction handling, permissions, timestamps, hidden/bundle semantics, and `std::filesystem` interop.
- **Important symbols/configuration**:
  - Test class `tst_QFileInfo` with many `private slots` grouped by API behavior.
  - Setup/teardown: `initTestCase()`, `cleanupTestCase()` establish temp cwd and extracted testdata.
  - Helpers:
    - FS heuristics: `qIsLikelyToBeFat`, `qIsLikelyToBeNfs`.
    - Error text helpers: `msgDoesNotExist`, `msgIsNoDirectory`, `msgIsNotRoot`, Windows privilege message helper.
    - State/internal helpers: `getPrivate(QFileInfo&)`, `stateCheck(...)`.
    - Cleanup RAII: `FileDeleter`, `NativeFileCreator`, `qScopeGuard` usages.
  - Platform/feature gates:
    - `Q_OS_*` branches for Unix/Windows/Darwin/Android/QNX/OHOS/VxWorks.
    - `Q_NO_SYMLINKS` for unsupported platforms.
    - `QT_CONFIG(process)` for macOS `hdiutil` case-sensitivity tests.
    - `QT_CONFIG(cxx17_filesystem)` for std::filesystem constructor/path parity checks.
  - Windows-specific structures/tests:
    - `NtfsTestResource`, `ntfsJunctionPointsAndSymlinks*`, `brokenShortcut()`, `IsUserAdmin()`.
- **Dependencies**:
  - Qt public APIs: `QFileInfo`, `QFile`, `QDir`, `QTemporaryDir`, `QTemporaryFile`, `QStorageInfo`, `QProcess`, `QTest`.
  - Qt private APIs: `qfileinfo_p.h`, `qwinregistry_p.h`, `qcomparisontesthelper_p.h`.
  - Shared test utility: `../../../../shared/filesystem.h`.
  - OS APIs:
    - Unix: `mknod`, `stat`, `pwd/group` APIs, symlink/file mode calls.
    - Windows: registry, user/group APIs, symbolic link/junction/mountpoint functions.
    - macOS: Foundation bookmark APIs, `hdiutil`.
- **Integration role**:
  - Validates `QFileInfo` contract at Qt Core layer against real filesystem behavior, special files, Qt resources (`:/`), and C++17 filesystem compatibility.
  - Acts as regression coverage for historical bugs (e.g., canonical path crashes, timestamp quirks, case sensitivity, symlink behavior).
- **Risks**:
  - Environment-sensitive and potentially flaky areas:
    - Time-based assertions using sleeps and FS clock skew assumptions.
    - Privilege-dependent symlink/junction creation on Windows.
    - External/system dependencies (`/proc`, `/dev/null`, `/etc/*`, `hdiutil`, UNC share availability).
    - Filesystem-specific semantics (NFS/FAT granularity, Darwin normalization/case rules).
  - Uses private Qt headers and reinterpret-cast access to internals (`getPrivate`), so maintenance risk is higher if internals change.
- **Study notes**:
  - Read in this order for fastest comprehension:
    1. `initTestCase`/resource paths and temp-dir strategy.
    2. Core property tests (`isFile/isDir/exists/isRoot/path splitters`).
    3. Metadata/timestamps (`fileTimes`, `setFileTimes`, `fakeFileTimes`, `refresh`).
    4. Link semantics (`isSymLink/isSymbolicLink/isShortcut/link`, Windows junction block).
    5. Interop (`stdfilesystem`) and platform-only suites (`isAlias`, Darwin case-sensitivity).
  - Treat each `_data()` + test pair as one behavioral contract unit.

