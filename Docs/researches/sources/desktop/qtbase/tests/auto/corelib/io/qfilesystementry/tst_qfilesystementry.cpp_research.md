# Research: sources/desktop/qtbase/tests/auto/corelib/io/qfilesystementry/tst_qfilesystementry.cpp

Source group: `group-015180-a598ab99de06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfilesystementry/CMakeLists.txt`

**Purpose**
Defines the `tst_qfilesystementry` autotest target and standalone-test bootstrap behavior for Qt’s `QFileSystemEntry` private API tests.

**Important symbols/configuration**
- Conditional bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qfilesystementry ...)`
  - Source: `tst_qfilesystementry.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::TestPrivate`

**Dependencies**
- CMake 3.16+ in standalone mode.
- Qt build internals package (`Qt6BuildInternals`) for standalone test setup.
- Private Qt modules (`CorePrivate`, `TestPrivate`), so this is internal-only testing.

**Integration role**
- Hooks this unit test into QtBase’s auto-test suite.
- Supports both in-tree Qt builds and standalone test execution environments.

**Risks**
- Depends on private Qt APIs and internal CMake macros; brittle for external consumers.
- Build behavior changes with `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT` flags.

**Study notes**
- Use this file to understand *how* Qt internal tests are registered and linked, not runtime behavior.
- The private linkage is a signal that tested semantics are implementation-level, not public API contract.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfilesystementry/tst_qfilesystementry.cpp`

**Purpose**
Exhaustively validates `QFileSystemEntry` parsing and classification behavior: path normalization, filename/suffix extraction, absolute/relative detection, cleanliness checks, and default-constructor invariants.

**Important symbols/configuration**
- Test class: `tst_QFileSystemEntry : public QObject` with `Q_OBJECT`.
- Data-driven tests via `QTest::addColumn`, `QTest::newRow`, `QFETCH`.
- Main test groups:
  - `getSetCheck[_data]` (platform-specific expectations for path/native-path transformations and derived fields).
  - `suffix`, `completeSuffix`, `baseName`, `completeBaseName` (+ `_data`).
  - Windows-only `absoluteOrRelative[_data]`.
  - `isClean[_data]`.
  - `defaultCtor`.
- Includes private header: `<QtCore/private/qfilesystementry_p.h>`.
- Entry point: `QTEST_MAIN(tst_QFileSystemEntry)`.

**Dependencies**
- Qt Test framework (`<QTest>`).
- Qt private filesystem internals (`QFileSystemEntry` private header).
- Platform macros (`Q_OS_WIN`) branch behavior and expected values.

**Integration role**
- Guards regression-sensitive filename/path semantics used internally by Qt Core I/O path handling.
- Explicitly tests both constructor paths:
  - From Qt-style path (`QFileSystemEntry(QString)`).
  - From native path (`QFileSystemEntry(native, FromNativePath())`).

**Risks**
- Platform-specific expectations are strict; behavior drift in native path handling (especially Windows `\\?\` and UNC) will fail tests.
- Duplicate row IDs in `absoluteOrRelative_data` (`"data1"`, `"data3"` repeated) reduce readability/debug trace clarity.
- Coverage focuses on parsing semantics, not filesystem existence/access behavior.
- Since this tests private API, internal refactors can require frequent fixture updates.

**Study notes**
- Hidden/dotfile edge cases are central:
  - `.ext`, `.file..ext2`, trailing slash, double dots, multi-part suffixes.
- `isClean` semantics here mean lexical cleanliness (reject `.`/`..` segments, duplicate separators), not canonical filesystem resolution.
- `defaultCtor` asserts null-vs-empty distinctions (`isNull()` checks), which are subtle and important for internal state contracts.
- On Windows, “drive-relative” (`C:path`) vs absolute (`C:/path`) and UNC/long-path handling are key behavior boundaries.

