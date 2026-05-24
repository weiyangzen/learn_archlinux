# Research: sources/desktop/qtbase/tests/auto/corelib/io/qdirlisting/tst_qdirlisting.cpp

Source group: `group-015132-1b33696b9c7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/io/qdirlisting/.gitignore`
**Purpose**  
Ignores the built test executable `tst_qdirlisting` in this test directory.

**Important symbols/configuration**  
`tst_qdirlisting` entry only.

**Dependencies**  
No code/runtime dependency; tied to local build artifact naming.

**Integration role**  
Keeps repository clean when building/running this specific Qt auto-test locally.

**Risks**  
If target name changes, stale artifacts may stop being ignored.

**Study notes**  
Confirms test binary name expected by build config is `tst_qdirlisting`.

---

## `sources/desktop/qtbase/tests/auto/corelib/io/qdirlisting/CMakeLists.txt`
**Purpose**  
Defines and configures the `tst_qdirlisting` Qt Core test, including filesystem test data and embedded resource data.

**Important symbols/configuration**  
`qt_internal_add_test(tst_qdirlisting ...)` builds test from `tst_qdirlisting.cpp` and links `Qt::Core` + `Qt::CorePrivate`.  
`TESTDATA entrylist` registers external test data folder.  
`qt_internal_add_resource(... PREFIX "/testdata/")` embeds two resource files for qrc-based tests.  
`qt_internal_extend_target(... CONFIG___contains___builtin_testdata DEFINES BUILTIN_TESTDATA)` gates builtin testdata extraction path.

**Dependencies**  
Qt internal CMake APIs (`qt_internal_add_test`, `qt_internal_add_resource`, `qt_internal_extend_target`).  
Standalone test bootstrap via `Qt6BuildInternals` when outside full Qt build.

**Integration role**  
Bridges runtime test behavior in `initTestCase()` with build-time data provisioning in two modes: filesystem data and embedded resource/builtin extraction.

**Risks**  
Mismatch between declared test data/resources and what test code expects can cause false failures.  
Uses private Qt module linkage (`Qt::CorePrivate`), so internal API churn can affect build stability.

**Study notes**  
Key conditional is `BUILTIN_TESTDATA`: test code has explicit branches for Android, builtin extraction, and temp-dir setup.

---

## `sources/desktop/qtbase/tests/auto/corelib/io/qdirlisting/tst_qdirlisting.cpp`
**Purpose**  
Comprehensive behavioral test suite for `QDirListing` iteration semantics across flags, symlinks, recursion, resources, hidden entries, long paths, UNC paths, debug formatting, and C++ ranges integration.

**Important symbols/configuration**  
`class tst_QDirListing : public QObject` with many `private slots` test cases.  
`Q_DECLARE_METATYPE(QDirListing::IteratorFlags)` enables parameterized flag columns.  
`using ItFlag = QDirListing::IteratorFlag` for concise flag composition.  
`initTestCase()` builds deterministic directory tree and links; platform-specific setup: Android resource copy-out, Windows UNC probe, Unix hidden-file fixtures.  
Data-driven tests via `QTest::addColumn` + `QTest::newRow` for flag matrix coverage (`Default`, `Recursive`, `ResolveSymlinks`, `IncludeBrokenSymlinks`, `FilesOnly`, `DirsOnly`, `IncludeDotAndDotDot`, etc.).  
`stopLinkLoop()` validates recursive+follow-symlink traversal does not loop indefinitely.  
`#ifdef QT_BUILD_INTERNAL` custom file-engine handlers test fallback/iterator behavior with `QFSFileEngine`.  
`debugStreamOperator()` verifies textual representation of combined flags, including alias normalization (`ExcludeFiles|ExcludeOther` -> `DirsOnly`).  
`QTEST_MAIN(tst_QDirListing)` standard Qt test entry.

**Dependencies**  
Public Qt Core APIs: `QDirListing`, `QDir`, `QFileInfo`, `QFile`, `QDebug`, `QTest`.  
Private Qt headers: `qdir_p.h`, `qfsfileengine_p.h` (internal-only paths).  
Shared test utility include: `../../../../shared/filesystem.h`.  
Platform conditionals: `Q_OS_ANDROID`, `Q_OS_WIN`, `Q_OS_VXWORKS`, `Q_OS_OHOS`, and C++20 ranges feature macros.

**Integration role**  
Acts as regression net for `QDirListing` contract and compatibility behavior versus legacy `QDir::entryList` in edge cases (dot filters, hidden entries, symlink handling).  
Validates both filesystem and qrc resource traversal paths, which align with CMake-provided resource/testdata setup.

**Risks**  
Heavy platform branching means coverage is fragmented; some failures may reproduce only on specific OS/toolchain combinations.  
Order is explicitly unspecific and sorted before compare; this avoids flaky ordering assumptions but can hide accidental traversal-order regressions.  
Symlink/UNC/environment assumptions can be brittle in constrained CI environments.  
Use of private Qt APIs in internal tests can break with internal refactors.

**Study notes**  
Most valuable reading path: `initTestCase()` -> `iterateRelativeDirectory_data()` -> `iterateRelativeDirectory()` for core semantics.  
Pay attention to canonical vs absolute path fallback for broken symlinks; this is a key assertion pattern repeated across tests.  
`dotNameFilters` section is useful for understanding behavioral parity/differences between `QDirListing` and legacy `QDir` filtering logic.

