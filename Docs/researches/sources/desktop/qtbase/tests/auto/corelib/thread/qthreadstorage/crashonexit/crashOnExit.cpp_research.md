# Research: sources/desktop/qtbase/tests/auto/corelib/thread/qthreadstorage/crashonexit/crashOnExit.cpp

Source group: `group-016024-3278b78c84de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/thread/qthreadstorage/crashonexit/CMakeLists.txt`

**Purpose**
- Defines a small test helper executable `crashOnExit_helper` for the `qthreadstorage` crash-on-exit scenario.

**Important symbols / configuration**
- `qt_internal_add_executable(crashOnExit_helper ...)`: Qt-internal CMake API to register/build the helper binary.
- `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/.."`: places the binary one level above the current test subdir build output.
- `INSTALL_DIRECTORY "${INSTALL_TESTSDIR}/tst_qthreadstorage/crashOnExit_helper"`: installs into test-specific location under Qt test install dir.
- `SOURCES crashOnExit.cpp`: single-source helper program.

**Dependencies**
- Qt’s internal CMake macros (`qt_internal_add_executable`).
- Build/install path variables: `CMAKE_CURRENT_BINARY_DIR`, `INSTALL_TESTSDIR`.

**Integration role**
- Provides a dedicated process binary likely launched by a parent autotest to validate process-exit behavior independently (important for crash detection).

**Risks**
- Path assumptions (`../`) can be brittle if build layout changes.
- Depends on Qt internal CMake API stability, not generic upstream CMake portability.

**Study notes**
- This file is intentionally minimal: all behavioral logic is in `crashOnExit.cpp`.
- Naming (`crashOnExit_helper`) suggests this is a subprocess fixture, not the primary test harness.

---

## `sources/desktop/qtbase/tests/auto/corelib/thread/qthreadstorage/crashonexit/crashOnExit.cpp`

**Purpose**
- Reproduces a shutdown-order edge case for `QThreadStorage`: creating/using thread storage inside a static object destructor after another static `QThreadStorage` has already been destroyed.

**Important symbols / configuration**
- `#define Q_NO_THREAD_STORAGE_TRIVIAL_WARNING`: suppresses trivial thread-storage warning for this targeted test case.
- `Class::~Class()`:
  - Declares `static QThreadStorage<int *> threadstorage;`
  - Calls `setLocalData(new int);` twice, forcing replacement/cleanup path.
  - Runs during static destruction phase, intentionally late.
- `main()`:
  - `static Class instance;` created first, destroyed last.
  - `static QThreadStorage<int *> threadstorage;` created second, destroyed first.
  - Also does two `setLocalData(new int);` calls.

**Dependencies**
- QtCore: `QCoreApplication` (included but unused here), `QThreadStorage`.
- C++ static object lifetime/destruction-order semantics.

**Integration role**
- Acts as a crash reproducer/helper binary for Qt’s `qthreadstorage` autotest suite.
- Validates that internal global teardown and late static-destructor usage of `QThreadStorage` do not crash.

**Risks**
- Memory intentionally leaked (`new int` without delete) to exercise storage replacement/teardown behavior; acceptable in short-lived test binary but noisy for sanitizer runs.
- Behavior is highly dependent on static init/fini ordering rules; subtle compiler/runtime differences could affect reproducibility.
- Unused `QCoreApplication` include may hide that no event loop/app object is required.

**Study notes**
- Core scenario: “old storage destroyed, then new storage created during global destruction.”
- Double `setLocalData` is a deliberate stress pattern for per-thread replacement/destructor logic.
- Good candidate to pair with tests that execute this helper as a subprocess and assert non-crash exit status.

