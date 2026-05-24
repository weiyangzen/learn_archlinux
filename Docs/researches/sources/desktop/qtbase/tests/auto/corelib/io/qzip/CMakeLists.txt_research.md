# Research: sources/desktop/qtbase/tests/auto/corelib/io/qzip/CMakeLists.txt

Source group: `group-015244-cf1ab02c0caa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/tests/auto/corelib/io/qzip/.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/io/qzip/.gitignore)
- **Purpose:** Ignores the built test executable `tst_qzip` in this test directory.
- **Important symbols/config:** Single ignore pattern `tst_qzip`.
- **Dependencies:** None (Git behavior only).
- **Integration role:** Keeps local build artifacts out of version control for this test target.
- **Risks:** If binary naming changes (platform/toolchain variants), extra artifacts may remain unignored.
- **Study notes:** Minimal file; mainly confirms expected test target name.

### [sources/desktop/qtbase/tests/auto/corelib/io/qzip/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/io/qzip/CMakeLists.txt)
- **Purpose:** Defines and wires the `tst_qzip` Qt auto test and its test data.
- **Important symbols/config:**
  - Conditional standalone setup via `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`.
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)` for out-of-tree test builds.
  - `file(GLOB_RECURSE test_data ... testdata/*)` to collect runtime fixtures.
  - `qt_internal_add_test(tst_qzip ...)` with `SOURCES tst_qzip.cpp`, `LIBRARIES Qt::CorePrivate`, `TESTDATA ${test_data}`.
- **Dependencies:** CMake >= 3.16 (standalone mode), Qt6 build internals, private Core API (`Qt::CorePrivate`).
- **Integration role:** Registers the test in Qt’s internal test framework and ensures zipped fixtures are deployed.
- **Risks:** `GLOB_RECURSE` can miss reconfiguration expectations when files are added/removed unless CMake regenerate occurs.
- **Study notes:** Reliance on `CorePrivate` indicates the test validates internal zip reader/writer behavior, not public API guarantees.

### [sources/desktop/qtbase/tests/auto/corelib/io/qzip/tst_qzip.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/io/qzip/tst_qzip.cpp)
- **Purpose:** Verifies core behavior of internal ZIP read/write support (`QZipReader`, `QZipWriter`), including metadata, symlinks, invalid input, and archive creation.
- **Important symbols/config:**
  - Test class `tst_QZip` with slots: `basicUnpack`, `symlinks`, `readTest`, `createArchive`.
  - Uses private headers: `qzipwriter_p.h`, `qzipreader_p.h`.
  - `QFINDTESTDATA("/testdata/...")` binds tests to packaged fixtures.
  - `QTEST_MAIN(tst_QZip)` entry point.
- **Dependencies:** Qt Test (`QTest`), Qt Core types (`QBuffer`, `QDateTime`, `QFile::Permissions`), internal zip classes from Core private API.
- **Integration role:**
  - `basicUnpack`: checks file list shape, type flags, permissions, timestamps, payload extraction, and invalid index handling.
  - `symlinks`: verifies symlink entry detection and stored link target data.
  - `readTest`: validates safe behavior for nonexistent archives.
  - `createArchive`: round-trip writes an in-memory ZIP and re-reads it to verify metadata/content.
- **Risks:**
  - Hard-coded timestamp/permission expectations may be sensitive to ZIP metadata normalization differences.
  - Assumes file ordering in `fileInfoList()` (`files.at(0/1)`), which can be brittle if implementation order changes.
  - Uses private API; upstream refactors may break test coupling.
- **Study notes:** Good coverage of basic semantics and regression points for internal ZIP handling, but limited edge-case coverage (large files, Unicode paths, nested dirs, corrupted archives, duplicate entries).

