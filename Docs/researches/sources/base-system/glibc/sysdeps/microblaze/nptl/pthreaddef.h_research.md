# Research: sources/base-system/glibc/sysdeps/microblaze/nptl/pthreaddef.h

Source group: `group-002818-a3b4f0b5a9ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/microblaze/nptl/pthreaddef.h`

- **Purpose**
  - MicroBlaze-specific NPTL thread layout constants: default stack sizing, alignment, guard minimum, and current frame access.
  - Acts as an architecture override point used by generic pthread/NPTL allocation and setup code.

- **Important symbols / configuration**
  - `ARCH_STACK_DEFAULT_SIZE` = `2 * 1024 * 1024` (2 MiB default per-thread stack).
  - `ARCH_MIN_GUARD_SIZE` = `0` (no mandatory minimum guard from arch layer).
  - `STACK_ALIGN` = `16` (required initial stack pointer alignment).
  - `MINIMAL_REST_STACK` = `2048` (minimum remaining stack after descriptor/guard placement).
  - `CURRENT_STACK_FRAME` = `__builtin_frame_address(0)` (current frame location helper).

- **Dependencies**
  - Includes `<stdlib.h>` and `<string.h>` (not directly used in this snippet; likely conventional/shared-header pattern).
  - Consumed by glibc NPTL internals for stack/descriptor computations.

- **Integration role**
  - Provides architecture-tuned constants that influence `pthread_create` stack provisioning and ABI-conformant startup state on MicroBlaze.

- **Risks / caveats**
  - `ARCH_MIN_GUARD_SIZE=0` may reduce overflow detection if higher layers do not enforce guard pages.
  - Wrong `STACK_ALIGN` would cause ABI breakage, potential crashes, or subtle register/save corruption.
  - `MINIMAL_REST_STACK` is tight; deep call chains or large TLS/local usage can still overflow.

- **Study notes**
  - Cross-check where these macros are consumed in generic NPTL stack allocation paths.
  - Verify MicroBlaze ABI docs for 16-byte stack alignment rationale.
  - Compare with other arch `pthreaddef.h` values to understand portability constraints.

---

## FILE: `sources/base-system/glibc/sysdeps/microblaze/nptl/tls.h`

- **Purpose**
  - Defines MicroBlaze TLS/TCB model and thread-pointer mechanics for glibc NPTL.
  - Establishes how current thread, DTV, and TLS initialization are represented/accessed.

- **Important symbols / configuration**
  - TLS model flags:
    - `TLS_DTV_AT_TP 1`, `TLS_TCB_AT_TP 0` (TP points at thread block containing DTV-capable head).
  - `tcbhead_t`:
    - `dtv_t *dtv`
    - `void *private`
  - Thread pointer access:
    - `READ_THREAD_POINTER()` reads register `r21`.
    - `TLS_INIT_TP(tcbp)` sets `r21` via inline asm `or r21,r0,%0`.
  - Size/layout macros:
    - `TLS_INIT_TCB_SIZE`, `TLS_TCB_SIZE` = `sizeof(tcbhead_t)`
    - `TLS_PRE_TCB_SIZE` = `sizeof(struct pthread)` (pthread struct placed before TP point).
  - DTV operations:
    - `INSTALL_DTV`, `INSTALL_NEW_DTV`, `GET_DTV`, `THREAD_DTV()`.
  - Current thread identity:
    - `THREAD_SELF` = `((struct pthread *)READ_THREAD_POINTER()) - 1`
    - `DB_THREAD_SELF` for `libthread_db` introspection.
  - Global-scope synchronization flags:
    - `THREAD_GSCOPE_FLAG_UNUSED/USED/WAIT`
    - `THREAD_GSCOPE_RESET_FLAG()` uses `atomic_exchange_release` + `lll_futex_wake`
    - `THREAD_GSCOPE_SET_FLAG()` uses store + `atomic_write_barrier`.

- **Dependencies**
  - Internal glibc headers: `<dl-sysdep.h>`, `<dl-dtv.h>`, `<sysdep.h>`, `<nptl/descr.h>`, `<tcb-access.h>`.
  - Relies on `struct pthread`, atomics, futex low-level lock helpers (`lll_futex_wake`), and loader DTV conventions.

- **Integration role**
  - Central architecture contract between:
    - dynamic loader TLS setup,
    - NPTL runtime thread management,
    - debugger support (`libthread_db`),
    - low-level atomic/futex synchronization paths.
  - Encodes exact TP-relative memory layout used across glibc internals.

- **Risks / caveats**
  - Hard binding to register `r21`; toolchain/ABI mismatch would break all TLS access.
  - Pointer arithmetic in `THREAD_SELF` assumes stable layout (`pthread` immediately before TP); any layout drift is catastrophic.
  - DTV convention (`dtvp + 1` points past length slot) must match loader allocation semantics.
  - Memory-ordering correctness in gscope flag macros is concurrency-critical; weak ordering bugs can deadlock or miss wakeups.

- **Study notes**
  - Trace TLS bootstrap path from dynamic loader into `TLS_INIT_TP`.
  - Confirm `struct pthread` layout and header fields used by gscope logic.
  - Compare with another architecture’s `tls.h` to isolate MicroBlaze-specific assumptions (especially TP register choice and `THREAD_SELF` math).

