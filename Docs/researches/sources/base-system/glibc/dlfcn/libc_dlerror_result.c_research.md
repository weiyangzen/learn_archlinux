# Research: sources/base-system/glibc/dlfcn/libc_dlerror_result.c

Source group: `group-002272-86b93545d1a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/dlfcn/Makefile`
- **Purpose:** Build/install rules for the `dlfcn` subdir, including exported headers, core `dl*` routines, ABI-compat `libdl` stubs, and a broad regression test matrix.
- **Important symbols/config:** `routines`, `libdl-routines`, `install-lib-ldscripts = libdl.so`, `modules-names`, `tests`, `tests-static`, per-target `LDFLAGS-*`, and explicit `.out` prerequisites wiring each test to its DSOs.
- **Dependencies/integration:** Includes `../Makeconfig` and `../Rules`; ties `libc` dlfcn entry points with compatibility `libdl`; conditionally enables shared/static/C++ tests based on `build-shared` and `CXX`.
- **Risks/study notes:** Subtle conditional build logic can hide regressions (e.g., `bug-atexit3` unsupported without C++). `*-so-no-z-defs = yes` deliberately allows unresolved references for negative/edge tests.

## `sources/base-system/glibc/dlfcn/Versions`
- **Purpose:** Version script mapping exported dlfcn symbols for `libc` and compatibility placeholders for `libdl`.
- **Important symbols/config:** `GLIBC_2.34` exports modern `dl*` from `libc`; older symbol versions remain under legacy tags; `GLIBC_PRIVATE` includes internal hooks (`_dlfcn_hook`, `_dlerror_run`, `__libc_dlerror_result`).
- **Dependencies/integration:** Works with `versioned_symbol`/`compat_symbol` in C files; enforces ABI continuity across the libdl→libc transition.
- **Risks/study notes:** Any version-tag mistake is ABI-breaking. `libdl` block intentionally keeps placeholder versions occupied.

## `sources/base-system/glibc/dlfcn/bug-atexit1-lib.c`
- **Purpose:** Stress module registering 40 `atexit` handlers and validating LIFO execution order.
- **Important symbols/config:** `foo()` registers `f00..f39`; shared state `next` initialized to `39`; each handler checks expected countdown and `_exit(1)` on mismatch.
- **Dependencies/integration:** Loaded by `bug-atexit1.c` via `dlopen`/`dlsym`.
- **Risks/study notes:** Uses process-global `atexit` behavior assumptions during `dlclose`; validates ordering and cleanup semantics under repeated load/unload.

## `sources/base-system/glibc/dlfcn/bug-atexit1.c`
- **Purpose:** Reproduces BZ #1158 pattern: repeated `dlopen`/`dlclose` of a module that registers many `atexit` callbacks.
- **Important symbols/config:** Two rounds loading `$ORIGIN/bug-atexit1-lib.so`, calling `foo`, then `dlclose`; emits `round done`.
- **Dependencies/integration:** Uses `../test-skeleton.c`; depends on module-side strict ordering checks.
- **Risks/study notes:** Fails hard if callbacks run at wrong time/order; probes correctness across repeated cycles.

## `sources/base-system/glibc/dlfcn/bug-atexit2-lib.c`
- **Purpose:** Minimal DSO that registers one `atexit` callback.
- **Important symbols/config:** `foo()` calls `atexit(fx)`; `fx()` prints marker.
- **Dependencies/integration:** Called from `bug-atexit2.c`.
- **Risks/study notes:** Simple helper to test interleaving main-program and DSO-exit handlers.

## `sources/base-system/glibc/dlfcn/bug-atexit2.c`
- **Purpose:** Validates relative ordering of main `atexit` handlers and DSO-registered handler around `dlclose`.
- **Important symbols/config:** `next` countdown (`f3`, `f2`, `f1` expected by values 3,2,1); sequence: register `f1`, load DSO/register `fx`, register `f2`, `dlclose`, register `f3`.
- **Dependencies/integration:** BZ #1158-derived test with `test-skeleton`.
- **Risks/study notes:** `_exit(1)` on any order mismatch; sensitive to unload-time callback semantics.

## `sources/base-system/glibc/dlfcn/bug-atexit3-lib.cc`
- **Purpose:** C++ DSO exercising destructor-time static initialization edge case.
- **Important symbols/config:** `extclass` global (`globvar`) with destructor creating function-local static `statclass`; constructor/destructor print via `write_message`.
- **Dependencies/integration:** Uses `<support/support.h>` test helper and C++ runtime (`-lstdc++` in Makefile).
- **Risks/study notes:** Targets shutdown sequencing and C++ ABI/runtime interactions during `dlclose`.

## `sources/base-system/glibc/dlfcn/bug-atexit3.c`
- **Purpose:** Smoke/regression for loading and unloading the C++ test DSO.
- **Important symbols/config:** `dlopen("$ORIGIN/bug-atexit3-lib.so", RTLD_LAZY)` with explicit error print.
- **Dependencies/integration:** Enabled only when C++ toolchain is present.
- **Risks/study notes:** Primarily catches crashes/assertions in destructor/atexit integration.

## `sources/base-system/glibc/dlfcn/bug-dl-leaf-lib-cb.c`
- **Purpose:** Constructor/destructor callback DSO for leaf-function optimization regression.
- **Important symbols/config:** `construct`/`destruct` with constructor/destructor attributes call back into main test library.
- **Dependencies/integration:** Invoked by `dlopen`/`dlclose` in `bug-dl-leaf-lib.c`.
- **Risks/study notes:** Relies on side effects being visible across call boundaries.

## `sources/base-system/glibc/dlfcn/bug-dl-leaf-lib.c`
- **Purpose:** Ensures `dlopen`/`dlclose` are not miscompiled/annotated as leaf (which broke state visibility with newer GCC).
- **Important symbols/config:** Globals `val`, `called`; `check_val_init/fini` assertions; `lib_main()` updates state around `dlopen`/`dlclose`.
- **Dependencies/integration:** Loads `bug-dl-leaf-lib-cb.so`; called directly by test executable.
- **Risks/study notes:** Assertion-based; catches optimizer/annotation-induced misbehavior in call-clobber/memory-effects assumptions.

## `sources/base-system/glibc/dlfcn/bug-dl-leaf.c`
- **Purpose:** Test harness wrapping `lib_main()` as `TEST_FUNCTION`.
- **Important symbols/config:** `#define TEST_FUNCTION lib_main ()`.
- **Dependencies/integration:** Uses `test-skeleton.c`; links against `bug-dl-leaf-lib`.
- **Risks/study notes:** Minimal wrapper; logic is in library.

## `sources/base-system/glibc/dlfcn/bug-dlopen1.c`
- **Purpose:** Checks dynamic token expansion robustness for `$` sequences that are not valid tokens.
- **Important symbols/config:** Calls `dlopen` on names containing `$1` and `${1`.
- **Dependencies/integration:** Standalone `main`.
- **Risks/study notes:** Pass criterion is “no crash/misparse side effects”; no explicit error checking.

## `sources/base-system/glibc/dlfcn/bug-dlsym1-lib1.c`
- **Purpose:** Test DSO with unresolved symbol expected from dependency.
- **Important symbols/config:** `foo()` returns `dlopen_test_variable` declared extern.
- **Dependencies/integration:** Depends on DT_NEEDED `bug-dlsym1-lib2.so`.
- **Risks/study notes:** Designed to verify symbol lookup traverses dependency objects correctly.

## `sources/base-system/glibc/dlfcn/bug-dlsym1-lib2.c`
- **Purpose:** Provides definition of `dlopen_test_variable` used by lib1.
- **Important symbols/config:** Global `char dlopen_test_variable`.
- **Dependencies/integration:** Loaded as dependency of lib1.
- **Risks/study notes:** Minimal provider DSO for cross-object symbol visibility test.

## `sources/base-system/glibc/dlfcn/bug-dlsym1.c`
- **Purpose:** Regression test for `dlsym` resolving symbols from dependency objects.
- **Important symbols/config:** `dlopen("bug-dlsym1-lib1.so", RTLD_NOW)` then `dlsym(handle,"dlopen_test_variable")`; aborts on failure.
- **Dependencies/integration:** Requires lib1->lib2 dependency chain.
- **Risks/study notes:** Confirms handle-based lookup includes dependent DSOs.

## `sources/base-system/glibc/dlfcn/default.c`
- **Purpose:** Validates `RTLD_DEFAULT` and `dladdr` behavior from main executable context.
- **Important symbols/config:** Checks `dladdr(main)` fields, resolves `main`, `found_in_mod1`, `found_in_mod2`, then calls module-side cross-checks.
- **Dependencies/integration:** Cooperates with `defaultmod1.so`/`defaultmod2.so`; build flags include `-rdynamic` and `Bsymbolic` on mod2.
- **Risks/study notes:** Sensitive to symbol interposition/export visibility and executable symbol availability.

## `sources/base-system/glibc/dlfcn/defaultmod1.c`
- **Purpose:** Module-side verification of `RTLD_DEFAULT` symbol reachability.
- **Important symbols/config:** Exports `found_in_mod1`; `test_in_mod1` checks `main`, `found_in_mod1`, `found_in_mod2`.
- **Dependencies/integration:** Called by `default` executable.
- **Risks/study notes:** Detects scope/lookup regressions from inside DSO context.

## `sources/base-system/glibc/dlfcn/defaultmod2.c`
- **Purpose:** Similar to mod1 but defines both `found_in_mod1` and `found_in_mod2` to test binding/interposition details.
- **Important symbols/config:** `test_in_mod2` repeats `RTLD_DEFAULT` checks.
- **Dependencies/integration:** Linked with `LDFLAGS-Bsymbolic` per Makefile.
- **Risks/study notes:** Good probe for `Bsymbolic` effects vs global lookup expectations.

## `sources/base-system/glibc/dlfcn/dladdr.c`
- **Purpose:** Implementation of `dladdr`.
- **Important symbols/config:** `__dladdr` calls hook if present else `_dl_addr`; exported as `dladdr@GLIBC_2.34` in `libc`, compat symbol for old `libdl`.
- **Dependencies/integration:** Uses `ldsodefs.h`, `shlib-compat.h`, dynamic linker internals.
- **Risks/study notes:** Hook path and ABI versioning are key integration points.

## `sources/base-system/glibc/dlfcn/dladdr1.c`
- **Purpose:** Implementation of `dladdr1` with optional extra outputs.
- **Important symbols/config:** Flag switch: `0`, `RTLD_DL_SYMENT`, `RTLD_DL_LINKMAP`; hook support; symbol versioning/compat export.
- **Dependencies/integration:** Delegates to `_dl_addr` with selective output pointers.
- **Risks/study notes:** Flag handling defaults to base behavior instead of hard error; callers must pass correct `extra` type.

## `sources/base-system/glibc/dlfcn/dlclose.c`
- **Purpose:** Implementation of `dlclose`.
- **Important symbols/config:** Hook fallback; wraps `GLRO(dl_close)` in `_dlerror_run`; returns `-1/0`.
- **Dependencies/integration:** Unified dlerror reporting path.
- **Risks/study notes:** Error propagation correctness depends on `_dlerror_run` and TLS result state.

## `sources/base-system/glibc/dlfcn/dlerror.c`
- **Purpose:** Core `dlerror` state machine and `_dlerror_run` wrapper.
- **Important symbols/config:** TLS pointer `__libc_dlerror_result`; sentinel `dl_action_result_malloc_failed`; one-shot delivery (`returned` flag); formatted message creation via `__asprintf`.
- **Dependencies/integration:** Integrates with rtld `dl_catch_error`, translation `_()`, per-namespace freeing rules from `dlerror.h`.
- **Risks/study notes:** Complex recursion/malloc-failure handling; correctness relies on careful ownership and “error consumed once” semantics.

## `sources/base-system/glibc/dlfcn/dlerror.h`
- **Purpose:** Internal dlerror result structure and memory-management helpers.
- **Important symbols/config:** `enum dl_action_result_errstring_source`, `struct dl_action_result`, `dl_action_result_errstring_free`, sentinel pointer constant, TLS extern declaration.
- **Dependencies/integration:** Bridges libc/rtld allocator boundary using `dl_error_free`.
- **Risks/study notes:** Wrong errstring source tagging can cause invalid frees or leaks.

## `sources/base-system/glibc/dlfcn/dlfcn.h`
- **Purpose:** Public API header for runtime dynamic loading.
- **Important symbols/config:** Declares `dlopen/dlclose/dlsym/dlerror/dlmopen/dlvsym/dladdr/dladdr1/dlinfo`; constants `RTLD_DEFAULT`, `RTLD_NEXT`; GNU extensions (`Lmid_t`, `Dl_info`, `Dl_serinfo`, `RTLD_DI_*`, `_dl_find_object`).
- **Dependencies/integration:** Includes target-specific bits headers (`bits/dlfcn.h`, `bits/dl_find_object.h`).
- **Risks/study notes:** ABI surface is broad; many Solaris-compatible but unsupported request constants are intentionally present.

## `sources/base-system/glibc/dlfcn/dlinfo.c`
- **Purpose:** Implementation of `dlinfo`.
- **Important symbols/config:** `dlinfo_doit` switch on `RTLD_DI_*`; returns data through typed `arg`; uses `_dlerror_run`; special `RTLD_DI_PHDR` return value is phdr count.
- **Dependencies/integration:** Consumes `link_map` internals; supports hook dispatch in shared build; versioned exports.
- **Risks/study notes:** Caller type correctness is critical; unsupported requests deliberately signal errors.

## `sources/base-system/glibc/dlfcn/dlmopen.c`
- **Purpose:** Implementation of namespace-aware dynamic loading.
- **Important symbols/config:** Validates namespace/mode (`RTLD_GLOBAL` disallowed outside base ns); delegates to `GLRO(dl_open)` with `nsid`.
- **Dependencies/integration:** Shared build dispatches through hook or local implementation; static build warns (`static_link_warning`).
- **Risks/study notes:** Namespace constraints are strict; behavior differs between shared and static contexts.

## `sources/base-system/glibc/dlfcn/dlopen.c`
- **Purpose:** Main `dlopen` implementation.
- **Important symbols/config:** Valid mode bitmask check; chooses namespace (`LM_ID_BASE` for `file==NULL`, else caller ns in shared); wraps rtld open in `_dlerror_run`.
- **Dependencies/integration:** Hook-aware, symbol-versioned export with old `libdl` compat.
- **Risks/study notes:** Mode validation and namespace selection are key policy points.

## `sources/base-system/glibc/dlfcn/dlopenold.c`
- **Purpose:** Compatibility implementation for `dlopen@GLIBC_2.0`.
- **Important symbols/config:** `__dlopen_nocheck`; default `RTLD_LAZY` if no binding mode; no modern mode validation.
- **Dependencies/integration:** Built only under `OTHER_SHLIB_COMPAT(libdl, GLIBC_2_0, GLIBC_2_1)`.
- **Risks/study notes:** Legacy semantics intentionally preserved; potential divergence from modern input validation is expected.

## `sources/base-system/glibc/dlfcn/dlsym.c`
- **Purpose:** Implementation of `dlsym`.
- **Important symbols/config:** `dlsym_implementation` wraps `_dl_sym` under recursive `dl_load_lock`; `_dlerror_run` for error translation.
- **Dependencies/integration:** Hook dispatch and symbol versioning; static aliases for non-shared.
- **Risks/study notes:** Locking is critical for load/unload race safety.

## `sources/base-system/glibc/dlfcn/dlvsym.c`
- **Purpose:** Implementation of versioned lookup `dlvsym`.
- **Important symbols/config:** Mirrors dlsym path but calls `_dl_vsym(handle,name,version,who)`; load lock + `_dlerror_run`.
- **Dependencies/integration:** Hook/version/compat wiring parallel to `dlsym`.
- **Risks/study notes:** Version string correctness is caller responsibility; same concurrency constraints as `dlsym`.

## `sources/base-system/glibc/dlfcn/errmsg1.c`
- **Purpose:** Tests `dlerror` initial NULL behavior and filename presence in load-failure message.
- **Important symbols/config:** Opens intentionally broken `errmsg1mod.so`, prints and checks error contains module name.
- **Dependencies/integration:** Paired with `errmsg1mod.c`; `errmsg1mod.so-no-z-defs = yes`.
- **Risks/study notes:** Depends on message formatting containing object name, not exact full string.

## `sources/base-system/glibc/dlfcn/errmsg1mod.c`
- **Purpose:** Intentionally unresolved module to trigger load-time error text.
- **Important symbols/config:** `foo()` calls undefined `bar()`.
- **Dependencies/integration:** Built with no `-z defs` enforcement for this target.
- **Risks/study notes:** Pure negative-test fixture.

## `sources/base-system/glibc/dlfcn/failtest.c`
- **Purpose:** Repeatedly tests failed `dlopen` followed by successful `dlopen` without calling `dlerror` in between.
- **Important symbols/config:** `TEST_ROUNDS=10`; unknown filename vs `failtestmod.so`; unbuffered stdout for deterministic logs.
- **Dependencies/integration:** Exercises error-state reset paths indirectly.
- **Risks/study notes:** Detects stale-error poisoning across calls.

## `sources/base-system/glibc/dlfcn/failtestmod.c`
- **Purpose:** Constructor-side nested dlfcn operations during module load.
- **Important symbols/config:** Constructor `constr` does `dlopen(NULL)`, `dlsym("main")`, `dlclose`.
- **Dependencies/integration:** Loaded by `failtest.c`.
- **Risks/study notes:** Stresses reentrancy and constructor-time dlfcn safety.

## `sources/base-system/glibc/dlfcn/glreflib1.c`
- **Purpose:** Provides `ref1()` returning 42.
- **Important symbols/config:** `ref1`.
- **Dependencies/integration:** Used by `glreflib2`/`glrefmain` dependency-tracking tests.
- **Risks/study notes:** Base provider for relocation dependency checks.

## `sources/base-system/glibc/dlfcn/glreflib2.c`
- **Purpose:** Secondary DSO with `ref2()` calling external `ref1()`.
- **Important symbols/config:** `ref2` depends on `ref1`.
- **Dependencies/integration:** Validates relocation-induced dependency retention after unloading provider handle.
- **Risks/study notes:** Central to “dependency tracking via relocation” scenario.

## `sources/base-system/glibc/dlfcn/glreflib3.c`
- **Purpose:** Builds another DSO by textual inclusion of `glreflib1.c`.
- **Important symbols/config:** `#include "glreflib1.c"`.
- **Dependencies/integration:** Used by dlinfo tests.
- **Risks/study notes:** Inclusion trick ensures similar symbol with different object identity.

## `sources/base-system/glibc/dlfcn/glrefmain.c`
- **Purpose:** End-to-end test of relocation-based dependency tracking across `dlclose`.
- **Important symbols/config:** Load `glreflib1` and `glreflib2`, call `ref2` before/after closing `glreflib1`; expect 42 both times.
- **Dependencies/integration:** Uses `error()` fail-fast path and `test-skeleton`.
- **Risks/study notes:** Captures regressions where unloading breaks still-needed provider mappings.

## `sources/base-system/glibc/dlfcn/libc_dlerror_result.c`
- **Purpose:** Defines TLS storage for dlfcn error state and thread-shutdown cleanup hook.
- **Important symbols/config:** `__thread __libc_dlerror_result`; `__libc_dlerror_result_free()`.
- **Dependencies/integration:** Works with `dlerror.c`/`dlerror.h` ownership rules.
- **Risks/study notes:** Must free according to source tag; wrong cleanup causes leaks/UAF across namespaces.

## `sources/base-system/glibc/dlfcn/libdl-compat.c`
- **Purpose:** Occupies legacy `libdl` symbol versions using placeholder symbol.
- **Important symbols/config:** `__libdl_version_placeholder_1` plus multiple `compat_symbol` mappings (`2.0`, `2.1`, `2.3.3`, `2.3.4`).
- **Dependencies/integration:** Supports ABI stability after moving real APIs to `libc`.
- **Risks/study notes:** Pure ABI scaffolding; accidental removal can alter generated version defs.

## `sources/base-system/glibc/dlfcn/modatexit.c`
- **Purpose:** DSO for `atexit`-on-unload behavior.
- **Important symbols/config:** `foo(p)` stores pointer and registers `dummy`; `dummy` sets `*ip` and `global` to 1.
- **Dependencies/integration:** Used by `tstatexit.c`.
- **Risks/study notes:** Verifies callback executes at `dlclose`/unload stage.

## `sources/base-system/glibc/dlfcn/modcxaatexit.c`
- **Purpose:** DSO for `__cxa_atexit` unload semantics.
- **Important symbols/config:** `bar(p)` registers `fluffy` with `__dso_handle`; `fluffy` writes through pointer.
- **Dependencies/integration:** Used by `tstcxaatexit.c`.
- **Risks/study notes:** Exercises per-DSO C++-style destructor registration.

## `sources/base-system/glibc/dlfcn/moddummy1.c`
- **Purpose:** Dummy function provider for recursive `dlopen` test.
- **Important symbols/config:** `dummy1()` returns 1 and prints.
- **Dependencies/integration:** Primary DSO loaded by `tst-rec-dlopen.c`.
- **Risks/study notes:** Return value drives pass/fail in recursion scenario.

## `sources/base-system/glibc/dlfcn/moddummy2.c`
- **Purpose:** Secondary dummy DSO used in recursive call from interposed `malloc`.
- **Important symbols/config:** `dummy2()` returns `-1`.
- **Dependencies/integration:** Called during nested `dlopen` to prove recursion happened.
- **Risks/study notes:** Negative return helps distinguish outer vs inner call path.

## `sources/base-system/glibc/dlfcn/modstatic.c`
- **Purpose:** Simple DSO used by static-executable `dlopen` tests.
- **Important symbols/config:** `test(int)` returns doubled input.
- **Dependencies/integration:** Used by `tststatic*` and `modstatic2` self-check path.
- **Risks/study notes:** Baseline functionality check for static dlopen support.

## `sources/base-system/glibc/dlfcn/modstatic2.c`
- **Purpose:** Comprehensive in-DSO exerciser of dlfcn APIs in static-runtime context.
- **Important symbols/config:** Inside `test(FILE*,int)`: negative/positive `dlopen`, self-`dlsym`, `dladdr`, `dladdr1`, `dlinfo(LMID)`, `dlvsym`, indirect `dlsym` via libdl, `dlmopen` base/newlm behavior, load/use `modstatic.so`.
- **Dependencies/integration:** Requires `<gnu/lib-names.h>`, `<first-versions.h>` for lib names/version strings.
- **Risks/study notes:** High-coverage regression surface; many hard exits indicate strict invariants.

## `sources/base-system/glibc/dlfcn/modstatic3.c`
- **Purpose:** Stateful global variable DSO for static global-scope mapping tests.
- **Important symbols/config:** global `foo`, accessors `getfoo`/`setfoo`.
- **Dependencies/integration:** Used by `tststatic3` and `tststatic4`.
- **Risks/study notes:** Validates consistent object-symbol view across handles/scopes.

## `sources/base-system/glibc/dlfcn/modstatic5.c`
- **Purpose:** DSO exposing `getpagesize()` for static-boundary initialization test.
- **Important symbols/config:** `my_getpagesize`.
- **Dependencies/integration:** Used by `tststatic5`.
- **Risks/study notes:** Ensures runtime globals/auxv-derived page size are correctly propagated.

## `sources/base-system/glibc/dlfcn/sdlfreeres.c`
- **Purpose:** Wrapper inclusion of `dlfreeres.c` for subdir build variant.
- **Important symbols/config:** single include.
- **Dependencies/integration:** Pulls shared free-resources logic into this build unit.
- **Risks/study notes:** Behavior depends entirely on included source.

## `sources/base-system/glibc/dlfcn/tst-dladdr.c`
- **Purpose:** Functional test for `dladdr`.
- **Important symbols/config:** Loads `glreflib1.so`, resolves `ref1`, calls `dladdr`, verifies all `Dl_info` fields non-NULL.
- **Dependencies/integration:** Uses `error()` and `test-skeleton`.
- **Risks/study notes:** Basic sanity; does not deeply validate exact symbol/object matching beyond presence.

## `sources/base-system/glibc/dlfcn/tst-dlinfo-phdr.c`
- **Purpose:** Validates `dlinfo(..., RTLD_DI_PHDR, ...)` against link_map, `dl_iterate_phdr`, and auxv.
- **Important symbols/config:** Iterates all link maps via `_r_debug`; checks `PT_DYNAMIC` consistency; confirms dlerror cleared after successful dlinfo.
- **Dependencies/integration:** Uses support test macros and `xdlsym`.
- **Risks/study notes:** Relies on glibc extension treating `link_map*` as valid handle.

## `sources/base-system/glibc/dlfcn/tst-dlinfo.c`
- **Purpose:** Coverage test for multiple `RTLD_DI_*` requests.
- **Important symbols/config:** Tests `LINKMAP`, `ORIGIN`, `ORIGIN_PATH`, `SERINFOSIZE`/`SERINFO`, `LMID`.
- **Dependencies/integration:** Loads `glreflib3.so`; uses macroized `TRY` flow and `support/check.h`.
- **Risks/study notes:** Mixes informative output with strict checks; stack allocation sized from returned `dls_size`.

## `sources/base-system/glibc/dlfcn/tst-dlsym-ctor.c`
- **Purpose:** Regression for crash when constructor tail-calls `dlsym` and caller resolves into dynamic linker map.
- **Important symbols/config:** `xdlopen("tst-dlsym-ctormod.so")` then close.
- **Dependencies/integration:** Paired with ctor module; uses support wrappers.
- **Risks/study notes:** Targets subtle caller-address/link-map scope bug.

## `sources/base-system/glibc/dlfcn/tst-dlsym-ctormod.c`
- **Purpose:** Trigger module for ctor-tailcall `dlsym` regression.
- **Important symbols/config:** Constructor calls `dlsym(RTLD_DEFAULT,"nonexistent")` and discards result to encourage tail-call lowering.
- **Dependencies/integration:** Loaded by `tst-dlsym-ctor`.
- **Risks/study notes:** Optimization-dependent trigger by design.

## `sources/base-system/glibc/dlfcn/tst-rec-dlopen.c`
- **Purpose:** Tests recursive `dlopen` behavior via interposed `malloc`.
- **Important symbols/config:** Custom `malloc` resolves original via `dlsym(RTLD_NEXT,"malloc")`; optionally calls nested `call_func(DSO1,FUNC1)` during allocations; main path loads `moddummy1`.
- **Dependencies/integration:** Exercises rtld lock/state robustness and `_r_debug` consistency expectations.
- **Risks/study notes:** Complex reentrancy test; comments note one historical bug (ld.so.cache unmapping) not fully testable in normal infra.

## `sources/base-system/glibc/dlfcn/tstatexit.c`
- **Purpose:** Verifies `atexit` callback registered inside DSO runs on `dlclose`.
- **Important symbols/config:** Loads `modatexit.so`, calls `foo(&v)`, closes handle, expects `v==1`.
- **Dependencies/integration:** Uses `modatexit`.
- **Risks/study notes:** Captures unload callback execution guarantees.

## `sources/base-system/glibc/dlfcn/tstcxaatexit.c`
- **Purpose:** Verifies `__cxa_atexit` callback in DSO runs on `dlclose`.
- **Important symbols/config:** Loads `modcxaatexit.so`, invokes `bar(&v)`, closes, expects `v==1`.
- **Dependencies/integration:** Uses `modcxaatexit`.
- **Risks/study notes:** Similar to `tstatexit` but through C++-style registration path.

## `sources/base-system/glibc/dlfcn/tststatic.c`
- **Purpose:** Basic static-executable `dlopen`/`dlsym`/`dlclose` sanity.
- **Important symbols/config:** Opens `modstatic.so`, calls `test(2)` expecting `4`.
- **Dependencies/integration:** Uses `test-skeleton`.
- **Risks/study notes:** Early detector for static dlopen breakage.

## `sources/base-system/glibc/dlfcn/tststatic2.c`
- **Purpose:** Static-executable counterpart to `modstatic2` API coverage.
- **Important symbols/config:** Exercises `dlopen`, `dlsym`, `dladdr`, `dladdr1`, `dlinfo`, `dlvsym`, indirect `dlsym`, `dlmopen` base/newlm checks, and calls module test function.
- **Dependencies/integration:** Requires lib names/version macros.
- **Risks/study notes:** Broad regression net for static runtime and symbol version behavior.

## `sources/base-system/glibc/dlfcn/tststatic3.c`
- **Purpose:** Regression for global-scope DSO mapping in static executables (BZ #15022).
- **Important symbols/config:** Loads `modstatic3.so` with `RTLD_GLOBAL`; validates shared state via direct object pointer and accessor funcs across updates.
- **Dependencies/integration:** Uses `MAGIC*` constants for deterministic checks.
- **Risks/study notes:** Focuses on global mapping correctness and object symbol access.

## `sources/base-system/glibc/dlfcn/tststatic4.c`
- **Purpose:** Extended static global-object symbol access consistency across multiple handles/scopes.
- **Important symbols/config:** Handles: `dlopen(NULL, GLOBAL)`, `dlopen(modstatic3, GLOBAL)`, `dlopen(NULL, LOCAL)`; verifies symbol visibility evolves and state updates are consistent from all views.
- **Dependencies/integration:** Builds on `modstatic3` behavior.
- **Risks/study notes:** Strong test for handle scope semantics and late symbol availability through old handles.

## `sources/base-system/glibc/dlfcn/tststatic5.c`
- **Purpose:** Static-boundary `GLRO(dl_pagesize)` initialization regression test.
- **Important symbols/config:** Compares `getpagesize()` in executable vs `my_getpagesize()` in loaded DSO.
- **Dependencies/integration:** Uses `modstatic5`.
- **Risks/study notes:** Detects failures in auxv/HWCAP propagation during static `dlopen` initialization.

