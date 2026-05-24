# Research: sources/base-system/glibc/malloc/tst-aligned-alloc-random-thread-cross.c

Source group: `group-002410-820af3e0ae3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/malloc/mtrace-impl.c`
- **Purpose:** Internal implementation of `mtrace`/`muntrace` malloc tracing, writing allocation/free events to a trace file from `MALLOC_TRACE`.
- **Key symbols/config + deps:** `mallstream`, `do_mtrace`, `do_muntrace`, `free_mtrace`, `malloc_mtrace_after`, `realloc_mtrace_after`, `memalign_mtrace_after`; uses `dladdr` (`Dl_info`) for callsite annotation, `secure_getenv`, `__malloc_debug_enable/disable`, `__cxa_atexit`, `__libc_freeres`.
- **Integration/risk/study notes:** Hook activation is guarded and reversible; output format drives `mtrace.pl`; locking is per-stream (`flockfile`), and teardown order avoids hook/file races (important to preserve).

### `sources/base-system/glibc/malloc/mtrace.c`
- **Purpose:** Public API shim exposing `mtrace()` and `muntrace()` and legacy compatibility symbols.
- **Key symbols/config + deps:** Includes `mtrace-impl.c` when not building inside libc; compatibility exports `mallwatch` and `tr_break` for `GLIBC_2_0`..`2.34`.
- **Integration/risk/study notes:** In-libc builds keep compatibility ABI but disable old behavior; external builds call `do_mtrace`/`do_muntrace`.

### `sources/base-system/glibc/malloc/mtrace.pl`
- **Purpose:** Post-processes mtrace logs to report leaks/double-alloc/free-never-alloc patterns with optional symbolization.
- **Key symbols/config + deps:** CLI parsing (`--help/--version`), allocation map `%allocated`, callsite cache `%cache`, `location()`/`addr2line()`; optionally uses `LD_TRACE_LOADED_OBJECTS=2` and `addr2line`.
- **Integration/risk/study notes:** Consumes exact record grammar emitted by `mtrace-impl.c`; relies on external tools and address stability/relocation heuristics, so symbol resolution quality varies.

### `sources/base-system/glibc/malloc/obstack.c`
- **Purpose:** Runtime implementation for obstack chunk allocation/growth/free operations behind macro API.
- **Key symbols/config + deps:** `_obstack_begin`, `_obstack_begin_1`, `_obstack_newchunk`, `__obstack_free`, `_obstack_memory_used`, `obstack_alloc_failed_handler`; macros `CALL_CHUNKFUN/CALL_FREEFUN`; compatibility symbol `_obstack`.
- **Integration/risk/study notes:** Heavy ABI-compat layering and dual allocator-callback signatures; correctness depends on alignment/chunk invariants and `maybe_empty_object` semantics.

### `sources/base-system/glibc/malloc/obstack.h`
- **Purpose:** Macro-heavy public obstack interface for fast object-stack style allocation.
- **Key symbols/config + deps:** `struct obstack`, `struct _obstack_chunk`, alignment macros `__PTR_ALIGN`; GNU C statement-expression fast path vs non-GNU fallback macros.
- **Integration/risk/study notes:** API warns about side effects in macro arguments; behavior/state transitions (`finish`, `free`, failed state) are macro-defined and easy to misuse if invariants are ignored.

### `sources/base-system/glibc/malloc/reallocarray.c`
- **Purpose:** Safe `reallocarray` implementation with multiplication overflow detection.
- **Key symbols/config + deps:** `__libc_reallocarray`, `__builtin_mul_overflow`, `__set_errno (ENOMEM)`, `weak_alias` to `reallocarray`.
- **Integration/risk/study notes:** Minimal wrapper around `realloc`; main contract is overflow-to-`ENOMEM` instead of wraparound.

### `sources/base-system/glibc/malloc/scratch_buffer_grow.c`
- **Purpose:** Grow scratch buffer by doubling, discarding existing contents.
- **Key symbols/config + deps:** `__libc_scratch_buffer_grow`, `scratch_buffer_free/init`, overflow check via `new_length >= old_length`.
- **Integration/risk/study notes:** On failure buffer is reinitialized to a valid freeable state; caller must not expect data preservation.

### `sources/base-system/glibc/malloc/scratch_buffer_grow_preserve.c`
- **Purpose:** Grow scratch buffer while preserving existing data.
- **Key symbols/config + deps:** `__libc_scratch_buffer_grow_preserve`, stack-space detection (`buffer->__space.__c`), `malloc` vs `realloc`, `memcpy`.
- **Integration/risk/study notes:** Heap-path failure frees old heap buffer then reinitializes; preserves API safety but discards data on failure.

### `sources/base-system/glibc/malloc/scratch_buffer_set_array_size.c`
- **Purpose:** Ensure scratch buffer can hold `nelem * size`, with overflow-safe sizing.
- **Key symbols/config + deps:** `__libc_scratch_buffer_set_array_size`, half-width fast overflow precheck, `scratch_buffer_free/init`.
- **Integration/risk/study notes:** Existing buffer is discarded before reallocation when growth needed; error path guarantees valid reset state.

### `sources/base-system/glibc/malloc/set-freeres.c`
- **Purpose:** Global libc “free internal resources” routine (`__libc_freeres`) for cleanup/reporting tooling.
- **Key symbols/config + deps:** Huge weak-hook list, `call_function_static_weak`, `call_free_static_weak`, atomic one-time guard, optional shared-library hooks (`GLRO (dl_libc_freeres)`).
- **Integration/risk/study notes:** Ordering matters (comments note resolver/thread teardown dependency); double-run protection avoids fatal double free.

### `sources/base-system/glibc/malloc/thread-freeres.c`
- **Purpose:** Per-thread resource cleanup on thread exit.
- **Key symbols/config + deps:** `__libc_thread_freeres`, weak calls to resolver/TLS/dlerror cleanup, final `__malloc_arena_thread_freeres`.
- **Integration/risk/study notes:** Explicitly required for correctness (not optional optimization); last-call ordering prevents `free` after arena shutdown.

### `sources/base-system/glibc/malloc/tst-aligned-alloc-random-thread-cross.c`
- **Purpose:** Variant enabling cross-thread deallocation scenario.
- **Key symbols/config + deps:** `#define CROSS_THREAD_DEALLOC` then includes shared thread test source.
- **Integration/risk/study notes:** Thin config wrapper; behavior controlled entirely by included file branches.

### `sources/base-system/glibc/malloc/tst-aligned-alloc-random-thread.c`
- **Purpose:** Stress test for multithreaded allocation/deallocation patterns (including optional cross-thread free).
- **Key symbols/config + deps:** `ITERATIONS`, `NUM_THREADS`, `NUM_ALLOCATIONS`, barrier staging, per-thread RNG seed, allocation matrix.
- **Integration/risk/study notes:** Exercises allocator contention and ownership-transfer paths; randomized sizes are bounded (`<2^16` scale).

### `sources/base-system/glibc/malloc/tst-aligned-alloc-random.c`
- **Purpose:** Randomized smoke test that `malloc` succeeds under random-size churn.
- **Key symbols/config + deps:** 1024 random allocations, `support/check.h`.
- **Integration/risk/study notes:** No frees in-loop (process-lifetime smoke pattern), mainly catches immediate allocation failures/regressions.

### `sources/base-system/glibc/malloc/tst-aligned-alloc-static.c`
- **Purpose:** Static-build variant wrapper for aligned_alloc test.
- **Key symbols/config + deps:** Includes `tst-aligned-alloc.c`.
- **Integration/risk/study notes:** No distinct logic; build-mode coverage.

### `sources/base-system/glibc/malloc/tst-aligned-alloc.c`
- **Purpose:** Validates C17-style `aligned_alloc` acceptance/rejection cases.
- **Key symbols/config + deps:** Tests alignments `64`, `1`, invalid `65`, `0`, and `SIZE_MAX/2+1`.
- **Integration/risk/study notes:** Asserts strict failure on invalid/non-power-of-two/overflow-like alignments and success on valid cases.

### `sources/base-system/glibc/malloc/tst-aligned_alloc-lib.c`
- **Purpose:** Test helper library interposing `malloc` with randomized choice among `aligned_alloc`, `__libc_malloc`, `__libc_calloc`.
- **Key symbols/config + deps:** `strong_alias (__random_malloc, malloc)`, thread-local RNG seed, counters for call distribution.
- **Integration/risk/study notes:** Designed to perturb allocation entrypoints and collect counts; useful for mixed-path allocator testing.

### `sources/base-system/glibc/malloc/tst-alloc_buffer.c`
- **Purpose:** Comprehensive behavioral/overflow/alignment tests for `alloc_buffer` APIs.
- **Key symbols/config + deps:** Extensive helpers (`test_empty`, `test_after_failure`, `test_large`, `test_copy_*`), custom aligned `struct twelve`, `alloc_buffer_*` macro/API coverage.
- **Integration/risk/study notes:** Focuses on fail-state stickiness, bounds/overflow correctness, and no-overwrite guarantees around padding.

### `sources/base-system/glibc/malloc/tst-calloc.c`
- **Purpose:** Verifies `calloc` zero-initialization and basic semantics across fixed/random sizes plus zero-size cases.
- **Key symbols/config + deps:** `fixed_test`, `random_test`, `null_test`, large sample count `N=50000`.
- **Integration/risk/study notes:** Heavy looping can expose sporadic nonzero-initialization bugs; zero-size behavior only sanity-checked for non-crash.

### `sources/base-system/glibc/malloc/tst-compathooks-off.c`
- **Purpose:** Tests deprecated malloc hook compatibility behavior when hook machinery is not enabled.
- **Key symbols/config + deps:** Legacy globals `__malloc_hook`, `__free_hook`, etc., compatibility symbol references, hook callbacks tracking `hook_count`.
- **Integration/risk/study notes:** Ensures ABI symbols exist and do not fire unexpectedly when disabled; recursion guarded by temporarily clearing hook pointers.

### `sources/base-system/glibc/malloc/tst-compathooks-on.c`
- **Purpose:** Enabled-hooks variant of compatibility hook test.
- **Key symbols/config + deps:** `#define HOOKS_ENABLED 1` then includes off variant.
- **Integration/risk/study notes:** Expects hook invocation parity with call count.

### `sources/base-system/glibc/malloc/tst-dynarray-at-fail.c`
- **Purpose:** Verifies out-of-bounds dynarray indexing aborts with exact fatal diagnostics.
- **Key symbols/config + deps:** `support_capture_subprocess`, expected stderr strings, `SIGABRT` checks.
- **Integration/risk/study notes:** Error-message text is part of the contract here; brittle to wording changes by design.

### `sources/base-system/glibc/malloc/tst-dynarray-fail.c`
- **Purpose:** Exercises dynarray failure paths under memory pressure (add/emplace/finalize/resize) for int and string element arrays.
- **Key symbols/config + deps:** Heap-filler allocator, `RLIMIT_AS` tuning/binary search, `mtrace()`, both `dynarray_int_*` and `dynarray_str_*`.
- **Integration/risk/study notes:** Intentionally stressy and environment-sensitive; validates state reset and element cleanup on failure.

### `sources/base-system/glibc/malloc/tst-dynarray-shared.h`
- **Purpose:** Shared dynarray test type generation and state-check macros.
- **Key symbols/config + deps:** Instantiates `dynarray_int` and `dynarray_str` via `dynarray-skeleton.c`; macros `CHECK_INIT_STATE`, `CHECK_EMPTY`.
- **Integration/risk/study notes:** Centralized invariants for other dynarray tests; failures here indicate broad contract breaks.

### `sources/base-system/glibc/malloc/tst-dynarray.c`
- **Purpose:** Main functional dynarray test suite across int/string/long/no-scratch/string-builder variants.
- **Key symbols/config + deps:** Multiple skeleton instantiations (`dynarray_long`, `dynarray_long_noscratch`, `zstr`), finalize/free/resize/remove/clear paths.
- **Integration/risk/study notes:** Broad contract coverage including initialization hooks, overflow behavior, and ownership transfer on finalize.

### `sources/base-system/glibc/malloc/tst-free-aligned-sized-trace.c`
- **Purpose:** mtrace-enabled wrapper for `free_aligned_sized` test.
- **Key symbols/config + deps:** Defines `MTRACE mtrace()` and includes base test.
- **Integration/risk/study notes:** Confirms feature works with tracing instrumentation active.

### `sources/base-system/glibc/malloc/tst-free-aligned-sized.c`
- **Purpose:** Smoke test of `free_aligned_sized`.
- **Key symbols/config + deps:** Calls `free_aligned_sized(NULL,0,0)` and valid aligned allocation/free pair.
- **Integration/risk/study notes:** Minimal API sanity; not validating mismatch/error handling.

### `sources/base-system/glibc/malloc/tst-free-errno.c`
- **Purpose:** Ensures `free` preserves `errno`, including uncommon `munmap` failure-related path.
- **Key symbols/config + deps:** Weak `get_errno` helper to block over-optimization, large mallocs, heavy VMA creation via `mmap`.
- **Integration/risk/study notes:** Linux-kernel-behavior dependent edge-path probe; includes warning path when address layout assumptions fail.

### `sources/base-system/glibc/malloc/tst-free-sized-trace.c`
- **Purpose:** mtrace-enabled wrapper for `free_sized` test.
- **Key symbols/config + deps:** Defines `MTRACE` and includes base `tst-free-sized.c`.
- **Integration/risk/study notes:** Trace-compatibility smoke path only.

### `sources/base-system/glibc/malloc/tst-free-sized.c`
- **Purpose:** Smoke test for `free_sized`.
- **Key symbols/config + deps:** `free_sized(NULL,0)` and `malloc(128)` then `free_sized(p,128)`.
- **Integration/risk/study notes:** Basic contract only; does not test incorrect size arguments.

### `sources/base-system/glibc/malloc/tst-interpose-aux-nothread.c`
- **Purpose:** Build variant selecting non-threaded interposed malloc helper.
- **Key symbols/config + deps:** `#define INTERPOSE_THREADS 0` + include.
- **Integration/risk/study notes:** Configuration shim.

### `sources/base-system/glibc/malloc/tst-interpose-aux-thread.c`
- **Purpose:** Build variant selecting threaded interposed malloc helper.
- **Key symbols/config + deps:** `#define INTERPOSE_THREADS 1` + include.
- **Integration/risk/study notes:** Configuration shim.

### `sources/base-system/glibc/malloc/tst-interpose-aux.c`
- **Purpose:** Minimal replacement malloc/calloc/realloc/free implementation for interposition tests, with allocation bookkeeping.
- **Key symbols/config + deps:** mmap-backed allocations with header metadata, optional mutex locking, destructor checks, `malloc_allocation_count` stats API.
- **Integration/risk/study notes:** Intentionally strict (mprotect on free, double-free detection); assumes no malloc use in certain internal formatting paths.

### `sources/base-system/glibc/malloc/tst-interpose-aux.h`
- **Purpose:** Declares interposed allocator statistics functions for tests.
- **Key symbols/config + deps:** `malloc_allocation_count`, `malloc_deallocation_count`.
- **Integration/risk/study notes:** Shared narrow interface between helper DSOs/tests.

### `sources/base-system/glibc/malloc/tst-interpose-nothread.c`
- **Purpose:** Non-threaded dynamic interposition test entrypoint.
- **Key symbols/config + deps:** `INTERPOSE_THREADS 0` + shared skeleton include.
- **Integration/risk/study notes:** Uses shared behavior from skeleton.

### `sources/base-system/glibc/malloc/tst-interpose-skeleton.c`
- **Purpose:** Common driver validating malloc interposition through stdio/getline/fork/sbrk invariants.
- **Key symbols/config + deps:** test file generation/readback, constructor/destructor checking `sbrk` unchanged, optional thread path.
- **Integration/risk/study notes:** Detects failed interposition by brk movement and missing allocation side effects.

### `sources/base-system/glibc/malloc/tst-interpose-static-nothread.c`
- **Purpose:** Static-link non-threaded interposition wrapper.
- **Key symbols/config + deps:** Includes `tst-interpose-nothread.c`.
- **Integration/risk/study notes:** Build-mode coverage.

### `sources/base-system/glibc/malloc/tst-interpose-static-thread.c`
- **Purpose:** Static-link threaded interposition wrapper (via included source).
- **Key symbols/config + deps:** Includes `tst-interpose-nothread.c` (as provided).
- **Integration/risk/study notes:** Worth cross-checking build intent since file name suggests threaded variant.

### `sources/base-system/glibc/malloc/tst-interpose-thread.c`
- **Purpose:** Threaded dynamic interposition test entrypoint.
- **Key symbols/config + deps:** `INTERPOSE_THREADS 1` + shared skeleton.
- **Integration/risk/study notes:** Same logic as skeleton, with multithread execution.

### `sources/base-system/glibc/malloc/tst-mallinfo2.c`
- **Purpose:** Smoke test for `mallinfo2` export and basic accounting movement.
- **Key symbols/config + deps:** Verifies field type size vs `size_t`, compares `uordblks` before/after allocations.
- **Integration/risk/study notes:** Not a strict accounting proof; only checks expected monotonic increase by at least requested total.

### `sources/base-system/glibc/malloc/tst-malloc-alternate-path.c`
- **Purpose:** Ensures malloc can fall back to `mmap` when heap growth via `sbrk/brk` is blocked.
- **Key symbols/config + deps:** Places fixed obstruction mapping at next break page, checks `sbrk` growth fails while `malloc` still succeeds.
- **Integration/risk/study notes:** Uses `MAP_FIXED` and layout assumptions; test is intrusive but targeted to alternate allocation path.

### `sources/base-system/glibc/malloc/tst-malloc-aux.h`
- **Purpose:** Prevents compile-time optimization around allocator calls in tests via volatile function-pointer indirection.
- **Key symbols/config + deps:** `*_indirect` pointers and macro redefinitions for `malloc` family including `reallocarray`.
- **Integration/risk/study notes:** Important for testing runtime behavior rather than compiler assumptions.

### `sources/base-system/glibc/malloc/tst-malloc-backtrace.c`
- **Purpose:** Regression test that allocator corruption abort paths do not deadlock during backtrace/reporting.
- **Key symbols/config + deps:** Deliberate post-free header corruption, `support_ptr_after_free`, expected `SIGABRT`.
- **Integration/risk/study notes:** Intentional UB-like corruption for robustness testing; suppresses stderr noise.

### `sources/base-system/glibc/malloc/tst-malloc-check.c`
- **Purpose:** Legacy-style malloc/realloc edge-case checks (`malloc(-1)`, `realloc(p,0)`, huge sizes, errno).
- **Key symbols/config + deps:** Error accumulator `merror`, diagnostic suppression for known compiler warnings.
- **Integration/risk/study notes:** Basic conformance/regression guard; depends on expected glibc semantics for zero-size realloc behavior.

### `sources/base-system/glibc/malloc/tst-malloc-fork-deadlock.c`
- **Purpose:** Concurrency deadlock stress around `fork`, `getline`, and `fflush(NULL)` across many threads.
- **Key symbols/config + deps:** separate fork/read/flush thread pools, large-line temp file, arena limit tuning with `mallopt`.
- **Integration/risk/study notes:** Time-based stress test (`nanosleep` window), designed to catch lock ordering bugs.

### `sources/base-system/glibc/malloc/tst-malloc-random.c`
- **Purpose:** Variant of generic malloc test with randomized allocator interposition setup.
- **Key symbols/config + deps:** Includes `tst-malloc.c`.
- **Integration/risk/study notes:** Behavior depends on build/link setup with randomized malloc helper.

### `sources/base-system/glibc/malloc/tst-malloc-stats-cancellation.c`
- **Purpose:** Regression test for cancellation state restoration around `malloc_stats`.
- **Key symbols/config + deps:** Cancels test thread before barrier release; stderr redirected through pipe and buffering thread.
- **Integration/risk/study notes:** Validates cancellation occurs before final `fputs`; checks `malloc_stats` output partially captured.

### `sources/base-system/glibc/malloc/tst-malloc-tcache-leak.c`
- **Purpose:** Detects per-thread tcache leaks by creating/joining many threads and bounding memory growth.
- **Key symbols/config + deps:** `mallinfo` before/after, 100k thread cycles, worker does alloc/free/alloc sequence.
- **Integration/risk/study notes:** Heuristic threshold (`before + threads`) may be platform-sensitive but effective for gross leak detection.

### `sources/base-system/glibc/malloc/tst-malloc-thread-exit.c`
- **Purpose:** Stresses arena/thread-exit races with synchronized inner-thread churn.
- **Key symbols/config + deps:** outer threads loop; inner threads alternate allocate-before/after barrier; `mallopt(M_ARENA_MAX,8)`.
- **Integration/risk/study notes:** Targets arena free-list/thread teardown race classes under repeated creation/join cycles.

### `sources/base-system/glibc/malloc/tst-malloc-thread-fail.c`
- **Purpose:** Multi-thread allocation-failure behavior test across many allocator APIs under constrained `RLIMIT_AS`.
- **Key symbols/config + deps:** configurable `allocation_function`, alignment-sensitive matrix, barriers, reduced stack threads, subprocess isolation.
- **Integration/risk/study notes:** Broad failure-path coverage (arena switching + mmap fallback); relies on resource-limit enforcement.

### `sources/base-system/glibc/malloc/tst-malloc-too-large.c`
- **Purpose:** Verifies impossibly large allocations reliably fail with `ENOMEM` across malloc-family and aligned APIs.
- **Key symbols/config + deps:** `test_large_allocations`, `test_large_aligned_allocations`, loops near `SIZE_MAX` and `PTRDIFF_MAX`, optional 64-bit `RLIMIT_AS`.
- **Integration/risk/study notes:** Guards against integer-overflow regressions in size padding/alignment logic (historical bug class).

### `sources/base-system/glibc/malloc/tst-malloc-usable-tunables.c`
- **Purpose:** Tunables build variant for malloc usable-size test.
- **Key symbols/config + deps:** Includes `malloc/tst-malloc-usable.c`.
- **Integration/risk/study notes:** Wrapper only.

### `sources/base-system/glibc/malloc/tst-malloc-usable.c`
- **Purpose:** Ensures `malloc_usable_size` behavior under `MALLOC_CHECK_` context.
- **Key symbols/config + deps:** Checks `malloc_usable_size(p)==requested` for `malloc(7)` and `malloc_usable_size(NULL)==0`.
- **Integration/risk/study notes:** Assumes specific allocator/check-mode contract for tiny allocations.

### `sources/base-system/glibc/malloc/tst-malloc.c`
- **Purpose:** Core malloc/realloc edge-case regression test (negative/zero/large sizes and errno handling).
- **Key symbols/config + deps:** Uses `tst-malloc-aux.h` wrappers, random seed, warning suppressions.
- **Integration/risk/study notes:** Basic sanity suite; catches major API contract regressions quickly.

### `sources/base-system/glibc/malloc/tst-malloc_info.c`
- **Purpose:** Smoke test invoking `malloc_info` in a multi-threaded process before and after heavy allocations.
- **Key symbols/config + deps:** per-thread linked-list allocations, barrier synchronization, XML output to `stdout`.
- **Integration/risk/study notes:** Primarily checks `malloc_info` stability under concurrent arena activity.

### `sources/base-system/glibc/malloc/tst-mallocalign1.c`
- **Purpose:** Verifies normal `malloc` returns pointers honoring `MALLOC_ALIGNMENT`.
- **Key symbols/config + deps:** Uses `MALLOC_ALIGN_MASK` and multiple allocation sizes.
- **Integration/risk/study notes:** Straightforward alignment invariant test.

### `sources/base-system/glibc/malloc/tst-mallocfork.c`
- **Purpose:** Historical regression scenario: forking from a signal handler after prior malloc activity.
- **Key symbols/config + deps:** `SIGALRM` handler calls `fork`/`waitpid`, child sends signal to parent.
- **Integration/risk/study notes:** Focuses on async signal interaction with allocator state.

### `sources/base-system/glibc/malloc/tst-mallocfork2.c`
- **Purpose:** Stress test for async-signal-safe `fork` in single-threaded context with concurrent malloc/free churn and external signal senders.
- **Key symbols/config + deps:** shared process barrier, multiple SIGUSR1 sender processes, SIGUSR2 liveness monitor, counters of signal-hit phases.
- **Integration/risk/study notes:** Explicitly not valid in multi-threaded mode; designed to expose malloc-lock deadlocks around `fork/free/malloc`.

### `sources/base-system/glibc/malloc/tst-mallocfork3.c`
- **Purpose:** Similar to `tst-mallocfork2`, but stresses `_Fork` safety in multithreaded environment.
- **Key symbols/config + deps:** thread-based signal senders, `_Fork` in signal handler and main loop, barrier-coordinated critical-window targeting.
- **Integration/risk/study notes:** Targets lock-safety guarantees specific to `_Fork`; reports phase-specific signal incidence.

### `sources/base-system/glibc/malloc/tst-mallocstate.c`
- **Purpose:** Validates compatibility stubs for `malloc_get_state`/`malloc_set_state` (expected failure behavior).
- **Key symbols/config + deps:** `compat_symbol_reference` to GLIBC_2.0 symbols, expects `malloc_set_state==-1`, `malloc_get_state==NULL`, `errno=ENOSYS`.
- **Integration/risk/study notes:** ABI-preservation check for legacy Emacs heap-dump interfaces, not functional state serialization.

### `sources/base-system/glibc/malloc/tst-mallopt.c`
- **Purpose:** Smoke test for accepted `mallopt` tunable knobs.
- **Key symbols/config + deps:** Checks return `1` for `M_CHECK_ACTION`, `M_MMAP_MAX`, `M_MMAP_THRESHOLD`, `M_MXFAST`, `M_PERTURB`, `M_TOP_PAD`, `M_TRIM_THRESHOLD`.
- **Integration/risk/study notes:** Validates control surface availability, not deep behavioral effects of each knob.

