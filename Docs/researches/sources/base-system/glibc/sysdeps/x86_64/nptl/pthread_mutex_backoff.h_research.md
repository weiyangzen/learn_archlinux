# Research: sources/base-system/glibc/sysdeps/x86_64/nptl/pthread_mutex_backoff.h

Source group: `group-003261-bf2bc9fa405e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/nptl/Makefile`
- **Purpose:** x86_64 NPTL subdir build hooks for generated constants and an internal TLS test.
- **Important symbols/config:**  
  - `gen-as-const-headers += tcb-offsets.sym` when `subdir=csu`.  
  - `tests-internal += tst-x86-64-tls-1` when `subdir=elf`.
- **Dependencies:** glibc subdir build system semantics (`csu`, `elf` phases), `tcb-offsets.sym`, `tst-x86-64-tls-1.c`.
- **Integration role:** ensures thread/TLS offset constants are generated for asm consumers and TLS macro behavior is regression-tested.
- **Risks:** wrong subdir gating can silently skip offset generation/tests.
- **Study notes:** confirm where `gen-as-const-headers` artifacts are emitted/consumed in the architecture build.

### `sources/base-system/glibc/sysdeps/x86_64/nptl/pthread-offsets.h`
- **Purpose:** hard-coded field offsets used by low-level pthread code.
- **Important symbols/config:**  
  - `__PTHREAD_MUTEX_KIND_OFFSET 16`  
  - `__PTHREAD_RWLOCK_FLAGS_OFFSET` is `40` under `__ILP32__`, else `48`.
- **Dependencies:** ABI/layout of pthread types; ILP32 vs LP64 data model.
- **Integration role:** lets asm/low-level code access internal fields without C struct dereference.
- **Risks:** ABI drift if struct layout changes without updating offsets.
- **Study notes:** compare against canonical pthread type definitions for x86_64 and x32.

### `sources/base-system/glibc/sysdeps/x86_64/nptl/pthread_mutex_backoff.h`
- **Purpose:** mutex spin/backoff tuning helpers.
- **Important symbols/config:**  
  - `get_jitter()` delegates to `get_fast_jitter()`.  
  - `MAX_BACKOFF 16`.  
  - `get_next_backoff(backoff)` doubles until cap.
- **Dependencies:** `<fast-jitter.h>`.
- **Integration role:** shared policy primitive for adaptive spinning in mutex paths.
- **Risks:** fixed cap may underperform on some contention/topologies; backoff policy is architecture-tuned but static.
- **Study notes:** identify call sites to see effective contention strategy and whether jitter/backoff are combined with futex fallback thresholds.

### `sources/base-system/glibc/sysdeps/x86_64/nptl/pthread_spin_init.c`
- **Purpose:** x86_64 reuses i386 implementation for spin init.
- **Important symbols/config:** single include of `sysdeps/i386/nptl/pthread_spin_init.c`.
- **Dependencies:** i386 generic implementation and shared ABI expectation.
- **Integration role:** avoids duplication for identical init semantics.
- **Risks:** hidden coupling to i386 path; changes there affect x86_64.
- **Study notes:** verify init value matches lock/trylock/unlock asm contract (`1` unlocked).

### `sources/base-system/glibc/sysdeps/x86_64/nptl/pthread_spin_lock.S`
- **Purpose:** atomic blocking spin-lock acquire on x86_64.
- **Important symbols/config:**  
  - `__pthread_spin_lock` uses `lock decl (%rdi)`.  
  - success when decrement result is zero.  
  - contention loop uses `rep nop` (`pause`) and retries when lock value becomes positive.  
  - symbol versioning: exported from `libc` as `pthread_spin_lock@GLIBC_2_34`, compat alias for old `libpthread`.
- **Dependencies:** `sysdep.h`, `shlib-compat.h`, lock word encoding (`1` unlocked, `0/neg` contended/held).
- **Integration role:** hot-path synchronization primitive for spinlocks.
- **Risks:** starvation/fairness limitations typical of raw spinlocks; correctness depends on exact shared lock-state convention.
- **Study notes:** inspect memory-ordering guarantees expected by POSIX and whether decrement protocol is shared across arches.

### `sources/base-system/glibc/sysdeps/x86_64/nptl/pthread_spin_trylock.S`
- **Purpose:** non-blocking spinlock acquire attempt.
- **Important symbols/config:**  
  - `xchgl %ecx,(%rdi)` with `%ecx=0`; old value compared to `1`.  
  - returns `0` on success, `EBUSY` on failure.  
  - versioned/compat symbols parallel to lock implementation.
- **Dependencies:** `errno.h` (`EBUSY`), same lock encoding as lock/unlock.
- **Integration role:** try-acquire path used by callers that avoid waiting.
- **Risks:** any mismatch in expected unlocked sentinel (`1`) breaks semantics.
- **Study notes:** branch comment indicates predictor/dependency optimization; useful for micro-arch performance analysis.

### `sources/base-system/glibc/sysdeps/x86_64/nptl/pthread_spin_unlock.S`
- **Purpose:** release spinlock (and reused implementation for spin init symbol).
- **Important symbols/config:**  
  - stores `1` to `(%rdi)`, returns `0`.  
  - `__pthread_spin_unlock` also version-exported as `pthread_spin_init` for `GLIBC_2_34` (identical implementation), with compat aliases.
- **Dependencies:** shared lock value contract; symbol versioning macros.
- **Integration role:** unlock fast path and ABI-level symbol consolidation.
- **Risks:** simple store relies on x86 memory model; cross-arch portability requires different handling elsewhere.
- **Study notes:** confirm why `spin_init` symbol aliasing is acceptable for all valid `pshared` values in glibc semantics.

### `sources/base-system/glibc/sysdeps/x86_64/nptl/tcb-access.h`
- **Purpose:** macros for direct thread descriptor member access via `%fs` segment.
- **Important symbols/config:**  
  - `THREAD_GETMEM`, `THREAD_GETMEM_VOLATILE`, `THREAD_GETMEM_NC`, `THREAD_SETMEM`, `THREAD_SETMEM_NC`.  
  - `_Static_assert` restricts element/member sizes to `1/4/8` bytes.
- **Dependencies:** compiler support for `__seg_fs`, statement expressions, thread descriptor layout.
- **Integration role:** central primitive used by TLS/NPTL code to generate efficient FS-relative accesses.
- **Risks:** compiler/clang compatibility nuances; nonconforming member sizes fail compile-time.
- **Study notes:** compare generated asm for GCC vs clang, especially for non-constant index variants.

### `sources/base-system/glibc/sysdeps/x86_64/nptl/tcb-offsets.sym`
- **Purpose:** declares offset constants to generate asm-consumable headers.
- **Important symbols/config:** offsets for `struct pthread` (`result`, `tid`, cancellation/cleanup fields), mutex futex lock word, and `tcbhead_t` fields (`multiple_threads`, guards, `feature_1`, `ssp_base`).
- **Dependencies:** `tls.h`, `kernel-features.h`, pthread/tcb struct definitions.
- **Integration role:** bridges C layout to assembler without hardcoding offsets in asm files.
- **Risks:** stale constants if structure changes and regeneration is skipped.
- **Study notes:** track where each generated constant is consumed (signal handling, cancellation, startup, TLS asm).

### `sources/base-system/glibc/sysdeps/x86_64/nptl/tls.h`
- **Purpose:** core x86_64 NPTL TLS/TCB definition and access macros.
- **Important symbols/config:**  
  - Defines `tcbhead_t` (TCB header fields including guards, `feature_1`, `ssp_base`, legacy padding).  
  - ILP32/LP64 `_Static_assert` offsets for `__private_ss`/`__glibc_unused2` ABI compatibility.  
  - TLS sizing/macros: `TLS_INIT_TCB_SIZE`, `TLS_TCB_SIZE`, `TLS_TCB_AT_TP`, `TLS_DTV_AT_TP`.  
  - `TLS_INIT_TP` performs `arch_prctl(ARCH_SET_FS)` syscall inline.  
  - `THREAD_SELF`, `THREAD_DTV`, guard setters/copiers, gscope flag ops.
- **Dependencies:** kernel arch_prctl ABI, `nptl/descr.h`, `dl-dtv.h`, `tcb-access.h`, futex helpers (`lll_futex_wake`), compiler support for `__seg_fs`.
- **Integration role:** foundational contract between runtime loader, libc, libpthread internals, and tooling (`libthread_db`).
- **Risks:** extremely ABI-sensitive; field offset or alignment mistakes can break sanitizer/tooling/libgcc split stack and thread runtime correctness.
- **Study notes:** this is the key file for x86_64 TLS invariants; map each macro to its primary call sites (startup, pthread create, cancellation, loader).

### `sources/base-system/glibc/sysdeps/x86_64/nptl/tst-x86-64-tls-1.c`
- **Purpose:** regression test for `THREAD_SETMEM`/`THREAD_SETMEM_NC` handling of large immediates on x86_64.
- **Important symbols/config:**  
  - writes/reads `header.ssp_base` with `(1ULL<<57)-1` and `-1ULL`.  
  - on non-ILP32, also tests `specific[1]` via non-constant index macros with pointer values up to 57-bit pattern and all-ones.
- **Dependencies:** `tls.h` macros and real thread descriptor layout; `support/check.h`; `support/test-driver.c`.
- **Integration role:** guards codegen correctness for FS-relative stores/loads with IMM64-like values.
- **Risks:** architecture/compiler codegen regressions may only appear under specific optimization/toolchain combos.
- **Study notes:** useful to run when changing `tcb-access.h` or TLS macro expansions; it validates correctness rather than performance.

