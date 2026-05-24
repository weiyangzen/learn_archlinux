# Research: sources/security/openssl/crypto/thread/arch/thread_posix.c

Source group: `group-026933-04c41e7442de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/thread/arch/thread_none.c`

- **Purpose**: Null backend for builds with `OPENSSL_THREADS_NONE`; provides required thread/mutex/condvar symbols with no real synchronization.
- **Important symbols/config**:
  - Compile gate: `#if defined(OPENSSL_THREADS_NONE)`.
  - All thread functions (`spawn`, `join`, `exit`, `is_self`) return `0`.
  - Mutex/condvar allocators return `NULL`; lock/unlock/wait/signal/free are no-ops.
- **Dependencies**: `internal/thread_arch.h` only.
- **Integration role**: Keeps the thread abstraction link-complete for single-thread/no-thread configurations.
- **Risks**:
  - Any caller assuming non-NULL mutex/condvar or successful spawn/join will fail unless higher layers guard for no-thread mode.
  - Silent no-op behavior can mask misuse in mixed assumptions.
- **Study notes**:
  - Verify upstream thread framework short-circuits correctly when this backend is selected.
  - Check whether tests explicitly cover `OPENSSL_THREADS_NONE` semantics.

---

### `sources/security/openssl/crypto/thread/arch/thread_posix.c`

- **Purpose**: POSIX pthread implementation of OpenSSL’s internal thread primitives.
- **Important symbols/config**:
  - Compile gate: `#if defined(OPENSSL_THREADS_POSIX)`.
  - `thread_start_thunk()` runs `thread->routine(thread->data)`, records state/retval under `statelock`, broadcasts `condvar`.
  - `ossl_crypto_thread_native_spawn()` allocates `pthread_t`, sets detach state if `!thread->joinable`, starts thread.
  - `ossl_crypto_thread_native_perform_join()` joins and rejects non-`NULL` pthread return (treats cancellation as failure).
  - Mutex wrappers around `pthread_mutex_*`; lock/unlock assert success.
  - Condvar wrappers around `pthread_cond_*`; timeout path converts `OSSL_TIME` to absolute `timespec`.
- **Dependencies**:
  - `pthread` APIs, `errno.h`, `unistd.h`, `sys/types.h`.
  - OpenSSL memory/assert/time helpers (`OPENSSL_zalloc/free`, `OPENSSL_assert`, `ossl_time_*`).
- **Integration role**: Primary Unix-like backend for thread lifecycle and synchronization used by higher crypto/thread logic.
- **Risks**:
  - Return values from some pthread calls (`pthread_cond_wait/timedwait`, attr init/setdetach) are mostly unchecked.
  - `perform_join()` and signature include `retval` parameter but this function does not populate it.
  - Timeout uses absolute timespec from `OSSL_TIME`; correctness depends on shared time base expectations.
- **Study notes**:
  - Cross-check where `thread->retval` is consumed vs `perform_join(..., retval)`.
  - Compare broadcast vs signal behavior with Windows backends for semantic parity.

---

### `sources/security/openssl/crypto/thread/arch/thread_win.c`

- **Purpose**: Windows implementation of thread/mutex/condvar primitives, with split paths for modern WinNT and legacy pre-Vista condition-variable support.
- **Important symbols/config**:
  - Compile gate: `#if defined(OPENSSL_THREADS_WINNT)`.
  - Thread creation via `_beginthreadex`; thunk sets `thread_id`, runs routine, marks finished, stores retval, signals condvar.
  - Join waits via `WaitForSingleObject`, validates `GetExitCodeThread()==0`, then `CloseHandle`.
  - Mutex is `CRITICAL_SECTION`; lock/try/unlock wrappers.
  - `determine_timeout()` maps `OSSL_TIME` deadline to Win32 `DWORD` timeout with clamp logic.
  - Legacy path: `#if defined(OPENSSL_THREADS_WINNT_LEGACY)` implements custom condvar (`LEGACY_CONDVAR`) using semaphores, admission control, `closed` state, `num_wait/num_wake/num_prewait`, and generation counter `gen`.
  - Modern path uses `CONDITION_VARIABLE` + `SleepConditionVariableCS`.
- **Dependencies**:
  - Win32 APIs (`windows.h`, `process.h`), plus OpenSSL alloc/time/mutex abstractions.
  - Legacy path also uses `<assert.h>`.
- **Integration role**: Windows counterpart to POSIX backend; legacy branch preserves behavior on older systems lacking native condition variables.
- **Risks**:
  - High complexity in legacy condvar path; subtle race/fairness edge cases are possible despite defensive design.
  - Some wait/error paths intentionally conflate timeout and failure, which may reduce diagnosability.
  - As in POSIX, join signature includes `retval` but function does not write through it.
- **Study notes**:
  - Legacy condvar comments are effectively design documentation; keep them tied to any future refactor.
  - Validate parity of wake semantics (`broadcast` fairness guarantees, `signal` weaker guarantees) against POSIX behavior.
  - Confirm handle lifecycle (`CloseHandle`) responsibilities at higher layers to avoid leaks/double-close.

