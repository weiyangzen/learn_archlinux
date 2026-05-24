# Research: sources/desktop/qtbase/tests/auto/corelib/ipc/qsharedmemory/tst_qsharedmemory.cpp

Source group: `group-015248-ea4bdf278743`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/ipc/qsharedmemory/CMakeLists.txt`

**Purpose**
- Defines the `tst_qsharedmemory` auto-test target for Qt Core IPC shared-memory behavior.

**Important symbols / configuration**
- `qt_internal_add_test(tst_qsharedmemory ...)` builds test from `tst_qsharedmemory.cpp`.
- Links `Qt::CorePrivate` (test relies on internal Qt Core behavior/APIs).
- `qt_internal_extend_target(... CONDITION LINUX LIBRARIES rt)` adds `librt` on Linux (needed for POSIX realtime shm APIs on some toolchains).
- `add_subdirectory(producerconsumer)` builds helper binary used by process-based test cases.
- `if(QT_FEATURE_process) add_dependencies(... producerconsumer_helper)` ensures helper exists when process tests are enabled.
- Standalone-test bootstrap path uses `Qt6BuildInternals` when not building inside full Qt tree.

**Dependencies**
- Qt test infra (`Qt6BuildInternals`, internal test macros).
- Platform-dependent runtime lib `rt` on Linux.
- Local helper subproject `producerconsumer`.

**Integration role**
- Wires this test into Qt’s internal CI/CTest pipeline with conditional platform/process behavior.

**Risks**
- If `producerconsumer_helper` build/dependency gating is wrong, process tests will fail at runtime.
- Linux `rt` linkage differences across distros/toolchains can cause link failures if omitted/mis-scoped.

**Study notes**
- Cross-check helper target name/export in `producerconsumer/CMakeLists.txt`.
- Verify how `QT_FEATURE_process` is set in this test matrix (affects skipped vs built behavior).

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/ipc/qsharedmemory/tst_qsharedmemory.cpp`

**Purpose**
- Comprehensive behavioral test suite for `QSharedMemory`: key handling, create/attach/detach semantics, locking, legacy API behavior, threading/process interaction, and resource-limit edge cases.

**Important symbols / configuration**
- Test class: `tst_QSharedMemory` with setup/teardown:
  - `initTestCase()` calls `IpcTestCommon::addGlobalTestRows<QSharedMemory>()` to parametrize key backends.
  - `init()` ensures an `"existing"` segment exists (`EXISTING_SIZE`).
  - `cleanup()` aggressively detaches/removes leftover segments and increments `seq` to namespace keys.
- Key helpers:
  - `mangleKey()` prefixes keys with PID + sequence for isolation.
  - `platformSafeKey()` + `rememberKey()` centralize backend-safe key generation and cleanup tracking.
- Platform cleanup function `remove(const QNativeIpcKey&)`:
  - POSIX: `shm_unlink`.
  - System V: `ftok`/`shmget`/`shmctl(IPC_RMID)` and key file removal.
- Legacy/deprecated API coverage:
  - `legacyKey()`, `createWithSameKey()` under deprecated warning guards.
- Concurrency/process fixtures:
  - `Producer`/`Consumer` QThread classes for lock-mediated coordination.
  - External helper via `QProcess` (`m_helperBinary = "./producerconsumer_helper"`).

**Dependencies**
- Qt modules: `QSharedMemory`, `QTest`, `QThread`, `QProcess` (conditional), `QElapsedTimer`, `QFile`, `QDebug`.
- Internal/private headers: `private/qtcore-config_p.h`, `../ipctestcommon.h`.
- OS IPC headers conditionally (`sys/mman.h`, `sys/ipc.h`, `sys/shm.h`, `unistd.h`).

**Integration role**
- Validates `QSharedMemory` across key types (`QNativeIpcKey::Type`) and platforms, including regressions (`QTBUG-*` references), making it a core safety net for Qt IPC behavior.

**Risks**
- Flaky/unstable paths are explicitly skipped (`QTBUG-25655`, `QTBUG-119321`, macOS/Windows/OHOS/ASan conditions).
- `useTooMuchMemory()` stress loop can be heavy and environment-sensitive.
- Cleanup correctness is critical: stale segments from crashes can affect later tests.
- Process tests depend on helper binary path and launch reliability.

**Study notes**
- Read `ipctestcommon.h` to understand global row/key-type matrix and `nextKeyType()` behavior.
- Inspect `producerconsumer` helper implementation to map `"producer"`, `"consumer"`, and `"readonly_segfault"` modes.
- Pay attention to backend-specific semantics (POSIX realtime vs System V) when interpreting failures.

