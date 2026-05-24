# Research: sources/graphics/mesa/src/c11/impl/threads_win32_tls_callback.cpp

Source group: `group-020834-a06286f0fdb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/c11/impl/.editorconfig`

- **Purpose**: Enforces local style for C sources in this directory.
- **Important config**: `[{*.c,*.h}]` uses spaces with `indent_size = 4`.
- **Dependencies**: Editor support for `.editorconfig`.
- **Integration role**: Keeps formatting consistent across `threads_*` and `time.c`.
- **Risks**: Scope is only `*.c,*.h`; C++ file (`threads_win32_tls_callback.cpp`) is not covered.
- **Study notes**: Small but useful signal that this subtree expects 4-space C indentation.

## FILE: `sources/graphics/mesa/src/c11/impl/meson.build`

- **Purpose**: Builds Mesa’s internal C11 compatibility static library for time/thread APIs.
- **Important symbols/configuration**:
  - `files_mesa_util_c11` starts with `time.c`.
  - Thread backend selection:
    - `with_c11_threads`: no emulation backend added.
    - Windows: `threads_win32.c` + `threads_win32_tls_callback.cpp`.
    - Else: `threads_posix.c`.
  - Produces `_libmesa_util_c11` (`static_library`, hidden symbols, not default build target).
  - Exposes `idep_mesautilc11` via `declare_dependency`.
- **Dependencies**: `dep_clock`, `dep_thread`, `dep_atomic`, `dep_m`, `dep_valgrind`; include path `../..`; `c_msvc_compat_args`.
- **Integration role**: Central switchboard for platform-specific C11 emulation wiring.
- **Risks**: Feature behavior depends on Meson options/platform detection; mis-set `with_c11_threads` can exclude needed emulation sources.
- **Study notes**: Start here to understand which backend is active for a given build.

## FILE: `sources/graphics/mesa/src/c11/impl/threads_posix.c`

- **Purpose**: POSIX (`pthread`) implementation of C11 `<threads.h>` API surface.
- **Important symbols/configuration**:
  - `EMULATED_THREADS_USE_NATIVE_TIMEDLOCK` toggles native `pthread_mutex_timedlock` vs busy-loop emulation.
  - Core wrappers: `cnd_*`, `mtx_*`, `thrd_*`, `tss_*`, `call_once`.
  - `impl_thrd_param` + `impl_thrd_routine` bridge C11 thread start signature to `pthread_create`.
  - Weak declarations for `pthread_mutexattr_*` under specific build conditions (link workaround).
- **Dependencies**: `pthread`, `nanosleep/sched_yield`, `timespec_get`, `assert`, standard libc.
- **Integration role**: Non-Windows fallback backend chosen by Meson when C11 threads are not provided natively.
- **Risks**:
  - Busy-loop timed lock path can waste CPU.
  - Some functions assume success paths (e.g., limited error mapping).
  - Weak-symbol workaround indicates fragile build/link edge cases (`-O0`, no pthread link).
- **Study notes**: Function names mirror C11 section numbering comments, making spec cross-reference straightforward.

## FILE: `sources/graphics/mesa/src/c11/impl/threads_win32.c`

- **Purpose**: Win32 emulation of C11 `<threads.h>` using Windows synchronization/thread APIs.
- **Important symbols/configuration**:
  - `EMULATED_THREADS_TSS_DTOR_SLOTNUM` fixed table size (`64`) for TLS destructors.
  - `static_assert` checks ABI-size compatibility between C11 typedefs and Win32 types.
  - `impl_current_thread` (`thread_local`) tracks duplicated handle lifecycle.
  - `__threads_win32_tls_callback()` invokes TSS destructors and closes duplicated handle.
  - Timed waits/locks implemented via absolute-to-relative millisecond conversion (`impl_abs2relmsec`) and retry/yield loop.
- **Dependencies**: `<windows.h>`, MSVCRT (`_beginthreadex`, `_endthreadex`), TLS APIs, condition variable/critical section APIs.
- **Integration role**: Windows-specific backend plus TLS destructor plumbing used with companion C++ file.
- **Risks**:
  - TSS destructor registry is global fixed-size, no locking shown; potential contention/limit issues.
  - `thrd_sleep` does not implement `remaining` (`assert(!remaining)`).
  - `mtx_timedlock` is busy-loop based.
  - Correctness depends on TLS callback running at thread teardown.
- **Study notes**: Pay attention to handle semantics (`DuplicateHandle`, `CloseHandle`) and C11 vs Win32 identity/equality differences.

## FILE: `sources/graphics/mesa/src/c11/impl/threads_win32.h`

- **Purpose**: Declares Win32 TLS teardown callback entrypoint.
- **Important symbols/configuration**: `void __threads_win32_tls_callback(void);` with `extern "C"` guards.
- **Dependencies**: Consumed by both C and C++ translation units.
- **Integration role**: Bridge header between `threads_win32.c` and TLS callback helper in C++.
- **Risks**: Narrow interface; correctness relies on matching symbol linkage and runtime callback invocation.
- **Study notes**: This file exists mainly for C/C++ linkage hygiene.

## FILE: `sources/graphics/mesa/src/c11/impl/threads_win32_tls_callback.cpp`

- **Purpose**: Ensures per-thread destructor callback execution on Windows using C++ `thread_local` object destruction.
- **Important symbols/configuration**:
  - `struct tls_callback` destructor calls `__threads_win32_tls_callback()`.
  - `static thread_local tls_callback tls_callback_instance;` triggers per-thread lifetime hooks.
- **Dependencies**: C++ TLS runtime, `threads_win32.h`.
- **Integration role**: Companion unit required by Win32 backend to emulate TLS destructor behavior not directly provided by plain C path.
- **Risks**:
  - Depends on compiler/runtime support for `thread_local` destructors.
  - If TLS destructors are skipped in unusual shutdown paths, cleanup may be incomplete.
- **Study notes**: This is why Meson adds a `.cpp` file only on Windows backend.

## FILE: `sources/graphics/mesa/src/c11/impl/time.c`

- **Purpose**: Implements `c23_timespec_get` when native `timespec_get` support is missing.
- **Important symbols/configuration**:
  - Entire file guarded by `_TIMESPEC_GET_NEED_IMPL`.
  - Windows-without-pthreads path uses:
    - `GetSystemTimeAsFileTime` for `TIME_UTC`.
    - `QueryPerformanceFrequency/Counter` for monotonic clocks.
    - `call_once` initialization via C11 once flag.
  - Non-Windows/general path maps C time bases to `clock_gettime` clocks (guarded by clock macro availability).
- **Dependencies**:
  - Windows path: `<windows.h>`, `c11/threads.h`.
  - Other path: POSIX `clock_gettime` and `CLOCK_*` constants.
- **Integration role**: Supplies cross-platform time-base support to C11/C23 compatibility layer.
- **Risks**:
  - Supported `base` values vary by platform macros (`CLOCK_*` presence).
  - Windows monotonic quality depends on performance counter availability/behavior.
  - Returns `0` for unsupported/failed bases; callers must handle fallback.
- **Study notes**: Good file to map Mesa’s custom `TIME_*` constants (`TIME_ACTIVE`, `TIME_THREAD_ACTIVE`, etc.) to OS clocks.

