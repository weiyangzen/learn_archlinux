# Research: sources/security/openssl/crypto/threads_pthread.c

Source group: `group-026806-d7717c02638c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/threads_pthread.c`

- **Purpose**: POSIX threading backend for libcrypto: RW locks/mutex fallbacks, thread-local storage, one-time init, atomic helpers, fork ID, and a full userspace RCU implementation used by internal lock-free pointer update paths.
- **Important symbols/config**:
  - Build guards: `OPENSSL_THREADS`, `!CRYPTO_TDEBUG`, `!OPENSSL_SYS_WINDOWS`, optional `USE_RWLOCK`.
  - Atomic abstraction macros: `ATOMIC_LOAD_N`, `ATOMIC_STORE_N`, `ATOMIC_ADD_FETCH`, etc., with GCC atomics or mutex-backed fallbacks.
  - RCU core: `struct rcu_lock_st`, `ossl_rcu_read_lock/unlock`, `ossl_synchronize_rcu`, `ossl_rcu_call`.
  - Optional diagnostics: `REPORT_RWLOCK_CONTENTION` path logs blocked RW lock acquisitions + backtraces.
  - TSAN hooks: `TSAN_FAKE_LOCK/UNLOCK` around write lock API.
- **Dependencies**: pthreads (`mutex`, `rwlock`, `cond`, TLS keys), OpenSSL alloc/thread/context APIs, optional `execinfo`, `syscall`, `writev`, internal time utilities.
- **Integration role**: Platform implementation behind public `CRYPTO_THREAD_*`, `CRYPTO_atomic_*`, and internal RCU interfaces (`internal/rcu.h`), used across crypto object lifetime and concurrent state transitions.
- **Risks/edge cases**:
  - `MAX_QPS` is fixed (`10`): too many simultaneously tracked lock entries per thread can trip assertions.
  - `ossl_synchronize_rcu` waits with tight polling on `qp->users` (no sleep/backoff), potential CPU burn under long reader sections.
  - Contention logging path creates per-thread files and uses backtrace allocation; heavy contention can produce substantial overhead/log volume.
- **Study notes**: Read `get_hold_current_qp()` and `update_qp()` together for memory-ordering intent (Acquire/Release pairing); this is the key correctness point.

---

### `sources/security/openssl/crypto/threads_win.c`

- **Purpose**: Windows threading backend parallel to pthread file: lock primitives, TLS, one-time init, atomics, and Windows variant of OpenSSL’s internal RCU.
- **Important symbols/config**:
  - Guards: `_WIN32`, `OPENSSL_THREADS`, `OPENSSL_SYS_WINDOWS`; `USE_RWLOCK` when `_WIN32_WINNT >= 0x600`.
  - Lock types: `SRWLOCK` wrapper (`CRYPTO_win_rwlock`) or `CRITICAL_SECTION`.
  - RCU: same conceptual structures (`rcu_qp`, `rcu_lock_st`) but synchronization via `CRYPTO_MUTEX/CRYPTO_CONDVAR` + `CRYPTO_RWLOCK` fallback lock for non-interlocked builds.
  - Atomics: either `Interlocked*` or lock-based fallback when `OSSL_USE_INTERLOCKEDOR64` unavailable.
- **Dependencies**: Win32 API (`Interlocked*`, TLS APIs, SRW locks/critical sections), OpenSSL internal thread abstraction (`thread_arch.h`, `threads_common.h`), `internal/rcu.h`.
- **Integration role**: Windows-specific implementation of the same public/internal threading contracts as pthread backend.
- **Risks/edge cases**:
  - `ossl_rcu_read_lock()` returns immediately if lock already held but does not increment `depth` in that branch (unlike pthread variant); nested read-lock semantics may diverge.
  - Fallback `CRYPTO_atomic_store()` / `CRYPTO_atomic_store_int()` use `CRYPTO_THREAD_read_lock()` instead of write lock; suspicious for write operation protection.
  - `CRYPTO_atomic_cmp_exch_ptr()` checks `*ptr == desire` after exchange instead of exchange return value; can report success ambiguously if pointer already equals `desire`.
- **Study notes**: Compare function-by-function with `threads_pthread.c`; semantic drift is easiest to spot that way.

---

### `sources/security/openssl/crypto/time.c`

- **Purpose**: Provides `ossl_time_now()` returning `OSSL_TIME` from system wall-clock time.
- **Important symbols/config**:
  - Windows path: `GetSystemTime` + `SystemTimeToFileTime`, then epoch rebias constant `116444736000000000`.
  - Non-Windows path: `gettimeofday()`, converts sec/usec into OpenSSL time units (`OSSL_TIME_US`).
  - Error handling: `ERR_raise_data(..., "calling gettimeofday()")` and returns `ossl_time_zero()` on failure.
- **Dependencies**: `internal/time.h`, `internal/e_os.h`, OpenSSL error subsystem.
- **Integration role**: Shared time primitive used by internal subsystems (e.g., lock contention timing, scheduling/timeout-like utility code).
- **Risks/edge cases**:
  - Uses wall-clock time (not monotonic), so clock adjustments can affect interval measurements.
  - Conversion arithmetic relies on 64-bit range; practical but worth noting in long uptime/time math chains.
- **Study notes**: If analyzing elapsed-time correctness elsewhere, confirm whether callers should use monotonic time instead.

---

### `sources/security/openssl/crypto/trace.c`

- **Purpose**: Runtime-configurable tracing framework for OpenSSL categories, with either BIO sink channels or callback-backed pseudo-channels.
- **Important symbols/config**:
  - Category map: `trace_categories[]`, `OSSL_trace_get_category_name/num`.
  - Per-category config: `trace_channels[]` with `bio`, `prefix`, `suffix`, channel type (`SIMPLE_CHANNEL` / `CALLBACK_CHANNEL`).
  - API surface: `OSSL_trace_set_channel/callback/prefix/suffix`, `OSSL_trace_enabled`, `OSSL_trace_begin/end`, `OSSL_trace_string`.
  - Serialization: global `trace_lock` used across begin/end write session.
- **Dependencies**: OpenSSL BIO layer, thread-once + RW lock APIs, ctype helpers, trace public headers.
- **Integration role**: Central debug/diagnostic plumbing for many subsystems (`TLS`, `PROVIDER`, `HTTP`, etc.) via category-based macros and runtime attachment.
- **Risks/edge cases**:
  - Global mutable channel/prefix/suffix state; dynamic reconfiguration during active tracing can be fragile if callers don’t coordinate.
  - `current_channel` is global and protected by `trace_lock` only during begin/end; misuse in caller patterns can assert/fail.
- **Study notes**: `set_trace_data()` lifecycle ordering (detach old -> free old -> set new -> attach callbacks) is the key ownership contract.

---

### `sources/security/openssl/crypto/uid.c`

- **Purpose**: Implements `OPENSSL_issetugid()` (secure-execution / elevated-privilege detection) with platform-specific strategies.
- **Important symbols/config**:
  - Returns `0` on platforms where concept isn’t applicable or not used (`WIN32`, `VXWORKS`, `UEFI`, `__wasi__`).
  - Uses native `issetugid()` on BSD-like targets.
  - Else path: prefers `getauxval(AT_SECURE)` when available (`glibc >= 2.16`, Android API >= 18), fallback to uid/gid vs euid/egid comparison.
- **Dependencies**: libc/unistd/sys types, optional `<sys/auxv.h>`.
- **Integration role**: Security hardening check used when deciding whether to trust environment/process state.
- **Risks/edge cases**:
  - Semantics are platform-dependent; behavior consistency across unusual libc/OS combinations should be validated.
- **Study notes**: `AT_SECURE` path is generally more authoritative than uid/euid diff fallback.

---

### `sources/security/openssl/crypto/vms_rms.h`

- **Purpose**: VMS compatibility macro layer abstracting differences between `NAM` and `NAML` RMS structures/fields.
- **Important symbols/config**:
  - Switches on `NAML$C_MAXRSS` presence.
  - Defines normalized aliases (`CC_RMS_NAMX`, `FAB_OR_NAML_*`, `NAMX_*`, `NAMX_STRUCT`, `NAMX_MAXRSS`).
  - Pointer-size-sensitive macro `NAMX_DNA_FNA_SET` for 64-bit pointer model.
- **Dependencies**: VMS RMS headers/types supplied by platform toolchain.
- **Integration role**: Lets shared VMS file/path code compile against multiple RMS variants without duplicating logic.
- **Risks/edge cases**:
  - Macro-heavy indirection can hide type/field mismatches; fragile if upstream RMS definitions change.
- **Study notes**: Treat as portability shim; inspect call sites to understand effective fields on each VMS target.

---

### `sources/security/openssl/crypto/x86_64cpuid.pl`

- **Purpose**: PerlAsm generator producing x86_64 assembly for CPU feature detection and low-level primitives.
- **Important symbols/config**:
  - Generates: `OPENSSL_ia32_cpuid`, `OPENSSL_atomic_add`, `OPENSSL_rdtsc`, `OPENSSL_cleanse`, `CRYPTO_memcmp`, `OPENSSL_instrument_bus*`, `OPENSSL_ia32_rdrand_bytes`, `OPENSSL_ia32_rdseed_bytes`.
  - Initializes capabilities via `.init` call to `OPENSSL_cpuid_setup`; exports `OPENSSL_ia32cap_P` (40 bytes, matching header-defined max indexes).
  - Handles ABI differences (`win64` arg registers vs Unix).
  - Includes newer capability harvesting (leaf `0x7,1` and AVX10 leaf `0x24` to cap index 9).
- **Dependencies**: Perl, `x86_64-xlate.pl` translator, assembler/toolchain, `crypto/cryptlib.h` contract.
- **Integration role**: Build-time generation of perf/constant-time/security-critical assembly used at runtime for capability gating and primitives.
- **Risks/edge cases**:
  - Capability bit manipulation is architecture- and OSXSAVE-sensitive; mistakes can mis-enable unsupported SIMD paths.
  - Generated assembly must stay synchronized with `OPENSSL_IA32CAP_P_MAX_INDEXES`.
- **Study notes**: Correlate cpuid bit masking with C-side feature checks to understand why certain instructions are force-disabled.

---

### `sources/security/openssl/crypto/x86cpuid.pl`

- **Purpose**: 32-bit x86 PerlAsm generator analogous to x86_64 version.
- **Important symbols/config**:
  - Generates 32-bit variants of `OPENSSL_ia32_cpuid`, `OPENSSL_rdtsc`, instrumentation helpers, `OPENSSL_atomic_add`, `OPENSSL_cleanse`, `CRYPTO_memcmp`, `OPENSSL_ia32_{rdrand,rdseed}_bytes`.
  - Uses `perlasm/x86asm.pl`; optional `-DOPENSSL_IA32_SSE2` influences instrumentation generation paths.
  - Populates extended cpuid leaves into `OPENSSL_ia32cap_P` including AVX10 leaf handling.
- **Dependencies**: Perl + perlasm framework, 32-bit assembler conventions, C-side capability consumers.
- **Integration role**: Build-time source for 32-bit optimized primitives and feature discovery.
- **Risks/edge cases**:
  - 32-bit calling convention and privilege-sensitive helpers (`instrument_halt`, `far_spin`) are niche and platform-fragile.
  - Same synchronization requirement with C capability-array sizing/interpretation.
- **Study notes**: Compare generated semantics with x86_64 script to see intentional differences (e.g., SSE2-gated paths, xgetbv gating logic).

