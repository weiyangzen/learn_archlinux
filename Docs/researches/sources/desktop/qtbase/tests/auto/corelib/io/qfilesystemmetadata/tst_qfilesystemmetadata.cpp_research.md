# Research: sources/desktop/qtbase/tests/auto/corelib/io/qfilesystemmetadata/tst_qfilesystemmetadata.cpp

Source group: `group-015181-1399ba6e7caa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfilesystemmetadata/CMakeLists.txt`

**Purpose**
- Defines the `tst_qfilesystemmetadata` auto-test target for Qt Core I/O filesystem metadata behavior.

**Important symbols / configuration**
- Conditional project bootstrap:
  - If not building inside full Qt (`NOT QT_BUILDING_QT`) and not standalone-tests mode, it sets `cmake_minimum_required(3.16)`, declares project, and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- `qt_internal_add_test(tst_qfilesystemmetadata ...)`
  - Source: `tst_qfilesystemmetadata.cpp`
  - Link: `Qt::CorePrivate` (private Qt API dependency).

**Dependencies**
- Build-time: CMake, Qt6 build internals macros.
- Link-time: `Qt::CorePrivate`, indicating use of non-public internals.

**Integration role**
- Registers this test into Qt’s internal test infrastructure; supports both in-tree Qt builds and a standalone test scenario.

**Risks**
- Reliance on `Qt::CorePrivate` makes this test sensitive to internal API changes.
- Conditional build paths can hide configuration issues if only one mode is exercised.

**Study notes**
- This file is minimal glue; behavioral logic is entirely in `tst_qfilesystemmetadata.cpp`.
- Presence of `CorePrivate` is a strong signal this test validates internal conversion logic not exposed publicly.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfilesystemmetadata/tst_qfilesystemmetadata.cpp`

**Purpose**
- Regression test for filesystem timestamp-to-`QDateTime` conversion around timezone-sensitive edge cases (QTBUG-48306).

**Important symbols / configuration**
- Test class: `tst_QFileSystemMetaData` with one slot: `timeSinceEpoch()`.
- Compile guards: `#if defined(QT_BUILD_INTERNAL) && defined(QT_SHARED)`
  - Full test only runs when internal symbols are available in shared build.
  - Otherwise test is skipped with `QSKIP(...)`.
- Windows helper: `epochToFileTime(long seconds)`
  - Converts Unix epoch seconds to Windows `FILETIME` (100ns ticks since 1601-01-01) using explicit epoch offset math.
- Core constants:
  - `afterEpochUtc = 1413957600L` (2014-10-22 06:00:00 UTC), chosen near Moscow TZ rule change.
- Platform branches:
  - Windows: fill `WIN32_FIND_DATA` + `meta.fillFromFindData()`, assert `birthTime().toUTC()`.
  - Non-Windows: fill `QT_STATBUF` + `meta.fillFromStatBuf()`, assert `metadataChangeTime().toUTC()`.

**Dependencies**
- `QTest` framework (`QTEST_MAIN`, `QCOMPARE`, `QSKIP`).
- `QDateTime`, `QTimeZone::UTC`.
- Private header: `qfilesystemmetadata_p.h`.
- Platform structs/APIs: `FILETIME`, `WIN32_FIND_DATA`, `QT_STATBUF`.

**Integration role**
- Verifies Qt internal filesystem metadata ingestion (`fillFromFindData` / `fillFromStatBuf`) preserves UTC epoch semantics independent of local timezone transitions.

**Risks**
- Coverage is narrow (single timestamp regression case).
- Uses `long` for epoch input; portability risk on unusual ABIs is low but present.
- Skipped entirely when internal/shared build conditions are not met, reducing effective test coverage in some configurations.
- Windows and POSIX branches validate different semantic fields (`birthTime` vs `metadataChangeTime`), so cross-platform equivalence is indirect.

**Study notes**
- Key assertion pattern: convert system-native timestamp source -> Qt metadata -> compare to `fromMSecsSinceEpoch(..., UTC)`.
- This test targets timezone conversion correctness, not filesystem syscall behavior.
- Useful reference for understanding Qt’s internal timestamp normalization path and platform-specific metadata mapping.

