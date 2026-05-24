# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/tst_qimagewriter.cpp

Source group: `group-016161-ffb5a763043a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/.gitignore`

- **Purpose**: Ignores the built test binary `tst_qimagewriter` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qimagewriter`.
- **Dependencies**: None.
- **Integration role**: Keeps generated test artifacts out of version control for the `qimagewriter` autotest.
- **Risks**: If binary naming changes, stale artifacts may stop being ignored.
- **Study notes**: Very standard per-test ignore pattern in Qt test trees.

---

## `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/CMakeLists.txt`

- **Purpose**: Defines build/test setup for `tst_qimagewriter` and collects test image data.
- **Important symbols/configuration**:
  - Standalone guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test data discovery:
    - `file(GLOB_RECURSE test_data_glob RELATIVE ${CMAKE_CURRENT_SOURCE_DIR} images/*)`
    - `list(APPEND test_data ${test_data_glob})`
  - Test target:
    - `qt_internal_add_test(tst_qimagewriter ... SOURCES tst_qimagewriter.cpp LIBRARIES Qt::Gui TESTDATA ${test_data})`
- **Dependencies**:
  - CMake 3.16+ for standalone mode.
  - Qt build internals and `Qt::Gui`.
  - Local `images/` directory as runtime test data.
- **Integration role**: Registers this as a Qt auto test and ensures image fixtures are packaged/available.
- **Risks**:
  - `GLOB_RECURSE` can hide missing explicit file tracking.
  - Relies on test data directory layout (`images/`) remaining stable.
- **Study notes**: Good example of Qt’s dual-mode test setup (in-tree vs standalone).

---

## `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/tst_qimagewriter.cpp`

- **Purpose**: Comprehensive functional/regression tests for `QImageWriter` behavior across formats, devices, options, and error paths.
- **Important symbols/configuration**:
  - Test class: `tst_QImageWriter` with slots:
    - API/setter checks: `getSetCheck`
    - Encode/decode roundtrip: `writeImage`, `writeImage2`
    - Capability lists: `supportedFormats`, `supportedMimeTypes`
    - Error/device handling: `writeToInvalidDevice`, `testCanWrite`, `writeEmpty`
    - Format inference and file APIs: `saveWithNoFormat`, `saveToTemporaryFile`, `saveToSaveFile`
    - Option support matrix: `supportsOption`
  - Helpers/macros:
    - `SKIP_IF_UNSUPPORTED(format)` skips when plugin/format unavailable.
    - `initializePadding(QImage*)` zeroes row padding before comparisons.
    - `equalImageContents(...)` pixel-wise compare workaround for indexed formats.
    - Local `is_sorted(...)` utility using `std::adjacent_find`.
  - Environment-sensitive logic:
    - On Unix, read-only write-failure test skipped when `geteuid() == 0` (root).
    - `Q_OS_OHOS` branch avoids restoring permissions with saved value.
- **Dependencies**:
  - Qt Test + Qt GUI classes (`QImage`, `QImageReader`, `QImageWriter`, `QImageIOHandler`, `QTemporaryFile`, `QSaveFile`, etc.).
  - Platform headers for Unix user-id checks.
  - Runtime image fixtures under `images/`.
- **Integration role**:
  - Validates `QImageWriter` contract in QtBase GUI/image stack.
  - Exercises plugin-driven format support and file/device semantics.
  - Guards against regressions in sorting/uniqueness of advertised formats/mime types.
- **Risks / edge cases covered**:
  - Format/plugin variability handled by skips; coverage depends on build environment.
  - Lossy format comparisons intentionally relaxed (format/depth checks).
  - Permissions behavior is platform-dependent; root execution bypasses one negative test.
  - Grayscale16 conversion path handles precision loss for formats lacking 16bpc support.
  - Checks that failed `canWrite()`/invalid-image writes do not leave empty files.
- **Study notes**:
  - Demonstrates robust Qt autotest patterns: `_data` tables, scoped writer/reader lifetimes, and explicit error enum checks.
  - `supportsOption` currently seeds only PNG expectations; useful anchor for extending per-format capability tests.
  - `saveToSaveFile` confirms transactional write flow (`QSaveFile::commit`) with both `QImageWriter` and `QImage::save`.

