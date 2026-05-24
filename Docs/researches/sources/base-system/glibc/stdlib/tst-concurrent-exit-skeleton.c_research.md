# Research: sources/base-system/glibc/stdlib/tst-concurrent-exit-skeleton.c

Source group: `group-002602-e029def06e21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdlib/tst-concurrent-exit-skeleton.c`
- Purpose: shared stress test for concurrent `EXIT`/`ATEXIT` behavior across threads and recursive exit-handler registration.
- Key symbols/config: `MAX_atexit` (64, forces multi-block handler storage), `expected`/`crumbs` execution trace, `SETUP_NANOSLEEP`, `fn0..fn3/fn_final`, child `xfork` path.
- Dependencies/integration: glibc test helpers (`support/check.h`, `xthread`, `xunistd`, `test-driver.c`); included by `tst-concurrent-exit*.c` via macro substitution.
- Risks/study notes: timing/race sensitivity by design; assumes glibc-specific recursive-exit semantics; failures can be nondeterministic and architecture/scheduler dependent.

### `sources/base-system/glibc/stdlib/tst-concurrent-exit.c`
- Purpose: instantiate skeleton for `exit`.
- Key symbols/config: `#define EXIT exit`, `#define ATEXIT atexit`.
- Dependencies/integration: thin macro wrapper over skeleton.
- Risks/study notes: same concurrency/ordering caveats as skeleton.

### `sources/base-system/glibc/stdlib/tst-concurrent-quick_exit.c`
- Purpose: instantiate skeleton for `quick_exit`.
- Key symbols/config: `#define EXIT quick_exit`, `#define ATEXIT at_quick_exit`.
- Dependencies/integration: macro wrapper over same concurrency skeleton.
- Risks/study notes: quick-exit handler model differs from full `exit`; validates parallel behavior under that contract.

### `sources/base-system/glibc/stdlib/tst-const.c`
- Purpose: compile-time type test for `bsearch` const-generic macro behavior.
- Key symbols/config: `_Generic`-based `CHECK_TYPE`, deliberate null-pointer cases, `(bsearch)` function-designator call to bypass macro.
- Dependencies/integration: `<libc-diag.h>` used to silence intentional `-Wnonnull`.
- Risks/study notes: primarily compile diagnostics coverage, minimal runtime value.

### `sources/base-system/glibc/stdlib/tst-cxa_atexit.c`
- Purpose: verify `__cxa_atexit` registration executes LIFO.
- Key symbols/config: custom `ATEXIT` macro wrapping `__cxa_atexit`, `EXIT` as `exit`.
- Dependencies/integration: reuses shared `tst-atexit-common.c`.
- Risks/study notes: assumes ABI-level `__cxa_atexit` availability.

### `sources/base-system/glibc/stdlib/tst-empty-env.c`
- Purpose: regression test for environment traversal hang with valueless env entry (`FOOBAR`).
- Key symbols/config: self-`execve` with `newenviron[] = { "FOOBAR", NULL }`.
- Dependencies/integration: relies on `program_invocation_name`; comments note usefulness with hardcoded test linker path.
- Risks/study notes: if `execve` pathing differs, test may become less meaningful.

### `sources/base-system/glibc/stdlib/tst-environ-change-1.c`
- Purpose: variant runner for environ-change scenario.
- Key symbols/config: `DO_EARLY_SETENV=0`, `DO_MALLOC=0`.
- Dependencies/integration: includes shared skeleton.
- Risks/study notes: behavior matrix depends entirely on skeleton logic.

### `sources/base-system/glibc/stdlib/tst-environ-change-2.c`
- Purpose: environ-change variant.
- Key symbols/config: `DO_EARLY_SETENV=0`, `DO_MALLOC=1`.
- Dependencies/integration: includes skeleton.
- Risks/study notes: explicitly touches invalid/free-compat paths in skeleton.

### `sources/base-system/glibc/stdlib/tst-environ-change-3.c`
- Purpose: environ-change variant.
- Key symbols/config: `DO_EARLY_SETENV=1`, `DO_MALLOC=0`.
- Dependencies/integration: includes skeleton.
- Risks/study notes: exercises early-setenv reuse semantics.

### `sources/base-system/glibc/stdlib/tst-environ-change-4.c`
- Purpose: environ-change variant.
- Key symbols/config: `DO_EARLY_SETENV=1`, `DO_MALLOC=1`.
- Dependencies/integration: includes skeleton.
- Risks/study notes: highest-risk compatibility path (early setenv + freed environ).

### `sources/base-system/glibc/stdlib/tst-environ-change-skeleton.c`
- Purpose: tests compatibility around replacing/freeing `environ`, including legacy app behaviors.
- Key symbols/config: `check_rewritten`, `save_environ`, optional `free(environ)` under `DO_MALLOC`, early-setenv branching.
- Dependencies/integration: `support/check.h`, `support/support.h`, `test-driver`.
- Risks/study notes: intentionally triggers internal use-after-free-compatible scenarios; can conflict with memory tracers (`__libc_freeres`/valgrind).

### `sources/base-system/glibc/stdlib/tst-environ.c`
- Purpose: broad functional test for `getenv`/`setenv`/`unsetenv`/`putenv`.
- Key symbols/config: mutable `putenv_val` buffer to validate aliasing/renaming semantics; EINVAL checks for invalid names.
- Dependencies/integration: uses legacy `test-skeleton.c` style and `libc-diag` for deliberate `nonnull` violation test.
- Risks/study notes: intentionally probes edge semantics (duplicate names, `putenv(VAR)` removal) that are implementation-sensitive.

### `sources/base-system/glibc/stdlib/tst-fmtmsg.c`
- Purpose: exercise `fmtmsg` output and `addseverity` lifecycle behavior.
- Key symbols/config: custom severity `MM_TEST`, repeated `fmtmsg` calls across severities, `addseverity(..., NULL)` remove/duplicate checks.
- Dependencies/integration: `mtrace` for heap diagnostics.
- Risks/study notes: output content validated externally by shell wrapper; this binary alone mostly checks return codes.

### `sources/base-system/glibc/stdlib/tst-fmtmsg.sh`
- Purpose: end-to-end golden-output test for many `MSGVERB` combinations.
- Key symbols/config: runs `tst-fmtmsg` repeatedly with varied `MSGVERB`; captures stderr and `cmp` against long here-doc expected transcript.
- Dependencies/integration: harness glue params (`test_program_prefix_*`, `run_program_env`, `objpfx`).
- Risks/study notes: brittle by design to formatting changes/locale differences; very strict compatibility gate.

### `sources/base-system/glibc/stdlib/tst-getenv-signal.c`
- Purpose: validate `getenv` safety when signal handler interrupts concurrent environment mutation.
- Key symbols/config: `signal_thread` sends `SIGUSR1`; handler calls `getenv` on unset and mutable key; main loop churns `setenv`/`putenv`/`unsetenv`.
- Dependencies/integration: support wrappers for threads/signals/allocation.
- Risks/study notes: signal+env interactions are delicate; test asserts practical robustness, not async-signal-safe API guarantees.

### `sources/base-system/glibc/stdlib/tst-getenv-static.c`
- Purpose: ensure user-defined `getenv` interposition in static context does not cause duplicate-symbol/link failures (BZ 32541).
- Key symbols/config: local `getenv` definition returns `NULL`.
- Dependencies/integration: simple link/runtime sanity via `support/check`.
- Risks/study notes: narrow regression scope, mostly toolchain/link behavior.

### `sources/base-system/glibc/stdlib/tst-getenv-thread.c`
- Purpose: check `getenv` while another thread repeatedly `setenv`s.
- Key symbols/config: shared `running` flag + barrier; reader loops on missing key.
- Dependencies/integration: pthread wrappers and `support/check`.
- Risks/study notes: race-driven; catches invalidation/use-after-free style regressions in env array handling.

### `sources/base-system/glibc/stdlib/tst-getenv-unsetenv.c`
- Purpose: test that `getenv("variable")` remains reliable while unrelated keys are concurrently removed.
- Key symbols/config: `iterations=10000`, per-iteration `clearenv` + bulk set/unset + barrier synchronization.
- Dependencies/integration: `xasprintf`-generated key names, pthread support.
- Risks/study notes: heavy stress; failures may be timing-dependent but indicate serious synchronization bugs.

### `sources/base-system/glibc/stdlib/tst-getrandom-errno.c`
- Purpose: verify `getrandom` sets errno correctly on invalid flags (BZ 32440).
- Key symbols/config: sentinel `errno`, call with `flags=-1`, accept `EINVAL` or `ENOSYS`.
- Dependencies/integration: `<sys/random.h>`, `support/check`.
- Risks/study notes: kernel support variability handled; narrow errno-contract test.

### `sources/base-system/glibc/stdlib/tst-getrandom.c`
- Purpose: comprehensive behavioral test for `getrandom` and `getentropy`.
- Key symbols/config: `test_length`, `getrandom_full`, flag matrix (`GRND_RANDOM`, `GRND_NONBLOCK`), zero/nonzero randomness checks, buffer overrun sentinels.
- Dependencies/integration: skips with `77` on `ENOSYS`; uses `support/test-driver.c`.
- Risks/study notes: probabilistic checks (all-zero/identical-buffer) have tiny false-positive chance; entropy availability can affect `GRND_RANDOM|NONBLOCK`.

### `sources/base-system/glibc/stdlib/tst-getrandom2.c`
- Purpose: regression test for `getrandom` through secondary libc loaded by `dlmopen` (vDSO path interaction).
- Key symbols/config: `xdlmopen(LM_ID_NEWLM, LIBC_SO)`, `xdlsym("getrandom")`, threaded repeated calls.
- Dependencies/integration: dynamic loader support helpers + threading.
- Risks/study notes: dynamic-linker namespace behavior is platform/toolchain sensitive.

### `sources/base-system/glibc/stdlib/tst-labs.c`
- Purpose: functional coverage for `labs`.
- Key symbols/config: edge checks (`LONG_MAX`, `LONG_MIN+1`) plus prime-step sweeps.
- Dependencies/integration: `support/check`.
- Risks/study notes: intentionally avoids undefined `labs(LONG_MIN)` overflow case.

### `sources/base-system/glibc/stdlib/tst-limits.c`
- Purpose: verify `<limits.h>` macro values against computed expectations and system page-size constants.
- Key symbols/config: `bitval` helper, `TEST` macro prints expected/actual.
- Dependencies/integration: legacy `test-skeleton.c`; uses `getpagesize`.
- Risks/study notes: assumes 8-bit bytes; output is diagnostic-heavy.

### `sources/base-system/glibc/stdlib/tst-llabs.c`
- Purpose: functional coverage for `llabs`, including 64-bit-pattern cases.
- Key symbols/config: explicit hex checks + prime-step loops across signed ranges.
- Dependencies/integration: `support/check`.
- Risks/study notes: avoids undefined `llabs(LLONG_MIN)` by testing `LLONG_MIN+1`.

### `sources/base-system/glibc/stdlib/tst-makecontext-align.c`
- Purpose: validate stack/object alignment guarantees under `makecontext`/`setcontext`.
- Key symbols/config: `check_align*` functions, weak + optimization barriers, callbacks with 0..3 args, subprocess isolation.
- Dependencies/integration: `ucontext`, `xmmap`, `support_isolate_in_subprocess`.
- Risks/study notes: architecture/ABI-specific; catches subtle calling-convention/alignment regressions.

### `sources/base-system/glibc/stdlib/tst-makecontext.c`
- Purpose: classic `makecontext` functional test plus unwind regression guard (BZ 18508 context).
- Key symbols/config: thread-local `thr`, argument propagation to `cf`, optional runtime `_Unwind_Backtrace` via `dlopen(LIBGCC_S_SO)`.
- Dependencies/integration: `ucontext`, `libunwind` ABI symbols, legacy test skeleton.
- Risks/study notes: relies on dynamic `libgcc_s` availability for extra check; otherwise partial coverage.

### `sources/base-system/glibc/stdlib/tst-makecontext2.c`
- Purpose: test `makecontext` arg passing, stack alignment, and stack bound writes under varying reduced stack sizes.
- Key symbols/config: aligned `st1`, canary tail bytes (`0x55`), `TEST_STACK_ALIGN`.
- Dependencies/integration: `ucontext`, `tst-stack-align.h`.
- Risks/study notes: sentinel corruption check is strong for overflow/stack-setup bugs.

### `sources/base-system/glibc/stdlib/tst-makecontext3.c`
- Purpose: stress multi-context control flow and high-arity argument passing (33 ints).
- Key symbols/config: `ctx[3]`, `f1/f2`, `flag/global` state machine, `atexit(check_called)`.
- Dependencies/integration: raw `main` test (not support driver), direct `ucontext` APIs.
- Risks/study notes: complex flow; useful for ABI argument marshalling bugs and context-link correctness.

### `sources/base-system/glibc/stdlib/tst-memalignment.c`
- Purpose: basic coverage for `memalignment` utility.
- Key symbols/config: null checks, `array_foreach` over `char` and `long long` arrays, lower/upper alignment expectations.
- Dependencies/integration: `<array_length.h>`, `support/check`.
- Risks/study notes: tests invariants without assuming exact allocator/object placement except bounded conditions.

### `sources/base-system/glibc/stdlib/tst-on_exit.c`
- Purpose: verify `on_exit` callback LIFO behavior.
- Key symbols/config: maps `ATEXIT` to `on_exit` signature cast.
- Dependencies/integration: shared `tst-atexit-common.c`.
- Risks/study notes: GNU extension path, not portable POSIX baseline.

### `sources/base-system/glibc/stdlib/tst-putenv.c`
- Purpose: consumer test expecting DSO constructor-modified env var to be visible.
- Key symbols/config: checks `SOMETHING_NOBODY_USES`.
- Dependencies/integration: paired with `tst-putenvmod.c` loader-side constructor behavior.
- Risks/study notes: depends on test harness linking/loading that module.

### `sources/base-system/glibc/stdlib/tst-putenvmod.c`
- Purpose: constructor-side environment mutation for `tst-putenv`.
- Key symbols/config: `__attribute__((constructor)) init`, static env string, `putenv`.
- Dependencies/integration: intended as DSO loaded before/with main test.
- Risks/study notes: uses `_exit(1)` in constructor on failure; hard fail before normal test path.

### `sources/base-system/glibc/stdlib/tst-qsort.c`
- Purpose: qsort callback safety/alignment test with very large elements.
- Key symbols/config: `struct big` (4 KiB), global array bounds validation inside comparator, `TEST_STACK_ALIGN`.
- Dependencies/integration: standalone `main`, `tst-stack-align.h`.
- Risks/study notes: asserts comparator pointers always within array; catches swap/index bugs.

### `sources/base-system/glibc/stdlib/tst-qsort2.c`
- Purpose: size/volume stress for qsort across multiple element sizes/counts.
- Key symbols/config: `test(nmemb,size)`, in-array pointer checks, post-sort monotonic verification.
- Dependencies/integration: standalone `main`; uses `random` for input bias.
- Risks/study notes: large allocations can fail on constrained systems; output indicates failing offset.

### `sources/base-system/glibc/stdlib/tst-qsort3.c`
- Purpose: adversarial distribution tests for `qsort` and `qsort_r` including worst-case quicksort patterns.
- Key symbols/config: array types (`Sorted/Random/Repeated/Bitonic/Duplicated`), typed comparators, reference insertion sort (`qsort_r_ref`), blob-equality verification.
- Dependencies/integration: support framework, `arc4random*`, verbosity via `test_verbose`.
- Risks/study notes: strong correctness oracle but O(n²) reference sort keeps tested sizes moderate.

### `sources/base-system/glibc/stdlib/tst-qsort4.c`
- Purpose: direct test of internal `heapsort_r` backend used by qsort fallback.
- Key symbols/config: includes `qsort.c` with cleanup macros neutralized; exhaustive combination generator up to length 8.
- Dependencies/integration: internal-source inclusion + support checks.
- Risks/study notes: there is an apparent bug in count-check loop (`TEST_COMPARE(expected_counts[i], expected_counts[i])` self-compare), reducing multiset validation strength.

### `sources/base-system/glibc/stdlib/tst-qsort6.c`
- Purpose: ensure qsort stays memory-safe even with invalid comparator contracts.
- Key symbols/config: comparators always return `-1` or `1`; marker-value checks verify comparator args remain in-bounds-like.
- Dependencies/integration: support checks.
- Risks/study notes: does not require sorted output correctness (comparator invalid); safety-focused regression guard.

### `sources/base-system/glibc/stdlib/tst-qsort7.c`
- Purpose: test qsort behavior under thread cancellation during comparator call (BZ 32058).
- Key symbols/config: barrier + comparator `pause()` inside `pthread_cleanup_push/pop`, cancellation of worker thread sorting large stack-forced-heap case.
- Dependencies/integration: pthread wrappers, `mtrace`.
- Risks/study notes: cancellation timing sensitive; targets cleanup/resource-leak safety path.

### `sources/base-system/glibc/stdlib/tst-qsortx7.c`
- Purpose: alias/alternate build of `tst-qsort7.c`.
- Key symbols/config: single include of `tst-qsort7.c`.
- Dependencies/integration: likely compiled under different options/variants by build system.
- Risks/study notes: behavior fully inherited from included source.

### `sources/base-system/glibc/stdlib/tst-quick_exit.cc`
- Purpose: verify `quick_exit` does not run C++ object destructors (BZ 20198).
- Key symbols/config: `thread_local A` with destructor calling `abort`, `optimization_barrier(a)` to force object materialization.
- Dependencies/integration: C++ test via legacy skeleton.
- Risks/study notes: clean binary pass strongly implies destructor suppression contract respected.

### `sources/base-system/glibc/stdlib/tst-rand-sequence.c`
- Purpose: lock down specific `rand()` sequences for compatibility.
- Key symbols/config: fixed expected values before and after `srand(1009)`.
- Dependencies/integration: `support/check`.
- Risks/study notes: explicitly architecture/build-sensitive and “borderline invalid,” but preserves ecosystem expectations.

### `sources/base-system/glibc/stdlib/tst-rand48-2.c`
- Purpose: range/sanity checks for `*rand48*` and reentrant variants with time-based seeds.
- Key symbols/config: loops validating output domains for `drand48/erand48/lrand48/mrand48/jrand48` and `_r` forms.
- Dependencies/integration: `struct drand48_data`, `time(NULL)` seed.
- Risks/study notes: non-deterministic values, only range correctness; weaker than sequence-golden tests.

### `sources/base-system/glibc/stdlib/tst-rand48.c`
- Purpose: deterministic state-transition verification for rand48 family (`srand48`, `seed48`, `lcong48`, `drand48`, `erand48`, etc.).
- Key symbols/config: strict expected numeric sequence/state arrays (`Xi`, `A`, `C` behavior), many line-linked diagnostics.
- Dependencies/integration: legacy skeleton; precision formatting via `DECIMAL_DIG`.
- Risks/study notes: highly compatibility-sensitive; catches subtle algorithm/state regressions.

### `sources/base-system/glibc/stdlib/tst-random-bz30584.c`
- Purpose: regression for unaligned state buffers in `initstate`/`initstate_r` (BZ 30584).
- Key symbols/config: `_Alignas(double)` buffer then intentionally pass `buf+1`.
- Dependencies/integration: minimal runtime smoke test.
- Risks/study notes: no return-value assertions; mainly checks non-crash/non-corruption path.

### `sources/base-system/glibc/stdlib/tst-random.c`
- Purpose: classic validation of `random` family state reproducibility, `initstate`/`setstate` switching, and return-value chaining.
- Key symbols/config: saved sequences for multiple seeds, interleaved regeneration with per-sequence state vectors.
- Dependencies/integration: legacy skeleton, raw prints + fatal `fail`.
- Risks/study notes: strong deterministic regression test for state machine correctness.

### `sources/base-system/glibc/stdlib/tst-random2.c`
- Purpose: verify `initstate` correctly preserves/restores old state.
- Key symbols/config: two-pass comparison with/without `initstate` detour; compare final generated numbers.
- Dependencies/integration: legacy skeleton.
- Risks/study notes: concise targeted regression for state handoff semantics.

### `sources/base-system/glibc/stdlib/tst-realpath-toolong.c`
- Purpose: verify `realpath` returns `NULL` + `ENAMETOOLONG` when canonical result exceeds limits.
- Key symbols/config: guarded by `#ifdef PATH_MAX`; uses `support_create_and_chdir_toolong_temp_directory`.
- Dependencies/integration: support temp-file/test-driver helpers.
- Risks/study notes: platform-dependent (`PATH_MAX` availability); returns `EXIT_UNSUPPORTED` otherwise.

### `sources/base-system/glibc/stdlib/tst-realpath.c`
- Purpose: compile-time/runtime guard against false `-Wmismatched-dealloc` with `realpath` malloc attributes.
- Key symbols/config: custom allocator/deallocator pair via GCC `malloc(dealloc,1)` attribute; calls `realpath("/", resolved_path)`.
- Dependencies/integration: GCC>=11 diagnostic controls.
- Risks/study notes: mostly compiler-warning contract test, not filesystem semantics.

### `sources/base-system/glibc/stdlib/tst-secure-getenv.c`
- Purpose: validate `secure_getenv` filtering under SGID execution.
- Key symbols/config: normal-mode equality checks vs `getenv`, then `support_capture_subprogram_self_sgid` with magic arg path.
- Dependencies/integration: support capture/subprocess SGID helper + PREPARE hook (`alternative_main`).
- Risks/study notes: may be unsupported if filesystem `nosuid` or no suitable supplementary group.

### `sources/base-system/glibc/stdlib/tst-setcontext.c`
- Purpose: broad `getcontext`/`setcontext`/`swapcontext` correctness, stack placement, arg passing, and altstack preservation (BZ 16629).
- Key symbols/config: `test_stack` clobber checks, `f1/f2`, `global` replay, `sigaltstack` before/after comparison, `atexit` guard.
- Dependencies/integration: standalone `main`, raw ucontext APIs.
- Risks/study notes: comprehensive but architecture-specific; includes no-op `makecontext` detection fallback.

### `sources/base-system/glibc/stdlib/tst-setcontext10.c`
- Purpose: regression for `longjmp` from user context back to main context with fortify interaction.
- Key symbols/config: `#undef _FORTIFY_SOURCE`, `setjmp` in main path, `makecontext` to `f3` which `longjmp`s.
- Dependencies/integration: support test-driver.
- Risks/study notes: explicitly documents fortify stack-relationship limitations with user contexts.

### `sources/base-system/glibc/stdlib/tst-setcontext11.c`
- Purpose: test `setjmp/longjmp` within user-context flow plus context switching.
- Key symbols/config: `jmpbuf`, `call_longjmp`, `f1/f2`, `global` replay and `atexit` return-to-main guard.
- Dependencies/integration: `ucontext` + support driver.
- Risks/study notes: sensitive control-flow test for mixed nonlocal-jump and context APIs.

### `sources/base-system/glibc/stdlib/tst-setcontext2.c`
- Purpose: verify `setcontext`/`swapcontext` restore signal masks and trigger pending signal delivery.
- Key symbols/config: SIGUSR1/SIGUSR2 mask choreography, `handlerCalled`, `global` phase machine, checks on `oldctx.uc_sigmask`.
- Dependencies/integration: legacy skeleton.
- Risks/study notes: signal timing and semantics are OS-dependent; strict expectations detect mask-restoration regressions.

### `sources/base-system/glibc/stdlib/tst-setcontext3.c`
- Purpose: regression test that last-context termination path runs `exit` (thus `atexit`), not `_exit` (BZ 18125).
- Key symbols/config: registers `atexit(exit_called)` writing a marker file; `makecontext` single callback then process should terminate via `exit`.
- Dependencies/integration: wrapper shell script supplies output filename.
- Risks/study notes: behavior may be affected by unresolved design around pthread termination (commented caveat).

### `sources/base-system/glibc/stdlib/tst-setcontext3.sh`
- Purpose: harness wrapper validating marker file creation from `tst-setcontext3`.
- Key symbols/config: temp file lifecycle, run test with filename argument, existence check.
- Dependencies/integration: build-system launch prefixes/env parameters.
- Risks/study notes: shell contains minor typo in comment (“secontext”), functional logic is straightforward.

### `sources/base-system/glibc/stdlib/tst-setcontext4.c`
- Purpose: variant of setcontext2 focusing on non-returning `swapcontext` path behavior.
- Key symbols/config: same signal-mask/pending-signal checks, but after `swapcontext` it expects not to return to certain point.
- Dependencies/integration: support driver instead of legacy skeleton.
- Risks/study notes: largely duplicate logic with altered control-flow expectations.

### `sources/base-system/glibc/stdlib/tst-setcontext5.c`
- Purpose: exercise repeated `setcontext` transitions between two contexts.
- Key symbols/config: `done` flag, chain `f1 -> f2 -> setcontext(ctx[1]) -> f3 -> setcontext(ctx[0])`.
- Dependencies/integration: support driver.
- Risks/study notes: good for detecting context re-entry bookkeeping bugs.

### `sources/base-system/glibc/stdlib/tst-setcontext6.c`
- Purpose: validate `getcontext`/`setcontext` on a context originally created by `makecontext`.
- Key symbols/config: `ctx[2]` capture inside `f1`, atomic `done`, branch on resumed state.
- Dependencies/integration: support driver, ucontext.
- Risks/study notes: checks resumability semantics of captured running user-context.

### `sources/base-system/glibc/stdlib/tst-setcontext7.c`
- Purpose: stress mixed `getcontext`/`setcontext`/`swapcontext` with multiple saved contexts.
- Key symbols/config: `ctx[5]`, atomic `done`, restore via `ctx[3]`/`ctx[4]`.
- Dependencies/integration: support driver.
- Risks/study notes: complex path validates preserved registers/stack and context linkage under nested swaps.

### `sources/base-system/glibc/stdlib/tst-setcontext8.c`
- Purpose: another context-capture/resume scenario on makecontext-created stack.
- Key symbols/config: `f1` captures `ctx[2]`, `f2` increments `done` then `setcontext(ctx[2])`.
- Dependencies/integration: support driver.
- Risks/study notes: narrow regression for restoring mid-function captured state.

### `sources/base-system/glibc/stdlib/tst-setcontext9.c`
- Purpose: advanced path mixing alternate stacks and context restoration ordering.
- Key symbols/config: `ctx[5]`, `f1a/f1b/f2`, comments documenting exact expected execution trace.
- Dependencies/integration: support driver; explicit secondary stack for `f1b`.
- Risks/study notes: crafted to catch register spills being overwritten when stack discipline is wrong.

### `sources/base-system/glibc/stdlib/tst-setenv-environ.c`
- Purpose: verify `setenv` works after replacing global `environ` pointer.
- Key symbols/config: `dummy_environ[] = {NULL}`, set/get key `A`.
- Dependencies/integration: support checks; directly references `extern char **environ`.
- Risks/study notes: simple but important ABI-compat behavior when apps mutate `environ`.

### `sources/base-system/glibc/stdlib/tst-stdbit-Wconversion.c`
- Purpose: compile-time warning hygiene test for `<stdbit.h>` type-generic macros under `-Wconversion`.
- Key symbols/config: invokes all macro families for multiple unsigned types.
- Dependencies/integration: support driver; runtime irrelevant.
- Risks/study notes: build-configuration dependent; catches unintended implicit-conversion diagnostics.

### `sources/base-system/glibc/stdlib/tst-stdbit-builtins.c`
- Purpose: exhaustive semantic/type/evaluation tests for `<stdbit.h>` macros when compiler `__builtin_stdc_*` support exists.
- Key symbols/config: huge `TEST_COMPARE` matrix across integer widths, `__int128`, optional `_BitInt`, `_Generic` type checks, side-effect single-eval checks (`a++`, `b++`).
- Dependencies/integration: gated by `__glibc_has_builtin(...)`.
- Risks/study notes: very broad conformance surface; conditional compilation means partial coverage on older compilers.

### `sources/base-system/glibc/stdlib/tst-stdbit.h`
- Purpose: shared test framework/macros for stdbit functional/type tests.
- Key symbols/config: `struct stdbit_test`, `TEST_STDBIT_*` macro families, top-level type assertion helpers.
- Dependencies/integration: included by all `tst-stdc_*` files.
- Risks/study notes: macro-heavy; correctness of all downstream tests depends on this harness logic.

### `sources/base-system/glibc/stdlib/tst-stdc_bit_ceil.c`
- Purpose: table-driven tests for `stdc_bit_ceil`.
- Key symbols/config: `inputs[]` with per-width expected results; `TEST_STDBIT_SAME`.
- Dependencies/integration: uses shared `tst-stdbit.h`.
- Risks/study notes: includes overflow-wrap expectations (result `0`) for narrow widths, which is intentional behavior.

### `sources/base-system/glibc/stdlib/tst-stdc_bit_floor.c`
- Purpose: table-driven tests for `stdc_bit_floor`.
- Key symbols/config: per-width expected floor powers for many values.
- Dependencies/integration: shared stdbit harness.
- Risks/study notes: validates truncation-aware behavior when input exceeds narrower type width.

### `sources/base-system/glibc/stdlib/tst-stdc_bit_width.c`
- Purpose: table-driven tests for `stdc_bit_width`.
- Key symbols/config: expected bit widths per converted type.
- Dependencies/integration: shared harness.
- Risks/study notes: many cases intentionally differ across 8/16/32/64 due to conversion truncation.

### `sources/base-system/glibc/stdlib/tst-stdc_count_ones.c`
- Purpose: table-driven tests for `stdc_count_ones`.
- Key symbols/config: expected popcount per width.
- Dependencies/integration: shared harness.
- Risks/study notes: good detector for per-width implementation or truncation mistakes.

### `sources/base-system/glibc/stdlib/tst-stdc_count_zeros.c`
- Purpose: table-driven tests for `stdc_count_zeros`.
- Key symbols/config: expected zero-bit counts per width.
- Dependencies/integration: shared harness.
- Risks/study notes: complements `count_ones`; sensitive to correct bit-width constants.

### `sources/base-system/glibc/stdlib/tst-stdc_first_leading_one.c`
- Purpose: tests first leading one position API.
- Key symbols/config: per-width positional expectations (`0` when absent).
- Dependencies/integration: shared harness.
- Risks/study notes: position indexing convention is central (1-based with 0 as none).

### `sources/base-system/glibc/stdlib/tst-stdc_first_leading_zero.c`
- Purpose: tests first leading zero position API.
- Key symbols/config: detailed position table across widths.
- Dependencies/integration: shared harness.
- Risks/study notes: edge behavior at all-ones values explicitly covered (`0`).

### `sources/base-system/glibc/stdlib/tst-stdc_first_trailing_one.c`
- Purpose: tests first trailing one position API.
- Key symbols/config: per-width expected index data.
- Dependencies/integration: shared harness.
- Risks/study notes: distinguishes absent-result semantics on zero input.

### `sources/base-system/glibc/stdlib/tst-stdc_first_trailing_zero.c`
- Purpose: tests first trailing zero position API.
- Key symbols/config: expected positions including overflow-width boundary cases.
- Dependencies/integration: shared harness.
- Risks/study notes: checks tricky all-ones behavior (`0`) and truncation effects.

### `sources/base-system/glibc/stdlib/tst-stdc_has_single_bit.c`
- Purpose: boolean test suite for `stdc_has_single_bit`.
- Key symbols/config: per-width true/false table across representative values.
- Dependencies/integration: shared harness with `TEST_STDBIT_BOOL`.
- Risks/study notes: strong guard for power-of-two detection correctness with truncation.

### `sources/base-system/glibc/stdlib/tst-stdc_leading_ones.c`
- Purpose: tests `stdc_leading_ones` counts.
- Key symbols/config: expected leading-one counts per type width.
- Dependencies/integration: shared harness.
- Risks/study notes: values chosen to expose width truncation and sign-independent bit patterns.

### `sources/base-system/glibc/stdlib/tst-stdc_leading_zeros.c`
- Purpose: tests `stdc_leading_zeros` counts.
- Key symbols/config: expected leading-zero counts across 8/16/32/64-bit converted inputs.
- Dependencies/integration: shared harness.
- Risks/study notes: core conformance matrix for width-sensitive leading-zero semantics.

