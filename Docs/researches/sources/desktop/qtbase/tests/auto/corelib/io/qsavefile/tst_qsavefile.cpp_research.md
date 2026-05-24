# Research: sources/desktop/qtbase/tests/auto/corelib/io/qsavefile/tst_qsavefile.cpp

Source group: `group-015232-adee50214fd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qsavefile/CMakeLists.txt`

**Purpose**
- Defines the `tst_qsavefile` auto test target in QtBase’s Corelib I/O test suite.

**Important symbols / configuration**
- Conditional standalone bootstrapping:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- `test_data` list includes `tst_qsavefile.cpp`.
- `qt_internal_add_test(tst_qsavefile ...)` registers sources and testdata.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- `Qt6BuildInternals` package for standalone test builds.

**Integration role**
- Bridge between Qt’s internal test infrastructure and this specific QSaveFile test source.
- Supports both in-tree Qt builds and standalone test execution contexts.

**Risks**
- Uses Qt-internal CMake macros; portability outside Qt build tooling is limited.
- Minimal test-data declaration means future data-file additions must be kept in sync manually.

**Study notes**
- This file is purely build wiring; behavior coverage lives entirely in `tst_qsavefile.cpp`.
- Standalone branch indicates intended reusability of this test outside full Qt superbuild.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qsavefile/tst_qsavefile.cpp`

**Purpose**
- Comprehensive unit/regression test suite for `QSaveFile` transactional writing semantics, error paths, and platform-specific edge cases.

**Important symbols / configuration**
- Test class: `tst_QSaveFile` with many `private slots` test cases.
- Helper RAII:
  - `PermissionRestorer`: restores permissions (and on non-Unix also removes file) to avoid temp-dir cleanup failures.
- Helper function:
  - `msgCannotOpen(const QFileDevice&)` standardizes open-failure messages.
- Data-driven tests:
  - `transactionalWriteNoPermissionsOnDir_data()`
  - `writeFailToDevFull_data()`
  - `writeFailResourceLimit_data()`
  - `alternateDataStream_data()`
  - Shared mode matrix via `bufferedAndUnbuffered()`.
- Platform guards:
  - Unix-only blocks (`Q_OS_UNIX`) for permission/device/resource-limit/symlink behavior.
  - Windows-only ADS tests (`Q_OS_WIN`).
  - Linux/macOS-only RLIMIT test (`RLIMIT_FSIZE` with OS guards).
  - Root-user skips (`geteuid()==0`) where permission tests become invalid.
- Entry point: `QTEST_MAIN(tst_QSaveFile)`.

**Dependencies**
- Qt test/runtime: `QTest`, `QSaveFile`, `QFile`, `QDir`, `QTemporaryDir`, `QTextStream`, `QFileInfo`.
- OS APIs:
  - Unix: `errno`, `signal`, `getrlimit/setrlimit`, `access`, `geteuid`, `SIGXFSZ`.
  - Windows: `qt_windows.h`.
- Qt config macro: `QT_CONFIG(cxx17_filesystem)` for std::filesystem coverage.

**Integration role**
- Validates core guarantees expected by higher-level Qt code relying on atomic save patterns:
  - temp-write + commit behavior,
  - cancel semantics,
  - rename failure mapping,
  - direct-write fallback behavior,
  - consistency with `QFile` permissions/time metadata.
- Acts as regression harness for named bug context (e.g., retry save loop scenario).

**Risks / fragile areas**
- Platform/filesystem timing sensitivity (explicit Windows `QTRY_VERIFY` workaround for metadata updates).
- Environment-dependent skips reduce effective coverage in some CI contexts (root user, missing `/dev/full`, unsupported FS features).
- Permission and symlink semantics can vary across kernels/filesystems, making failures potentially non-deterministic across environments.
- ADS test may skip on FAT temp dirs, leaving Windows stream behavior partially unverified.

**Study notes**
- Key behavioral split: buffered vs unbuffered writes affect when errors surface (`write()` vs `commit()`).
- `setDirectWriteFallback(true)` is central to scenarios where atomic temp-file path is not writable but direct overwrite may work.
- Symlink tests assert preserving link behavior and handling unusual cyclic-link cases, not just straightforward file targets.
- Permission-restoration RAII is essential for avoiding false negatives caused by teardown/cleanup failures rather than `QSaveFile` logic.

