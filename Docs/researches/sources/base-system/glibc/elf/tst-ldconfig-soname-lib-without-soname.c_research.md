# Research: sources/base-system/glibc/elf/tst-ldconfig-soname-lib-without-soname.c

Source group: `group-002280-e4fe6b1a8ca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/elf/tst-dlsym-error.c`
- **Purpose & integration:** Validates `dlsym`/`dlvsym` failure reporting format and `dlerror` consumption semantics across `RTLD_DEFAULT`, `RTLD_NEXT`, and explicit `dlopen(LIBC_SO)` handles.
- **Symbols/config/deps/risks/study:** Core helpers `test_one`, `test_handles`, `dlvsym_*`; checks suffix variants for missing version and `GLIBC_PRIVATE`; depends on `dlfcn` and `support/test-driver.c`; brittle if error text format changes.

## `sources/base-system/glibc/elf/tst-dst-needed-leaf-mod.c`
- **Purpose & integration:** Minimal leaf DSO used by DST/`DT_NEEDED` stack-depth regression chain.
- **Symbols/config/deps/risks/study:** Only `tst_dst_needed_leaf_dummy`; behavior is link-time metadata (SONAME tokens), not runtime logic; useful anchor when inspecting test link scripts.

## `sources/base-system/glibc/elf/tst-dst-needed-minstack.c`
- **Purpose & integration:** Reproduces deep-path `$DST` expansion during `dlopen` on a `PTHREAD_STACK_MIN` thread to ensure failure path avoids stack overflow.
- **Symbols/config/deps/risks/study:** `build_deep_directory`, `do_prepare`, `minstack_thread`; uses support temp/copy/thread wrappers; expected `dlopen` failure is success criterion; path-length assumptions are intentional.

## `sources/base-system/glibc/elf/tst-dst-needed-wrap-mod.c`
- **Purpose & integration:** Wrapper DSO carrying `DT_NEEDED` entry that references the DST-heavy leaf SONAME.
- **Symbols/config/deps/risks/study:** Only dummy symbol; runtime behavior comes from ELF metadata, so source is intentionally trivial.

## `sources/base-system/glibc/elf/tst-dst-static.c`
- **Purpose & integration:** Static-binary smoke test for loader-side DST expansion paths (`_dl_init_paths` area) during startup.
- **Symbols/config/deps/risks/study:** `main` returns 0; crash-before-main is the failure mode being tested; comments contain typos (`carsh`, `dl-loac`) but intent is clear.

## `sources/base-system/glibc/elf/tst-env-setuid-static.c`
- **Purpose & integration:** Static variant of setuid env-filter test by defining `PROFILE_LIB` then including shared harness.
- **Symbols/config/deps/risks/study:** Pure compile-time specialization via include; behavior inherited from `tst-env-setuid.c`.

## `sources/base-system/glibc/elf/tst-env-setuid-tunables.c`
- **Purpose & integration:** Verifies `GLIBC_TUNABLES` is ignored under secure execution (`AT_SECURE`/SGID), and tunable runtime values remain defaults.
- **Symbols/config/deps/risks/study:** Uses `TUNABLE_GET_FULL`, `support_capture_subprogram_self_sgid`; table-driven malformed/duplicate strings; sensitive to nosuid mounts and tunable default changes.

## `sources/base-system/glibc/elf/tst-env-setuid.c`
- **Purpose & integration:** Canonical secure-exec env sanitization test for `unsecvars`-style variables, including `LD_PROFILE`/`LD_DEBUG_OUTPUT` side effects.
- **Symbols/config/deps/risks/study:** `filtered_envvars`, `unfiltered_envvars`, SGID child path; checks profile/debug files not created; depends on hardcoded-path test mode for dynamic loader branch.

## `sources/base-system/glibc/elf/tst-execstack-mod.c`
- **Purpose & integration:** DSO that actively requires executable stack via nested-function trampoline and callback.
- **Symbols/config/deps/risks/study:** `tryme`, `callme`; success if trampoline executes and sets local flag; GCC nested-functions dependency is architecture/toolchain sensitive.

## `sources/base-system/glibc/elf/tst-execstack-needed.c`
- **Purpose & integration:** Ensures loading a needed execstack DSO makes current and newly grown stack executable.
- **Symbols/config/deps/risks/study:** Calls `tryme`, then `deeper` with ~1.1MB stack array; depends on `tst-execstack-mod.so`; tests runtime page permission propagation.

## `sources/base-system/glibc/elf/tst-execstack-prog-static-tunable.c`
- **Purpose & integration:** Static+tunable flavor by including `tst-execstack-prog-static.c`.
- **Symbols/config/deps/risks/study:** No standalone logic; link/run flags select semantics.

## `sources/base-system/glibc/elf/tst-execstack-prog-static.c`
- **Purpose & integration:** Static executable-stack variant by including shared `tst-execstack-prog.c`.
- **Symbols/config/deps/risks/study:** Behavior is inherited; useful for matrix coverage.

## `sources/base-system/glibc/elf/tst-execstack-prog.c`
- **Purpose & integration:** Execstack test where executable itself contains trampoline logic (`tst-execstack-mod.c` included directly).
- **Symbols/config/deps/risks/study:** `tryme`, `deeper`; validates deep stack growth remains executable; includes C file intentionally for same-object behavior.

## `sources/base-system/glibc/elf/tst-execstack-tunable.c`
- **Purpose & integration:** Tunables-enabled wrapper for main execstack test (`#include <tst-execstack.c>`).
- **Symbols/config/deps/risks/study:** No local logic; build system controls environment.

## `sources/base-system/glibc/elf/tst-execstack.c`
- **Purpose & integration:** Main executable-stack policy test across `dlopen`, threads, SELinux policy, and stack mapping stability.
- **Symbols/config/deps/risks/study:** Key gates: `DEFAULT_RWX_STACK`, `USE_PTHREADS`, `allow_execstack`; loads `tst-execstack(-threads)-mod.so`; expected pass/fail flips by ABI/SELinux configuration.

## `sources/base-system/glibc/elf/tst-filterobj-aux.c`
- **Purpose & integration:** Auxiliary filter object for symbol-resolution precedence testing.
- **Symbols/config/deps/risks/study:** `get_text` intentionally FAIL string; `get_text2` PASS fallback (not in filtee); validates resolver prefers filtee when available.

## `sources/base-system/glibc/elf/tst-filterobj-dlopen.c`
- **Purpose & integration:** Regression test (BZ#16272) for `dlopen` on filter object resolving symbols to filtee.
- **Symbols/config/deps/risks/study:** Uses `xdlopen/xdlsym` and `TEST_COMPARE_STRING` on `get_text`; depends on filter/filtee build metadata correctness.

## `sources/base-system/glibc/elf/tst-filterobj-filtee.c`
- **Purpose & integration:** Provides desired canonical implementation for filter redirection.
- **Symbols/config/deps/risks/study:** `get_text` returns `"Hello from filtee (PASS)"`; used by direct and dlopen filter tests.

## `sources/base-system/glibc/elf/tst-filterobj-filtee.h`
- **Purpose & integration:** Shared prototypes for filtee and auxiliary/filter objects.
- **Symbols/config/deps/risks/study:** Declares `get_text` and `get_text2`; ensures ABI consistency across participating DSOs/tests.

## `sources/base-system/glibc/elf/tst-filterobj-flt.c`
- **Purpose & integration:** Filter object containing a conflicting local implementation that should be bypassed.
- **Symbols/config/deps/risks/study:** `get_text` returns FAIL marker; resolution to this string indicates loader bug.

## `sources/base-system/glibc/elf/tst-filterobj.c`
- **Purpose & integration:** Non-`dlopen` variant checking filter resolution in normal linking path.
- **Symbols/config/deps/risks/study:** Calls `get_text` directly; PASS requires filtee string; complements `tst-filterobj-dlopen.c`.

## `sources/base-system/glibc/elf/tst-finilazyfailmod.c`
- **Purpose & integration:** Helper DSO for destructor-time lazy binding failure fatality test.
- **Symbols/config/deps/risks/study:** Destructor `fini` calls unresolved `undefined_function`; should terminate process with lookup error.

## `sources/base-system/glibc/elf/tst-getauxval-static.c`
- **Purpose & integration:** Verifies `getauxval` correctness from main static context and dynamically loaded module wrapper.
- **Symbols/config/deps/risks/study:** Finds first missing auxv type (`ENOENT`), compares `AT_RANDOM/HWCAP/HWCAP2`; uses `xdlopen` and function pointer cast safety.

## `sources/base-system/glibc/elf/tst-glibc-hwcaps-2-cache.c`
- **Purpose & integration:** Container wrapper running `ldconfig` then `tst-glibc-hwcaps-2` to exercise cache-based hwcaps selection.
- **Symbols/config/deps/risks/study:** Uses `support_capture_subprogram`; fails hard on `execv`; behavior delegated to sysdeps-specific test body.

## `sources/base-system/glibc/elf/tst-glibc-hwcaps-2-cache.script`
- **Purpose & integration:** Container setup script that installs ISA-level libraries into `glibc-hwcaps/x86-64-v{2,3}` hierarchy.
- **Symbols/config/deps/risks/study:** Uses `$B` (build) and `$L` (container root); correctness depends on file layout naming conventions.

## `sources/base-system/glibc/elf/tst-glibc-hwcaps-cache.c`
- **Purpose & integration:** Earlier wrapper variant using `system(ldconfig)` then exec of `tst-glibc-hwcaps`.
- **Symbols/config/deps/risks/study:** Similar role as `-2-cache`; less strict subprocess capture; integration test for `/etc/ld.so.cache` path.

## `sources/base-system/glibc/elf/tst-glibc-hwcaps-cache.script`
- **Purpose & integration:** Populates per-architecture hwcaps directories (power, z, x86-64) with marker DSO variants for precedence testing.
- **Symbols/config/deps/risks/study:** High data-setup density; wrong copy targets silently distort expectations; essential to interpret marker-return tests.

## `sources/base-system/glibc/elf/tst-glibc-hwcaps-mask.c`
- **Purpose & integration:** Validates `--glibc-hwcaps-mask` behavior by asserting baseline implementation selection (`marker1()==1`).
- **Symbols/config/deps/risks/study:** Minimal logic; depends on launcher passing mask options and marker library matrix.

## `sources/base-system/glibc/elf/tst-glibc-hwcaps-prepend-cache.c`
- **Purpose & integration:** Full lifecycle test for `--glibc-hwcaps-prepend` with cache updates and stale cache behavior via `dlopen`.
- **Symbols/config/deps/risks/study:** Installs/removes `libmarkermod1.so` variants, runs `ldconfig` between phases; explicitly documents current limitation after unlink without cache rebuild.

## `sources/base-system/glibc/elf/tst-glibc-hwcaps-prepend.c`
- **Purpose & integration:** Non-cache prepend test asserting selected marker implementation is override (`marker1()==2`).
- **Symbols/config/deps/risks/study:** Tiny functional assertion; integration relies on loader CLI options from test harness.

## `sources/base-system/glibc/elf/tst-glibc-hwcaps.c`
- **Purpose & integration:** Generic placeholder test for platforms without specialized hwcaps implementation.
- **Symbols/config/deps/risks/study:** Prints informational message and passes; useful sentinel for test plumbing only.

## `sources/base-system/glibc/elf/tst-glibcelf.py`
- **Purpose & integration:** Deep consistency checker between Python `glibcelf` constants/types/hashes and C `<elf.h>` macros.
- **Symbols/config/deps/risks/study:** Key checks: duplicate enums, prefix discipline, skipped constants/aliases, value parity, `elf_hash`/`gnu_hash`; depends on `glibcextract.compute_macro_consts` and compiler availability (`--cc`).

## `sources/base-system/glibc/elf/tst-global1.c`
- **Purpose & integration:** Exercises `RTLD_GLOBAL` + `RTLD_DEEPBIND` interactions and symbol availability after closing one handle.
- **Symbols/config/deps/risks/study:** Opens `testobj6.so` then `testobj2.so`, resolves `p`, invokes it; legacy-style failure printing, no support wrappers.

## `sources/base-system/glibc/elf/tst-global2.c`
- **Purpose & integration:** Front-end for BZ#28455: DT_RUNPATH executable calling into DSO that `dlopen`s another DSO.
- **Symbols/config/deps/risks/study:** Delegates to external `test()` (in module); validates loader path semantics in hardcoded-path builds.

## `sources/base-system/glibc/elf/tst-globalmod2.c`
- **Purpose & integration:** Implements `test()` for BZ#28455 by `dlopen("reldepmod4.so", RTLD_GLOBAL)` then checking `dlsym(RTLD_DEFAULT, "call_me")`.
- **Symbols/config/deps/risks/study:** PASS/FAIL via presence of symbol; depends on secondary module exporting `call_me`.

## `sources/base-system/glibc/elf/tst-gnu2-tls1.c`
- **Purpose & integration:** Tests GNU2 TLS access models across main executable (`gd`) and module-local dynamic TLS.
- **Symbols/config/deps/risks/study:** Calls `get/set/test_{gd,ld}`; asserts pointer identity and value propagation; aborts on mismatch.

## `sources/base-system/glibc/elf/tst-gnu2-tls1mod.c`
- **Purpose & integration:** Companion DSO exposing accessors for external `gd` and internal `ld` TLS variables.
- **Symbols/config/deps/risks/study:** `static __thread int ld; extern __thread int gd;`; verifies cross-DSO TLS descriptors work both ways.

## `sources/base-system/glibc/elf/tst-gnu2-tls2.c`
- **Purpose & integration:** TLSDESC relocation stress test with module-ID reuse, generation bumps, and thread-local DTV NULL-slot slow path.
- **Symbols/config/deps/risks/study:** Interposes `malloc` counter, loads/unloads `tst-gnu2-tls2mod{0,1,2}.so`, accesses `apply_tls`; architecture hooks (`IS_SUPPORTED`, `PREPARE_MALLOC`) enable ABI-specific register-clobber checks.

## `sources/base-system/glibc/elf/tst-gnu2-tls2.h`
- **Purpose & integration:** Shared ABI for TLS struct and optional architecture instrumentation macros.
- **Symbols/config/deps/risks/study:** `struct tls {int64_t a,b,c,d;}` + `apply_tls` prototype; macro hooks around implicit TLSDESC call sites.

## `sources/base-system/glibc/elf/tst-gnu2-tls2mod0.c`
- **Purpose & integration:** DSO variant 0 with hidden TLS scalar used by TLSDESC relocation tests.
- **Symbols/config/deps/risks/study:** `__thread struct tls tls_var0`; `apply_tls` copies payload and returns TLS address with macro instrumentation points.

## `sources/base-system/glibc/elf/tst-gnu2-tls2mod1.c`
- **Purpose & integration:** DSO variant 1 with larger TLS array to force dynamic TLS paths.
- **Symbols/config/deps/risks/study:** `tls_var1[100]` and returns element 1; used to exercise allocation/offset complexity.

## `sources/base-system/glibc/elf/tst-gnu2-tls2mod2.c`
- **Purpose & integration:** DSO variant 2, structurally similar to mod0 for multi-module sequencing.
- **Symbols/config/deps/risks/study:** Hidden scalar TLS and `apply_tls`; contributes to modid gap/reuse scenario.

## `sources/base-system/glibc/elf/tst-hash-collision1-gnu.c`
- **Purpose & integration:** GNU-hash build flavor wrapper including shared test body.
- **Symbols/config/deps/risks/study:** No local logic; linker flags determine hash style under test.

## `sources/base-system/glibc/elf/tst-hash-collision1-mod-gnu.c`
- **Purpose & integration:** GNU-hash flavor for collision module definitions.
- **Symbols/config/deps/risks/study:** Includes `tst-hash-collision1-mod.c`; build-time variant only.

## `sources/base-system/glibc/elf/tst-hash-collision1-mod-sysv.c`
- **Purpose & integration:** SysV-hash flavor wrapper for same collision symbol set.
- **Symbols/config/deps/risks/study:** Variant coverage for classic hash table lookup behavior.

## `sources/base-system/glibc/elf/tst-hash-collision1-mod.c`
- **Purpose & integration:** Defines large crafted symbol corpus producing collisions/specific values across SysV and GNU hash functions.
- **Symbols/config/deps/risks/study:** Many functions returning fixed IDs (1..70); dataset used by collision tests to validate exact resolution under extreme hash buckets.

## `sources/base-system/glibc/elf/tst-hash-collision1-sysv.c`
- **Purpose & integration:** SysV-hash executable wrapper including common collision assertions.
- **Symbols/config/deps/risks/study:** No local runtime logic; complements `-gnu` variant.

## `sources/base-system/glibc/elf/tst-hash-collision1.c`
- **Purpose & integration:** Main assertion matrix checking all crafted symbols resolve to expected function bodies.
- **Symbols/config/deps/risks/study:** Extensive `extern` declarations and `TEST_COMPARE` chain; catches mis-resolution in hash lookup and collision traversal.

## `sources/base-system/glibc/elf/tst-hash-collision2-gnu.c`
- **Purpose & integration:** Second collision scenario executable wrapper (GNU flavor), reusing same assertion body.
- **Symbols/config/deps/risks/study:** Pairs with split symbol providers `mod1/mod2`.

## `sources/base-system/glibc/elf/tst-hash-collision2-mod1-gnu.c`
- **Purpose & integration:** GNU-hash build wrapper for split provider module 1.
- **Symbols/config/deps/risks/study:** Includes `tst-hash-collision2-mod1.c`; variant only.

## `sources/base-system/glibc/elf/tst-hash-collision2-mod1-sysv.c`
- **Purpose & integration:** SysV-hash wrapper for split provider module 1.
- **Symbols/config/deps/risks/study:** Build-only differentiation.

## `sources/base-system/glibc/elf/tst-hash-collision2-mod1.c`
- **Purpose & integration:** First half of split collision symbols; tests cross-DSO collision handling.
- **Symbols/config/deps/risks/study:** Provides subset of functions/values; resolution must combine with mod2 without confusion.

## `sources/base-system/glibc/elf/tst-hash-collision2-mod2-gnu.c`
- **Purpose & integration:** GNU wrapper for split provider module 2.
- **Symbols/config/deps/risks/study:** Includes `tst-hash-collision2-mod2.c`.

## `sources/base-system/glibc/elf/tst-hash-collision2-mod2-sysv.c`
- **Purpose & integration:** SysV wrapper for split provider module 2.
- **Symbols/config/deps/risks/study:** Variant-only file.

## `sources/base-system/glibc/elf/tst-hash-collision2-mod2.c`
- **Purpose & integration:** Second half of split collision symbols complementing mod1.
- **Symbols/config/deps/risks/study:** Supplies remaining function/value set; tests symbol table merge/traversal robustness.

## `sources/base-system/glibc/elf/tst-hash-collision2-sysv.c`
- **Purpose & integration:** SysV executable wrapper for collision scenario 2.
- **Symbols/config/deps/risks/study:** Includes common test assertions from collision1 body.

## `sources/base-system/glibc/elf/tst-hash-collision2.c`
- **Purpose & integration:** Generic wrapper for collision scenario 2 in default build config.
- **Symbols/config/deps/risks/study:** Includes `tst-hash-collision1.c`; behavior shaped by linked modules/hash style.

## `sources/base-system/glibc/elf/tst-hash-collision3-mod.c`
- **Purpose & integration:** Symbol-version hash collision provider: same base names (`foo`, `bar`) with multiple version tags.
- **Symbols/config/deps/risks/study:** `symbol_version` aliases map `foo1..5`, `bar1..5` to colliding version names; validates version lookup hashing.

## `sources/base-system/glibc/elf/tst-hash-collision3-mod.map`
- **Purpose & integration:** Version script declaring version nodes and exported aliases for `foo`/`bar`.
- **Symbols/config/deps/risks/study:** `Base` localizes everything else; each collision name gets global alias entry.

## `sources/base-system/glibc/elf/tst-hash-collision3.c`
- **Purpose & integration:** Consumes specific symbol versions via `symbol_version_reference` and validates each resolves to expected implementation.
- **Symbols/config/deps/risks/study:** Critical for version-hash collision regressions; asserts values 1..10 across both families.

## `sources/base-system/glibc/elf/tst-ifunc-fault-bindnow.c`
- **Purpose & integration:** BIND_NOW-linked flavor of crashing IFUNC resolver program.
- **Symbols/config/deps/risks/study:** Includes lazy variant source; only link mode differs to test eager relocation tools/paths.

## `sources/base-system/glibc/elf/tst-ifunc-fault-lazy.c`
- **Purpose & integration:** Constructs local IFUNC (`magic`) whose resolver intentionally crashes; used to ensure tools like `ldd` do not execute such relocations.
- **Symbols/config/deps/risks/study:** Guarded by `HAVE_GCC_IFUNC`; both resolver and implementation null-deref; program itself should not be run normally.

## `sources/base-system/glibc/elf/tst-ifunc-plt-bindnow.c`
- **Purpose & integration:** Eager-binding variant of IFUNC-PLT resolver test (`LD_BIND_NOW=1` path).
- **Symbols/config/deps/risks/study:** Reuses `tst-ifunc-plt.c`; exercises `.rela.plt` processing order under eager relocation.

## `sources/base-system/glibc/elf/tst-ifunc-plt-dep.c`
- **Purpose & integration:** Simple dependency DSO exposing `get_value()==42` for resolver PLT calls.
- **Symbols/config/deps/risks/study:** Minimal function used by IFUNC resolvers in library under test.

## `sources/base-system/glibc/elf/tst-ifunc-plt-dlopen-bindnow.c`
- **Purpose & integration:** `dlopen(..., RTLD_NOW)` entry-path test ensuring IFUNC resolvers that call PLT functions still succeed.
- **Symbols/config/deps/risks/study:** Loads `tst-ifunc-plt-lib.so`, checks `compute_a/b` return 1/2; validates eager dlopen relocation ordering.

## `sources/base-system/glibc/elf/tst-ifunc-plt-dlopen.c`
- **Purpose & integration:** Lazy `dlopen` variant of same IFUNC/PLT resolver ordering test.
- **Symbols/config/deps/risks/study:** Uses `RTLD_LAZY|RTLD_LOCAL`; expected results same as bindnow variant.

## `sources/base-system/glibc/elf/tst-ifunc-plt-lib.c`
- **Purpose & integration:** Shared library defining two IFUNCs whose resolvers both call external `get_value` through PLT.
- **Symbols/config/deps/risks/study:** `compute_a/b` ifunc to `resolve_a/b`; verifies all `IRELATIVE` entries are deferred until PLT relocations are ready.

## `sources/base-system/glibc/elf/tst-ifunc-plt.c`
- **Purpose & integration:** Startup-time (non-dlopen) assertion that multi-IFUNC library relocates correctly when resolvers use PLT calls.
- **Symbols/config/deps/risks/study:** Checks `compute_a()==1`, `compute_b()==2`; tight regression target for relocation ordering.

## `sources/base-system/glibc/elf/tst-ifunc-textrel.c`
- **Purpose & integration:** Tests coexistence of IFUNC and text relocations (`DT_TEXTREL/DF_TEXTREL`) by forcing address-in-`.text`.
- **Symbols/config/deps/risks/study:** Declares `foo` as GNU IFUNC via asm type directive; pass condition is nonzero function pointer.

## `sources/base-system/glibc/elf/tst-initfinilazyfail.c`
- **Purpose & integration:** Verifies lazy-binding failures in constructors/destructors are fatal (exit 127) and emit expected lookup errors.
- **Symbols/config/deps/risks/study:** Uses `support_capture_subprocess` around `dlopen`/`dlclose` scenarios; matches stderr substrings for both helper modules.

## `sources/base-system/glibc/elf/tst-initlazyfailmod.c`
- **Purpose & integration:** Constructor-failure helper module for previous test.
- **Symbols/config/deps/risks/study:** Constructor calls unresolved `undefined_function`; expected process termination on load.

## `sources/base-system/glibc/elf/tst-initorder.c`
- **Purpose & integration:** Main program for constructor/destructor order test suite.
- **Symbols/config/deps/risks/study:** Prints `main`; combined with side modules and `.exp` file defines expected ordering.

## `sources/base-system/glibc/elf/tst-initorder.exp`
- **Purpose & integration:** Golden output for `tst-initorder` ordering expectations.
- **Symbols/config/deps/risks/study:** Captures precise constructor/destructor interleaving; any deviation flags loader init/fini ordering regressions.

## `sources/base-system/glibc/elf/tst-initorder2.c`
- **Purpose & integration:** Dual-mode file: main program or constructor/destructor module depending on `NAME` macro.
- **Symbols/config/deps/risks/study:** Prints `init:`/`fini:` with label; used to build multi-DSO chain with deterministic order.

## `sources/base-system/glibc/elf/tst-initorder2.exp`
- **Purpose & integration:** Expected output for `tst-initorder2` stack-like init/fini ordering.
- **Symbols/config/deps/risks/study:** Verifies reverse-order destruction relative to initialization.

## `sources/base-system/glibc/elf/tst-initordera1.c`
- **Purpose & integration:** Constructor/destructor emitter module A1 for ordering tests.
- **Symbols/config/deps/risks/study:** Prints `start_a1`/`finish_a1`; simple instrumentation DSO.

## `sources/base-system/glibc/elf/tst-initordera2.c`
- **Purpose & integration:** Module A2 instrumentation for init/fini order.
- **Symbols/config/deps/risks/study:** Same pattern as A1 with unique markers.

## `sources/base-system/glibc/elf/tst-initordera3.c`
- **Purpose & integration:** Module A3 instrumentation for ordering.
- **Symbols/config/deps/risks/study:** Unique markers `start_a3`/`finish_a3`.

## `sources/base-system/glibc/elf/tst-initordera4.c`
- **Purpose & integration:** Module A4 instrumentation for ordering.
- **Symbols/config/deps/risks/study:** Marker prints for expected sequence matching `.exp`.

## `sources/base-system/glibc/elf/tst-initorderb1.c`
- **Purpose & integration:** Module B1 instrumentation for ordering tests.
- **Symbols/config/deps/risks/study:** Constructor/destructor print markers.

## `sources/base-system/glibc/elf/tst-initorderb2.c`
- **Purpose & integration:** Module B2 instrumentation for ordering tests.
- **Symbols/config/deps/risks/study:** Marker print functions only.

## `sources/base-system/glibc/elf/tst-latepthread.c`
- **Purpose & integration:** Regression for bug 16628: loading pthread-linked DSO must preserve dynamic linker fatal-error behavior.
- **Symbols/config/deps/risks/study:** Child subprocess captures stderr after triggering undefined symbol; expects exit 127 and message substring.

## `sources/base-system/glibc/elf/tst-latepthreadmod.c`
- **Purpose & integration:** DSO that forces `libpthread` linkage then performs unresolved call to trigger loader failure path.
- **Symbols/config/deps/risks/study:** `pthread_create_ptr` ensures linkage; `trigger_dynlink_failure` calls undefined symbol.

## `sources/base-system/glibc/elf/tst-ld_profile.c`
- **Purpose & integration:** Tests `LD_PROFILE`/`LD_PROFILE_OUTPUT` interaction (bug 33797), including warning when output path missing.
- **Symbols/config/deps/risks/study:** Recursive self-exec harness; checks profile creation/non-creation across 3 env configurations; asserts no fallback `/var/tmp` artifact.

## `sources/base-system/glibc/elf/tst-ldconfig-X.sh`
- **Purpose & integration:** Ensures `ldconfig -X` keeps stale symlinks (does not clean links).
- **Symbols/config/deps/risks/study:** Creates relative/absolute dangling links, runs ldconfig with custom cache path, re-checks symlink presence.

## `sources/base-system/glibc/elf/tst-ldconfig-bad-aux-cache.c`
- **Purpose & integration:** Bug 18093 regression: truncated/corrupt aux-cache must not crash `ldconfig`.
- **Symbols/config/deps/risks/study:** Runs ldconfig, truncates `/var/cache/ldconfig/aux-cache` repeatedly, reruns ldconfig; uses subprocess capture and optional `nftw` diagnostics.

## `sources/base-system/glibc/elf/tst-ldconfig-ld-mod.c`
- **Purpose & integration:** Simple DSO payload (`bar`) used in ldconfig update/cache visibility tests.
- **Symbols/config/deps/risks/study:** Prints marker text; primarily existence/soname target.

## `sources/base-system/glibc/elf/tst-ldconfig-ld_so_conf-update.c`
- **Purpose & integration:** Verifies running process sees new `/etc/ld.so.cache` only after `ldconfig`, not merely after editing `ld.so.conf`.
- **Symbols/config/deps/risks/study:** Moves DSO into `/tmp/tst-ldconfig`, toggles config, tries `dlopen` before/after ldconfig; captures subprocess execution of ldconfig.

## `sources/base-system/glibc/elf/tst-ldconfig-p.sh`
- **Purpose & integration:** Validates `ldconfig -p` output format/content against current system cache.
- **Symbols/config/deps/risks/study:** Accepts endianness mismatch exit 1 with specific message; otherwise expects first-line cache banner and a `libc.so.*` entry.

## `sources/base-system/glibc/elf/tst-ldconfig-soname-lib-with-soname.c`
- **Purpose & integration:** Intentionally empty DSO source used to build a library *with* SONAME metadata.
- **Symbols/config/deps/risks/study:** Test behavior is in build flags and `ldconfig-soname.sh`, not code.

## `sources/base-system/glibc/elf/tst-ldconfig-soname-lib-without-soname.c`
- **Purpose & integration:** Intentionally empty DSO source used to build a library *without* SONAME.
- **Symbols/config/deps/risks/study:** Allows verifying ldconfig does not create symlink for no-SONAME library.

## `sources/base-system/glibc/elf/tst-ldconfig-soname.sh`
- **Purpose & integration:** Checks ldconfig symlink creation follows SONAME and avoids extra links for no-SONAME library.
- **Symbols/config/deps/risks/study:** Runs `ldconfig -vn`, then strict `find -type l` equality check.

## `sources/base-system/glibc/elf/tst-leaks1.c`
- **Purpose & integration:** Leak regression around repeated failing `dlopen` paths (including `$ORIGIN` expansion).
- **Symbols/config/deps/risks/study:** Warm-up failing call before `mtrace`; 10 failing opens expected; success is no unexpected open and leak-check via test harness tooling.

## `sources/base-system/glibc/elf/tst-link-map-contiguous-ldso.c`
- **Purpose & integration:** Tests `_dl_find_object` correctness with contiguous/non-contiguous `ld.so` mappings and mapping gaps.
- **Symbols/config/deps/risks/study:** Uses direct mmap probing plus `/proc/self/maps` fallback; verifies holes not misattributed to ld.so link map.

## `sources/base-system/glibc/elf/tst-link-map-contiguous-libc.c`
- **Purpose & integration:** Ensures `libc.so` link map reports contiguous and has no mmap-detectable holes when expected.
- **Symbols/config/deps/risks/study:** Probes each page with fixed-address mmap; fails on any hole; depends on dynamic loader filling gaps with `PROT_NONE`.

## `sources/base-system/glibc/elf/tst-link-map-contiguous-main.c`
- **Purpose & integration:** Validates main program link-map contiguity and page readability when kernel-loaded directly.
- **Symbols/config/deps/risks/study:** Opens `""` via `xdlopen` to get main map; unsupported if non-contiguous; linear read across map range.

## `sources/base-system/glibc/elf/tst-linkall-static.c`
- **Purpose & integration:** Link-time conflict detector for static linkage against many glibc-related libraries.
- **Symbols/config/deps/risks/study:** `references[]` forces symbol pulls from `libm`, `pthread`, `resolv`, `dl`, `util`, `rt`, `anl`; runtime does nothing.

## `sources/base-system/glibc/elf/tst-main1.c`
- **Purpose & integration:** Placeholder source for “main in shared object” unit test arrangement.
- **Symbols/config/deps/risks/study:** Intentionally empty; behavior driven by paired module and build/test scripts.

## `sources/base-system/glibc/elf/tst-main1mod.c`
- **Purpose & integration:** Simple test-driver-based module returning success for main-in-DSO unit test.
- **Symbols/config/deps/risks/study:** `do_test` returns 0; infrastructure coverage target.

## `sources/base-system/glibc/elf/tst-next-ver.c`
- **Purpose & integration:** Verifies `dlsym` with `RTLD_DEFAULT`/`RTLD_NEXT` chooses default symbol version (`@@`) when multiple versions exist.
- **Symbols/config/deps/risks/study:** Resolves `foo` expected to return 3 (v3); catches wrong version preference in lookup logic.

## `sources/base-system/glibc/elf/tst-nodelete-dlclose-dso.c`
- **Purpose & integration:** Reproduces bug 11941 scenario: primary DSO loads `RTLD_NODELETE` plugin that depends back on primary; destructor calls `dlclose`.
- **Symbols/config/deps/risks/study:** `primary`, `primary_dtor`, `primary_reference`; should not assert on already-destructed map states.

## `sources/base-system/glibc/elf/tst-nodelete-dlclose-plugin.c`
- **Purpose & integration:** Plugin DSO depending on primary DSO, with destructor print marker for shutdown ordering.
- **Symbols/config/deps/risks/study:** `plugin_func` references `primary_reference` to preserve `DT_NEEDED`; supports destruction-order regression.

## `sources/base-system/glibc/elf/tst-nodelete-dlclose.c`
- **Purpose & integration:** Application-level driver for nodelete/dlclose destructor-order test.
- **Symbols/config/deps/risks/study:** Calls `primary()` then exits; expected success is “no assert/crash during teardown”.

## `sources/base-system/glibc/elf/tst-nodelete-opened-lib.c`
- **Purpose & integration:** Tiny DSO exporting `foo_var` for RTLD_NODELETE re-open behavior test.
- **Symbols/config/deps/risks/study:** Global `foo_var=42` dereferenced after closes in caller to detect unload.

## `sources/base-system/glibc/elf/tst-nodelete-opened.c`
- **Purpose & integration:** Ensures second `dlopen` with `RTLD_NODELETE` upgrades existing load state so post-`dlclose` symbol memory remains valid.
- **Symbols/config/deps/risks/study:** Opens same DSO twice (`normal`, `NODELETE`), closes both, dereferences `foo_var`; segfault would indicate regression.

## `sources/base-system/glibc/elf/tst-nodelete-rtldmod.cc`
- **Purpose & integration:** Failure module with unresolved symbol, loaded via `RTLD_NODELETE` in `tst-nodelete.cc`.
- **Symbols/config/deps/risks/study:** `foo` calls `not_exist`; verifies failed load does not leave `NOLOAD`-visible residue.

## `sources/base-system/glibc/elf/tst-nodelete-uniquemod.cc`
- **Purpose & integration:** Similar failure module but with `STB_GNU_UNIQUE` emission (`static` in inline fn) to test cleanup after failed load.
- **Symbols/config/deps/risks/study:** `make_unique` creates unique symbol; `foo` still fails on `not_exist`.

## `sources/base-system/glibc/elf/tst-nodelete-zmod.cc`
- **Purpose & integration:** Failure module intended for `-z nodelete` flag scenario.
- **Symbols/config/deps/risks/study:** Same unresolved call pattern; tests cleanup of DF_1_NODELETE failures.

## `sources/base-system/glibc/elf/tst-nodelete.cc`
- **Purpose & integration:** Consolidated regression for failed `dlopen` cleanup across `RTLD_NODELETE`, `-z nodelete`, and GNU unique symbol modules.
- **Symbols/config/deps/risks/study:** Each first `dlopen` must fail and second `RTLD_NOLOAD` must also fail; any residual handle indicates leak/state bug.

## `sources/base-system/glibc/elf/tst-nodelete2.c`
- **Purpose & integration:** Ensures clearing DF_1_NODELETE on failed module does not accidentally clear it for unrelated libs (e.g., pthread).
- **Symbols/config/deps/risks/study:** Opens pthread, triggers failing `dlopen` on `tst-nodelete2mod.so`, then `dlclose(pthread)` must remain safe.

## `sources/base-system/glibc/elf/tst-nodelete2mod.c`
- **Purpose & integration:** Minimal unresolved-symbol module used by `tst-nodelete2.c`.
- **Symbols/config/deps/risks/study:** `foo` calls `not_exist`; intentional load failure vector.

## `sources/base-system/glibc/elf/tst-nodeps1-mod.c`
- **Purpose & integration:** Module without explicit libc dependency but with references to likely-IFUNC string functions (bug 31083 trigger path).
- **Symbols/config/deps/risks/study:** Exposes pointers to `memcpy/memmove/memset`; used for implicit-dependency relocation behavior.

## `sources/base-system/glibc/elf/tst-nodeps1.c`
- **Purpose & integration:** Startup-only regression shell for bug 31083 (testing before `main`).
- **Symbols/config/deps/risks/study:** Empty `main`; failure expected as startup/linker crash if bug regresses.

## `sources/base-system/glibc/elf/tst-nodeps2-mod.c`
- **Purpose & integration:** Empty module that depends on `tst-nodeps1-mod.so` for dlmopen implicit-libc path testing.
- **Symbols/config/deps/risks/study:** Link metadata is the test surface.

## `sources/base-system/glibc/elf/tst-nodeps2.c`
- **Purpose & integration:** Exercises `xdlmopen(LM_ID_NEWLM, ...)` with module chain lacking explicit libc dependency.
- **Symbols/config/deps/risks/study:** Opens/closes `tst-nodeps2-mod.so`; checks no loader failure in new namespace.

## `sources/base-system/glibc/elf/tst-noload.c`
- **Purpose & integration:** Validates `RTLD_NOLOAD` semantics and a historical `RTLD_NOLOAD|RTLD_NODELETE` crash case.
- **Symbols/config/deps/risks/study:** Ensures no implicit load, then same-handle return when already loaded (`LIBM_SO`), then clean `dlclose`.

## `sources/base-system/glibc/elf/tst-non-directory-mod.c`
- **Purpose & integration:** Tiny library used in non-directory search-path robustness test.
- **Symbols/config/deps/risks/study:** Exports `foo`; functional logic irrelevant.

## `sources/base-system/glibc/elf/tst-non-directory-path.c`
- **Purpose & integration:** Test program that calls `foo` to validate loader still finds library despite non-directory path entries.
- **Symbols/config/deps/risks/study:** Used with custom `ld.so --library-path` invocations from shell script.

## `sources/base-system/glibc/elf/tst-non-directory-path.sh`
- **Purpose & integration:** Drives multiple absolute/relative `--library-path` cases containing invalid/non-directory entries; expects success.
- **Symbols/config/deps/risks/study:** Moves module into custom directory, runs several rtld commands; regression target is premature search termination.

## `sources/base-system/glibc/elf/tst-null-argv-lib.c`
- **Purpose & integration:** Support library for null-`argv[0]` + `LD_DEBUG` robustness test.
- **Symbols/config/deps/risks/study:** No-op `foo`; used to force symbol lookup/debug output.

## `sources/base-system/glibc/elf/tst-null-argv.c`
- **Purpose & integration:** Simulates missing program name by shifting `argv`, then performs symbol lookup; should not crash with `LD_DEBUG`.
- **Symbols/config/deps/risks/study:** `TEST_FUNCTION_ARGV` path mutates arguments; integrates with debug-output-sensitive loader code.

## `sources/base-system/glibc/elf/tst-order-a1.c`
- **Purpose & integration:** Constructor/destructor marker module for `tst-order-*` family.
- **Symbols/config/deps/risks/study:** Prints `start_a1`/`finish_a1`; pure ordering instrumentation.

## `sources/base-system/glibc/elf/tst-order-a2.c`
- **Purpose & integration:** Marker module A2 for ordering tests.
- **Symbols/config/deps/risks/study:** Same pattern, distinct labels.

## `sources/base-system/glibc/elf/tst-order-a3.c`
- **Purpose & integration:** Marker module A3 for ordering tests.
- **Symbols/config/deps/risks/study:** Constructor/destructor print only.

## `sources/base-system/glibc/elf/tst-order-a4.c`
- **Purpose & integration:** Marker module A4 for ordering tests.
- **Symbols/config/deps/risks/study:** Output labels used in expected-order comparison.

## `sources/base-system/glibc/elf/tst-order-b1.c`
- **Purpose & integration:** Marker module B1 for ordering tests.
- **Symbols/config/deps/risks/study:** Print-only lifecycle hooks.

## `sources/base-system/glibc/elf/tst-order-b2.c`
- **Purpose & integration:** Marker module B2 for ordering tests.
- **Symbols/config/deps/risks/study:** Supports cross-library init/fini order assertions.

## `sources/base-system/glibc/elf/tst-order-main.c`
- **Purpose & integration:** Main driver printing `main` and exiting, paired with order marker modules.
- **Symbols/config/deps/risks/study:** `exit(EXIT_SUCCESS)` ensures predictable teardown path.

## `sources/base-system/glibc/elf/tst-origin.c`
- **Purpose & integration:** Program calling `foo` for `$ORIGIN` + symlink-resolution regression (BZ 25263).
- **Symbols/config/deps/risks/study:** Behavior tested via shell harness that relocates binary/library and executes through symlink.

## `sources/base-system/glibc/elf/tst-origin.sh`
- **Purpose & integration:** Sets up symlinked executable location, runs via `ld.so --library-path`, and verifies both execution and `LD_TRACE_LOADED_OBJECTS`.
- **Symbols/config/deps/risks/study:** Moves artifacts out of build dir, cleans up on trap; key check is absence of “not found”.

## `sources/base-system/glibc/elf/tst-p_align.h`
- **Purpose & integration:** Shared prototype for PT_LOAD alignment test modules.
- **Symbols/config/deps/risks/study:** Declares `do_load_test`; build variants provide implementation.

## `sources/base-system/glibc/elf/tst-p_align1.c`
- **Purpose & integration:** Runtime harness invoking `do_load_test` for one alignment configuration.
- **Symbols/config/deps/risks/study:** Minimal glue to test-driver; heavy logic resides in loaded module.

## `sources/base-system/glibc/elf/tst-p_align2.c`
- **Purpose & integration:** Same as `p_align1`, different link/script configuration.
- **Symbols/config/deps/risks/study:** Variant matrix coverage.

## `sources/base-system/glibc/elf/tst-p_align3.c`
- **Purpose & integration:** Invalid-alignment executable that delegates to `do_load_test`; expected failure checked externally.
- **Symbols/config/deps/risks/study:** Works with `tst-p_align3.sh` which requires loader error and status 127.

## `sources/base-system/glibc/elf/tst-p_align3.sh`
- **Purpose & integration:** Validates invalid `p_align` rejection message and exit code for `tst-p_align3`.
- **Symbols/config/deps/risks/study:** Captures stderr and greps for `"ELF load command address/offset not page-aligned"`.

## `sources/base-system/glibc/elf/tst-p_alignmod-base.c`
- **Purpose & integration:** Core alignment test module: defines aligned object `foo` and verifies runtime address alignment.
- **Symbols/config/deps/risks/study:** Uses `ALIGN` macro from build, weak `is_aligned_p`; checks loader honoring PT_LOAD alignment constraints.

## `sources/base-system/glibc/elf/tst-p_alignmod3.c`
- **Purpose & integration:** Dummy module for invalid `p_align` case.
- **Symbols/config/deps/risks/study:** `do_load_test` returns 0; failure is expected before/around load phase due ELF header constraints.

## `sources/base-system/glibc/elf/tst-pathopt.c`
- **Purpose & integration:** Exercises library lookup path optimization by opening renamed DSO and invoking symbol.
- **Symbols/config/deps/risks/study:** Uses `mtrace`, `dlopen("renamed.so")`, `dlsym("in_renamed")`; script sets path list including empty dirs.

## `sources/base-system/glibc/elf/tst-pathopt.sh`
- **Purpose & integration:** Prepares renamed DSO in dedicated directory and runs loader with long `LD_LIBRARY_PATH` including empty/misc entries.
- **Symbols/config/deps/risks/study:** Regression target is path-caching/optimization correctness and no crashes/leaks.

## `sources/base-system/glibc/elf/tst-pie-address-static.c`
- **Purpose & integration:** Static PIE variant wrapper for non-zero load-address test.
- **Symbols/config/deps/risks/study:** Includes `tst-pie-address.c`; behavior mostly linker/runtime layout dependent.

## `sources/base-system/glibc/elf/tst-pie-address.c`
- **Purpose & integration:** Basic PIE non-zero load address smoke test.
- **Symbols/config/deps/risks/study:** Prints `"Hello"` and exits; failure modes are startup relocation/loading issues.

## `sources/base-system/glibc/elf/tst-pie-bss-static.c`
- **Purpose & integration:** Static PIE wrapper for empty-first-PT_LOAD/bss layout regression.
- **Symbols/config/deps/risks/study:** Includes `tst-pie-bss.c`; layout tested via link script/options.

## `sources/base-system/glibc/elf/tst-pie-bss.c`
- **Purpose & integration:** PIE test with very large aligned `bss` to force specific segment layout.
- **Symbols/config/deps/risks/study:** `char bss[0xb5dce8] aligned(65536)`; prints Hello; regression target is loader handling of empty PT_LOAD at offset 0.

## `sources/base-system/glibc/elf/tst-pie1.c`
- **Purpose & integration:** Simple function provider (`foo=34`) used by PIE-related interposition/link tests.
- **Symbols/config/deps/risks/study:** Minimal symbol payload.

## `sources/base-system/glibc/elf/tst-pie2.c`
- **Purpose & integration:** BZ#16381 constructor test ensuring static/global init state is correct in PIE context.
- **Symbols/config/deps/risks/study:** Constructor `init_g` asserts `g==0`, increments; catches duplicate or misordered initialization.

## `sources/base-system/glibc/elf/tst-piemod1.c`
- **Purpose & integration:** Interposition/PIE check that local `foo()` (21) is overridden/redirected to expected value 34.
- **Symbols/config/deps/risks/study:** `do_test` fails if `foo()!=34`; validates symbol resolution semantics in build arrangement.

## `sources/base-system/glibc/elf/tst-pldd.c`
- **Purpose & integration:** End-to-end test of `pldd` attaching to child process and reporting loaded objects.
- **Symbols/config/deps/risks/study:** Spawns target + runner subprocesses, handles YAMA ptrace scope, parses output for PID, loader, libc entries; sensitive to environment hardening.

## `sources/base-system/glibc/elf/tst-preload-pthread-libc.c`
- **Purpose & integration:** Reproduces relocation ordering case where executable is `libc.so.6` with `LD_PRELOAD=libpthread` and `LD_BIND_NOW=1`.
- **Symbols/config/deps/risks/study:** `execve(libc, argv, envp)`; failure indicates preload relocation-order issue (bug 20972 class).

## `sources/base-system/glibc/elf/tst-protected1a.c`
- **Purpose & integration:** Comprehensive protected-visibility semantics test when link order is `moda` then `modb`.
- **Symbols/config/deps/risks/study:** Checks address/value identity, cross-DSO writes, executable-defined `protected2`, and divergent `protected3`; relies on PIE to avoid copy relocations.

## `sources/base-system/glibc/elf/tst-protected1b.c`
- **Purpose & integration:** Same protected-visibility matrix but with reverse link order (`modb`, `moda`) to expose order-sensitive binding.
- **Symbols/config/deps/risks/study:** Expected identities invert for `protected1/3`; extensive mutation/assertion sequence mirrors 1a with swapped assumptions.

## `sources/base-system/glibc/elf/tst-protected1mod.h`
- **Purpose & integration:** Shared interface for protected symbol variables and test helper functions.
- **Symbols/config/deps/risks/study:** Declares globals and setters/checkers across main + two DSOs; ABI contract for large visibility test.

## `sources/base-system/glibc/elf/tst-protected1moda.c`
- **Purpose & integration:** Defines protected symbols `protected1/2/3` and helper routines for expected-value tracking.
- **Symbols/config/deps/risks/study:** Uses inline asm `.protected`; functions mutate/check internal expected values; central reference module.

## `sources/base-system/glibc/elf/tst-protected1modb.c`
- **Purpose & integration:** Secondary module defining its own `protected1` and protected `protected3` with independent expectation logic.
- **Symbols/config/deps/risks/study:** Demonstrates distinct storage for some protected symbols depending on link order/definition site.

## `sources/base-system/glibc/elf/tst-ptrguard1-static.c`
- **Purpose & integration:** Static build variant wrapper for pointer guard randomization test.
- **Symbols/config/deps/risks/study:** Includes `tst-ptrguard1.c`; behavior same, linkage differs.

## `sources/base-system/glibc/elf/tst-ptrguard1.c`
- **Purpose & integration:** Validates pointer guard initialization stability and per-process randomness/defaulting across forks/execs.
- **Symbols/config/deps/risks/study:** Constructor captures `POINTER_CHK_GUARD`; forks children that emit guard value; statistical check requires enough diversity or default-guard dominance.

## `sources/base-system/glibc/elf/tst-recursive-tls.c`
- **Purpose & integration:** Stress test for recursive TLS allocation paths when `malloc` is interposed and many TLS modules are loaded/unloaded.
- **Symbols/config/deps/risks/study:** Opens 16 modules, reuses slot 0, calls TLS accessors to force DTV growth; expects `malloc_subsytem_counter>0`.

## `sources/base-system/glibc/elf/tst-recursive-tlsmallocmod.c`
- **Purpose & integration:** Interposer DSO overriding `malloc/free/calloc/realloc` with TLS counter tracking.
- **Symbols/config/deps/risks/study:** Constructor resolves real allocators via `dlsym(RTLD_NEXT, ...)`; recursion safety depends on early resolver availability.

## `sources/base-system/glibc/elf/tst-recursive-tlsmodN.c`
- **Purpose & integration:** Template module (macro-driven `VAR`/`FUNC`) exposing large global-dynamic TLS object for DTV reallocation pressure.
- **Symbols/config/deps/risks/study:** `__thread char VAR[32768]`; function touches TLS to force relocation/allocation.

## `sources/base-system/glibc/elf/tst-relr-mod2.c`
- **Purpose & integration:** DT_RELR correctness test module without `DT_NEEDED`.
- **Symbols/config/deps/risks/study:** Encoded pointer/value pattern arrays (`arr`, `val`) and `foo()` consistency checker; verifies relocation decoding.

## `sources/base-system/glibc/elf/tst-relr-mod3a.c`
- **Purpose & integration:** DT_RELR module variant with external call (`bar`) and without `DT_VERNEED`.
- **Symbols/config/deps/risks/study:** Same relocation pattern check as mod2 plus `bar()` call ensures cross-DSO linkage path works.

## `sources/base-system/glibc/elf/tst-relr-mod3b.c`
- **Purpose & integration:** Companion provider of `bar()` for mod3a.
- **Symbols/config/deps/risks/study:** Empty body; linkage scaffold.

## `sources/base-system/glibc/elf/tst-relr-mod4a.c`
- **Purpose & integration:** Reuses mod3a logic for scenario lacking `libc.so` on `DT_NEEDED`.
- **Symbols/config/deps/risks/study:** Include-based variant; build metadata drives dependency shape.

## `sources/base-system/glibc/elf/tst-relr-mod4b.c`
- **Purpose & integration:** Reuses mod3b `bar()` for no-libc-needed scenario.
- **Symbols/config/deps/risks/study:** Pair with map file controls symbol/version exposure.

## `sources/base-system/glibc/elf/tst-relr-mod4b.map`
- **Purpose & integration:** Version script exposing `bar` in `DT_RELR` version node.
- **Symbols/config/deps/risks/study:** Metadata-only file; required for specific verneed/verdef test shape.

## `sources/base-system/glibc/elf/tst-relr-pie.c`
- **Purpose & integration:** PIE wrapper for base DT_RELR test.
- **Symbols/config/deps/risks/study:** Includes `tst-relr.c`; expected RELR presence differs for PIE vs non-PIE.

## `sources/base-system/glibc/elf/tst-relr.c`
- **Purpose & integration:** Core DT_RELR test validating dynamic tags and relocation of packed pointer arrays.
- **Symbols/config/deps/risks/study:** Scans `_DYNAMIC` for `DT_RELR` with PIE-conditional expectation; verifies every `arr[i]`/`val[i]` pair.

## `sources/base-system/glibc/elf/tst-relr2.c`
- **Purpose & integration:** Driver calling `foo()` from module variant without `DT_NEEDED`.
- **Symbols/config/deps/risks/study:** Minimal `do_test`; failure propagates from module checker.

## `sources/base-system/glibc/elf/tst-relr3.c`
- **Purpose & integration:** Driver for DT_RELR test where shared object omits libc on `DT_NEEDED`.
- **Symbols/config/deps/risks/study:** Delegates to `foo()`.

## `sources/base-system/glibc/elf/tst-relr4.c`
- **Purpose & integration:** Include-wrapper variant of `tst-relr3.c`.
- **Symbols/config/deps/risks/study:** Build matrix coverage only.

## `sources/base-system/glibc/elf/tst-relro-symbols.py`
- **Purpose & integration:** Static analyzer ensuring selected symbols/sections lie within `PT_GNU_RELRO`.
- **Symbols/config/deps/risks/study:** Reads ELF via `glibcelf`, checks `SHT_SYMTAB` entries and `.data.rel.ro*`; reports missing/typed/size errors; exits 77 for stripped binaries.

## `sources/base-system/glibc/elf/tst-relsort1.c`
- **Purpose & integration:** Basic load test for relocation sorting scenario by opening `tst-relsort1mod1.so`.
- **Symbols/config/deps/risks/study:** Success is `dlopen` not failing; details exercised in dependent modules.

## `sources/base-system/glibc/elf/tst-relsort1mod1.c`
- **Purpose & integration:** Module requiring external `foo(double)` to create relocation dependency.
- **Symbols/config/deps/risks/study:** `bar()` calls `foo(1.2)`; companion module provides symbol.

## `sources/base-system/glibc/elf/tst-relsort1mod2.c`
- **Purpose & integration:** Provides `foo(double)` implementation using `floor`.
- **Symbols/config/deps/risks/study:** Links math dependency into relocation graph.

## `sources/base-system/glibc/elf/tst-ro-dynamic-mod.c`
- **Purpose & integration:** Data payload for DSO with read-only `.dynamic` layout test.
- **Symbols/config/deps/risks/study:** Global `foo=-1`; actual special behavior comes from custom linker script.

## `sources/base-system/glibc/elf/tst-ro-dynamic-mod.map`
- **Purpose & integration:** Linker script placing `.dynamic` in read-only segment and mapping PHDRs manually.
- **Symbols/config/deps/risks/study:** Defines `PT_DYNAMIC`, `PT_NOTE`, GNU property headers; key artifact for loader compatibility check.

## `sources/base-system/glibc/elf/tst-ro-dynamic.c`
- **Purpose & integration:** Runtime checker confirming imported `foo` value from readonly-dynamic DSO.
- **Symbols/config/deps/risks/study:** `TEST_COMPARE(foo, -1)`; pass indicates DSO loaded/relocated despite nonstandard segment permissions.

## `sources/base-system/glibc/elf/tst-rootdir-lib.c`
- **Purpose & integration:** Simple library for root-directory lookup test.
- **Symbols/config/deps/risks/study:** `test_func` returns `"Success"`; used with container/root script.

## `sources/base-system/glibc/elf/tst-rootdir.c`
- **Purpose & integration:** Validates `dlopen("libtest.so")` and symbol call when library is placed in root directory.
- **Symbols/config/deps/risks/study:** Uses `TEST_VERIFY_EXIT` + `TEST_COMPARE_STRING`; relies on `tst-rootdir.script` install step.

## `sources/base-system/glibc/elf/tst-rootdir.script`
- **Purpose & integration:** Container setup script copying built `tst-rootdir-lib.so` to `/libtest.so`.
- **Symbols/config/deps/risks/study:** Minimal but essential to place artifact at root path.

## `sources/base-system/glibc/elf/tst-rtld-argv0.sh`
- **Purpose & integration:** Tests loader `--argv0` option forwarding to target program.
- **Symbols/config/deps/risks/study:** Runs rtld with explicit library path and argv0, echoes invocation/exit status for harness comparison.

## `sources/base-system/glibc/elf/tst-rtld-dash-dash.sh`
- **Purpose & integration:** Validates `ld.so --` option handling and exact error output for non-existent “program” name beginning with dashes.
- **Symbols/config/deps/risks/study:** Requires status 127 and single-line stderr match; uses `--inhibit-cache` for deterministic output.

## `sources/base-system/glibc/elf/tst-rtld-does-not-exist.sh`
- **Purpose & integration:** Similar to previous, for plain nonexistent program path without `--`.
- **Symbols/config/deps/risks/study:** Exact stderr/line-count/status checks enforce stable diagnostics contract.

## `sources/base-system/glibc/elf/tst-rtld-list-diagnostics.py`
- **Purpose & integration:** Syntax/consistency validator for `ld.so --list-diagnostics` output, with optional ABNF/manual cross-check.
- **Symbols/config/deps/risks/study:** Parses key/value subscripts, detects duplicates/type/index mismatches; optional `abnf` module and texi fragment diff checks.

## `sources/base-system/glibc/elf/tst-rtld-list-tunables.exp`
- **Purpose & integration:** Expected filtered output regex lines for `--list-tunables` test.
- **Symbols/config/deps/risks/study:** Captures key malloc/rtld tunables and min/max forms, normalizing unbounded hex with regex classes.

## `sources/base-system/glibc/elf/tst-rtld-list-tunables.sh`
- **Purpose & integration:** Runs `ld.so --list-tunables`, normalizes output, filters to malloc/rtld entries for comparison with `.exp`.
- **Symbols/config/deps/risks/study:** Sets `GLIBC_TUNABLES` explicitly; uses `sort`, `grep -E`, and `sed` normalization.

## `sources/base-system/glibc/elf/tst-rtld-load-self.sh`
- **Purpose & integration:** Exercises loader self-execution in normal/list/verify/trace modes.
- **Symbols/config/deps/risks/study:** Expects mode-specific exit codes (`<=127`, `0`, `2`, `0`); useful smoke test for rtld CLI behavior.

## `sources/base-system/glibc/elf/tst-rtld-no-malloc-audit.c`
- **Purpose & integration:** Audit-build flavor wrapper of `tst-rtld-no-malloc.c`.
- **Symbols/config/deps/risks/study:** No local logic; compile/link options select audited scenario.

## `sources/base-system/glibc/elf/tst-rtld-no-malloc-preload.c`
- **Purpose & integration:** Preload-build flavor wrapper of `tst-rtld-no-malloc.c`.
- **Symbols/config/deps/risks/study:** Same source inclusion strategy for test-matrix variant coverage.

