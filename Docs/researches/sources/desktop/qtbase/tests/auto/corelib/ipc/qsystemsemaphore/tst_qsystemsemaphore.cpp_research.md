# Research: sources/desktop/qtbase/tests/auto/corelib/ipc/qsystemsemaphore/tst_qsystemsemaphore.cpp

Source group: `group-015250-1d64db31ceba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/ipc/qsystemsemaphore/CMakeLists.txt`
- **Purpose**: Defines the `tst_qsystemsemaphore` Qt autotest target and wires required helper build/test dependencies.
- **Important configuration/symbols**:
  - Standalone guard: when not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, declares project, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qsystemsemaphore SOURCES tst_qsystemsemaphore.cpp)` registers the test executable.
  - `add_subdirectory(acquirerelease)` brings in helper program(s) used by process-based test cases.
  - `if(QT_FEATURE_process) add_dependencies(tst_qsystemsemaphore acquirerelease_helper)` ensures helper is built before the test only when process support exists.
- **Dependencies**: Qt internal CMake APIs, `Qt6BuildInternals`, and the `acquirerelease` subdir target `acquirerelease_helper`.
- **Integration role**: Build-system entry point connecting the main semaphore test to cross-process helper tooling.
- **Risks**:
  - If `QT_FEATURE_process` is off, helper dependency is skipped; process tests in C++ will runtime-skip, reducing coverage.
  - Relies on subdirectory target naming (`acquirerelease_helper`) staying stable.
- **Study notes**:
  - Inspect `acquirerelease/CMakeLists.txt` and helper source to confirm command-line contract (`acquire`, `release`, `acquirerelease`) used by the test file.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/ipc/qsystemsemaphore/tst_qsystemsemaphore.cpp`
- **Purpose**: Validates `QSystemSemaphore` behavior for key handling, acquire/release semantics, multi-instance use, and cross-process IPC behavior across supported key types/platforms.
- **Important symbols/configuration**:
  - `HELPERWAITTIME = 10000` ms timeout for helper process synchronization.
  - `tst_QSystemSemaphore` test class with lifecycle hooks:
    - `initTestCase()` seeds global key-type rows via `IpcTestCommon::addGlobalTestRows<QSystemSemaphore>()`.
    - `init()/cleanup()` create/destroy `existingLock` and increment `seq` to avoid key collisions.
  - Key utilities:
    - `mangleKey(QStringView)` prefixes test keys with PID/sequence.
    - `platformSafeKey(const QString&)` converts to `QNativeIpcKey` using fetched global `keyType`.
  - Core test slots:
    - Key API tests: `nativeKey_data/nativeKey`, deprecated API compatibility `legacyKey`.
    - Key-type switching: `changeKeyType`.
    - Semaphore operations: `basicacquire`, `complexacquire`, `release`, `twoSemaphores`.
    - Process tests with helper binary `./acquirerelease_helper`: `basicProcesses`, `processes(_data)`, `undo`, `initialValue`.
  - Platform/feature guards:
    - `#if QT_CONFIG(process)` for `QProcess`.
    - OHOS skip for process-launch limitations.
    - `undo()` explicitly limited to `SystemV` key type.
- **Dependencies**:
  - Qt modules: `QTest`, `QSystemSemaphore`, `QProcess` (conditional), `QNativeIpcKey`, `QCoreApplication`.
  - Local support: `../ipctestcommon.h` for key-type parameterization and key-type transitions.
  - External helper executable from sibling subdir.
- **Integration role**: Functional/regression test in Qt Core IPC suite; exercises both API surface and OS-backed semaphore semantics (including multi-process coordination).
- **Risks**:
  - Process timing sensitivity and fixed 10s waits can cause flaky behavior on slow/loaded CI.
  - Coverage gaps on platforms without process support or OHOS due to unconditional skips.
  - `undo()` validates System V–specific auto-undo behavior only; other backends are intentionally untested here.
  - Uses relative helper path (`./acquirerelease_helper`), so runtime working directory assumptions matter.
- **Study notes**:
  - Verify helper argument behavior and exit codes in `acquirerelease_helper` source, since many assertions depend on its contract.
  - `QTemporaryDir` is included but unused in this file; likely leftover include worth checking for cleanup.


