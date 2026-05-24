# Research: sources/desktop/qtbase/tests/auto/corelib/io/qtemporaryfile/tst_qtemporaryfile.cpp

Source group: `group-015237-d87aabcae374`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qtemporaryfile/.gitignore`

**Purpose**
- Ignores the built test binary `tst_qtemporaryfile` in this test directory.

**Important symbols/config**
- Single ignore entry: `tst_qtemporaryfile`.

**Dependencies**
- Depends on local build output naming convention matching the target name.

**Integration role**
- Keeps generated test executable out of source control noise for this specific auto-test.

**Risks**
- If binary naming changes (platform/toolchain suffix differences), stale artifacts may still show up in git status.

**Study notes**
- Cross-check with CMake target name (`qt_internal_add_test(tst_qtemporaryfile, ...)`) confirms alignment.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qtemporaryfile/CMakeLists.txt`

**Purpose**
- Defines and configures the `tst_qtemporaryfile` Qt auto-test, including bundled resource files and platform-specific linkage/resource behavior.

**Important symbols/configuration**
- Standalone test bootstrap:
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)` under non-Qt-tree conditions.
- Test target:
  - `qt_internal_add_test(tst_qtemporaryfile ...)`
  - Source: `tst_qtemporaryfile.cpp`
  - Library: `Qt::TestPrivate`
  - Test data: `tst_qtemporaryfile.cpp` (via `test_data` list).
- Resources:
  - `qt_internal_add_resource(... "qtemporaryfile" PREFIX "/" FILES resources/test.txt)`.
- Android-only extra resource bundle:
  - Prefix `/android_testdata`
  - Files: `resources/test.txt`, `tst_qtemporaryfile.cpp`.
- Windows-only link extension:
  - `qt_internal_extend_target(... WIN32 LIBRARIES shlwapi)`.

**Dependencies**
- Qt internal build macros and `Qt::TestPrivate`.
- Windows API helper lib `shlwapi`.
- Android resource packaging path for runtime test data extraction.

**Integration role**
- Connects test code expectations to runtime assets:
  - Non-Android tests can use `:/resources/test.txt`.
  - Android test init copies from `:/android_testdata/...` into writable cache.
- Ensures platform-specific APIs referenced in test code are link-resolved.

**Risks**
- Resource duplication paths (`qtemporaryfile` and `android_testdata`) can drift if files are added/renamed.
- Test-data assumptions are sensitive to CMake resource prefix consistency with C++ hardcoded paths.

**Study notes**
- The CMake Android resource block mirrors `android_testdata.qrc` content; likely legacy/alternative packaging route, worth checking actual build-system usage to avoid divergence.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qtemporaryfile/android_testdata.qrc`

**Purpose**
- Declares Android test resources under `/android_testdata` containing `tst_qtemporaryfile.cpp` and `resources/test.txt`.

**Important symbols/configuration**
- `<qresource prefix="/android_testdata">`
- Files:
  - `tst_qtemporaryfile.cpp`
  - `resources/test.txt`

**Dependencies**
- Qt resource system (RCC) and runtime `:/android_testdata/...` lookup paths.

**Integration role**
- Matches Android setup logic in `initTestCase()` that iterates `:/android_testdata/` and copies assets to cache.

**Risks**
- Potential duplication with equivalent CMake `qt_internal_add_resource(... "android_testdata" ...)` can cause maintenance drift if one definition changes.

**Study notes**
- Verify whether this `.qrc` is still consumed in current build flow or superseded by CMake resource generation.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qtemporaryfile/tst_qtemporaryfile.cpp`

**Purpose**
- Comprehensive behavioral regression test suite for `QTemporaryFile` across lifecycle, naming/template rules, I/O semantics, rename/move behavior, platform quirks, and C++17 filesystem interop.

**Important symbols/configuration**
- Test class: `tst_QTemporaryFile` with broad slot coverage (`construction`, `fileTemplate`, `autoRemove`, `rename`, `moveToTrash`, `stdfilesystem`, etc.).
- Global test setup:
  - `QStandardPaths::setTestModeEnabled(true)`
  - Temporary working directory via `QTemporaryDir m_temporaryDir`
  - Android resource copy from `:/android_testdata/` into cache.
- Data-driven tests:
  - `fileTemplate_data`, `rename_data`, `createNativeFile_data`, `QTBUG_4796_data`.
- Utility/guard patterns:
  - RAII helpers (`ChdirOnReturn`, scoped cleaners, `qScopeGuard`)
  - `QDuplicateTracker` in `stressTest()` for uniqueness checks.
- Platform guards:
  - Windows (`shlwapi`, `SetErrorMode`, UNC path cases)
  - Unix fd leak checks using `open/close`, `errno == EBADF`
  - Android/OHOS/VxWorks/WebOS skip branches.
- Bug regression hooks:
  - `QTBUG_4796`, `QTBUG-39976`, `QTBUG-74291`, `QTBUG-130066`.

**Dependencies**
- Qt Core/Test APIs: `QTemporaryFile`, `QTemporaryDir`, `QFile`, `QDir`, `QStandardPaths`, `QTest`.
- Qt private test/helper APIs: `QtTest/private/qtesthelpers_p.h`, `QtCore/private/qduplicatetracker_p.h`.
- OS APIs:
  - POSIX headers for fd/permissions behavior checks.
  - Win32 path/drive and error-mode APIs.
- Optional C++17 filesystem feature gate: `QT_CONFIG(cxx17_filesystem)`.

**Integration role**
- Validates `QTemporaryFile` contract relied on by higher-level Qt and app code:
  - Auto-remove defaults and close semantics.
  - Naming/template parsing and uniqueness.
  - Rename overwrite behavior and file descriptor lifecycle.
  - Resource-to-native temp conversion (`createNativeFile`).
  - Cross-platform behavior differences explicitly codified with skips/expectations.

**Risks**
- Platform-conditional complexity can hide regressions on rarely tested targets (OHOS, VxWorks, Android edge paths).
- Tests depend on filesystem/environment specifics (permissions, writable paths, root-drive behavior) and may be flaky in constrained CI/sandboxed setups.
- Use of private Qt headers increases coupling to internal API movement.

**Study notes**
- Read in clusters for comprehension:
  - Lifecycle/autoremove: `fileNameIsEmpty`, `autoRemove`, `removeAndReOpen`, `removeUnnamed`.
  - Naming/templates: `fileTemplate_data` + `QTBUG_4796`.
  - Rename semantics: `rename`, `renameFdLeak`, `autoRemoveAfterFailedRename`.
  - Platform specifics: `openOnRootDrives`, `moveToTrash`, Android init copy logic.
- The suite intentionally tests both public API behavior and historical bug regressions; preserving case-specific assertions is important during refactors.

