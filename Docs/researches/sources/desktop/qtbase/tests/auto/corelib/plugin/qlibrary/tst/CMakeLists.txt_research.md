# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/tst/CMakeLists.txt

Source group: `group-015344-104203ac59f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/tst/CMakeLists.txt`

**Purpose**
- Defines the `tst_qlibrary` Qt auto-test build setup and runtime packaging details for plugin/library-loading behavior.
- Ensures test binary, test data, and helper libraries are available across desktop and mobile/platform variants.

**Important symbols/configuration**
- `list(APPEND test_data "../library_path/invalid.so")`
  - Registers negative-path test artifact (`invalid.so`) as `TESTDATA`.
- `qt_internal_add_test(tst_qlibrary ...)`
  - Creates the test target.
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/../"` places test output one level up from this subdir.
  - `SOURCES ../tst_qlibrary.cpp` points to shared test source in parent dir.
  - `LIBRARIES mylib mylib2 Qt::CorePrivate` links helper libs plus private Qt Core API.
- `add_dependencies(tst_qlibrary mylib mylib2)`
  - Forces build order for helper libs before test target.
- `if(OHOS) ... BUILD_RPATH_USE_ORIGIN TRUE`
  - Adjusts runtime lookup behavior via origin-based RPATH on OHOS.
- `if(ANDROID) ... QT_ANDROID_EXTRA_LIBS`
  - Explicitly packages two `.so` files into Android test deployment:
    - `libmylib.so`
    - `libsystem.qt.test.mylib.so`

**Dependencies**
- Internal Qt test macro: `qt_internal_add_test`.
- Local helper targets: `mylib`, `mylib2` (must be defined elsewhere in this test tree).
- Qt private module linkage: `Qt::CorePrivate`.
- Platform conditionals: `OHOS`, `ANDROID`.

**Integration role**
- Acts as the platform-aware wiring layer between test logic (`tst_qlibrary.cpp`) and dynamically loaded test libraries.
- Critical for validating runtime library discovery/loading under different deployment models (desktop vs Android packaging vs OHOS RPATH behavior).

**Risks / fragility**
- Hardcoded `.so` naming and paths can be brittle across toolchains/ABI naming differences.
- Relative paths (`../...`) depend on stable directory layout.
- Use of `Qt::CorePrivate` couples test to Qt internals, increasing churn risk on internal API/build changes.
- Android extra-lib list must stay in sync with actual produced library names/locations.

**Study notes**
- Inspect definitions of `mylib`/`mylib2` to confirm produced filenames and install/output dirs.
- Cross-check `tst_qlibrary.cpp` expectations around `invalid.so` and helper library load paths.
- Verify whether non-ELF platforms need alternate invalid test artifact naming or conditional data handling.

