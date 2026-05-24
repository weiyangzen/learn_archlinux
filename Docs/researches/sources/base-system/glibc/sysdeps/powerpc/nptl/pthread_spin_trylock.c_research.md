# Research: sources/base-system/glibc/sysdeps/powerpc/nptl/pthread_spin_trylock.c

Source group: `group-002852-c631f9cc8ff5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/nptl/Makefile`
- **Purpose**: Adds PowerPC NPTL-specific build glue for generating constant-offset headers.
- **Important symbols/config**:
  - `ifeq ($(subdir),csu)` gate limits effect to `csu` build phase.
  - `gen-as-const-headers += tcb-offsets.sym` registers the symbol-offset source.
- **Dependencies**: Relies on glibc build system variable `gen-as-const-headers` and `tcb-offsets.sym`.
- **Integration role**: Ensures thread-control-block offsets are materialized for assembler/C boundary use during startup/runtime support compilation.
- **Risks**:
  - If not triggered in the intended subdir, generated offsets can go stale/missing for asm consumers.
- **Study notes**:
  - Track where `tcb-offsets.sym` output is consumed (likely `tcb-offsets.h` in asm paths).

### `sources/base-system/glibc/sysdeps/powerpc/nptl/pthread-offsets.h`
- **Purpose**: Defines fixed struct-field offsets for pthread internals by word size.
- **Important symbols/config**:
  - `__PTHREAD_MUTEX_KIND_OFFSET`: `16` (64-bit), `12` (32-bit).
  - `__PTHREAD_RWLOCK_FLAGS_OFFSET`: `48` (64-bit), `27` (32-bit).
  - Conditional on `__WORDSIZE`.
- **Dependencies**: `<bits/wordsize.h>`, and implicit layout of pthread mutex/rwlock types.
- **Integration role**: Used by low-level/arch code that needs direct field access without C-offsetof at runtime.
- **Risks**:
  - Hardcoded offsets must match ABI layout exactly; mismatch causes silent corruption.
- **Study notes**:
  - Verify origin of these constants against struct definitions in generic/nptl headers.

### `sources/base-system/glibc/sysdeps/powerpc/nptl/pthread_spin_lock.c`
- **Purpose**: PowerPC implementation of blocking `pthread_spin_lock`.
- **Important symbols/config**:
  - `__pthread_spin_lock`.
  - LL/SC loop via `lwarx` / `stwcx.`.
  - Acquire fence via `isync` (`__ARCH_ACQ_INSTR`).
  - Power6 hints: `MUTEX_HINT_ACQ`, `MUTEX_HINT_REL`.
  - Symbol versioning: `versioned_symbol(... GLIBC_2_34)` plus compat export for `GLIBC_2_2`.
- **Dependencies**: `pthreadP.h`, `shlib-compat.h`, PowerPC inline asm semantics.
- **Integration role**: Core lock primitive in NPTL for PowerPC; participates in libc/libpthread symbol migration compatibility.
- **Risks**:
  - Busy-wait path can burn CPU under contention.
  - Correctness depends on subtle memory-ordering and reservation behavior.
  - Architecture-specific hints may age with newer cores.
- **Study notes**:
  - Compare with unlock/trylock ordering guarantees to validate full acquire-release contract.

### `sources/base-system/glibc/sysdeps/powerpc/nptl/pthread_spin_trylock.c`
- **Purpose**: Non-blocking PowerPC `pthread_spin_trylock`.
- **Important symbols/config**:
  - `__pthread_spin_trylock`.
  - Returns `EBUSY` if already locked; `0` on success.
  - Uses `lwarx`/`stwcx.` retry only for failed store-conditional race.
  - Acquire fence `isync` on success path.
  - Versioned/compat symbols (`GLIBC_2_34`, `GLIBC_2_2`).
- **Dependencies**: `<errno.h>`, `pthreadP.h`, `shlib-compat.h`, PowerPC asm.
- **Integration role**: Fast-path lock probe primitive used by higher-level pthread callers.
- **Risks**:
  - Memory-order assumptions must stay aligned with lock/unlock implementation.
  - Inline asm constraints are delicate; compiler/ABI drift can break behavior.
- **Study notes**:
  - Check consistency with POSIX trylock semantics (no blocking, deterministic `EBUSY`).

### `sources/base-system/glibc/sysdeps/powerpc/nptl/pthread_spin_unlock.c`
- **Purpose**: PowerPC `pthread_spin_unlock`.
- **Important symbols/config**:
  - `__pthread_spin_unlock`.
  - `atomic_store_release(lock, 0)` for release semantics.
  - Versioned/compat symbols as above.
- **Dependencies**: `pthreadP.h`, `lowlevellock.h`, `shlib-compat.h`.
- **Integration role**: Completes spinlock acquire/release protocol with lock/trylock implementations.
- **Risks**:
  - Any weakening of release store semantics breaks synchronization guarantees.
- **Study notes**:
  - Minimal implementation indicates dependency on shared atomic abstraction correctness.

### `sources/base-system/glibc/sysdeps/powerpc/nptl/pthreaddef.h`
- **Purpose**: PowerPC thread architecture defaults/constants.
- **Important symbols/config**:
  - `ARCH_STACK_DEFAULT_SIZE` = 4 MiB.
  - `ARCH_MIN_GUARD_SIZE` = 0.
  - `STACK_ALIGN` = 16.
  - `MINIMAL_REST_STACK` = 4096.
  - `CURRENT_STACK_FRAME` via `__builtin_frame_address(0)`.
- **Dependencies**: Compiler builtin support; ABI alignment requirements.
- **Integration role**: Feeds pthread stack allocation and ABI-conformant frame/alignment behavior.
- **Risks**:
  - Guard size `0` shifts overflow protection burden elsewhere.
  - Defaults may be suboptimal for some workloads but are ABI/system-policy constrained.
- **Study notes**:
  - Cross-check where these values are consumed in NPTL stack setup paths.

### `sources/base-system/glibc/sysdeps/powerpc/nptl/tcb-offsets.sym`
- **Purpose**: Generates numeric offsets for thread/TCB fields relative to thread register.
- **Important symbols/config**:
  - Rebinds `__thread_register` to `0` to compute static offsets.
  - `thread_offsetof(mem)` based on `THREAD_SELF`.
  - Emits constants: `MULTIPLE_THREADS_OFFSET` (conditional), `TID`, `POINTER_GUARD`, `TAR_SAVE`, `DSO_SLOT1/2`, `TCB_AT_PLATFORM`, `PADDING` (32-bit), `TCB_HWCAP`, `TCB_HWCAP_EXTN`.
- **Dependencies**: `sysdep.h`, `tls.h`, `kernel-features.h`, `struct pthread`, `tcbhead_t`.
- **Integration role**: Bridge for assembler/runtime code needing stable offsets without C type access.
- **Risks**:
  - Sensitive to `tcbhead_t`/`struct pthread` layout changes; requires synchronized regeneration.
- **Study notes**:
  - Distinct 32/64-bit `at_platform`/`padding` handling mirrors ABI layout split in `tls.h`.

### `sources/base-system/glibc/sysdeps/powerpc/nptl/tls.h`
- **Purpose**: Central PowerPC NPTL TLS/TCB contract: thread-pointer register use, TCB layout, access macros, and initialization.
- **Important symbols/config**:
  - Thread pointer register mapping:
    - 32-bit: `PT_THREAD_POINTER PT_R2`
    - 64-bit: `PT_THREAD_POINTER PT_R13`
  - TLS model flags: `TLS_DTV_AT_TP=1`, `TLS_TCB_AT_TP=0`, `TLS_MULTIPLE_THREADS_IN_TCB=1`.
  - `tcbhead_t` layout includes `hwcap_extn`, `hwcap`, `at_platform` (ABI-dependent placement), `pointer_guard`, `stack_guard`, `dtv`, and reserved ABI slots.
  - Size/placement macros: `TLS_PRE_TCB_SIZE`, fixed `TLS_TCB_OFFSET 0x7000`.
  - Key access/init macros: `TLS_INIT_TP`, `TLS_DEFINE_INIT_TP`, `THREAD_SELF`, `THREAD_DTV`, guard/hwcap setters/getters.
  - `DB_THREAD_SELF` encodes debugger/libthread_db thread-self computation.
  - Gscope flags/macros for loader synchronization (`THREAD_GSCOPE_*`).
- **Dependencies**:
  - Headers: `dl-sysdep.h`, `dl-dtv.h`, `thread_pointer.h`, `sysdep.h`, `nptl/descr.h`, `tcb-access.h`, `hwcapinfo.h`, asm `ptrace`.
  - Atomics/futex (`atomic_exchange_release`, `lll_futex_wake`, barriers).
- **Integration role**:
  - Defines ABI-critical TLS geometry and per-thread metadata access across libc, rtld, pthreads, debugger tooling, and GCC builtins (`__builtin_cpu_*`, stack protector).
- **Risks**:
  - ABI-sensitive: field order and offsets are externally consumed by GCC and debugging tooling.
  - Fixed `TLS_TCB_OFFSET` and pointer arithmetic are brittle if ABI assumptions change.
  - Concurrency correctness in gscope macros depends on memory barriers/futex protocol.
- **Study notes**:
  - This file is the anchor for PowerPC thread ABI; changes require coordinated updates to offset generation (`tcb-offsets.sym`), asm users, and toolchain expectations.

