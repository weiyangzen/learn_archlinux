# Research: sources/base-system/glibc/elf/tst-single_threaded-pthread-static.c

Source group: `group-002281-52ddca122e64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/elf/tst-rtld-no-malloc.c`
- **Purpose:** Verifies early program loading can complete without calling allocator entry points.
- **Key symbols/config:** Overrides `malloc/calloc/realloc/free` to hard-fail via `_exit(1)`; uses raw `write` + `_exit` to avoid libc buffering/allocations.
- **Dependencies/integration:** Standalone test binary (no support test wrapper by design).
- **Risks/study notes:** Any added libc helper call in `main` could create false failures; test is intentionally minimal.

### `sources/base-system/glibc/elf/tst-rtld-preload.sh`
- **Purpose:** Driver script for testing `ld.so --preload` behavior.
- **Key symbols/config:** Parameters: `rtld`, `test_program`, env wrappers, `--library-path`, preload list.
- **Dependencies/integration:** Part of glibc test harness; prints invocation and propagates exit status.
- **Risks/study notes:** Uses shell word-splitting for env wrapper variables; malformed wrapper strings can break execution.

### `sources/base-system/glibc/elf/tst-rtld-run-static.c`
- **Purpose:** Tests invoking a statically linked program through `ld.so`, including `--argv0`.
- **Key symbols/config:** Runs `ldconfig --help` twice (with/without `--argv0`) and checks output prefix.
- **Dependencies/integration:** Uses support helpers (`support_capture_subprogram`, `xasprintf`, `TEST_VERIFY`).
- **Risks/study notes:** Output string checks are strict; usage text changes can require test update.

### `sources/base-system/glibc/elf/tst-single_threaded-mod1.c`
- **Purpose:** Shared object exposing current `__libc_single_threaded` state.
- **Key symbols/config:** `single_threaded_1()` returns `__libc_single_threaded`.
- **Dependencies/integration:** Used by single-threaded state cross-DSO tests.
- **Risks/study notes:** Tiny probe module; behavior tied to libc-global state semantics.

### `sources/base-system/glibc/elf/tst-single_threaded-mod2.c`
- **Purpose:** Same probe role as mod1 for dynamic load path.
- **Key symbols/config:** `single_threaded_2()`.
- **Dependencies/integration:** Loaded via `dlopen` in tests.
- **Risks/study notes:** Confirms state visibility in newly loaded module.

### `sources/base-system/glibc/elf/tst-single_threaded-mod3.c`
- **Purpose:** Probe module for new namespace / late load scenarios.
- **Key symbols/config:** `single_threaded_3()`.
- **Dependencies/integration:** Used by `dlmopen`/late-load tests.
- **Risks/study notes:** Expected to differ in inner namespace cases.

### `sources/base-system/glibc/elf/tst-single_threaded-mod4.c`
- **Purpose:** Additional probe module for `dlmopen` namespace behavior.
- **Key symbols/config:** `single_threaded_4()`.
- **Dependencies/integration:** Loaded in new link-map namespace.
- **Risks/study notes:** Helps validate namespace-specific single-threading assumptions.

### `sources/base-system/glibc/elf/tst-single_threaded-pthread-static.c`
- **Purpose:** Static binary test of `__libc_single_threaded` transition with pthread creation/join.
- **Key symbols/config:** Two barriers; checks false state across threads and after joins.
- **Dependencies/integration:** `support/xthread.h` wrappers + test driver.
- **Risks/study notes:** Final state after joining all threads is intentionally non-deterministic.

### `sources/base-system/glibc/elf/tst-single_threaded-pthread.c`
- **Purpose:** Full dynamic test of single-threaded flag across threads, `dlopen`, `dlmopen`, and subprocesses.
- **Key symbols/config:** Function pointers from `dlsym`; subprocess closure compares expected state.
- **Dependencies/integration:** Uses `support_isolate_in_subprocess`, `xdlopen`, `xdlsym`, barriers.
- **Risks/study notes:** Encodes current inheritance semantics (“subprocess inherits current state”); this is policy-sensitive.

### `sources/base-system/glibc/elf/tst-single_threaded-static-dlopen.c`
- **Purpose:** Static main + `dlopen` test: outer static libc stays single-threaded while inner dynamic libc is treated multi-threaded.
- **Key symbols/config:** Checks failed and successful `dlopen` side effects on state.
- **Dependencies/integration:** Uses mod1/mod2 probes.
- **Risks/study notes:** Documents implementation limitation for static-dlopen split libc worlds.

### `sources/base-system/glibc/elf/tst-single_threaded-static.c`
- **Purpose:** Baseline static no-threads test for `__libc_single_threaded`.
- **Key symbols/config:** Single assertion true.
- **Dependencies/integration:** Test driver only.
- **Risks/study notes:** Serves as sanity baseline.

### `sources/base-system/glibc/elf/tst-single_threaded.c`
- **Purpose:** Dynamic no-threads variant checking state across `dlopen` and `dlmopen`.
- **Key symbols/config:** `single_threaded_1/2/3`, subprocess checks.
- **Dependencies/integration:** `xdlopen`, `xdlsym`, `support_isolate_in_subprocess`.
- **Risks/study notes:** Explicitly expects inner namespace (`dlmopen`) to appear multi-threaded.

### `sources/base-system/glibc/elf/tst-sonamemove-dlopen.c`
- **Purpose:** Validates `dlsym`/`dlvsym` can find a versioned symbol moved to dependency DSO.
- **Key symbols/config:** Looks up `moved_function` and version `SONAME_MOVE`.
- **Dependencies/integration:** Runtime depends on runmod1 -> runmod2 chain.
- **Risks/study notes:** Exercises symbol version resolution across SONAME move.

### `sources/base-system/glibc/elf/tst-sonamemove-link.c`
- **Purpose:** Link-time + run-time SONAME move compatibility test.
- **Key symbols/config:** Calls `moved_function()` linked against stub SONAME/version.
- **Dependencies/integration:** Link stubs vs runtime providers split across modules/maps.
- **Risks/study notes:** Detects ABI breakage when symbol version moves library.

### `sources/base-system/glibc/elf/tst-sonamemove-linkmod1.c`
- **Purpose:** Old-link-era stub implementation of moved symbol.
- **Key symbols/config:** Empty `moved_function`.
- **Dependencies/integration:** Used only for link interface simulation.
- **Risks/study notes:** Intentional dummy; correctness comes from versioning scripts.

### `sources/base-system/glibc/elf/tst-sonamemove-linkmod1.map`
- **Purpose:** Assigns `moved_function` to version `SONAME_MOVE`.
- **Dependencies/integration:** Controls link-time symbol version binding.
- **Risks/study notes:** Version script drives ABI compatibility behavior.

### `sources/base-system/glibc/elf/tst-sonamemove-runmod1.c`
- **Purpose:** Runtime module no longer defining moved symbol; keeps version namespace alive.
- **Key symbols/config:** `other_function` exported.
- **Dependencies/integration:** Depends on runmod2 for actual moved symbol.
- **Risks/study notes:** Ensures relocation can resolve via dependency, not original SONAME.

### `sources/base-system/glibc/elf/tst-sonamemove-runmod1.map`
- **Purpose:** Exports `other_function` under `SONAME_MOVE`.
- **Integration role:** Keeps matching version node in runtime module graph.
- **Risks/study notes:** Needed for realistic moved-symbol scenario.

### `sources/base-system/glibc/elf/tst-sonamemove-runmod2.c`
- **Purpose:** Actual runtime implementation of moved symbol.
- **Key symbols/config:** Defines `moved_function`.
- **Dependencies/integration:** Loaded as dependency of runmod1.
- **Risks/study notes:** Core provider after symbol migration.

### `sources/base-system/glibc/elf/tst-sonamemove-runmod2.map`
- **Purpose:** Exports `moved_function` with `SONAME_MOVE`.
- **Integration role:** Maintains version identity across migration.
- **Risks/study notes:** Version mismatch here would break test premise.

### `sources/base-system/glibc/elf/tst-sprof-basic.c`
- **Purpose:** Minimal workload for `sprof` profile generation.
- **Key symbols/config:** Calls `hello()` from profiling module.
- **Dependencies/integration:** Invoked by shell driver with `LD_PROFILE`.
- **Risks/study notes:** Simple by design; mostly validates tool pipeline.

### `sources/base-system/glibc/elf/tst-sprof-basic.sh`
- **Purpose:** End-to-end `sprof` smoke: generate profile then read it.
- **Key symbols/config:** Sets `LD_PROFILE`, `LD_PROFILE_OUTPUT`, runs built `ld.so` and `sprof`.
- **Dependencies/integration:** Requires profile-capable runtime and module `tst-sprof-mod.so`.
- **Risks/study notes:** Environment/path assumptions are strict.

### `sources/base-system/glibc/elf/tst-sprof-mod.c`
- **Purpose:** Profile target DSO function implementation.
- **Key symbols/config:** `hello()` prints message.
- **Dependencies/integration:** Linked into basic profiling test.
- **Risks/study notes:** I/O side effect ensures function executes visibly.

### `sources/base-system/glibc/elf/tst-stackguard1-static.c`
- **Purpose:** Static variant entrypoint for stackguard randomness test.
- **Integration role:** Includes shared logic from `tst-stackguard1.c`.
- **Risks/study notes:** Behavior depends entirely on included file.

### `sources/base-system/glibc/elf/tst-stackguard1.c`
- **Purpose:** Verifies stack canary stability per process and sufficient variability/default fallback across forks.
- **Key symbols/config:** Constructor captures `STACK_CHK_GUARD`; forks N=16 children; passes guard through pipe.
- **Dependencies/integration:** Uses command-line options (`--command`, `--child`) via test-driver hooks.
- **Risks/study notes:** Heuristic threshold (`>= N/2` differences or defaults) may be platform RNG-policy sensitive.

### `sources/base-system/glibc/elf/tst-startup-errno.c`
- **Purpose:** Ensures `errno==0` at first constructor execution and at main entry.
- **Key symbols/config:** Constructor stores `errno`; `main` checks both points.
- **Dependencies/integration:** Standalone.
- **Risks/study notes:** Detects startup path pollution of thread-local errno.

### `sources/base-system/glibc/elf/tst-stringtable.c`
- **Purpose:** Unit tests ldconfig string table dedup/tail-merge/finalization logic.
- **Key symbols/config:** Exercises empty/single/prefix-heavy/large-hash-resize cases; expects offsets and finalized content.
- **Dependencies/integration:** Recompiles `stringtable.c` + `stringtable_free.c` directly.
- **Risks/study notes:** GCC version guard (`__GNUC_PREREQ (5,0)`); many exact invariants make it sensitive to algorithm changes.

### `sources/base-system/glibc/elf/tst-thrlock.c`
- **Purpose:** Concurrency smoke test for `dlopen/dlsym/dlclose` under threads.
- **Key symbols/config:** 10 threads repeatedly open `libm`, resolve `sin`, close.
- **Dependencies/integration:** Uses `LIBM_SO` from `gnu/lib-names.h`.
- **Risks/study notes:** Good at catching loader lock/regression races.

### `sources/base-system/glibc/elf/tst-tls-allocation-failure-static.c`
- **Purpose:** Base binary for patched “impossibly large TLS segment” failure test.
- **Key symbols/config:** Binary later edited by `tst-elf-edit.py --maximize-tls-size`.
- **Dependencies/integration:** Static TLS allocation failure scenario.
- **Risks/study notes:** Comment has typos but intent clear; behavior relies on post-link binary patching.

### `sources/base-system/glibc/elf/tst-tls-debug-recursive.sh`
- **Purpose:** Validates `LD_DEBUG=tls` logging messages for recursive TLS events.
- **Key symbols/config:** Runs test, captures `LD_DEBUG_OUTPUT`, grep-checks multiple regexes.
- **Dependencies/integration:** Shell harness around `tst-tls-debug-recursive` binary.
- **Risks/study notes:** Log format-dependent; minor message text changes can break grep patterns.

### `sources/base-system/glibc/elf/tst-tls-dlinfo.c`
- **Purpose:** Tests `dlinfo` TLS queries (`RTLD_DI_TLS_MODID`, `RTLD_DI_TLS_DATA`) before/after TLS use.
- **Key symbols/config:** Expects TLS block null before use, equals `foo` address after access.
- **Dependencies/integration:** Loads `tst-tlsmod2.so`, calls `in_dso`.
- **Risks/study notes:** Assumes lazy TLS allocation semantics.

### `sources/base-system/glibc/elf/tst-tls-ie-dlmopen.c`
- **Purpose:** Verifies static TLS surplus accounting with multiple namespaces (`dlmopen`) and IE TLS loads.
- **Key symbols/config:** Requires tunables (`rtld.nns=4`, `rtld.optional_static_tls=512`); expects final `dlmopen` failure.
- **Dependencies/integration:** Uses parameterized TLS modules mod0..mod6.
- **Risks/study notes:** Tunable/layout dependent; failure expectation tied to byte-budget math.

### `sources/base-system/glibc/elf/tst-tls-ie-mod.h`
- **Purpose:** Template for TLS-size/model modules.
- **Key symbols/config:** Macros `N/SIZE/MODEL`; defines `__thread char varN[SIZE]` and `accessN`.
- **Dependencies/integration:** Included by `tst-tls-ie-mod[0-6].c`.
- **Risks/study notes:** Alignment and model strings directly influence loader behavior.

### `sources/base-system/glibc/elf/tst-tls-ie-mod0.c`
- **Purpose:** Instantiates template: module 0, `SIZE=480`, `global-dynamic`.
- **Integration role:** Dynamic TLS consumer in surplus accounting tests.
- **Risks/study notes:** Size contributes to budget calculations.

### `sources/base-system/glibc/elf/tst-tls-ie-mod1.c`
- **Purpose:** Template instantiation (`SIZE=120`, GD).
- **Integration role:** Additional dynamic TLS load.
- **Risks/study notes:** Participates in cumulative static-surplus pressure indirectly.

### `sources/base-system/glibc/elf/tst-tls-ie-mod2.c`
- **Purpose:** Template instantiation (`SIZE=24`, GD).
- **Integration role:** Small dynamic TLS module.
- **Risks/study notes:** Helps mix module sizes/modids.

### `sources/base-system/glibc/elf/tst-tls-ie-mod3.c`
- **Purpose:** Template instantiation (`SIZE=16`, GD).
- **Integration role:** Dynamic TLS module for load sequence.
- **Risks/study notes:** Minor size but relevant for namespace behavior.

### `sources/base-system/glibc/elf/tst-tls-ie-mod4.c`
- **Purpose:** Template instantiation (`SIZE=1024`, initial-exec).
- **Integration role:** Large IE TLS module expected to stress/fail in some scenarios.
- **Risks/study notes:** IE model requires static TLS reserve.

### `sources/base-system/glibc/elf/tst-tls-ie-mod5.c`
- **Purpose:** Template instantiation (`SIZE=128`, initial-exec).
- **Integration role:** Additional IE TLS allocation.
- **Risks/study notes:** Used to push reserve near exhaustion.

### `sources/base-system/glibc/elf/tst-tls-ie-mod6.c`
- **Purpose:** Template instantiation (`SIZE=576`, initial-exec).
- **Integration role:** In one test loaded successfully; in another expected failure target.
- **Risks/study notes:** Size chosen to cross surplus threshold.

### `sources/base-system/glibc/elf/tst-tls-ie.c`
- **Purpose:** Single-namespace analogue of surplus static TLS exhaustion test.
- **Key symbols/config:** Expects final `dlopen` of IE module to fail after prior loads.
- **Dependencies/integration:** Uses mod0..mod6 with thread active to force real TLS behavior.
- **Risks/study notes:** Tunable and architecture dependent.

### `sources/base-system/glibc/elf/tst-tls-manydynamic.c`
- **Purpose:** Stress dynamic TLS allocation with many modules and per-module TLS variables.
- **Key symbols/config:** `COUNT` modules loaded, setters/getters via `dlsym`, value round-trip validation.
- **Dependencies/integration:** Depends on generated `tst-tls-manydynamic%02dmod.so`.
- **Risks/study notes:** Detects TLS block overlap/corruption bugs.

### `sources/base-system/glibc/elf/tst-tls-manydynamic.h`
- **Purpose:** Shared interface/constants for many-dynamic TLS tests/modules.
- **Key symbols/config:** `COUNT=100`, `struct value`, setter/getter typedefs.
- **Dependencies/integration:** Included by test and module template.
- **Risks/study notes:** `PER_VALUE_COUNT` controls pressure level.

### `sources/base-system/glibc/elf/tst-tls-manydynamicmod.c`
- **Purpose:** Macro-parameterized module defining one TLS variable with setter/getter.
- **Key symbols/config:** Macros `NAME/SETTER/GETTER` from Makefile.
- **Dependencies/integration:** Instantiated many times to build 100 DSOs.
- **Risks/study notes:** Build-system parameterization is critical.

### `sources/base-system/glibc/elf/tst-tls-surplus.c`
- **Purpose:** Verifies runtime `_dl_tls_static_surplus` is at least historical compatibility floor.
- **Key symbols/config:** Reads `_rtld_global_ro` via `xdlsym`; checks `>=1664`.
- **Dependencies/integration:** Includes internal `ldsodefs.h` with `SHARED`.
- **Risks/study notes:** Internal-ABI probing; value threshold encodes backward-compat policy.

### `sources/base-system/glibc/elf/tst-tls1-static-non-pie.c`
- **Purpose:** Static non-PIE wrapper for `tst-tls1.c`.
- **Integration role:** Build-mode coverage.
- **Risks/study notes:** Same logic as included file.

### `sources/base-system/glibc/elf/tst-tls1-static.c`
- **Purpose:** Static wrapper for `tst-tls1.c`.
- **Integration role:** Static-link TLS model verification.
- **Risks/study notes:** Shared test body.

### `sources/base-system/glibc/elf/tst-tls1.c`
- **Purpose:** Basic TLS model interoperability test (LE/IE/LD/GD aliases on same vars).
- **Key symbols/config:** `foo/bar` with multiple TLS model declarations and aliasing.
- **Dependencies/integration:** Uses support test driver.
- **Risks/study notes:** Sensitive to TLS relocation/TLSDESC correctness.

### `sources/base-system/glibc/elf/tst-tls10.c`
- **Purpose:** Multi-DSO TLS struct consistency test (values, addresses, cross-module refs).
- **Key symbols/config:** Checks globals `a1..a4`, helper functions `f1a..f10a`, `check1/2`.
- **Dependencies/integration:** Couples with `tst-tls10.h` and tlsmod7/8/9/10/11/12.
- **Risks/study notes:** Catches symbol interposition/model mismatch and bad TLS binding.

### `sources/base-system/glibc/elf/tst-tls10.h`
- **Purpose:** Shared declarations for TLS struct-A tests.
- **Key symbols/config:** `struct A`, extern thread vars/functions/check routines.
- **Dependencies/integration:** Used by multiple test/DSO files.
- **Risks/study notes:** Central ABI contract for the tls10 family.

### `sources/base-system/glibc/elf/tst-tls11.c`
- **Purpose:** Variant of tls10 checks focused on accessor functions and consistency.
- **Key symbols/config:** `CHECK` macro over `f1a..f10a`.
- **Dependencies/integration:** Reuses same DSO ecosystem.
- **Risks/study notes:** Short-path validation; no direct variable access.

### `sources/base-system/glibc/elf/tst-tls12.c`
- **Purpose:** Smaller direct-variable variant of tls10 tests.
- **Key symbols/config:** Directly checks `a1`, `a2`.
- **Dependencies/integration:** Uses `check1` for baseline.
- **Risks/study notes:** Focused sanity check.

### `sources/base-system/glibc/elf/tst-tls13.c`
- **Purpose:** Repeated load/unload loop test for static TLS-contained module.
- **Key symbols/config:** 1000 rounds of `dlopen`/`dlclose` for `tst-tlsmod13a.so`.
- **Dependencies/integration:** Works with tlsmod13 chain.
- **Risks/study notes:** Long loop catches leaks/use-after-unload.

### `sources/base-system/glibc/elf/tst-tls14.c`
- **Purpose:** Checks large alignment (4096) for TLS and non-TLS vars in exe and DSOs.
- **Key symbols/config:** `AL=4096`, calls `in_dso1` and dlsym-loaded `in_dso2`.
- **Dependencies/integration:** Uses tlsmod14a/b.
- **Risks/study notes:** Architecture/linker TLS alignment bug detector.

### `sources/base-system/glibc/elf/tst-tls15.c`
- **Purpose:** Negative/positive `dlopen` TLS resolution test.
- **Key symbols/config:** Expects `tst-tlsmod15a.so` fail, `tst-tlsmod15b.so` succeed.
- **Dependencies/integration:** Symbol lookup `in_dso` in success module.
- **Risks/study notes:** Ensures bad relocations don’t poison subsequent loads.

### `sources/base-system/glibc/elf/tst-tls16.c`
- **Purpose:** Tests conflict between dynamic-TLS-assigned symbol and later IE requirement.
- **Key symbols/config:** `dlopen` mod16a then mod16b; failure expected but success tolerated with extra pointer-consistency check.
- **Dependencies/integration:** Uses `tlsvar` symbol across DSOs.
- **Risks/study notes:** Comment notes non-deterministic pass/fail conditions by platform/config.

### `sources/base-system/glibc/elf/tst-tls17.c`
- **Purpose:** Aggregated TLS access validity across many modules via `tlsmod17b`.
- **Key symbols/config:** Calls exported `tlsmod17b()`.
- **Dependencies/integration:** Depends on generated/set tlsmod17aN functions.
- **Risks/study notes:** Catches broken per-module TLS access sequencing.

### `sources/base-system/glibc/elf/tst-tls18.c`
- **Purpose:** Loads 20 TLS DSOs and validates each `test` function.
- **Key symbols/config:** Dynamic soname generation `tst-tlsmod18a%d.so`.
- **Dependencies/integration:** Works with parameterized `tst-tlsmod18a`.
- **Risks/study notes:** Exercises many-module TLS scale and symbol lookup loops.

### `sources/base-system/glibc/elf/tst-tls19.c`
- **Purpose:** Regression test (BZ12453) for mixed TLS models across dependent modules.
- **Key symbols/config:** `dlopen` mod1 global; resolves `foo`.
- **Dependencies/integration:** mod1 calls `bar` (IE TLS) and `baz` (LD TLS).
- **Risks/study notes:** Exposes resolver/link-map issues in mixed model chains.

### `sources/base-system/glibc/elf/tst-tls19mod1.c`
- **Purpose:** Aggregator function for tls19 test.
- **Key symbols/config:** `foo()` calls `bar()` and `baz()`, validates expected values.
- **Dependencies/integration:** Links with mod2/mod3 providers.
- **Risks/study notes:** Prints diagnostic values for mismatch triage.

### `sources/base-system/glibc/elf/tst-tls19mod2.c`
- **Purpose:** IE TLS provider for `bar`.
- **Key symbols/config:** `__thread tbar` (`initial-exec`), `setter`, `bar`.
- **Dependencies/integration:** Called via mod1.
- **Risks/study notes:** Checks IE access correctness in DSO dependency graph.

### `sources/base-system/glibc/elf/tst-tls19mod3.c`
- **Purpose:** LD TLS provider for `baz`.
- **Key symbols/config:** `__thread tbaz` (`local-dynamic`), address print.
- **Dependencies/integration:** Called via mod1.
- **Risks/study notes:** Combines with IE provider to test model coexistence.

### `sources/base-system/glibc/elf/tst-tls2-static.c`
- **Purpose:** Static wrapper for `tst-tls2.c` (not shown in snippet).
- **Integration role:** Build-mode coverage.
- **Risks/study notes:** Depends on included source content.

### `sources/base-system/glibc/elf/tst-tls20.c`
- **Purpose:** Stress test DTV gap handling with load/unload, dependency chains, invalid deps, and generation skew.
- **Key symbols/config:** `NMOD=100`, gap bitmaps, thread access paths, RTLD_NOW/LAZY invalid dependency variants.
- **Dependencies/integration:** Reuses manydynamic modules and special bad module.
- **Risks/study notes:** Complex combinatorial harness; high value for regressions (bug 27135 class).

### `sources/base-system/glibc/elf/tst-tls20mod-bad.c`
- **Purpose:** Intentionally unresolved-symbol DSO to force `dlopen` failure and create DTV gap state.
- **Key symbols/config:** Calls undefined `missing_symbol`.
- **Dependencies/integration:** Used by `load_fail()` path in tls20.
- **Risks/study notes:** Must remain unresolved for test validity.

### `sources/base-system/glibc/elf/tst-tls21.c`
- **Purpose:** Regression test (BZ19329) for concurrent `dlopen` vs massive `pthread_create`.
- **Key symbols/config:** Atomic `done`, up to `THREADS=10000` short-lived threads.
- **Dependencies/integration:** `start` thread loads `tst-tls21mod.so`.
- **Risks/study notes:** Race-sensitive stress test.

### `sources/base-system/glibc/elf/tst-tls21mod.c`
- **Purpose:** Minimal TLS-bearing dependency for tls21.
- **Key symbols/config:** `__thread int x`.
- **Dependencies/integration:** Loaded by tls21 start thread.
- **Risks/study notes:** Minimal content isolates loader/TLS concurrency logic.

### `sources/base-system/glibc/elf/tst-tls22-gnu2.c`
- **Purpose:** GNU2 TLS dialect build variant of `tst-tls22.c`.
- **Integration role:** Include-based compile variant.
- **Risks/study notes:** Ensures alternate TLS codegen path coverage.

### `sources/base-system/glibc/elf/tst-tls22-mod1-gnu2.c`
- **Purpose:** GNU2 variant of module1 logic.
- **Integration role:** Includes `tst-tls22-mod1.c`.
- **Risks/study notes:** Parallel coverage for toolchain TLS mode.

### `sources/base-system/glibc/elf/tst-tls22-mod1-vars.c`
- **Purpose:** Defines mod1 TLS variables via macro remap + shared var template.
- **Key symbols/config:** Maps `tdata*/tbss*` to `mod1_*`.
- **Dependencies/integration:** Includes `tst-tlsalign-vars.c`.
- **Risks/study notes:** Macro mapping errors would silently invalidate checks.

### `sources/base-system/glibc/elf/tst-tls22-mod1.c`
- **Purpose:** Records TLS addresses seen from mod1 perspective.
- **Key symbols/config:** `test_mod1` storing `mod1_self`, `exe_from_mod1`, `mod2_from_mod1`.
- **Dependencies/integration:** Called by main tls22 thread function.
- **Risks/study notes:** Address consistency is key invariant.

### `sources/base-system/glibc/elf/tst-tls22-mod2-gnu2.c`
- **Purpose:** GNU2 variant of module2 logic.
- **Integration role:** Includes `tst-tls22-mod2.c`.
- **Risks/study notes:** Coverage variant only.

### `sources/base-system/glibc/elf/tst-tls22-mod2-vars.c`
- **Purpose:** Defines mod2 TLS variables via template remapping.
- **Key symbols/config:** `mod2_tdata*`, `mod2_tbss*`.
- **Dependencies/integration:** Shared with tls22 family.
- **Risks/study notes:** Provides separate TLS block with alignment constraints.

### `sources/base-system/glibc/elf/tst-tls22-mod2.c`
- **Purpose:** Records TLS addresses seen from mod2.
- **Key symbols/config:** `test_mod2` stores mod2 self and exe view.
- **Dependencies/integration:** Used in each worker thread.
- **Risks/study notes:** Complements cross-module address-equality checks.

### `sources/base-system/glibc/elf/tst-tls22-vars.c`
- **Purpose:** Defines executable-side TLS variables for tls22 suite.
- **Key symbols/config:** `exe_tdata*`, `exe_tbss*` via shared template.
- **Dependencies/integration:** Pairs with mod1/mod2 vars.
- **Risks/study notes:** Initial values underpin before/after validation.

### `sources/base-system/glibc/elf/tst-tls22.c`
- **Purpose:** Large multithreaded TLS alignment/value/address consistency test across exe + 2 modules.
- **Key symbols/config:** 50 iterations, 16 threads, helper checks for alignment and cross-module identity.
- **Dependencies/integration:** Uses `tst-tls22.h`, `test_mod1/2`, and generated vars.
- **Risks/study notes:** Strong detector for TLS initialization races and misaligned layout.

### `sources/base-system/glibc/elf/tst-tls22.h`
- **Purpose:** Shared API/macros/structs for tls22 test family.
- **Key symbols/config:** Declares all TLS vars as `initial-exec`; macros `STORE_ADDRS/STORE_VALUES/OVERWRITE_VALUES`.
- **Dependencies/integration:** Included by exe and module units.
- **Risks/study notes:** Macro correctness critical; small typo can corrupt all checks.

### `sources/base-system/glibc/elf/tst-tls23-mod.c`
- **Purpose:** DSO used to trigger `__tls_get_addr` during function call path.
- **Key symbols/config:** hidden `__thread struct tls tls_var0`; hooks `INIT/BEFORE/AFTER_TLS_CALL`.
- **Dependencies/integration:** Called by `tst-tls23.c`.
- **Risks/study notes:** Hook macros permit arch-specific register-preservation instrumentation.

### `sources/base-system/glibc/elf/tst-tls23.c`
- **Purpose:** Tests that `__tls_get_addr` preserves caller-saved registers (bug-class regression).
- **Key symbols/config:** Overrides `malloc` to count calls (and optionally clobber regs via macro), `access_mod("apply_tls")`.
- **Dependencies/integration:** Loads `tst-tls23-mod.so`, runs in thread.
- **Risks/study notes:** Architecture-dependent support gates via `IS_SUPPORTED`/`PREPARE_MALLOC`.

### `sources/base-system/glibc/elf/tst-tls23.h`
- **Purpose:** Shared struct and instrumentation hook macros for tls23.
- **Key symbols/config:** `struct tls{a,b,c,d}` and optional macro hooks.
- **Dependencies/integration:** Used by both main and DSO.
- **Risks/study notes:** Hooks are extension points for arch-specific ABI checks.

### `sources/base-system/glibc/elf/tst-tls3.c`
- **Purpose:** TLS model interoperability test with aliasing and DSO callout.
- **Key symbols/config:** `foo/bar` IE, `baz` LE, aliases for GD/LD.
- **Dependencies/integration:** Calls external `in_dso`.
- **Risks/study notes:** Exercises mixed-model accesses in same TU.

### `sources/base-system/glibc/elf/tst-tls4.c`
- **Purpose:** Basic `dlopen` + TLS symbol access (`foo`) and DSO function interaction.
- **Key symbols/config:** Expects final `foo==16`.
- **Dependencies/integration:** Loads `tst-tlsmod2.so`.
- **Risks/study notes:** Baseline for per-thread TLS symbol address/data behavior.

### `sources/base-system/glibc/elf/tst-tls5.c`
- **Purpose:** Verifies dlsym-returned TLS address stability across calls and mutation/reset behavior.
- **Key symbols/config:** Writes `*foo=42`, runs `in_dso`, re-queries `foo`.
- **Dependencies/integration:** `tst-tlsmod2.so`.
- **Risks/study notes:** Detects unstable TLS descriptor/address caching issues.

### `sources/base-system/glibc/elf/tst-tls6.c`
- **Purpose:** Repeated load/unload test for stable TLS module ID reuse and TLS symbol behavior.
- **Key symbols/config:** Peeks `((struct link_map*)h)->l_tls_modid`.
- **Dependencies/integration:** Uses private loader struct fields.
- **Risks/study notes:** “Dirty test code” intentionally depends on internal ABI.

### `sources/base-system/glibc/elf/tst-tls7.c`
- **Purpose:** Similar modid stability test for `tst-tlsmod3.so`.
- **Key symbols/config:** Repeats 10 `dlopen` cycles, checks `l_tls_modid`.
- **Dependencies/integration:** Calls `in_dso2`.
- **Risks/study notes:** Internal-field dependency as above.

### `sources/base-system/glibc/elf/tst-tls8.c`
- **Purpose:** Multi-module open/close ordering test with TLS modid reuse and value checks.
- **Key symbols/config:** Opens mod3/mod4 twice per round with reverse close order second time.
- **Dependencies/integration:** Uses `$ORIGIN` and link_map internals.
- **Risks/study notes:** Contains likely copy/paste modid check against `h1` where `h2` intended; still useful as stress path.

### `sources/base-system/glibc/elf/tst-tls9-static.c`
- **Purpose:** Static wrapper for `tst-tls9.c`.
- **Integration role:** Static coverage.
- **Risks/study notes:** Same semantics as included file.

### `sources/base-system/glibc/elf/tst-tls9.c`
- **Purpose:** Smoke test opening two TLS modules and closing them.
- **Key symbols/config:** `tst-tlsmod5.so`, `tst-tlsmod6.so`.
- **Dependencies/integration:** Basic loader/TLS init path.
- **Risks/study notes:** Minimal but catches outright load failures.

### `sources/base-system/glibc/elf/tst-tls_tp_offset.c`
- **Purpose:** Validates compile-time `TLS_TP_OFFSET` against runtime addresses/offsets.
- **Key symbols/config:** Uses `__thread_pointer()`, `THREAD_SELF`, `_r_debug.r_map->l_tls_offset`.
- **Dependencies/integration:** Requires internal TLS headers.
- **Risks/study notes:** Architecture-layout sensitive; handles both pre/post-`struct pthread` TLS placement.

### `sources/base-system/glibc/elf/tst-tlsalign-extern-static.c`
- **Purpose:** Static wrapper for extern-defined TLS alignment test.
- **Integration role:** Includes `tst-tlsalign-extern.c`.
- **Risks/study notes:** Build-mode variant.

### `sources/base-system/glibc/elf/tst-tlsalign-extern.c`
- **Purpose:** Reproduces large TLS alignment test using external variable definitions (BZ18383 case).
- **Key symbols/config:** Checks alignments 4/16/4096 and expected initial values.
- **Dependencies/integration:** Depends on `tst-tlsalign-vars.c`.
- **Risks/study notes:** Specifically targets codegen/assembler-path differences from same-TU case.

### `sources/base-system/glibc/elf/tst-tlsalign-lib.c`
- **Purpose:** DSO-side TLS variables with varied alignment.
- **Key symbols/config:** `mod_tdata*`/`mod_tbss*` with 0x10/0x1000 attributes.
- **Dependencies/integration:** Referenced by `tst-tlsalign.c` (non-`NO_LIB` mode).
- **Risks/study notes:** Confirms alignment across shared-object TLS blocks.

### `sources/base-system/glibc/elf/tst-tlsalign-static.c`
- **Purpose:** Static/no-lib variant of TLS alignment test.
- **Key symbols/config:** `#define NO_LIB` then include `tst-tlsalign.c`.
- **Dependencies/integration:** Excludes DSO variables.
- **Risks/study notes:** Isolates executable TLS layout.

### `sources/base-system/glibc/elf/tst-tlsalign-vars.c`
- **Purpose:** External TLS variable definitions for extern-case alignment test.
- **Key symbols/config:** Declares aligned vars; includes `unused()` to influence emission order.
- **Dependencies/integration:** Used by `tst-tlsalign-extern.c` and tls22 var remap trick.
- **Risks/study notes:** Ordering comment indicates compiler behavior sensitivity.

### `sources/base-system/glibc/elf/tst-tlsalign.c`
- **Purpose:** Core large-alignment TLS test (exe vars and optional DSO vars).
- **Key symbols/config:** `test_one` checks alignment + initial value.
- **Dependencies/integration:** Optional external module vars gated by `NO_LIB`.
- **Risks/study notes:** Valuable for loader and compiler TLS alignment regressions.

### `sources/base-system/glibc/elf/tst-tlsgap-mod0.c`
- **Purpose:** Small TLS module for modid-gap reuse test.
- **Key symbols/config:** `__thread int tls0`, accessor `f0`.
- **Dependencies/integration:** Loaded by `tst-tlsgap.c`.
- **Risks/study notes:** Simple baseline module.

### `sources/base-system/glibc/elf/tst-tlsgap-mod1.c`
- **Purpose:** Large TLS module to force dynamic TLS path.
- **Key symbols/config:** `tls1[100]` size comment tied to optional_static_tls.
- **Dependencies/integration:** Critical for bug 29039 scenario.
- **Risks/study notes:** Size threshold assumption may vary if tunables change.

### `sources/base-system/glibc/elf/tst-tlsgap-mod2.c`
- **Purpose:** Additional small TLS module in gap test.
- **Key symbols/config:** `tls2`, accessor `f2`.
- **Dependencies/integration:** Supports sequence creating/reusing modid gaps.
- **Risks/study notes:** Used to perturb generation/modid state.

### `sources/base-system/glibc/elf/tst-tlsgap.c`
- **Purpose:** Regression test for TLS modid gap reuse bug 29039.
- **Key symbols/config:** Open/close sequence creates modid gap; thread accesses reloaded module TLS.
- **Dependencies/integration:** Uses mod0/1/2 DSOs and support wrappers.
- **Risks/study notes:** Relies on subtle DTV generation/update behavior; high regression sensitivity.

### `sources/base-system/glibc/elf/tst-tlsmod1.c`
- **Purpose:** DSO helper for TLS model cross-checks (`IE` plus `GD/TLSDESC`).
- **Key symbols/config:** `foo/bar` + extern `baz`; validates sums/values.
- **Dependencies/integration:** Called from main TLS tests.
- **Risks/study notes:** Includes asm barrier to force expected codegen path.

### `sources/base-system/glibc/elf/tst-tlsmod10.c`
- **Purpose:** Alias build of tlsmod8 implementation.
- **Integration role:** Includes `tst-tlsmod8.c`.
- **Risks/study notes:** Reuse for alternative linking scenarios.

### `sources/base-system/glibc/elf/tst-tlsmod11.c`
- **Purpose:** Defines TLS structs `a1/a2` for tls10 family.
- **Dependencies/integration:** Used by check modules/tests.
- **Risks/study notes:** Initial values are asserted elsewhere.

### `sources/base-system/glibc/elf/tst-tlsmod12.c`
- **Purpose:** Validates imported TLS vars (`a1/a2`) from another module.
- **Key symbols/config:** `a2` forced `initial-exec`.
- **Dependencies/integration:** Called as `check1`.
- **Risks/study notes:** Ensures cross-DSO model-specific access works.

### `sources/base-system/glibc/elf/tst-tlsmod13.c`
- **Purpose:** IE TLS provider for unload/tls13 tests.
- **Key symbols/config:** `__thread int a[2]`, `foo`.
- **Dependencies/integration:** Used by mod13a.
- **Risks/study notes:** Accesses static TLS in repeated load cycles.

### `sources/base-system/glibc/elf/tst-tlsmod13a.c`
- **Purpose:** Secondary IE TLS module depending on `foo`.
- **Key symbols/config:** `b[2]`, `bar = foo()+b[0]`.
- **Dependencies/integration:** Target of repeated `dlopen`/`dlclose`.
- **Risks/study notes:** Exercises combined static TLS/dependency unload path.

### `sources/base-system/glibc/elf/tst-tlsmod14a.c`
- **Purpose:** DSO function checking 4096 alignment of TLS and regular static var.
- **Key symbols/config:** `FCT` macro for function name reuse.
- **Dependencies/integration:** Used by main tls14 and mod14b include variant.
- **Risks/study notes:** Useful for inter-DSO alignment validation.

### `sources/base-system/glibc/elf/tst-tlsmod14b.c`
- **Purpose:** Second function variant (`in_dso2`) via include trick.
- **Integration role:** Compiles same logic as mod14a with different symbol.
- **Risks/study notes:** Ensures consistency across multiple DSOs.

### `sources/base-system/glibc/elf/tst-tlsmod15a.c`
- **Purpose:** Intentionally bad module referencing undefined symbol.
- **Dependencies/integration:** Should fail in tls15 test.
- **Risks/study notes:** Must stay unresolved for negative-path check.

### `sources/base-system/glibc/elf/tst-tlsmod15b.c`
- **Purpose:** Valid module with IE TLS variable and accessor.
- **Dependencies/integration:** Success case in tls15.
- **Risks/study notes:** Contrasts with failing mod15a.

### `sources/base-system/glibc/elf/tst-tlsmod16a.c`
- **Purpose:** Defines TLS variable `tlsvar` for conflict test.
- **Integration role:** Loaded before IE consumer.
- **Risks/study notes:** Model assignment outcome affects tls16 result path.

### `sources/base-system/glibc/elf/tst-tlsmod16b.c`
- **Purpose:** IE TLS reference to external `tlsvar`.
- **Key symbols/config:** `in_dso` returns `&tlsvar`.
- **Dependencies/integration:** Loaded after mod16a.
- **Risks/study notes:** Designed to expose static-vs-dynamic TLS incompatibility.

### `sources/base-system/glibc/elf/tst-tlsmod17a.c`
- **Purpose:** Parameterized TLS module returning pass/fail for one TLS var.
- **Key symbols/config:** Macro `N`, `vN`, function `tlsmod17aN`.
- **Dependencies/integration:** Aggregated by `tst-tlsmod17b`.
- **Risks/study notes:** asm barrier prevents compiler null-assumption optimization.

### `sources/base-system/glibc/elf/tst-tlsmod17b.c`
- **Purpose:** Aggregator calling many `tlsmod17aN` checks.
- **Key symbols/config:** Macro-generated externs and call list.
- **Dependencies/integration:** Invoked by `tst-tls17.c`.
- **Risks/study notes:** Missing one index in macro list is intentional/historical; check list integrity when modifying.

### `sources/base-system/glibc/elf/tst-tlsmod18a.c`
- **Purpose:** Parameterized simple TLS validity function for many-module load test.
- **Key symbols/config:** static TLS `var=4`, function `test`.
- **Dependencies/integration:** Instantiated as 20 DSOs.
- **Risks/study notes:** Detects per-module TLS pointer/value corruption.

### `sources/base-system/glibc/elf/tst-tlsmod2.c`
- **Purpose:** Core DSO exposing TLS var `foo` and checker `in_dso`.
- **Key symbols/config:** Compares caller-passed pointer/value, sets `foo=16`.
- **Dependencies/integration:** Used by tls4/5/6/dlinfo tests.
- **Risks/study notes:** Exercises repeated dlsym address stability.

### `sources/base-system/glibc/elf/tst-tlsmod3.c`
- **Purpose:** DSO combining external TLS `foo` and local TLS `comm_n` state progression.
- **Key symbols/config:** `in_dso2` increments static `n`, sync-checks with TLS `comm_n`.
- **Dependencies/integration:** Calls `in_dso` from tlsmod2.
- **Risks/study notes:** Tests TLS + static state interactions across repeated loads.

### `sources/base-system/glibc/elf/tst-tlsmod4.c`
- **Purpose:** Parallel of tlsmod2 but for TLS var `baz`.
- **Dependencies/integration:** Used by `tst-tls8.c`.
- **Risks/study notes:** Supports multi-module order/load tests.

### `sources/base-system/glibc/elf/tst-tlsmod5.c`
- **Purpose:** Minimal TLS-only module (`foo`).
- **Integration role:** Used by tls9.
- **Risks/study notes:** Smoke-level dependency.

### `sources/base-system/glibc/elf/tst-tlsmod6.c`
- **Purpose:** Minimal TLS-only module (`bar`).
- **Integration role:** Used by tls9.
- **Risks/study notes:** Complements mod5 load pair.

### `sources/base-system/glibc/elf/tst-tlsmod7.c`
- **Purpose:** Main complex provider for tls10 family with mixed TLS models and local/global vars.
- **Key symbols/config:** defines `a1..a4`, locals, `check1`, accessors `f1a..f6a`, value funcs `f1b..f6b`.
- **Dependencies/integration:** Cross-checked by tls10/11.
- **Risks/study notes:** Strongly coupled expected constants across many tests.

### `sources/base-system/glibc/elf/tst-tlsmod8.c`
- **Purpose:** Secondary provider for tls10 family.
- **Key symbols/config:** defines `a2/a4`, locals, `check2`, accessors `f7a..f10a`.
- **Dependencies/integration:** Paired with mod7/mod9/mod10.
- **Risks/study notes:** Mixed visibility and IE model coverage.

### `sources/base-system/glibc/elf/tst-tlsmod9.c`
- **Purpose:** Variant provider using extern IE reference `a4`.
- **Key symbols/config:** `check1` includes external `a2/a4` assumptions.
- **Dependencies/integration:** Alternative linkage path for tls10 family.
- **Risks/study notes:** Cross-DSO extern IE path is subtle.

### `sources/base-system/glibc/elf/tst-trace1.exp`
- **Purpose:** Expected dependency trace baseline (which libs are direct).
- **Key symbols/config:** Lines `name flag` (1 direct, 0 indirect).
- **Dependencies/integration:** Compared by trace tests.
- **Risks/study notes:** Sensitive to link dependency graph changes.

### `sources/base-system/glibc/elf/tst-trace2.exp`
- **Purpose:** Expected trace for scenario 2.
- **Integration role:** Golden output file.
- **Risks/study notes:** Must track intentional link-graph changes.

### `sources/base-system/glibc/elf/tst-trace3.exp`
- **Purpose:** Expected trace for scenario 3.
- **Integration role:** Golden output.
- **Risks/study notes:** Same as above.

### `sources/base-system/glibc/elf/tst-trace4.exp`
- **Purpose:** Expected trace for scenario 4.
- **Integration role:** Golden output.
- **Risks/study notes:** Same as above.

### `sources/base-system/glibc/elf/tst-trace5.exp`
- **Purpose:** Expected trace for scenario 5.
- **Integration role:** Golden output.
- **Risks/study notes:** Same as above.

### `sources/base-system/glibc/elf/tst-tunables-enable_secure-env.c`
- **Purpose:** Ensures `enable_secure` filtering survives env-var removal/re-exec without assertions.
- **Key symbols/config:** Respawns with `--restart`; verifies `GLIBC_TUNABLES`/`LD_BIND_NOW` stripped; optional auxv invariants.
- **Dependencies/integration:** Uses `support_capture_subprogram`.
- **Risks/study notes:** Linux auxv checks conditional; argument counting is strict.

### `sources/base-system/glibc/elf/tst-tunables-enable_secure.c`
- **Purpose:** Matrix test for tunables parsing when `glibc.rtld.enable_secure` is set/unset.
- **Key symbols/config:** Table-driven env combinations and expected `malloc.check`/`enable_secure`.
- **Dependencies/integration:** Requires internal tunables headers/macros.
- **Risks/study notes:** Many precedence rules encoded; easy to break with parser changes.

### `sources/base-system/glibc/elf/tst-tunables.c`
- **Purpose:** Broad parser/validation/precedence tests for `GLIBC_TUNABLES` and aliases.
- **Key symbols/config:** Huge table: malformed keys/values, ranges, duplicates, aliases.
- **Dependencies/integration:** Respawn-based verification via internal tunables getters.
- **Risks/study notes:** Contains typoed comments/strings but intentional malformed cases; high regression coverage.

### `sources/base-system/glibc/elf/tst-unique1.c`
- **Purpose:** Tests GNU unique object coalescing across DSOs and reload/reorder cycles.
- **Key symbols/config:** `f1` returns address of unique `var`, `f2` validates same address/value.
- **Dependencies/integration:** Uses `tst-unique1mod1/2`.
- **Risks/study notes:** Includes mmap perturbation to change load addresses.

### `sources/base-system/glibc/elf/tst-unique1mod1.c`
- **Purpose:** Defines `%gnu_unique_object` `var` and returns its address.
- **Key symbols/config:** Inline asm emits symbol type.
- **Dependencies/integration:** Called by unique1 main.
- **Risks/study notes:** Asm syntax/toolchain support required.

### `sources/base-system/glibc/elf/tst-unique1mod2.c`
- **Purpose:** Second DSO defining same GNU-unique symbol and comparator function.
- **Key symbols/config:** `f(int *p)` checks `&var==p && *p==1`.
- **Dependencies/integration:** Validates coalescing with mod1.
- **Risks/study notes:** Fails if uniqueness semantics regress.

### `sources/base-system/glibc/elf/tst-unique2.c`
- **Purpose:** Tests GNU unique object across main program + loaded DSO.
- **Key symbols/config:** global `var` in main, DSO function checks pointer/value.
- **Dependencies/integration:** Uses `tst-unique2mod1/2`.
- **Risks/study notes:** Confirms unique symbol unification beyond DSO-DSO.

### `sources/base-system/glibc/elf/tst-unique2mod1.c`
- **Purpose:** Defines GNU-unique `var` for main linkage.
- **Integration role:** Provides symbol instance in initial link set.
- **Risks/study notes:** No code, symbol metadata only.

### `sources/base-system/glibc/elf/tst-unique2mod2.c`
- **Purpose:** DSO consumer of GNU-unique `var`.
- **Key symbols/config:** `f` compares pointer and value.
- **Dependencies/integration:** Called by unique2.
- **Risks/study notes:** Detects unique symbol mismatch across load boundaries.

### `sources/base-system/glibc/elf/tst-unique3.cc`
- **Purpose:** C++ template static member uniqueness/interposition test across executable and DSOs.
- **Key symbols/config:** `S<char>::i`, `in_lib`, `in_lib2` sequence checks 1->2->3 progression.
- **Dependencies/integration:** Uses `dlopen` on `tst-unique3lib2.so`.
- **Risks/study notes:** Sensitive to C++ ABI/template instantiation/linkage rules.

### `sources/base-system/glibc/elf/tst-unique3.h`
- **Purpose:** Declares template `S<T>` and `in_lib`.
- **Integration role:** Shared interface for unique3 files.
- **Risks/study notes:** Minimal header, central type contract.

### `sources/base-system/glibc/elf/tst-unique3lib.cc`
- **Purpose:** Defines template static `S<T>::i=1` and tests increment in DSO context.
- **Dependencies/integration:** Called from main unique3 test.
- **Risks/study notes:** Demonstrates persistent shared template static state.

### `sources/base-system/glibc/elf/tst-unique3lib2.cc`
- **Purpose:** Second DSO check that sees updated `S<char>::i==3`.
- **Key symbols/config:** `extern "C" in_lib2`.
- **Dependencies/integration:** Dynamically loaded late by main.
- **Risks/study notes:** Confirms cross-DSO unified template state.

### `sources/base-system/glibc/elf/tst-unique4.cc`
- **Purpose:** C++ test with many template specializations and const static member.
- **Key symbols/config:** Reads `S<1..24>::i`, checks `S<1>::j==-1`.
- **Dependencies/integration:** Extern template declarations matched by lib definitions.
- **Risks/study notes:** Regression guard for template static symbol resolution at scale.

### `sources/base-system/glibc/elf/tst-unique4.h`
- **Purpose:** Template declaration for unique4 suite.
- **Key symbols/config:** `static int i; static const int j;`.
- **Dependencies/integration:** Shared by exe/lib.
- **Risks/study notes:** ABI consistency required.

### `sources/base-system/glibc/elf/tst-unique4lib.cc`
- **Purpose:** Defines 24 `S<N>::i` specializations and `S<1>::j`.
- **Dependencies/integration:** Provider for unique4 executable.
- **Risks/study notes:** Missing specialization would fail initialization checks.

### `sources/base-system/glibc/elf/tst-unwind-ctor-lib.c`
- **Purpose:** Constructor-time `_Unwind_Backtrace` smoke test.
- **Key symbols/config:** `alarm(20)` to catch infinite unwind loop.
- **Dependencies/integration:** Loaded by `tst-unwind-ctor`.
- **Risks/study notes:** Constructor context avoids test-driver infrastructure.

### `sources/base-system/glibc/elf/tst-unwind-ctor.c`
- **Purpose:** Harness that loads/calls into ctor-test DSO.
- **Key symbols/config:** `main` calls `dummy()`.
- **Dependencies/integration:** Real test runs in DSO constructor.
- **Risks/study notes:** Minimal wrapper.

### `sources/base-system/glibc/elf/tst-unwind-main.c`
- **Purpose:** Tests unwinding through `main` / thread start routine.
- **Key symbols/config:** `_Unwind_Backtrace` in `func`; optional pthread path.
- **Dependencies/integration:** Uses `DEFAULT_TIMEOUT`.
- **Risks/study notes:** Built with unwind tables end-to-end requirement.

### `sources/base-system/glibc/elf/tst-valgrind-smoke.sh`
- **Purpose:** Runs valgrind smoke checks with system and newly built loader.
- **Key symbols/config:** Skips (77) if valgrind/system-rtld validation unavailable.
- **Dependencies/integration:** Executes `test_prog` under built `ld.so`.
- **Risks/study notes:** Environment-sensitive; uses shell-embedded command strings.

### `sources/base-system/glibc/elf/tst-version-hash-zero-linkmod.c`
- **Purpose:** Stub link module for zero-hash version test with intentionally different version script.
- **Dependencies/integration:** Includes base mod source; version set by map.
- **Risks/study notes:** Runtime mismatch is intentional to force relocation failure path.

### `sources/base-system/glibc/elf/tst-version-hash-zero-linkmod.map`
- **Purpose:** Assigns `global_variable` to `OTHER_VERSION`.
- **Integration role:** Creates deliberate version discrepancy.
- **Risks/study notes:** Essential for negative relocation test.

### `sources/base-system/glibc/elf/tst-version-hash-zero-mod.c`
- **Purpose:** Defines `global_variable` whose version is controlled by map file.
- **Dependencies/integration:** Base provider for hash-zero version string scenario.
- **Risks/study notes:** Symbol itself trivial; version metadata is test focus.

### `sources/base-system/glibc/elf/tst-version-hash-zero-mod.map`
- **Purpose:** Creates version node `PPPPPPPPPPPP` (hash zero) exporting `global_variable`.
- **Dependencies/integration:** Also defines `OTHER_VERSION` node for initial checks.
- **Risks/study notes:** Validates loader handling of version-hash zero edge case.

### `sources/base-system/glibc/elf/tst-version-hash-zero-refmod.c`
- **Purpose:** Module referencing `global_variable@@OTHER_VERSION` via link stub.
- **Dependencies/integration:** Expected to fail at runtime against provider exposing only hash-zero version.
- **Risks/study notes:** Drives relocation failure diagnostics.

### `sources/base-system/glibc/elf/tst-version-hash-zero.c`
- **Purpose:** Regression test for bug 29190 (zero version hash should not match arbitrary version; no crash).
- **Key symbols/config:** `xdlvsym` success for `PPPP...`; `dlvsym`/`dlopen` failure checks for `OTHER_VERSION`.
- **Dependencies/integration:** Loads mod and refmod variants.
- **Risks/study notes:** Error-message substring match is strict.

### `sources/base-system/glibc/elf/unload.c`
- **Purpose:** Verifies actual object unmapping/reinitialization behavior across `dlclose`.
- **Key symbols/config:** Prints link map `lt_loaded`; checks `testdat` reset after reload.
- **Dependencies/integration:** Uses `unloadmod.so`.
- **Risks/study notes:** Relies on glibc-specific unloading expectations (not POSIX-required generally).

### `sources/base-system/glibc/elf/unload2.c`
- **Purpose:** Tests refcounted unload ordering and dependency survival.
- **Key symbols/config:** Multiple handles to same DSO plus dependent module, call `foo` after partial unload.
- **Dependencies/integration:** `unload2mod.so`, `unload2dep.so`.
- **Risks/study notes:** Uses `_r_debug` link_map iteration for diagnostics.

### `sources/base-system/glibc/elf/unload2dep.c`
- **Purpose:** Defines `foo` for dependency module.
- **Integration role:** Target function called after unload sequencing.
- **Risks/study notes:** Minimal provider.

### `sources/base-system/glibc/elf/unload2mod.c`
- **Purpose:** Module referencing `foo` through `bar`.
- **Integration role:** Creates dependency edge for unload2.
- **Risks/study notes:** Simple relocation dependency test.

### `sources/base-system/glibc/elf/unload3.c`
- **Purpose:** Tests unload/reload behavior with global modules and later functional call path.
- **Key symbols/config:** Opens mod1/2 then mod3/4; calls `bar(16)==24`.
- **Dependencies/integration:** Works with unload3mod* chain.
- **Risks/study notes:** Ensures stale relocation state not retained incorrectly.

### `sources/base-system/glibc/elf/unload3mod1.c`
- **Purpose:** Dummy global symbol module.
- **Integration role:** Loader state perturbation in unload3/5.
- **Risks/study notes:** Placeholder only.

### `sources/base-system/glibc/elf/unload3mod2.c`
- **Purpose:** Second dummy perturbation module.
- **Integration role:** Paired with mod1 for preloading/unloading.
- **Risks/study notes:** Placeholder.

### `sources/base-system/glibc/elf/unload3mod3.c`
- **Purpose:** Defines `foo(x)=x*2` with prints.
- **Dependencies/integration:** Called from mod4 `bar`.
- **Risks/study notes:** Diagnostic output helps ordering trace.

### `sources/base-system/glibc/elf/unload3mod4.c`
- **Purpose:** Defines `bar` calling `foo` from mod3.
- **Key symbols/config:** `bar` subtracts 4 then doubles via `foo`.
- **Dependencies/integration:** Target function in unload3/5.
- **Risks/study notes:** Verifies relocations after prior unload churn.

### `sources/base-system/glibc/elf/unload4.c`
- **Purpose:** Tests unload/reload and symbol resolution under heap perturbation.
- **Key symbols/config:** Optional `mallopt(M_PERTURB)`, runs function expectations across two module families.
- **Dependencies/integration:** `unload4mod1` and `unload4mod3`.
- **Risks/study notes:** Perturbed allocator helps expose UAF/initialization bugs.

### `sources/base-system/glibc/elf/unload4mod1.c`
- **Purpose:** `foo` calls external `bar`, adds 2.
- **Dependencies/integration:** `bar` comes from other module in unload4 setup.
- **Risks/study notes:** Part of inter-DSO call chain.

### `sources/base-system/glibc/elf/unload4mod2.c`
- **Purpose:** Provides `baz(x)=x*4`.
- **Integration role:** Linked into unload4 call graph.
- **Risks/study notes:** Should be selected over aborting alternative when resolution is correct.

### `sources/base-system/glibc/elf/unload4mod3.c`
- **Purpose:** Independent function chain `mod3fn2 -> mod3fn1`.
- **Dependencies/integration:** Second phase of unload4 test.
- **Risks/study notes:** Validates clean symbol state after previous unload.

### `sources/base-system/glibc/elf/unload4mod4.c`
- **Purpose:** Alternate provider where `baz` aborts; `bar` calls it.
- **Integration role:** Negative guard path if wrong symbol binding chosen.
- **Risks/study notes:** Abort indicates incorrect resolution/unload behavior.

### `sources/base-system/glibc/elf/unload5.c`
- **Purpose:** Variant of unload3 adding extra pre-open of mod4 before unload cycle.
- **Dependencies/integration:** Same mod3/mod4 functional check.
- **Risks/study notes:** Stresses global-scope symbol table state persistence.

### `sources/base-system/glibc/elf/unload6.c`
- **Purpose:** Exercises recursive constructor/destructor dlopen/dlclose cycle via nested modules.
- **Key symbols/config:** Calls `foo(16)` from mod1 expecting 24.
- **Dependencies/integration:** mod1 opens/closes mod2; mod2 ctor opens mod3; mod3 ctor reopens mod1.
- **Risks/study notes:** Targets deadlock/refcount edge cases in recursive loading.

### `sources/base-system/glibc/elf/unload6mod1.c`
- **Purpose:** Opens and closes mod2 inside exported function.
- **Dependencies/integration:** Entry point for unload6 recursion test.
- **Risks/study notes:** Ensures runtime handles nested loader operations.

### `sources/base-system/glibc/elf/unload6mod2.c`
- **Purpose:** Constructor opens mod3; destructor closes it.
- **Dependencies/integration:** Middle layer of recursive cycle.
- **Risks/study notes:** Uses `_exit(1)` in ctor on failure to avoid inconsistent state.

### `sources/base-system/glibc/elf/unload6mod3.c`
- **Purpose:** Constructor opens mod1; destructor closes it.
- **Dependencies/integration:** Completes cyclic dependency chain.
- **Risks/study notes:** Critical for recursion/refcount correctness under ctor/dtor context.

### `sources/base-system/glibc/elf/unload7.c`
- **Purpose:** Ensures failed `dlsym(RTLD_DEFAULT, nonexistent)` behavior remains correct across unrelated load/unload.
- **Key symbols/config:** Calls function from mod1 before/after loading mod2.
- **Dependencies/integration:** `$ORIGIN` modules.
- **Risks/study notes:** Detects symbol-cache corruption after unload events.

### `sources/base-system/glibc/elf/unload7mod1.c`
- **Purpose:** Checks that lookup of nonexistent symbol returns `NULL`.
- **Dependencies/integration:** Invoked by unload7.
- **Risks/study notes:** Inverted return convention (`1` success) is intentional in caller logic.

### `sources/base-system/glibc/elf/unload7mod2.c`
- **Purpose:** Dummy module used to perturb loader state.
- **Integration role:** Load/unload side effect only.
- **Risks/study notes:** No behavior.

### `sources/base-system/glibc/elf/unload8.c`
- **Purpose:** Tests unload interactions with `atexit` registration and re-entrant dlopen in callback chain.
- **Key symbols/config:** Loads `unload8mod1` + temporary mod1x, then calls `mod1`.
- **Dependencies/integration:** mod1 -> mod2 -> mod3 chain.
- **Risks/study notes:** Catches finalization-order and unloading hazards.

### `sources/base-system/glibc/elf/unload8mod1.c`
- **Purpose:** `mod1` forwards to `mod2`.
- **Integration role:** Chain start.
- **Risks/study notes:** Minimal relay.

### `sources/base-system/glibc/elf/unload8mod1x.c`
- **Purpose:** Dummy sibling module.
- **Integration role:** Extra load/unload perturbation.
- **Risks/study notes:** No logic.

### `sources/base-system/glibc/elf/unload8mod2.c`
- **Purpose:** `mod2` forwards to `mod3`.
- **Integration role:** Middle chain module.
- **Risks/study notes:** No direct checks.

### `sources/base-system/glibc/elf/unload8mod3.c`
- **Purpose:** Registers `atexit` callback and performs `dlopen` inside `mod3`.
- **Key symbols/config:** `mod3_fini` calls `mod3_fini2`; `atexit(mod3_fini)`.
- **Dependencies/integration:** Opens `unload8mod2.so`.
- **Risks/study notes:** Exercises teardown with callbacks touching module code.

### `sources/base-system/glibc/elf/unloadmod.c`
- **Purpose:** Data-only module for unload test (`testdat` global).
- **Integration role:** State reset sentinel across unload/reload.
- **Risks/study notes:** Used to detect true unmapping/reinit.

### `sources/base-system/glibc/elf/valgrind-test.c`
- **Purpose:** Non-trivial runtime smoke payload for valgrind compatibility.
- **Key symbols/config:** Locale/textdomain setup, prints binary/ld.so paths.
- **Dependencies/integration:** Invoked by `tst-valgrind-smoke.sh`.
- **Risks/study notes:** Touches i18n/path/loading paths known to expose valgrind issues.

### `sources/base-system/glibc/elf/vismain.c`
- **Purpose:** Comprehensive `.protected` symbol/function/variable visibility and interposition test across main + DSOs (+preload interceptor).
- **Key symbols/config:** Many checks on pointer identity vs call results for `protlocal`, `protinmod`, `protitcpt` and variable counterparts.
- **Dependencies/integration:** Uses `vismod.h` interface; requires PIE build to avoid copy reloc issues (noted in comment).
- **Risks/study notes:** Some checks intentionally commented (`XXX`) due known unresolved behavior; very ABI/linker-sensitive.

### `sources/base-system/glibc/elf/vismod.h`
- **Purpose:** Shared declarations for visibility test modules.
- **Key symbols/config:** Accessor/caller APIs for each symbol family.
- **Dependencies/integration:** Included by vismain and vismod1/2/3.
- **Risks/study notes:** Interface completeness is required for linkage matrix.

### `sources/base-system/glibc/elf/vismod1.c`
- **Purpose:** First DSO defining `.protected` symbols/functions/variables and accessor wrappers.
- **Key symbols/config:** `asm(".protected ...")` on multiple symbols.
- **Dependencies/integration:** Supplies one side of visibility comparisons.
- **Risks/study notes:** Protected semantics differ from default interposition; core to test intent.

### `sources/base-system/glibc/elf/vismod2.c`
- **Purpose:** Second DSO with different protected symbol values; also contains aborting stubs that must never be called.
- **Key symbols/config:** Similar accessor set as mod1; `callitcpt3/getitcpt3/getvaritcpt3` abort.
- **Dependencies/integration:** Counterpart in pointer-identity and dispatch tests.
- **Risks/study notes:** Abort paths catch incorrect resolver/interposition routing.

### `sources/base-system/glibc/elf/vismod3.c`
- **Purpose:** Interceptor DSO for `protitcpt` symbol and variable.
- **Key symbols/config:** Defines protected `protitcpt`, `callitcpt3`, `getitcpt3`, `getvaritcpt3`.
- **Dependencies/integration:** Preload/interception role in vismain scenario.
- **Risks/study notes:** Validates controlled interception even with protected symbols.

