# Research: sources/base-system/glibc/nptl/tst-thread_local1.cc

Source group: `group-002481-09fdaaebffd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/nptl/tst-thread_local1.cc`
- **Purpose:** Validates basic C++ `thread_local` construction/destruction semantics in glibc test runtime across both `pthread_create` and `std::thread`.
- **Important symbols/config:** `counter`, `counting<Counter>`, per-storage-scope TLS vars (`counting_static`, anonymous-namespace TLS, `counting_extern`, function-local TLS), `__attribute_optimization_barrier__`, `check_counters`.
- **Dependencies:** POSIX threads, C++ stdlib threading, glibc `test-skeleton.c`.
- **Integration role:** Regression test for TLS lifetime behavior and ABI linkage combinations (static, anonymous namespace, extern definition, function-local TLS).
- **Risks/study notes:** Relies on deterministic constructor/destructor count expectations; barrier attributes/inline asm are essential to prevent optimizer elision of TLS use.

## FILE: `sources/base-system/glibc/nptl/tst-tls-debug-mod.c`
- **Purpose:** DSO-side fixture for dynamic linker TLS logging tests.
- **Important symbols/config:** `__thread char tls_var[32768]` with `tls_model("global-dynamic")`, `in_dso()`.
- **Dependencies:** ELF TLS model handling by rtld.
- **Integration role:** Forces sizable GD-model TLS access from a module to exercise loader TLS bookkeeping/logging.
- **Risks/study notes:** Large TLS block and explicit GD model intentionally stress non-local-exec TLS paths.

## FILE: `sources/base-system/glibc/nptl/tst-tls3-malloc.c`
- **Purpose:** Re-runs TLS stress test with malloc interposition active.
- **Important symbols/config:** `#define STACK_SIZE_MB 5`, `static long stack_size_in_mb = 10`, `INTERPOSE_THREADS 1`, includes `tst-tls3.c` and `../malloc/tst-interpose-aux.c`.
- **Dependencies:** Base logic from `tst-tls3.c`, malloc interpose harness.
- **Integration role:** Checks TLS/thread stack behavior when allocator hooks/interposition are present and some stacks get freed.
- **Risks/study notes:** Inclusion-based composition means macro/order coupling is critical.

## FILE: `sources/base-system/glibc/nptl/tst-tls3.c`
- **Purpose:** Stress test for TLS + signal handling + thread lifecycle across repeated thread batches.
- **Important symbols/config:** `N=10`, `TOTAL_SIGS=1000`, barrier `b`, semaphore `s`, `nsigs`, dynamic loading of `tst-tls3mod.so` (`tf`, `handler`), configurable `stack_size_in_mb`.
- **Dependencies:** `pthread`, `sigaction`, `dlopen/dlsym`, glibc internal `pthreaddef.h` (`TCB_ALIGNMENT`), `TEMP_FAILURE_RETRY`.
- **Integration role:** Main driver coordinating worker threads and signal traffic to validate TLS correctness under contention and repeated creation/join cycles.
- **Risks/study notes:** Uses process-wide signal delivery and strict synchronization assumptions; sensitive to scheduling and signal mask sequencing.

## FILE: `sources/base-system/glibc/nptl/tst-tls3mod.c`
- **Purpose:** Companion DSO implementing thread function and signal handler for `tst-tls3.c`.
- **Important symbols/config:** TLS function pointer `static __thread void (*fp)(void)`, `handler(int)`, `tf(void*)`, external refs `b`, `s`, `nsigs`, `TOTAL_SIGS`.
- **Dependencies:** Shared state from main test object, `support/xunistd.h` for robust writes, `TCB_ALIGNMENT`.
- **Integration role:** Verifies per-thread TLS callback isolation by invoking thread-specific callback from signal handler.
- **Risks/study notes:** Signal handler invokes TLS state and semaphore operations; correctness depends on expected async-signal-safe behavior in this constrained harness.

## FILE: `sources/base-system/glibc/nptl/tst-tls5.c`
- **Purpose:** Validates TLS variable alignment, non-overlap, and relative layout vs `pthread_self()`/TCB.
- **Important symbols/config:** `tls_registry[64]`, `qsort` by address, checks for alignment/overlap, architecture model branches `TLS_TCB_AT_TP` vs `TLS_DTV_AT_TP`.
- **Dependencies:** `tst-tls5.h` registration protocol, glibc internal `struct pthread` (`pthreadP.h`), loader/TLS ABI macros.
- **Integration role:** Core verifier consumed by preload-based scenarios (`tst-tls6.sh`).
- **Risks/study notes:** Fixed registry capacity, heavy ABI dependence; behavior differs by TLS model macro selection.

## FILE: `sources/base-system/glibc/nptl/tst-tls5.h`
- **Purpose:** Shared TLS registration infrastructure for `tst-tls5*` modules.
- **Important symbols/config:** `struct tls_obj`, global `tls_registry[]`, `TLS_REGISTER(x)` constructor macro records name/address/size/alignment.
- **Dependencies:** Constructor execution order across DSOs.
- **Integration role:** Lets each module self-register TLS objects for central layout validation.
- **Risks/study notes:** Constructor order is load-order dependent; linear probe assumes bounded registry and proper sentinel termination.

## FILE: `sources/base-system/glibc/nptl/tst-tls5mod.c`
- **Purpose:** Ensures `tls_registry` symbol is referenced/export-visible in module context.
- **Important symbols/config:** `void *tst_tls5mod attribute_hidden = tls_registry;` (under `TLS_REGISTER`).
- **Dependencies:** `tst-tls5.h`.
- **Integration role:** Link-time/runtime anchoring helper so registry symbol is retained.
- **Risks/study notes:** `attribute_hidden` affects visibility expectations; intended for test-internal linking behavior.

## FILE: `sources/base-system/glibc/nptl/tst-tls5moda.c`
- **Purpose:** Provides aligned TLS sample object.
- **Important symbols/config:** `static __thread char a[32] __attribute__((aligned(64)));`, `TLS_REGISTER(a)`.
- **Dependencies:** Registration macro.
- **Integration role:** Tests high-alignment TLS handling.
- **Risks/study notes:** Alignment-sensitive case used in preload permutations.

## FILE: `sources/base-system/glibc/nptl/tst-tls5modb.c`
- **Purpose:** Provides simple TLS int sample.
- **Important symbols/config:** `static __thread int b;`, `TLS_REGISTER(b)`.
- **Dependencies:** Registration macro.
- **Integration role:** Baseline TLS object for ordering/overlap checks.
- **Risks/study notes:** Low-complexity control case in mixed preload sets.

## FILE: `sources/base-system/glibc/nptl/tst-tls5modc.c`
- **Purpose:** Another simple TLS int sample.
- **Important symbols/config:** `static __thread int c;`, `TLS_REGISTER(c)`.
- **Dependencies/integration:** Same pattern as modb; adds another independently placed TLS symbol.
- **Risks/study notes:** Helps detect overlap/order regressions across multiple DSOs.

## FILE: `sources/base-system/glibc/nptl/tst-tls5modd.c`
- **Purpose:** Another simple TLS int sample.
- **Important symbols/config:** `static __thread int d;`, `TLS_REGISTER(d)`.
- **Dependencies/integration:** Same as modb/modc; expands preload permutation coverage.
- **Risks/study notes:** Combined with others to stress loader placement decisions.

## FILE: `sources/base-system/glibc/nptl/tst-tls5mode.c`
- **Purpose:** Mixed initialized/aligned TLS samples in one DSO.
- **Important symbols/config:** `e1` initialized int, `e2[32]` aligned 64, both registered.
- **Dependencies:** Registration macro, TLS init image handling.
- **Integration role:** Tests coexistence of `.tdata` and aligned `.tbss`-style TLS entries.
- **Risks/study notes:** Useful for padding/alignment boundary regressions.

## FILE: `sources/base-system/glibc/nptl/tst-tls5modf.c`
- **Purpose:** Mixed TLS + non-TLS object module variant.
- **Important symbols/config:** hidden non-TLS `tst_tls5modf[60]`, TLS `f1` initialized int, aligned TLS `f2[32]`, both registered.
- **Dependencies:** TLS/non-TLS section layout interactions.
- **Integration role:** Adds module-shape diversity for preload TLS layout test matrix.
- **Risks/study notes:** Non-TLS data presence can expose linker/loader placement corner cases.

## FILE: `sources/base-system/glibc/nptl/tst-tls6.sh`
- **Purpose:** Test driver script running `tst-tls5` under many `LD_PRELOAD` orders.
- **Important symbols/config:** Inputs `common_objpfx`, wrapper env vars, logfile path, brace-expanded preload sets over modules `{a,e,f,b,c,d}`.
- **Dependencies:** Built test DSOs/binary, runtime loader honoring `LD_PRELOAD`.
- **Integration role:** Order-permutation harness to catch TLS layout dependence on DSO load order.
- **Risks/study notes:** Shell expansion/sed normalization are brittle points; failures accumulated via `fail` flag rather than immediate exit.

## FILE: `sources/base-system/glibc/nptl/tst-tpp.h`
- **Purpose:** Helper utilities/macros for priority-protection (TPP) tests on Linux.
- **Important symbols/config:** `CHECK_TPP_PRIORITY(normal, boosted)` macro compares pthread vs kernel thread priorities; `init_tpp_test()` sets `SCHED_FIFO` priority baseline.
- **Dependencies:** Linux syscalls (`gettid`, `sched_getparam`), realtime scheduler permissions.
- **Integration role:** Shared test prelude/assertion logic for mutex priority boosting tests.
- **Risks/study notes:** Requires privilege/capability for `SCHED_FIFO`; may skip/exit benignly on unsuitable systems.

## FILE: `sources/base-system/glibc/nptl/tst-tsd3.c`
- **Purpose:** Verifies TSD destructor chaining across multiple keys eventually clears all state.
- **Important symbols/config:** keys `key1/key2`, counter `left`, destructors `destr1/destr2` that re-set the opposite key until exhaustion.
- **Dependencies:** pthread key/destructor semantics at thread exit.
- **Integration role:** Regression for destructor iteration behavior with cross-key rearming.
- **Risks/study notes:** Uses global `left`; test assumes single worker thread drives destructor sequence.

## FILE: `sources/base-system/glibc/nptl/tst-tsd4.c`
- **Purpose:** Tests NPTL-specific behavior for repeated self-rearming TSD destructor.
- **Important symbols/config:** one key, `rounds` incremented in destructor; expects at least `PTHREAD_DESTRUCTOR_ITERATIONS`, then key data cleared.
- **Dependencies:** pthread destructor iteration limit policy.
- **Integration role:** Captures non-portable but intentional NPTL behavior.
- **Risks/study notes:** Comment explicitly flags non-standard expectation; portability outside NPTL is limited.

## FILE: `sources/base-system/glibc/nptl/unwind.c`
- **Purpose:** Core NPTL forced-unwind path used by pthread cancellation cleanup/unwind interop.
- **Important symbols/config:** `unwind_stop`, `__pthread_unwind`, `___pthread_unwind_next`, `FRAME_LEFT`, `_JMPBUF_CFA_UNWINDS_ADJ`, cleanup-chain execution via `THREAD_GETMEM/SETMEM`, `_Unwind_ForcedUnwind`.
- **Dependencies:** libgcc unwind ABI, glibc pthread internals (`pthreadP.h`), jump-buffer unwind helpers, symbol versioning/compat (`shlib-compat.h`).
- **Integration role:** Bridges low-level unwind frames with legacy pthread cleanup handlers, then longjmps into cancellation landing point.
- **Risks/study notes:** Highly architecture/ABI sensitive (stack direction, CFA semantics, jmp_buf layout); wrong ordering/pointer comparisons can cause missed cleanup or fatal aborts.

## FILE: `sources/base-system/glibc/nptl/unwindbuf.sym`
- **Purpose:** Exposes structural constants for unwind buffer ABI.
- **Important symbols/config:** `UNWINDBUFSIZE = sizeof(__pthread_unwind_buf_t)`, `UWJMPBUF = offsetof(...,__cancel_jmp_buf)`.
- **Dependencies:** `pthread.h`, `stddef.h`, symbol-generation pipeline.
- **Integration role:** Keeps assembly/other components synchronized with C struct layout.
- **Risks/study notes:** Any struct layout drift requires regenerating/validating these offsets.

## FILE: `sources/base-system/glibc/nptl/vars.c`
- **Purpose:** Defines global defaults for pthread attributes and associated lock.
- **Important symbols/config:** `__default_pthread_attr` (`union pthread_attr_transparent`), `__default_pthread_attr_lock = LLL_LOCK_INITIALIZER`, both hidden data defs.
- **Dependencies:** pthread internals (`pthreadP.h`), low-level lock/TLS infrastructure.
- **Integration role:** Central shared state for thread creation when caller does not supply explicit attributes.
- **Risks/study notes:** Global mutable defaults require strict locking discipline; visibility is intentionally hidden for libc-internal use.

