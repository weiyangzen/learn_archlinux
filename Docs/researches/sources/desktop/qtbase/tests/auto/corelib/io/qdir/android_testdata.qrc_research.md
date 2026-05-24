# Research: sources/desktop/qtbase/tests/auto/corelib/io/qdir/android_testdata.qrc

Source group: `group-015103-2524ba7e0d31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qdir/.gitignore`
- **Purpose:** Ignores local test binary `tst_qdir` generated in this directory.
- **Integration role:** Keeps test build artifacts out of source control for this test target.
- **Risk note:** If build output name changes (or multi-config generators emit additional binaries), ignore rules may become incomplete.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qdir/CMakeLists.txt`
- **Purpose:** Defines and configures the `tst_qdir` Qt autotest across host/platform variants.
- **Important configuration:**
- Collects test payload from `testdir`, `testData`, `searchdir`, `resources`, `entrylist`, `types`, and `tst_qdir.cpp`.
- Builds explicit resource file lists (`testdata_resource_files`, `qdir_resource_files`) for embedded test data.
- Platform branches:
- `WASM`: embeds all discovered `test_data_files` into resource prefix `/tst_qdir`.
- `ANDROID`/`OHOS`: test data dirs + two resources (`/tst_qdir/` and `/testdata`).
- Other platforms: filesystem `TESTDATA` dirs + `/tst_qdir/` resource.
- Conditional define `BUILTIN_TESTDATA` via `qt_internal_extend_target(... CONFIG___contains___builtin_testdata)`.
- **Dependencies:** `Qt::CorePrivate`, `Qt::TestPrivate`, Qt internal CMake API (`qt_internal_add_test`, `qt_internal_add_resource`).
- **Integration role:** Controls how `tst_qdir.cpp` finds data (filesystem vs extracted resources), which is central to cross-platform test behavior.
- **Risk notes:** Resource prefix/data-shape mismatches can break tests that assume specific paths; `file(GLOB_RECURSE ...)` can hide missing/renamed fixture issues until runtime.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qdir/Info.plist`
- **Purpose:** iOS app bundle metadata template for running this test as an app target.
- **Important keys:** bundle identifiers/version placeholders, minimum iOS version, launch storyboard, supported orientations, `NSPhotoLibraryUsageDescription`.
- **Dependencies:** Xcode/Qt build-time substitution variables like `${PRODUCT_NAME}`, `${IPHONEOS_DEPLOYMENT_TARGET}`, `${QMAKE_FULL_VERSION}`.
- **Integration role:** Required for iOS packaging/runtime permissions when the test is deployed as an application.
- **Risk notes:** Stale/missing placeholder values or permission text can cause packaging/runtime failures or review issues.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qdir/android_testdata.qrc`
- **Purpose:** Declares embedded Android test fixtures under resource prefix `/android_testdata`.
- **Important symbols/configuration:** Single `<qresource>` with many explicit fixture files from `entrylist`, `searchdir`, `testData`, `testdir`, `types`, and `resources/entryList`.
- **Dependencies:** Qt resource system (`RCC`), file paths must match repo fixture layout.
- **Integration role:** Supplies read-only packaged test inputs for Android-style resource access.
- **Risk notes:** Manual file list can drift from actual fixtures; ordering/coverage mismatches can cause platform-specific test gaps.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qdir/tst_qdir.cpp`
- **Purpose:** Comprehensive behavioral test suite for `QDir` path handling, listing/filtering/sorting, creation/removal, permissions, links, search paths, and `std::filesystem` interop.
- **Important symbols/configuration:**
- `class tst_QDir` with many `private slots` test cases using QtTest data-driven patterns.
- `m_dataPath`, `m_dataDir`, `m_testDirs`, `uncServerAvailable` manage fixture location and platform conditions.
- Constructor/init path logic differs by platform and build mode (`BUILTIN_TESTDATA`, Android cache copy from resources, optional C++17 filesystem copy).
- Helpers: `msgDoesNotExist`, `filterLinks`, `msgEntryListFailed`.
- Conditional compilation across `Q_OS_*`, `Q_NO_SYMLINKS`, `QT_BUILD_INTERNAL`, `QT_CONFIG(cxx17_filesystem)`.
- **Dependencies:**
- Qt test/core APIs: `QTest`, `QDir`, `QFileInfo`, `QDirIterator`, `QTemporaryDir`, `QStandardPaths`, `QProcess` (optional), `QEXTRACTTESTDATA`, `QFINDTESTDATA`.
- Platform APIs: POSIX (`chmod`, `umask`, `symlink`, `getuid`) and Windows-specific internals (`QFSFileEngine`, UNC checks).
- Shared helper include: `../../../../shared/filesystem.h`.
- **Integration role:** Acts as regression net for `QDir` semantics across local FS, resources (`:/...`), symlink handling, permissions edge cases, root/UNC/drive behavior, and path normalization bugs (many historical QTBUG cases encoded as test rows).
- **Risk notes:**
- Environment-sensitive tests (root user, symlink capability, `/bin/touch`, UNC share availability) can skip/fail non-deterministically.
- Platform-conditional expectations are dense; refactors in `QDir` internals can break many cases at once.
- Test-data coupling is strict; missing fixture files or prefix changes can cascade into broad failures.
- **Study notes:**
- Start from lifecycle methods: constructor, `init()`, `initTestCase()`, `cleanupTestCase()` to understand fixture strategy.
- Then trace high-value clusters: `entryList*`, `cleanPath*`/`normalizePathSegments*`, `searchPaths*`, `mkdir/removeRecursively*`, `stdfilesystem()`.
- Use data tables (`*_data`) as executable specs for expected cross-platform behavior.

