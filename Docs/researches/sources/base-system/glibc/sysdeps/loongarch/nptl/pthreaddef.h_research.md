# Research: sources/base-system/glibc/sysdeps/loongarch/nptl/pthreaddef.h

Source group: `group-002769-c0683e3e59a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/loongarch/nptl/pthreaddef.h`

- **Purpose:** LoongArch-specific NPTL thread stack/constants header; defines baseline stack/guard/alignment behavior used by pthread setup paths.
- **Important symbols/configuration:**
  - `ARCH_STACK_DEFAULT_SIZE` = `2 * 1024 * 1024` (default pthread stack size, 2 MiB).
  - `ARCH_MIN_GUARD_SIZE` = `0` (no architecture-enforced minimum guard region).
  - `STACK_ALIGN` = `16` (ABI-sensitive stack pointer alignment target).
  - `MINIMAL_REST_STACK` = `2048` (minimum usable stack remainder after descriptor/guard handling).
  - `CURRENT_STACK_FRAME` = `__builtin_frame_address(0)` (current frame locator macro).
- **Dependencies:** No local struct dependencies; relies on compiler builtin support for frame address and on generic NPTL code that consumes these macros.
- **Integration role:** Feeds stack allocation/validation logic in common pthread code paths (e.g., default attrs and minimum-stack checks) for the LoongArch port.
- **Risks/edge concerns:**
  - `ARCH_MIN_GUARD_SIZE == 0` can reduce overflow-detection protection unless higher layers/user attrs enforce guards.
  - `MINIMAL_REST_STACK` is very small; deep call chains or signal-heavy paths can still exhaust stack if caller chooses near-minimum sizes.
  - `CURRENT_STACK_FRAME` depends on compiler/runtime conventions; frame-pointer-elision behavior can affect diagnostics/introspection quality.
- **Study notes:** Cross-compare with other arch `pthreaddef.h` values to understand porting tradeoffs (safety vs memory footprint).

## `sources/base-system/glibc/sysdeps/loongarch/nptl/tls.h`

- **Purpose:** Defines LoongArch TLS/TCB model for glibc NPTL, including thread-pointer interpretation, DTV access, thread self lookup, clone TP init, and debugger metadata.
- **Important symbols/configuration:**
  - TLS model flags: `TLS_DTV_AT_TP=1`, `TLS_TCB_AT_TP=0`.
  - `tcbhead_t { dtv_t *dtv; void *private; }`.
  - `TLS_INIT_TCB_SIZE=0`, `TLS_TCB_SIZE=0` (because effective TCB placement is “before TP” in this model).
  - `TLS_TCB_ALIGN=__alignof__(struct pthread)`.
  - `TLS_PRE_TCB_SIZE` computes pre-TP area containing `struct pthread` plus aligned `tcbhead_t`.
  - `TLS_TCB_OFFSET=0`; TP-relative formulas drive `THREAD_DTV()` and `THREAD_SELF`.
  - DTV install/access macros: `INSTALL_DTV`, `INSTALL_NEW_DTV`, `GET_DTV`.
  - TP init: `TLS_INIT_TP(tcbp)` writes `__thread_self`.
  - Clone handoff: `TLS_DEFINE_INIT_TP(tp, pd)`.
  - Debug contract: `DB_THREAD_SELF` declares TP register as LoongArch register 2 with offset formula.
  - Loader-state sentinel: `NO_TLS_OFFSET = -1`.
  - gscope synchronization flags/macros: `THREAD_GSCOPE_*`, `THREAD_GSCOPE_RESET_FLAG`, `THREAD_GSCOPE_SET_FLAG`.
- **Dependencies:** `dl-sysdep.h`, `dl-dtv.h`, `sysdep.h`, `nptl/descr.h`, `thread_pointer.h`, `tcb-access.h`, atomic/futex helpers (`atomic_exchange_release`, `atomic_write_barrier`, `lll_futex_wake`).
- **Integration role:** Core ABI glue between dynamic loader TLS machinery, pthread runtime, kernel `clone` thread-register setup, and `libthread_db` debugger unwinding/introspection.
- **Risks/edge concerns:**
  - TP-relative pointer arithmetic with `[-1]` header access is layout-critical; any offset/alignment mismatch is catastrophic.
  - Early init ordering is strict: `__thread_self` must be valid before TLS-dependent code executes.
  - `DB_THREAD_SELF` hard-codes register semantics; debugger/tooling breakage risk if ABI assumptions drift.
  - gscope flag transitions depend on correct memory ordering and futex wake behavior; races can cause missed wakeups or stalls.
- **Study notes:** Draw the exact memory layout around TP (`struct pthread` + aligned `tcbhead_t` before TP) and trace where `THREAD_SELF`/`THREAD_DTV` are consumed in loader and NPTL startup paths.

