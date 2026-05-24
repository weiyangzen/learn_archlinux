# Research: sources/desktop/qtbase/src/corelib/ipc/qsystemsemaphore_systemv.cpp

Source group: `group-014211-c158b87369f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/ipc/qsharedmemory.cpp`
- **Purpose:** Public `QSharedMemory` implementation: key setup, create/attach/detach lifecycle, lock/unlock bridge, error mapping, backend dispatch.
- **Important symbols/config:** `QT_CONFIG(sharedmemory)`, optional `QT_CONFIG(systemsemaphore)`, `QSharedMemoryPrivate::{constructBackend,destructBackend,initKey}`, `setNativeKey()`, `create()`, `attach()`, `detach()`, `isKeyTypeSupported()`, `platformSafeKey()/legacyNativeKey()`.
- **Dependencies:** `qsharedmemory_p.h`, `qtipccommon_p.h` (`isIpcSupported`, key helpers), `QSystemSemaphore`, platform errno/Win32 error handling.
- **Integration role:** Central orchestrator over backend-specific files (`posix/systemv/win`), plus semaphore-based cross-process mutual exclusion.
- **Risks:** Key-type mismatch across processes, lock misuse (manual `lock()`/`unlock()` discipline), backend recreation on key type change, OS-specific key-length truncation (`MAX_PATH`/suffix behavior).
- **Study notes:** `setNativeKey()` may destroy/reconstruct backend when IPC type changes; `initKey()` maps semaphore errors into shared-memory error enum; OHOS/Windows semaphore key suffixing avoids name collisions.

## `sources/desktop/qtbase/src/corelib/ipc/qsharedmemory.h`
- **Purpose:** Public API contract for shared memory IPC object.
- **Important symbols/config:** `AccessMode`, `SharedMemoryError`, overloads for legacy vs `QNativeIpcKey`, static key helpers, conditional `lock()/unlock()` under `QT_CONFIG(systemsemaphore)`.
- **Dependencies:** `QObject`, `qtipccommon.h` (`QNativeIpcKey`).
- **Integration role:** Stable interface consumed by Qt apps; implementation hidden in private/backend files.
- **Risks:** API exposes both legacy and native key flows; mixed usage can create interoperability confusion.
- **Study notes:** Default key type for string overloads uses `legacyDefaultTypeForOs()` for backward compatibility.

## `sources/desktop/qtbase/src/corelib/ipc/qsharedmemory_p.h`
- **Purpose:** Internal shared-memory state and backend abstraction.
- **Important symbols/config:** `QSharedMemoryPrivate`, `QSharedMemoryLocker` RAII helper, backend structs (`QSharedMemoryPosix/SystemV/Win32`), `IpcStorageVariant` dispatch.
- **Dependencies:** `qsystemsemaphore.h`, `qtipccommon_p.h`, optional `<sys/mman.h>/<sys/shm.h>`.
- **Integration role:** Connects public API to concrete OS primitives while keeping one private state model.
- **Risks:** Union-backed manual lifetime management requires strict `constructBackend()/destructBackend()` correctness.
- **Study notes:** `visit()` routes by `nativeKey.type()`; `tryLocker()` standardizes lock-failure error reporting.

## `sources/desktop/qtbase/src/corelib/ipc/qsharedmemory_posix.cpp`
- **Purpose:** POSIX shared-memory backend (`shm_open`, `mmap`, `munmap`).
- **Important symbols/config:** `QT_CONFIG(posix_shm)`, `runtimeSupportCheck()`, `create()`, `attach()`, `detach()`, optional `F_ADD_SEALS` shrink sealing.
- **Dependencies:** POSIX syscalls, `QFile::encodeName`, `qcore_unix` wrappers/macros.
- **Integration role:** Implements `QSharedMemoryPrivate` backend operations for `Type::PosixRealtime`.
- **Risks:** On non-QNX, code explicitly notes leaked shm objects (no auto-unlink path); mmap lifetime and size trust depend on kernel metadata.
- **Study notes:** Name validity errors (`EINVAL`) are mapped to `KeyError`; size retrieved via `fstat` before mapping.

## `sources/desktop/qtbase/src/corelib/ipc/qsharedmemory_systemv.cpp`
- **Purpose:** System V shared-memory backend (`ftok`, `shmget`, `shmat`, `shmdt`, `shmctl`).
- **Important symbols/config:** `QT_CONFIG(sysv_shm)`, sandbox guard on Darwin, key-file creation + `ftok`, attachment-count based cleanup.
- **Dependencies:** SysV IPC syscalls, `QtIpcCommon::createUnixKeyFile`, unix error mapping.
- **Integration role:** Backend for `Type::SystemV`, including cleanup policy when last attachment detaches.
- **Risks:** Depends on filesystem key file correctness; cleanup races/process crashes can leave artifacts; Darwin sandbox disables support.
- **Study notes:** `cleanHandle()` removes segment/file only when `shm_nattch == 0`.

## `sources/desktop/qtbase/src/corelib/ipc/qsharedmemory_win.cpp`
- **Purpose:** Win32 shared-memory backend (`CreateFileMapping`, `MapViewOfFile`).
- **Important symbols/config:** `setWindowsErrorString()`, `handle()`, `create()`, `attach()`, `detach()`.
- **Dependencies:** `<qt_windows.h>`, Win32 kernel object namespace semantics.
- **Integration role:** Backend for `Type::Windows`; maps Win32 errors to Qt enum.
- **Risks:** Existing mapping returns valid handle plus `ERROR_ALREADY_EXISTS`; logic must treat that as failure for `create()`.
- **Study notes:** Region size determined via `VirtualQuery` (page-aligned, may exceed requested size).

## `sources/desktop/qtbase/src/corelib/ipc/qsystemsemaphore.cpp`
- **Purpose:** Public `QSystemSemaphore` implementation: construction/rebinding, acquire/release, error conversion, backend dispatch.
- **Important symbols/config:** `setNativeKey()`, `acquire()`, `release(int)`, `isKeyTypeSupported()`, legacy/native key helpers.
- **Dependencies:** `qsystemsemaphore_p.h`, `qtipccommon_p.h`, errno-based Unix mapping.
- **Integration role:** Cross-process lock/count primitive; also used internally by `QSharedMemory` for mutual exclusion.
- **Risks:** Misuse of `release()` with unmatched counts can alter semaphore capacity; Unix `Create` vs `Open` semantics differ from Windows.
- **Study notes:** Changing key type reconstructs backend; destructor closes handle but underlying kernel object lifetime is OS-dependent.

## `sources/desktop/qtbase/src/corelib/ipc/qsystemsemaphore.h`
- **Purpose:** Public API contract for system semaphore IPC object.
- **Important symbols/config:** `AccessMode {Open, Create}`, `SystemSemaphoreError`, key setters/getters, static key utilities.
- **Dependencies:** `qtipccommon.h`, Qt core string/application headers.
- **Integration role:** User-facing semaphore API and compatibility layer for legacy key workflows.
- **Risks:** No QObject base; lifetime is purely value/RAII style, so ownership assumptions differ from many Qt classes.
- **Study notes:** `setNativeKey(QString, ..., type)` defaults to legacy OS type for interoperability.

## `sources/desktop/qtbase/src/corelib/ipc/qsystemsemaphore_p.h`
- **Purpose:** Internal semaphore backend abstraction and state.
- **Important symbols/config:** `QSystemSemaphorePrivate`, backend structs (`Posix/SystemV/Win32`), `IpcStorageVariant` dispatch.
- **Dependencies:** `qtipccommon_p.h`, optional POSIX/SysV semaphore headers, platform config flags.
- **Integration role:** Shared private engine behind public methods; unifies backend lifecycle and error state.
- **Risks:** Union/object lifetime and backend switching complexity; platform-conditional members mean behavior diverges significantly by build config.
- **Study notes:** `modifySemaphore(int)` is the single operation for acquire/release semantics (`count <0` vs `>0`).

## `sources/desktop/qtbase/src/corelib/ipc/qsystemsemaphore_posix.cpp`
- **Purpose:** POSIX named semaphore backend (`sem_open`, `sem_wait`, `sem_post`, `sem_unlink`).
- **Important symbols/config:** `runtimeSupportCheck()`, `handle(mode)` with `O_EXCL` strategy, retry loops for races, rollback on partial `sem_post` failure.
- **Dependencies:** POSIX semaphore APIs, `QFile::encodeName`, EINTR wrappers.
- **Integration role:** Backend for `Type::PosixRealtime` semaphores.
- **Risks:** Documented race windows around `sem_unlink`/recreate; potential leak if creator detection is lost in `Open` path.
- **Study notes:** Handles removed semaphore (`EINVAL`/`EIDRM`) by reopening and retrying operation.

## `sources/desktop/qtbase/src/corelib/ipc/qsystemsemaphore_systemv.cpp`
- **Purpose:** System V semaphore backend (`semget`, `semop`, `semctl`).
- **Important symbols/config:** Darwin sandbox guard, `createUnixKeyFile` + `ftok`, `SEM_UNDO` use in `semop`, cleanup via `IPC_RMID`.
- **Dependencies:** SysV semaphore syscalls, unix error mapping, optional mac sandbox check.
- **Integration role:** Backend for `Type::SystemV` semaphores with crash-survival handling.
- **Risks:** File/semaphore cleanup races and crash leftovers; forced recreation under `Create` can disrupt existing expected counts.
- **Study notes:** On `EIDRM`/`EINVAL`, code recreates handle and retries operation.

## `sources/desktop/qtbase/src/corelib/ipc/qsystemsemaphore_win.cpp`
- **Purpose:** Win32 semaphore backend (`CreateSemaphore`, `ReleaseSemaphore`, `WaitForSingleObjectEx`).
- **Important symbols/config:** `setWindowsErrorString()`, `handle()`, `modifySemaphore()`, `cleanHandle()`.
- **Dependencies:** Win32 API and Qt translation/error helpers.
- **Integration role:** Backend for `Type::Windows` semaphores.
- **Risks:** Windows does not auto-reconcile leaked acquires; process bugs can deadlock peers.
- **Study notes:** `AccessMode` is effectively ignored on Windows (create-or-open behavior from kernel object namespace).

## `sources/desktop/qtbase/src/corelib/ipc/qtipccommon.cpp`
- **Purpose:** Shared IPC-key machinery (`QNativeIpcKey` serialization/parsing, safe-key generation, legacy compatibility transforms).
- **Important symbols/config:** `typeToString/stringToType`, `platformSafeKey()`, `legacyPlatformSafeKey()`, `QNativeIpcKey::toString()/fromString()`, Darwin/OHOS/Windows-specific key rules.
- **Dependencies:** `QCryptographicHash`, `QStandardPaths`, `QUrl/QUrlQuery`, platform macros and sandbox checks.
- **Integration role:** Common substrate for both `QSharedMemory` and `QSystemSemaphore` key interoperability.
- **Risks:** Apple name-length truncation increases collision risk; strict query parsing rejects unknown fields (forward-extension sensitivity).
- **Study notes:** Legacy mode stores original legacy key in optional slow-path private data for compatibility/equality semantics.

## `sources/desktop/qtbase/src/corelib/ipc/qtipccommon.h`
- **Purpose:** Public definition of `QNativeIpcKey`.
- **Important symbols/config:** `Type` enum (`SystemV`, `PosixRealtime`, `Windows`), `DefaultTypeForOs`, `legacyDefaultTypeForOs()`, value semantics, `toString()/fromString()`.
- **Dependencies:** Qt core foundational types/macros.
- **Integration role:** Canonical typed key passed into shared memory/semaphore APIs.
- **Risks:** Equality includes hidden slow-path metadata checks; relying only on `nativeKey()` without type can break cross-process interop.
- **Study notes:** Non-Windows default is `PosixRealtime`, but legacy default may differ (notably Unix compatibility behavior).

## `sources/desktop/qtbase/src/corelib/ipc/qtipccommon_p.h`
- **Purpose:** Internal IPC-common helpers/private storage abstractions.
- **Important symbols/config:** `QNativeIpcKeyPrivate` (legacy-key extension), `QtIpcCommon::IpcType`, `isIpcSupported()`, `IpcStorageVariant`, `createUnixKeyFile()`.
- **Dependencies:** Qt private config/globals, optional Unix file/syscall wrappers.
- **Integration role:** Central private utility layer used by both shared memory and semaphore private implementations.
- **Risks:** `IpcStorageVariant` dispatch assumes correct `supports(type)` coverage; unsupported build combinations return generic `false` paths.
- **Study notes:** `createUnixKeyFile()` returns tri-state (`1` created, `0` exists, `-1` error), widely used for SysV key derivation flow.

