# Research: sources/base-system/glibc/sysdeps/pthread/tst-cancel-self-cancelstate.c

Source group: `group-002979-3b6dc4dc57bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/pthread/Makeconfig`
- **Purpose:** Enables internal libc locking for pthread-capable builds.
- **Key config:** `libc-reentrant = yes`.
- **Integration/risk:** Global build-mode switch; wrong setting would break thread-safety assumptions across libc internals.

### `sources/base-system/glibc/sysdeps/pthread/Makefile`
- **Purpose:** Main sysdeps fragment wiring pthread/C11-thread sources, modules, and a very large test matrix.
- **Key symbols/config:** `routines`, `headers`, `tests`, `tests-time64`, `tests-static`, `tests-reverse`, `tests-nolibpthread`, module `.so` lists, per-test `CFLAGS`/`LDFLAGS`, symbol-version-sensitive test selection.
- **Dependencies/integration:** Integrates with glibc top-level build vars (`subdir`, `build-shared`, `run-built-tests`, `shared-thread-library`, `librt`, etc.); central for ABI/behavior regression coverage.
- **Risks/study:** High coupling to toolchain quirks (`-fno-builtin`, fortify, exceptions). Any edit can silently drop tests or alter link order semantics.

### `sources/base-system/glibc/sysdeps/pthread/allocalim.h`
- **Purpose:** Inline decision helper for stack vs non-stack allocation in pthread sysdeps.
- **Key symbols:** `__libc_use_alloca(size)`; uses `__libc_alloca_cutoff` and optional `PTHREAD_STACK_MIN/4`.
- **Dependencies/integration:** Depends on platform cutoff logic and likely branch hints (`__glibc_likely`).
- **Risks/study:** Mis-tuned thresholds risk stack overflow or unnecessary heap usage; check per-arch overrides and large-allocation call sites.

### `sources/base-system/glibc/sysdeps/pthread/call_once.c`
- **Purpose:** C11 `call_once` implementation via pthread once primitive.
- **Key symbols:** `__call_once`; `_Static_assert` on `once_flag`/`pthread_once_t` size+alignment; `versioned_symbol`/`compat_symbol`.
- **Dependencies/integration:** `thrd_priv.h`, `c11-thread.h`, `shlib-compat.h`, `__pthread_once`.
- **Risks/study:** ABI/layout assumptions are explicit; symbol-version paths must remain consistent across libc/libpthread history.

### `sources/base-system/glibc/sysdeps/pthread/cnd_broadcast.c`
- **Purpose:** C11 `cnd_broadcast` wrapper over pthread cond broadcast.
- **Key symbols:** `__cnd_broadcast`; maps pthread error via `thrd_err_map`.
- **Dependencies/integration:** C11 API export in libc with backward-compat symbol in libpthread.
- **Risks/study:** Error-code mapping collapse (`default -> thrd_error`) hides detailed errno classes by design.

### `sources/base-system/glibc/sysdeps/pthread/cnd_destroy.c`
- **Purpose:** C11 `cnd_destroy`.
- **Key symbols:** `__cnd_destroy` direct call to `__pthread_cond_destroy`.
- **Dependencies/integration:** Minimal wrapper plus symbol versioning.
- **Risks/study:** No return value in C11 API; failures (if any) are not surfaced.

### `sources/base-system/glibc/sysdeps/pthread/cnd_init.c`
- **Purpose:** C11 `cnd_init`.
- **Key symbols:** `_Static_assert` for `cnd_t` vs `pthread_cond_t`; `__pthread_cond_init(..., NULL)`; `thrd_err_map`.
- **Dependencies/integration:** Relies on binary layout compatibility of public opaque unions.
- **Risks/study:** Layout/align invariants are critical ABI constraints.

### `sources/base-system/glibc/sysdeps/pthread/cnd_signal.c`
- **Purpose:** C11 `cnd_signal`.
- **Key symbols:** `__cnd_signal` -> `__pthread_cond_signal` + error mapping.
- **Dependencies/integration:** Thin ABI bridge with versioned exports.
- **Risks/study:** Same mapped-error granularity limitations as other C11 wrappers.

### `sources/base-system/glibc/sysdeps/pthread/cnd_timedwait.c`
- **Purpose:** C11 timed condition wait.
- **Key symbols:** `__cnd_timedwait(cond, mutex, time_point)` -> pthread timedwait + `thrd_err_map`.
- **Dependencies/integration:** Uses POSIX `timespec` semantics directly.
- **Risks/study:** Time base semantics come from pthread backend; verify time64 redirects elsewhere.

### `sources/base-system/glibc/sysdeps/pthread/cnd_wait.c`
- **Purpose:** C11 untimed condition wait.
- **Key symbols:** `__cnd_wait` wrapper.
- **Dependencies/integration:** Bridges C11 mutex/cond abstractions onto pthread objects.
- **Risks/study:** Correctness depends on type-layout assertions in companion init code, not here.

### `sources/base-system/glibc/sysdeps/pthread/eintr.c`
- **Purpose:** Shared EINTR test helper: installs signal handler and launches signal-generating thread.
- **Key symbols:** `setup_eintr`, `eintr_source`, `eintr_handler`, global `the_sig`.
- **Dependencies/integration:** Uses support wrappers (`xpthread_*`, `xsignal`) for test robustness.
- **Risks/study:** Infinite signal source loop is intentional; tests must coordinate lifetime carefully to avoid hangs/noise.

### `sources/base-system/glibc/sysdeps/pthread/mtx_destroy.c`
- **Purpose:** C11 `mtx_destroy`.
- **Key symbols:** `__mtx_destroy` -> `__pthread_mutex_destroy`.
- **Dependencies/integration:** Straight wrapper + symbol versioning.
- **Risks/study:** Non-reporting destroy errors by C11 signature.

### `sources/base-system/glibc/sysdeps/pthread/mtx_init.c`
- **Purpose:** C11 mutex initialization with type translation.
- **Key symbols:** `_Static_assert` layout checks; type mapping to `PTHREAD_MUTEX_NORMAL`/`RECURSIVE`; `__pthread_mutexattr_*`; `thrd_err_map`.
- **Dependencies/integration:** Implements C11 `mtx_plain/timed/recursive` policy on pthread attributes.
- **Risks/study:** Unknown/combined flags fall through to normal mutex; this is permissive behavior worth verifying against C11 expectations.

### `sources/base-system/glibc/sysdeps/pthread/mtx_lock.c`
- **Purpose:** C11 `mtx_lock`.
- **Key symbols:** `__mtx_lock` wrapper + error mapping.
- **Dependencies/integration:** pthread mutex lock backend.
- **Risks/study:** Mapping may hide precise deadlock/owner errors.

### `sources/base-system/glibc/sysdeps/pthread/mtx_timedlock.c`
- **Purpose:** C11 timed mutex lock.
- **Key symbols:** `__mtx_timedlock` -> `__pthread_mutex_timedlock`.
- **Dependencies/integration:** shared with time64 variant tests via build system.
- **Risks/study:** absolute-time interpretation inherited from pthread implementation.

### `sources/base-system/glibc/sysdeps/pthread/mtx_trylock.c`
- **Purpose:** C11 non-blocking mutex lock.
- **Key symbols:** `__mtx_trylock`.
- **Dependencies/integration:** Maps `EBUSY` to `thrd_busy`.
- **Risks/study:** Other errors collapse to `thrd_error`.

### `sources/base-system/glibc/sysdeps/pthread/mtx_unlock.c`
- **Purpose:** C11 mutex unlock.
- **Key symbols:** `__mtx_unlock`.
- **Dependencies/integration:** pthread unlock backend.
- **Risks/study:** Owner/type misuse becomes `thrd_error` only.

### `sources/base-system/glibc/sysdeps/pthread/posix-timer.h`
- **Purpose:** Internal data model/helpers for userspace POSIX timer implementation on pthreads.
- **Key symbols/config:** `thread_node`, `timer_node`, `TIMER_MAX`, globals (`__timer_array`, `__timer_mutex`, init flags), refcount helpers, timespec helpers, idempotent `list_unlink_ip`.
- **Dependencies/integration:** Shared contract for timer implementation modules; relies on `list.h`, pthread primitives, signal/timer structs.
- **Risks/study:** Heavy shared-state/refcount logic under global lock; race/leak potential if lock/ref discipline breaks.

### `sources/base-system/glibc/sysdeps/pthread/pthread_atfork.c`
- **Purpose:** Primary `pthread_atfork` entry registering handlers with DSO ownership.
- **Key symbols:** `__pthread_atfork`, weak alias `pthread_atfork`, `__register_atfork(..., __dso_handle)`.
- **Dependencies/integration:** Connects handler lifecycle to module unload behavior.
- **Risks/study:** Symbol visibility/hidden semantics matter for correct local DSO resolution.

### `sources/base-system/glibc/sysdeps/pthread/pthread_atfork_compat.c`
- **Purpose:** Compatibility `pthread_atfork` symbol for old libpthread ABIs.
- **Key symbols:** macro-renamed include of `pthread_atfork.c`; `compat_symbol`.
- **Dependencies/integration:** Conditional on `OTHER_SHLIB_COMPAT`.
- **Risks/study:** Include-based reuse is compact but fragile if base file assumptions change.

### `sources/base-system/glibc/sysdeps/pthread/pthread_early_init.h`
- **Purpose:** Generic no-op early pthread init hook called from libc early init.
- **Key symbols:** inline `__pthread_early_init`.
- **Dependencies/integration:** Placeholder for arch/threading-model-specific overrides.
- **Risks/study:** Easy to assume no-op globally; check platform overrides before conclusions.

### `sources/base-system/glibc/sysdeps/pthread/pthread_mutex_conf.h`
- **Purpose:** Generic no-op mutex tunables init hook.
- **Key symbols:** inline `__pthread_tunables_init`.
- **Dependencies/integration:** Extension point for model/arch-specific tunables.
- **Risks/study:** Runtime behavior may diverge where overridden.

### `sources/base-system/glibc/sysdeps/pthread/sem_close.c`
- **Purpose:** Named semaphore close path.
- **Key symbols:** `__sem_close`, `__sem_remove_mapping`, `EINVAL` on unknown mapping; NPTL/HTL versioned symbol blocks.
- **Dependencies/integration:** Works with mapping tree in `sem_routines.c`.
- **Risks/study:** Behavior depends on mapping bookkeeping correctness, not kernel object lifetime.

### `sources/base-system/glibc/sysdeps/pthread/sem_open.c`
- **Purpose:** Named semaphore open/create including mmap + mapping dedup.
- **Key symbols/config:** `SEM_OPEN_FLAGS`; cancellation disabling around operation; create path with temp file + `link`; `__sem_check_add_mapping`; value validation.
- **Dependencies/integration:** `shm-directory`, `semaphoreP`, `sem_routines`, libc syscalls wrappers.
- **Risks/study:** Complex error/retry cleanup path; `mktemp` usage is intentional but sensitive; races around create/open are explicitly handled.

### `sources/base-system/glibc/sysdeps/pthread/sem_routines.c`
- **Purpose:** Internal mapping registry for named semaphore mmaps.
- **Key symbols:** `struct inuse_sem`, tree comparator `sem_search`, `sem_mappings` + `lll_lock`, `__sem_check_add_mapping`, `__sem_remove_mapping`.
- **Dependencies/integration:** Used by `sem_open`/`sem_close` to dedupe mappings and manage refcounts.
- **Risks/study:** Tree walk by pointer (`__twalk_r`) for removal is O(n); lock coverage and mmap/unmap error paths are critical.

### `sources/base-system/glibc/sysdeps/pthread/sem_routines.h`
- **Purpose:** Internal declarations for semaphore mapping helpers.
- **Key symbols:** `__sem_check_add_mapping`, `__sem_remove_mapping` with `attribute_hidden`.
- **Dependencies/integration:** Private header consumed by semaphore implementation files.
- **Risks/study:** Hidden linkage indicates strict internal ABI.

### `sources/base-system/glibc/sysdeps/pthread/sem_unlink.c`
- **Purpose:** Remove named semaphore file path.
- **Key symbols:** `__sem_unlink`; name canonicalization via `__shm_get_name`; `EPERM -> EACCES` translation.
- **Dependencies/integration:** Shared-memory directory naming contract.
- **Risks/study:** Does not touch in-process mapping table directly; open mappings can persist.

### `sources/base-system/glibc/sysdeps/pthread/semaphore.h`
- **Purpose:** Public POSIX semaphore API declarations for this sysdeps layer.
- **Key symbols/config:** declarations for `sem_*`; time64 redirect blocks for timed APIs; feature-test-gated GNU extension `sem_clockwait`.
- **Dependencies/integration:** Pulls type definitions from bits headers and glibc feature macros.
- **Risks/study:** ABI surface depends heavily on macro environment (`__USE_*`, redirects).

### `sources/base-system/glibc/sysdeps/pthread/thrd_create.c`
- **Purpose:** C11 `thrd_create`.
- **Key symbols:** size assert for `thrd_t/pthread_t`; `__pthread_create(..., ATTR_C11_THREAD, ...)`.
- **Dependencies/integration:** C11 thread attributes are funneled through pthread internal attribute preset.
- **Risks/study:** Cast from `thrd_start_t` to pthread start signature is ABI-sensitive but standard practice.

### `sources/base-system/glibc/sysdeps/pthread/thrd_detach.c`
- **Purpose:** C11 `thrd_detach`.
- **Key symbols:** `__thrd_detach` -> `__pthread_detach` + map.
- **Dependencies/integration:** Thin wrapper.
- **Risks/study:** Error fidelity reduced to C11 enums.

### `sources/base-system/glibc/sysdeps/pthread/thrd_equal.c`
- **Purpose:** C11 thread equality test implementation.
- **Key symbols:** direct `return lhs == rhs;`.
- **Dependencies/integration:** Depends on `thrd_t` representation being equality-comparable.
- **Risks/study:** Simpler than calling `pthread_equal`; relies on internal type choice.

### `sources/base-system/glibc/sysdeps/pthread/thrd_exit.c`
- **Purpose:** C11 thread exit with integer result.
- **Key symbols:** `__thrd_exit` calls `__pthread_exit((void*)(uintptr_t)res)`.
- **Dependencies/integration:** Value transport via pointer-width cast.
- **Risks/study:** Potential truncation/sign nuances when joining back into `int` on exotic ABIs.

### `sources/base-system/glibc/sysdeps/pthread/thrd_join.c`
- **Purpose:** C11 join with optional integer return.
- **Key symbols:** `__thrd_join`; collects `void*` and casts to `int`.
- **Dependencies/integration:** pairs with `thrd_exit` casting contract.
- **Risks/study:** same integer/pointer conversion caveat.

### `sources/base-system/glibc/sysdeps/pthread/thrd_priv.h`
- **Purpose:** Internal C11 threads helper definitions.
- **Key symbols:** `thrd_err_map` mapping errno-like codes to `thrd_*`; includes `pthreadP.h`.
- **Dependencies/integration:** Centralized error normalization for most C11 wrappers.
- **Risks/study:** Non-listed errno values become `thrd_error`; behavior intentionally lossy.

### `sources/base-system/glibc/sysdeps/pthread/thrd_sleep.c`
- **Purpose:** C11 `thrd_sleep` implementation via `clock_nanosleep`.
- **Key symbols:** returns `0`, `-1` on `EINTR`, `-2` on other failures per C11 wording.
- **Dependencies/integration:** uses `CLOCK_REALTIME`.
- **Risks/study:** Caller-visible negatives are coarse; realtime clock sensitivity applies.

### `sources/base-system/glibc/sysdeps/pthread/threads.h`
- **Purpose:** Public C11 `<threads.h>` API/type definitions.
- **Key symbols/config:** `thrd_*`, `mtx_*`, `cnd_*`, `tss_*`, enums, `thread_local` macro fallback, time64 redirects, optional inline `thrd_equal`.
- **Dependencies/integration:** Bridges language-level C11 threads API to glibc/pthread-backed types and redirects.
- **Risks/study:** ABI and source-compat depend on feature macros, compiler version checks, and hidden type sizes from bits headers.

### `sources/base-system/glibc/sysdeps/pthread/tss_create.c`
- **Purpose:** C11 TSS key creation.
- **Key symbols:** size assert for `tss_t/pthread_key_t`; optional destructor-iteration assert; `__pthread_key_create`.
- **Dependencies/integration:** C11<->pthread TLS key bridge.
- **Risks/study:** Destructor iteration contract must match pthread implementation when macro exists.

### `sources/base-system/glibc/sysdeps/pthread/tss_delete.c`
- **Purpose:** C11 TSS key deletion wrapper.
- **Key symbols:** `__tss_delete` -> `__pthread_key_delete`.
- **Dependencies/integration:** No error return by C11 signature.
- **Risks/study:** Silent failures impossible to report at API level.

### `sources/base-system/glibc/sysdeps/pthread/tss_get.c`
- **Purpose:** C11 TSS value fetch.
- **Key symbols:** `__tss_get` -> `__pthread_getspecific`.
- **Dependencies/integration:** Direct mapping.
- **Risks/study:** Distinguishing unset/null remains caller responsibility.

### `sources/base-system/glibc/sysdeps/pthread/tss_set.c`
- **Purpose:** C11 TSS value set.
- **Key symbols:** `__tss_set` -> `__pthread_setspecific` + error map.
- **Dependencies/integration:** Uses shared thrd error mapping.
- **Risks/study:** Detailed reasons compressed to `thrd_nomem`/`thrd_error`.

### `sources/base-system/glibc/sysdeps/pthread/tst-_res1.c`
- **Purpose:** Regression test for historic `_res` resolver state behavior vs `__res_state()` in threaded context.
- **Key symbols:** thread fn mutates `_res.retry`; checks pointer identity relationships.
- **Dependencies/integration:** Exercises resolver TLS/compat semantics.
- **Risks/study:** Intentionally “dirty” non-portable behavior; validates legacy ABI expectations.

### `sources/base-system/glibc/sysdeps/pthread/tst-_res1mod1.c`
- **Purpose:** Test module exporting its own `_res` symbol.
- **Key symbols:** `struct __res_state _res`.
- **Dependencies/integration:** Used by `_res` multi-module tests.
- **Risks/study:** Symbol interposition/visibility corner case.

### `sources/base-system/glibc/sysdeps/pthread/tst-_res1mod2.c`
- **Purpose:** Empty companion module for dynamic-linking scenario setup.
- **Integration/risk:** Verifies loader/module graph behavior rather than code logic.

### `sources/base-system/glibc/sysdeps/pthread/tst-abstime-time64.c`
- **Purpose:** Time64 variant build of `tst-abstime`.
- **Key symbols:** includes `tst-abstime.c`.
- **Dependencies/integration:** Driven by `tests-time64`.
- **Risks/study:** Relies on compile-time redirects to exercise 64-bit time paths.

### `sources/base-system/glibc/sysdeps/pthread/tst-abstime.c`
- **Purpose:** Checks that past absolute times produce immediate `ETIMEDOUT` across timed pthread/rwlock/semaphore APIs.
- **Key symbols:** negative `timespec` (`tv_sec=-2`), `TEST_COMPARE`.
- **Dependencies/integration:** covers mutex/rwlock/cond/sem timed operations and clock-specific variants.
- **Risks/study:** Good sentinel for timeout semantics consistency and time64 regression.

### `sources/base-system/glibc/sysdeps/pthread/tst-atfork1.c`
- **Purpose:** Validates basic atfork handler ordering/effects for parent/child.
- **Key symbols:** two handler triplets; expected `val` outcomes `24` parent / `80` child.
- **Dependencies/integration:** tests registration order semantics.
- **Risks/study:** Arithmetic expectations encode prepare reverse-order + parent/child order rules.

### `sources/base-system/glibc/sysdeps/pthread/tst-atfork2.c`
- **Purpose:** Tests atfork handlers across `dlopen`/`dlclose` module unload lifecycle.
- **Key symbols:** loads `tst-atfork2mod.so`, forks before/after unload, checks `val`.
- **Dependencies/integration:** uses `mtrace` and preloaded malloc debug per Makefile env.
- **Risks/study:** Detects stale handler leakage after DSO unload.

### `sources/base-system/glibc/sysdeps/pthread/tst-atfork2mod.c`
- **Purpose:** DSO registering atfork handlers in constructor.
- **Key symbols:** constructor `init`, prints `__dso_handle`, registers prepare/parent/child.
- **Dependencies/integration:** used by `tst-atfork2`.
- **Risks/study:** Constructor-time registration must tie to DSO handle for correct deregistration.

### `sources/base-system/glibc/sysdeps/pthread/tst-atfork3.c`
- **Purpose:** Regression (BZ#24595): ensure atfork callbacks can safely call `dlclose` without deadlock.
- **Key symbols:** configurable booleans for prepare/parent/child `dlclose`; subprocess capture harness.
- **Dependencies/integration:** `xdlfcn`, `support_capture_subprocess`, multithreaded process precondition.
- **Risks/study:** Targets lock-order reentrancy in atfork infrastructure.

### `sources/base-system/glibc/sysdeps/pthread/tst-atfork3mod.c`
- **Purpose:** DSO exporting function that registers its own atfork handlers.
- **Key symbols:** `atfork3mod_func`.
- **Dependencies/integration:** invoked by `tst-atfork3`.
- **Risks/study:** Minimal module to trigger list mutation paths.

### `sources/base-system/glibc/sysdeps/pthread/tst-atfork4.c`
- **Purpose:** Tests that atfork handlers may register new handlers and `dlclose` modules during handler execution.
- **Key symbols:** `prepare` registers second handler set and unloads module; run-count assertions across two forks.
- **Dependencies/integration:** with `tst-atfork4mod.so`.
- **Risks/study:** Validates that newly registered handlers are deferred to next fork and unloaded module handlers are skipped.

### `sources/base-system/glibc/sysdeps/pthread/tst-atfork4mod.c`
- **Purpose:** Module whose atfork handlers abort if called; should be unloaded before fork.
- **Key symbols:** `reg_atfork_handlers`.
- **Dependencies/integration:** safety oracle for `tst-atfork4`.
- **Risks/study:** Any execution of these handlers indicates lifecycle bug.

### `sources/base-system/glibc/sysdeps/pthread/tst-attr1.c`
- **Purpose:** Fuzz-like invalid-value checks for pthread attr/mutexattr/rwlockattr/cancel APIs.
- **Key symbols:** repeated random invalid inputs; expects `EINVAL` and unchanged state.
- **Dependencies/integration:** broad parameter validation coverage.
- **Risks/study:** Good guard against accidental acceptance of invalid enum values.

### `sources/base-system/glibc/sysdeps/pthread/tst-bad-schedattr.c`
- **Purpose:** Ensures `pthread_create` rejects attr containing policy/priority mismatch.
- **Key symbols:** set param valid for FIFO but invalid for OTHER; expect `EINVAL`.
- **Dependencies/integration:** requires scheduler support; skips gracefully otherwise.
- **Risks/study:** Regression target for attribute validation path in create.

### `sources/base-system/glibc/sysdeps/pthread/tst-barrier1.c`
- **Purpose:** Basic barrier API semantics.
- **Key symbols:** `pthread_barrier_init` count 0 -> `EINVAL`; count 1 always returns serial-thread code.
- **Dependencies/integration:** core barrier contract.
- **Risks/study:** catches invalid-count handling regressions.

### `sources/base-system/glibc/sysdeps/pthread/tst-barrier2.c`
- **Purpose:** Process-shared barrier behavior across `fork` with shared mmap.
- **Key symbols:** pshared attr checks, N=30 rounds, serial-thread count sum invariant.
- **Dependencies/integration:** mmap-backed shared object + parent/child sync.
- **Risks/study:** detects pshared barrier kernel/user-space semantics breakage.

### `sources/base-system/glibc/sysdeps/pthread/tst-barrier3.c`
- **Purpose:** Stress test many barriers with varying participant counts.
- **Key symbols:** `NTHREADS=20`, `ROUNDS=20`, counter/serial consistency checks.
- **Dependencies/integration:** intensive multi-thread coordination.
- **Risks/study:** race-sensitive; useful for fairness/serial return uniqueness.

### `sources/base-system/glibc/sysdeps/pthread/tst-barrier4.c`
- **Purpose:** Reinitialize/destroy barriers immediately after synchronization repeatedly.
- **Key symbols:** two global barriers, 20 threads, 30 rounds.
- **Dependencies/integration:** exercises lifetime edges under contention.
- **Risks/study:** detects use-after-destroy and generation-reset bugs.

### `sources/base-system/glibc/sysdeps/pthread/tst-basic1.c`
- **Purpose:** Minimal create/join/result propagation and same-PID expectation.
- **Key symbols:** thread returns argument pointer-like value.
- **Dependencies/integration:** sanity baseline for pthread runtime.
- **Risks/study:** foundational smoke test.

### `sources/base-system/glibc/sysdeps/pthread/tst-basic2.c`
- **Purpose:** Validates `pthread_equal` identity semantics in many threads.
- **Key symbols:** per-thread lock gating + compare `pthread_self()` with stored ID.
- **Dependencies/integration:** stack-size attr configured.
- **Risks/study:** catches thread-id storage/comparison regressions.

### `sources/base-system/glibc/sysdeps/pthread/tst-basic3.c`
- **Purpose:** Chain of joins where main exits via `pthread_exit`; checks `atexit`/signal behavior.
- **Key symbols:** `final_test` sends `SIGUSR1`; expected termination signal.
- **Dependencies/integration:** tests process lifetime with surviving threads.
- **Risks/study:** subtle interaction between thread teardown and process exit hooks.

### `sources/base-system/glibc/sysdeps/pthread/tst-basic4.c`
- **Purpose:** Fork-from-thread plus child `pthread_exit` path and `atexit` signaling behavior.
- **Key symbols:** child should terminate by `SIGUSR1`.
- **Dependencies/integration:** thread+fork boundary semantics.
- **Risks/study:** detects post-fork thread library state issues.

### `sources/base-system/glibc/sysdeps/pthread/tst-basic5.c`
- **Purpose:** Tests `pthread_setconcurrency/getconcurrency`.
- **Key symbols:** initial 0, set 1, negative -> `EINVAL`.
- **Dependencies/integration:** legacy API behavior.
- **Risks/study:** mostly compatibility coverage.

### `sources/base-system/glibc/sysdeps/pthread/tst-basic6.c`
- **Purpose:** Confirms `chdir`/cwd are process-wide across threads.
- **Key symbols:** barrier sync, compare `getcwd` before/after worker `chdir("..")`.
- **Dependencies/integration:** pthread + filesystem process state.
- **Risks/study:** guards against incorrect per-thread cwd assumptions.

### `sources/base-system/glibc/sysdeps/pthread/tst-basic7.c`
- **Purpose:** Attempts to force thread creation memory failure (`EAGAIN`) by exhausting address space.
- **Key symbols:** recursive stack use to pre-touch stack, RLIMIT_AS reduction, repeated `mmap`.
- **Dependencies/integration:** resource-limit behavior with pthread_create.
- **Risks/study:** environment-sensitive; may pass without failure.

### `sources/base-system/glibc/sysdeps/pthread/tst-bug24963.c`
- **Purpose:** Regression for lock ordering deadlock between `fflush(NULL)`, `_flushlbf`, `fopen/fclose`, `freopen`.
- **Key symbols:** multiple worker threads, atomic `running` flag.
- **Dependencies/integration:** stdio locking under concurrent thread activity.
- **Risks/study:** timing-sensitive; useful deadlock detector for stdio-global vs stream lock ordering.

### `sources/base-system/glibc/sysdeps/pthread/tst-call-once.c`
- **Purpose:** C11 `call_once` correctness under concurrency.
- **Key symbols:** `once_flag`, `value++`, 20 threads.
- **Dependencies/integration:** validates wrapper in `call_once.c`.
- **Risks/study:** simple but essential one-time init guarantee test.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel-self-cancelstate.c`
- **Purpose:** Self-cancel while cancellation disabled, then re-enable at cancellation point.
- **Key symbols:** cleanup handler from shared include, `pthread_setcancelstate`.
- **Dependencies/integration:** deferred cancellation semantics.
- **Risks/study:** verifies pending cancellation delivery timing.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel-self-canceltype.c`
- **Purpose:** Self-cancel in asynchronous mode.
- **Key symbols:** infinite loop expecting immediate cancellation.
- **Dependencies/integration:** async cancel delivery path.
- **Risks/study:** hangs if async cancel broken.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel-self-cleanup.c`
- **Purpose:** Shared cleanup callback for self-cancel tests.
- **Key symbols:** `cleanup` prints and exits with pass/fail flag.
- **Dependencies/integration:** included by multiple tests.
- **Risks/study:** direct `exit` in cleanup intentionally ends test process.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel-self-testcancel.c`
- **Purpose:** Self-cancel followed by explicit `pthread_testcancel`.
- **Key symbols:** shared cleanup handler.
- **Dependencies/integration:** verifies explicit cancellation points.
- **Risks/study:** should never reach post-testcancel print.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel-self.c`
- **Purpose:** Self-cancel delivered at implicit cancellation point (`printf`/write path).
- **Key symbols:** shared cleanup.
- **Dependencies/integration:** deferred cancellation + libc I/O cancellation point.
- **Risks/study:** sensitive to cancellation-point coverage in stdio internals.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel1.c`
- **Purpose:** Async cancellation while thread blocks on mutex path, with cleanup arg validation.
- **Key symbols:** two mutexes for orchestration, signal mask blocking, cleanup counter.
- **Dependencies/integration:** cancellation signal delivery independent of user signal mask.
- **Risks/study:** intentionally non-standard mutex use under async cancel to stress behavior.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel10.c`
- **Purpose:** Threads self-cancel under both deferred/async modes; cleanup calls `pthread_cancel` again.
- **Key symbols:** 20 threads, each expects `PTHREAD_CANCELED`.
- **Dependencies/integration:** reentrancy/stability of cancellation state machinery.
- **Risks/study:** ensures cleanup re-cancel does not corrupt termination path.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel11.c`
- **Purpose:** Cancel thread blocked in `read`; ensure cleanup handler runs exactly once.
- **Key symbols:** barrier + pipe synchronization.
- **Dependencies/integration:** syscall cancellation path.
- **Risks/study:** double-cleanup or missing-cleanup detection.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel12.c`
- **Purpose:** Cancellation of thread calling uncontended `sem_wait` (value > 0).
- **Key symbols:** barrier sync; cancel issued before wait region.
- **Dependencies/integration:** semaphore fast-path cancellation semantics.
- **Risks/study:** catches missing pre-check for pending cancellation on fast path.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel13.c`
- **Purpose:** Cancellation while blocked in contended `sem_wait` (value 0).
- **Key symbols:** sleep to ensure blocking before cancel.
- **Dependencies/integration:** semaphore slow-path cancellation semantics.
- **Risks/study:** detects stuck waits or lost cancellations.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel14.c`
- **Purpose:** Cancellation handling around `sem_timedwait` uncontended case.
- **Key symbols:** timeout setup, cancel before useful wait.
- **Dependencies/integration:** timed semaphore entrypoint cancellation check.
- **Risks/study:** ensures cancellation wins over normal completion.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel15.c`
- **Purpose:** Cancellation while blocked in contended `sem_timedwait`.
- **Key symbols:** sem init 0 + timed wait + delayed cancel.
- **Dependencies/integration:** contended timed path.
- **Risks/study:** cleanup and cancellation responsiveness.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel16.c`
- **Purpose:** Cancellation of thread blocked in `lockf`, with cross-process file lock orchestration.
- **Key symbols:** shared-process barrier in mmap file + second intra-process barrier + cleanup flag.
- **Dependencies/integration:** cancellation over file-lock syscall and pshared synchronization.
- **Risks/study:** complex multi-process timing; good regression for cancellation cleanup execution.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel18.c`
- **Purpose:** Cancellation while in `clock_nanosleep`, both in-time and early.
- **Key symbols:** cleanup call count checks.
- **Dependencies/integration:** cancellation interactions with nanosleep wrapper/restart logic.
- **Risks/study:** ensures exactly-once cleanup and cancellation semantics in both timing modes.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel19.c`
- **Purpose:** Verifies `pthread_setcanceltype` old-state reporting survives many cancellation-point/syscall transitions and register pressure.
- **Key symbols:** `clobber_lots_of_regs`, repeated toggles after `close/pause/creat/open/select`.
- **Dependencies/integration:** low-level TLS/register restoration correctness.
- **Risks/study:** architecture-sensitive; catches ABI clobber bugs.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel2.c`
- **Purpose:** Cancel thread blocked in large `write` to pipe; ensure canceled result.
- **Key symbols:** SIGPIPE ignored; closure of read end to unblock/write-fail path.
- **Dependencies/integration:** cancellation with write-side blocking/syscall exit races.
- **Risks/study:** validates side-effect visibility vs cancellation ordering.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel20.c`
- **Purpose:** Stress cleanup-stack ordering when cancellation occurs while target thread is inside signal handler cleanup scopes.
- **Key symbols:** nested cleanup handlers encode order into `cleanups` expected `0x1234`.
- **Dependencies/integration:** signal delivery (`pthread_kill`), barrier sync, alt stack variants via sa_flags.
- **Risks/study:** deep interaction of cancellation unwinding and signal handler frames.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel21-static.c`
- **Purpose:** Static-link variant of `tst-cancel21`.
- **Key symbols:** include-only wrapper.
- **Dependencies/integration:** ensures behavior parity for static linking.
- **Risks/study:** catches static-vs-shared unwind/cancel differences.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel21.c`
- **Purpose:** Similar to `tst-cancel20`, but split across forked subprocess for isolation and repeated flag configurations.
- **Key symbols:** parent waits child exit code; expected cleanup order `0x1234`.
- **Dependencies/integration:** combines fork, signal handler, barriers, cancellation.
- **Risks/study:** robustly checks cancellation correctness independent of prior test contamination.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel22.c`
- **Purpose:** Ensures cancellation does not trigger while cancel state is disabled.
- **Key symbols:** worker disables cancel, sleeps, sets `seen=1`, re-enables, then should cancel.
- **Dependencies/integration:** cancel state transition semantics.
- **Risks/study:** verifies pending cancellation deferred until enabled.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel23.c`
- **Purpose:** Link-order/variant wrapper reusing `tst-cancel22.c`.
- **Integration/risk:** same logic; primarily different build/link context coverage.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel25.c`
- **Purpose:** Internal test that cancellation cleanup can create another thread without inheriting blocked `SIGCANCEL`.
- **Key symbols:** cleanup `unwhand` creates `th2`; checks signal mask membership.
- **Dependencies/integration:** uses `internal-signals.h`; marked `tests-internal`.
- **Risks/study:** protects against internal signal-mask leakage across thread creation.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel26.c`
- **Purpose:** Validates cancellation-point failure path preserves syscall error (`write(-1)` => `-1/EBADF`) when not canceled.
- **Key symbols:** optional compile-time `SET_CANCEL_DISABLE`.
- **Dependencies/integration:** shared by cancel26/27.
- **Risks/study:** regression for wrappers that might incorrectly consume errno/return on cancel checks.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel27.c`
- **Purpose:** Same as cancel26 but with cancellation disabled.
- **Key symbols:** `#define SET_CANCEL_DISABLE 1` + include.
- **Dependencies/integration:** validates identical failure-path behavior with disabled state.
- **Risks/study:** ensures wrapper logic is state-agnostic for non-cancel errors.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel28.c`
- **Purpose:** Checks that SIGEV_THREAD timer callback thread is cancelable.
- **Key symbols:** timer-created thread stores `pthread_t`, barrier, cleanup.
- **Dependencies/integration:** POSIX timers + pthread cancellation.
- **Risks/study:** detects timer-thread creation/cancel integration regressions.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel29.c`
- **Purpose:** Ensures threads with cancellation disabled do not receive spurious EINTR from internal SIGCANCEL on non-restarting syscalls.
- **Key symbols:** table-driven tests (`sigtimedwait/poll/ppoll/select/pselect/clock_nanosleep`) with expected normal timeout returns.
- **Dependencies/integration:** cancellation internals vs signal interruption semantics.
- **Risks/study:** critical for correctness of cancel-disable guarantees.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel3.c`
- **Purpose:** Cancel thread blocked on `read`.
- **Key symbols:** pipe sync, close read end to force return path.
- **Dependencies/integration:** basic cancellation syscall-point regression.
- **Risks/study:** complements write-side test (`tst-cancel2`).

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel30.c`
- **Purpose:** Regression (BZ#29214): stdio-like internal locking must not clear async cancel mode.
- **Key symbols:** verify `pthread_setcanceltype(...,&old)` remains `ASYNCHRONOUS` before/after `printf`; then block in raw `ppoll` syscall waiting for cancel.
- **Dependencies/integration:** tests cancel type restoration in libc internal lock wrappers.
- **Risks/study:** short timeout catches failure quickly.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel32.c`
- **Purpose:** Regression (BZ 32782): cancellation during `pthread_setcanceltype` loop must not re-enter/restart incorrectly.
- **Key symbols:** `NITER=1000`, `NTHREADS=8`, repeated create/cancel/join.
- **Dependencies/integration:** stress on cancellation entrypoint and unwind stability.
- **Risks/study:** race-heavy stress test for rare cancellation-state bugs.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel4-common.c`
- **Purpose:** Shared driver for a family of cancellation-point tests (in-time and early cancellation phases).
- **Key symbols:** iterates `tests[]`, barrier setup, cancel/join checks, cleanup-count checks, per-test temp resource cleanup.
- **Dependencies/integration:** relies on definitions in `tst-cancel4-common.h` and specific test implementations.
- **Risks/study:** harness correctness is crucial; leaked temp resources or barrier misuse can create false failures.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel4-common.h`
- **Purpose:** Shared fixtures/utilities for cancel4 test variants.
- **Key symbols/config:** global fds/temp handles, barrier `b2`, `WRITE_BUFFER_SIZE`, `set_socket_buffer`, cleanup handlers, `struct cancel_tests` and `ADD_TEST`.
- **Dependencies/integration:** included by multiple cancel4_* tests to unify environment/setup.
- **Risks/study:** global mutable state requires disciplined reset per test iteration to avoid cross-test contamination.

