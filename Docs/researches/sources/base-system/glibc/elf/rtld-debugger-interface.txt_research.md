# Research: sources/base-system/glibc/elf/rtld-debugger-interface.txt

Source group: `group-002277-bd7e545e311a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/elf/endswith.h`
- **Purpose:** Tiny inline helper for suffix checks on bounded/unbounded strings.
- **Key symbols:** `endswithn(name, n, suffix)`, `endswith(subject, suffix)`.
- **Deps/integration:** Uses `<string.h>` (`strlen`, `memcmp`); used by tooling like `ldconfig` scanners.
- **Risks/study notes:** Recomputes `strlen(suffix)` multiple times (fine for expected literal suffixes).

### `sources/base-system/glibc/elf/failobj.c`
- **Purpose:** Negative test object that references nonexistent `xyzzy`.
- **Key symbols:** `foo(int)` calls undefined `xyzzy(int)`.
- **Deps/integration:** Loaded by load-failure tests to verify linker failure/cleanup paths.
- **Risks/study notes:** Intentionally unresolved symbol; not production code.

### `sources/base-system/glibc/elf/filter.c`
- **Purpose:** Test that `foo` resolves from expected filter/provider module.
- **Key symbols:** `main`, `foo()`, result check against `"filtmod2.c"`.
- **Deps/integration:** Uses `mtrace`, `strcmp`, `printf`; pairs with `filtmod1.c`/`filtmod2.c`.
- **Risks/study notes:** File-name-string comparison is build-path sensitive.

### `sources/base-system/glibc/elf/filtmod1.c`
- **Purpose:** Test module returning its own file identity.
- **Key symbols:** `foo()` returns `__FILE__`.
- **Deps/integration:** Competes with `filtmod2.c` in filter-resolution tests.
- **Risks/study notes:** Depends on compiler `__FILE__` expansion format.

### `sources/base-system/glibc/elf/filtmod2.c`
- **Purpose:** Alternate provider for `foo()` in filter tests.
- **Key symbols:** `foo()` returns `__FILE__`.
- **Deps/integration:** Expected winning provider in `filter.c` test.
- **Risks/study notes:** Same path-format sensitivity as above.

### `sources/base-system/glibc/elf/firstobj.c`
- **Purpose:** Small module used by init/first-object tests.
- **Key symbols:** `foo()` sets `errno=0`.
- **Deps/integration:** Loaded from `initfirst.c` via `dlopen`/`dlsym`.
- **Risks/study notes:** Side effect on `errno` is intentional test signal.

### `sources/base-system/glibc/elf/gen-trusted-dirs.awk`
- **Purpose:** Generates C macros for trusted system directories.
- **Key symbols/config:** `SYSTEM_DIRS`, `SYSTEM_DIRS_LEN`, `SYSTEM_DIRS_MAX_LEN`.
- **Deps/integration:** Consumes whitespace-separated dir inputs; outputs compile-time header fragments.
- **Risks/study notes:** Input tokenization is simple (`FS=" "`), no quoting semantics.

### `sources/base-system/glibc/elf/gen-tst-bz26577-mod.py`
- **Purpose:** Creates crafted ELF with huge `e_phnum` (`0x7FFF`) for loader-stress regression test.
- **Key symbols/config:** `EVIL_PHNUM`, ABI copied from reference ELF, first `PT_LOAD` + many `PT_NULL`.
- **Deps/integration:** Uses `glibcelf` Python module; feeds `tst-bz26577`.
- **Risks/study notes:** Assumes page size 4096; deliberately malformed object expected to fail gracefully.

### `sources/base-system/glibc/elf/genrtldtbl.awk`
- **Purpose:** Generates static `rtld_search_dir*` chain/array C code from colon-separated path list.
- **Key symbols:** `rtld_search_dirs[]`, `all_dirs`.
- **Deps/integration:** Build-time codegen for runtime linker search path tables.
- **Risks/study notes:** Trims trailing slashes; no escaping/quoting for special path chars.

### `sources/base-system/glibc/elf/get-dynamic-info.h`
- **Purpose:** Core loader helper to parse `.dynamic` into indexed `l_info[]` and normalize flags/pointers.
- **Key symbols/config:** `elf_get_dynamic_info`, `DT_*` index mapping logic, `l_flags`, `l_flags_1`, `DF_*`.
- **Deps/integration:** Tight with `link_map`, machine relocation policy (`dl-machine-rel.h`), loader bootstrap/static PIE paths.
- **Risks/study notes:** High-risk correctness area; tag mapping/relocation adjustment/boot assertions are subtle and architecture-dependent.

### `sources/base-system/glibc/elf/global.c`
- **Purpose:** Test driver delegating to `test()`.
- **Key symbols:** `main -> test`.
- **Deps/integration:** Paired with modules (e.g., `globalmod1.c`) for RTLD_GLOBAL behavior.
- **Risks/study notes:** Minimal wrapper.

### `sources/base-system/glibc/elf/globalmod1.c`
- **Purpose:** Verifies global symbol visibility after `dlopen(..., RTLD_GLOBAL)`.
- **Key symbols:** `test()`, `dlopen("reldepmod4.so", RTLD_GLOBAL)`, `dlsym(RTLD_DEFAULT,"call_me")`.
- **Deps/integration:** Uses reldep modules to validate global namespace export.
- **Risks/study notes:** Assumes module names/search path fixed in test environment.

### `sources/base-system/glibc/elf/ifuncdep1.c`
- **Purpose:** IFUNC dependency test variant (non-PIC).
- **Key symbols:** includes `ifuncmod1.c`.
- **Deps/integration:** Build-mode matrix for IFUNC relocation behavior.
- **Risks/study notes:** Behavior driven by included file and linker flags.

### `sources/base-system/glibc/elf/ifuncdep1pic.c`
- **Purpose:** IFUNC dependency test variant (PIC).
- **Key symbols:** includes `ifuncmod1.c`.
- **Deps/integration:** PIC-specific relocation path coverage.
- **Risks/study notes:** Same semantics as base with PIC codegen differences.

### `sources/base-system/glibc/elf/ifuncdep2.c`
- **Purpose:** Defines three distinct IFUNC symbols (`foo1/2/3`) to test resolver selection and visibility.
- **Key symbols:** `foo1_ifunc`, `foo2_ifunc`, `foo3_ifunc`, `global` as `.protected`.
- **Deps/integration:** Uses `ifunc_sel` helper; exercises GNU indirect function symbol type.
- **Risks/study notes:** Inline asm symbol typing is toolchain-sensitive.

### `sources/base-system/glibc/elf/ifuncdep2pic.c`
- **Purpose:** PIC variant of `ifuncdep2`.
- **Key symbols:** includes `ifuncdep2.c`.
- **Deps/integration:** Validates IFUNC under PIC.
- **Risks/study notes:** Same logical expectations with PIC relocations.

### `sources/base-system/glibc/elf/ifuncdep5.c`
- **Purpose:** Non-PIC IFUNC test variant using `ifuncmod5.c`.
- **Key symbols:** include-based composition.
- **Deps/integration:** Part of IFUNC test matrix.
- **Risks/study notes:** No direct calls in underlying module; focuses pointer/binding behavior.

### `sources/base-system/glibc/elf/ifuncdep5pic.c`
- **Purpose:** PIC variant of `ifuncdep5`.
- **Key symbols:** includes `ifuncmod5.c`.
- **Deps/integration:** PIC matrix coverage.
- **Risks/study notes:** Toolchain/arch relocation behavior is the variable.

### `sources/base-system/glibc/elf/ifuncmain1.c`
- **Purpose:** Main IFUNC behavior test: direct calls, function pointers, hidden/protected handling.
- **Key symbols:** `foo_ptr`, optional `foo_procted_ptr` (`__PIE__`), `get_foo_*_p`.
- **Deps/integration:** Consumes IFUNC providers (`ifuncmod1`-style DSOs).
- **Risks/study notes:** Protected-symbol pointer semantics vary by PIE/non-PIE and architecture.

### `sources/base-system/glibc/elf/ifuncmain1pic.c`
- **Purpose:** PIC build variant of `ifuncmain1`.
- **Key symbols:** includes `ifuncmain1.c`.
- **Deps/integration:** IFUNC validation with PIC executable.
- **Risks/study notes:** Same assertions, different relocation model.

### `sources/base-system/glibc/elf/ifuncmain1picstatic.c`
- **Purpose:** Static+PIC variant of `ifuncmain1`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Covers static IFUNC relocation path.
- **Risks/study notes:** Static linking changes resolution timing.

### `sources/base-system/glibc/elf/ifuncmain1pie.c`
- **Purpose:** PIE variant of `ifuncmain1`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Enables protected-pointer checks gated by `__PIE__`.
- **Risks/study notes:** PIE-specific expectations are architecture-sensitive.

### `sources/base-system/glibc/elf/ifuncmain1static.c`
- **Purpose:** Static variant of `ifuncmain1`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Exercises static resolver handling.
- **Risks/study notes:** No DSO interposition path.

### `sources/base-system/glibc/elf/ifuncmain1staticpic.c`
- **Purpose:** `-fPIC` no-DSO variant of `ifuncmain1`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Pure executable-side IFUNC behavior.
- **Risks/study notes:** Toolchain-specific codegen differences matter.

### `sources/base-system/glibc/elf/ifuncmain1staticpie.c`
- **Purpose:** PIE/no-DSO static variant of `ifuncmain1`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Another link-mode coverage point.
- **Risks/study notes:** Same logical checks as base test.

### `sources/base-system/glibc/elf/ifuncmain1vis.c`
- **Purpose:** Tests IFUNC with local symbol overrides (`foo`, `foo_hidden`, `foo_protected`) in main.
- **Key symbols:** overridden functions returning `-30/-20/-40`; pointer/address comparisons.
- **Deps/integration:** Ensures resolver/binding honor visibility/interposition rules.
- **Risks/study notes:** Strong signal for symbol-preemption regressions.

### `sources/base-system/glibc/elf/ifuncmain1vispic.c`
- **Purpose:** PIC variant of `ifuncmain1vis`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Visibility/interposition checks under PIC.
- **Risks/study notes:** Same expectations with PIC relocation.

### `sources/base-system/glibc/elf/ifuncmain1vispie.c`
- **Purpose:** PIE variant of `ifuncmain1vis`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Visibility checks in PIE mode.
- **Risks/study notes:** Address identity constraints can differ by target ABI.

### `sources/base-system/glibc/elf/ifuncmain2.c`
- **Purpose:** Verifies calling IFUNC `foo1()` among multiple IFUNC defs yields expected impl.
- **Key symbols:** `foo1`, abort on mismatch.
- **Deps/integration:** Pairs with `ifuncdep2*`.
- **Risks/study notes:** Simple regression sentinel for resolver selection.

### `sources/base-system/glibc/elf/ifuncmain2pic.c`
- **Purpose:** PIC variant of `ifuncmain2`.
- **Key symbols:** include wrapper.
- **Deps/integration:** PIC IFUNC call-path coverage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain2picstatic.c`
- **Purpose:** PIC+static variant of `ifuncmain2`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Static IFUNC with PIC code generation.
- **Risks/study notes:** Link-mode dependent.

### `sources/base-system/glibc/elf/ifuncmain2static.c`
- **Purpose:** Static variant of `ifuncmain2`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Static IFUNC matrix point.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain3.c`
- **Purpose:** IFUNC + `dlopen` test with symbol lookup and override behavior.
- **Key symbols:** `dlopen("ifuncmod3.so")`, `dlsym` for `foo`, `get_foo_*_p`, `ret_*`.
- **Deps/integration:** Validates runtime-loaded module IFUNCs and host override interactions.
- **Risks/study notes:** Good coverage for runtime relocation + interposition edge cases.

### `sources/base-system/glibc/elf/ifuncmain4.c`
- **Purpose:** Single-TU test combining IFUNC provider and consumer via includes.
- **Key symbols:** includes `ifuncmod1.c` + `ifuncmain1.c`.
- **Deps/integration:** Ensures in-file composition does not break IFUNC handling.
- **Risks/study notes:** Include-based test can mask linkage differences from separate TUs.

### `sources/base-system/glibc/elf/ifuncmain4picstatic.c`
- **Purpose:** PIC+static variant of `ifuncmain4`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Build-mode coverage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain4static.c`
- **Purpose:** Static variant of `ifuncmain4`.
- **Key symbols:** include wrapper.
- **Deps/integration:** IFUNC in monolithic static build path.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain5.c`
- **Purpose:** IFUNC test focused on function-pointer acquisition without direct call sites.
- **Key symbols:** `get_foo`, optional `get_foo_protected` (`__PIE__`), pointer invocation checks.
- **Deps/integration:** Pairs with IFUNC providers where pointer relocations are central.
- **Risks/study notes:** Protects against regressions in address-significant relocation paths.

### `sources/base-system/glibc/elf/ifuncmain5pic.c`
- **Purpose:** PIC variant of `ifuncmain5`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Pointer-only IFUNC semantics under PIC.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain5picstatic.c`
- **Purpose:** PIC+static variant of `ifuncmain5`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Static pointer relocation coverage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain5pie.c`
- **Purpose:** PIE variant of `ifuncmain5`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Enables protected-pointer path.
- **Risks/study notes:** ABI-dependent pointer rules.

### `sources/base-system/glibc/elf/ifuncmain5static.c`
- **Purpose:** Static variant of `ifuncmain5`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Static IFUNC pointer behavior.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain5staticpic.c`
- **Purpose:** `-fPIC` no-DSO variant of `ifuncmain5`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Non-DSO PIC IFUNC pointer path.
- **Risks/study notes:** Toolchain-sensitive.

### `sources/base-system/glibc/elf/ifuncmain6pie.c`
- **Purpose:** PIE-local IFUNC plus cross-DSO reference test.
- **Key symbols:** local IFUNC `foo`, `foo_ptr`, external `call_foo`, `get_foo_p`.
- **Deps/integration:** Uses `ifuncmod6`-style shared library to consume symbol.
- **Risks/study notes:** Exercises interaction between PIE IFUNC and shared-library consumers.

### `sources/base-system/glibc/elf/ifuncmain7.c`
- **Purpose:** Tests **local** IFUNC symbol behavior (direct calls + pointers).
- **Key symbols:** static IFUNC `foo`, `foo_ptr`, `get_foo/get_foo_p`.
- **Deps/integration:** Self-contained local-resolution regression test.
- **Risks/study notes:** Uses asm type directive; sensitive to compiler/linker handling.

### `sources/base-system/glibc/elf/ifuncmain7pic.c`
- **Purpose:** PIC variant of local IFUNC test.
- **Key symbols:** include wrapper.
- **Deps/integration:** Local IFUNC in PIC code.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain7picstatic.c`
- **Purpose:** PIC+static variant of local IFUNC test.
- **Key symbols:** include wrapper.
- **Deps/integration:** Static local IFUNC coverage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain7pie.c`
- **Purpose:** PIE variant of local IFUNC test.
- **Key symbols:** include wrapper.
- **Deps/integration:** PIE local IFUNC behavior.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain7static.c`
- **Purpose:** Static variant of local IFUNC test.
- **Key symbols:** include wrapper.
- **Deps/integration:** Static local IFUNC.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain9.c`
- **Purpose:** GCC-attribute IFUNC correctness test (resolver/implementation call counts).
- **Key symbols:** `implementation_called`, `resolver_called`, `magic` with `__attribute__((ifunc("resolver")))`.
- **Deps/integration:** Conditional on `__GNUC_PREREQ(5,5)`; fallback `EXIT_UNSUPPORTED`.
- **Risks/study notes:** Valuable for lazy-binding and resolver invocation semantics.

### `sources/base-system/glibc/elf/ifuncmain9pic.c`
- **Purpose:** PIC wrapper for `ifuncmain9`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Build matrix coverage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain9picstatic.c`
- **Purpose:** PIC+static wrapper for `ifuncmain9`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Build matrix coverage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain9pie.c`
- **Purpose:** PIE wrapper for `ifuncmain9`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Build matrix coverage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmain9static.c`
- **Purpose:** Static wrapper for `ifuncmain9`.
- **Key symbols:** include wrapper.
- **Deps/integration:** Build matrix coverage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/ifuncmod1.c`
- **Purpose:** Primary IFUNC provider module with default/hidden/protected variants and helper getters.
- **Key symbols:** IFUNC resolvers for `foo`, `foo_hidden`, `foo_protected`; `get_foo_*_p`; `ret_*` externs.
- **Deps/integration:** Shared by many `ifuncmain*` tests.
- **Risks/study notes:** Heavy inline asm + visibility directives; core interposition/visibility test asset.

### `sources/base-system/glibc/elf/ifuncmod3.c`
- **Purpose:** `dlopen`-oriented IFUNC module.
- **Key symbols:** includes `ifuncmod1.c`, defines `ret_foo*` storage.
- **Deps/integration:** Consumed by `ifuncmain3.c`.
- **Risks/study notes:** Distinguishes state ownership from base module.

### `sources/base-system/glibc/elf/ifuncmod5.c`
- **Purpose:** IFUNC provider variant without direct test-call helper functions.
- **Key symbols:** IFUNC defs + visibility directives only.
- **Deps/integration:** Used with pointer-centric `ifuncmain5*`.
- **Risks/study notes:** Good for isolating relocation of function addresses.

### `sources/base-system/glibc/elf/ifuncmod6.c`
- **Purpose:** Shared library that references IFUNC symbol in PIE test.
- **Key symbols:** `get_foo_p`, `call_foo`.
- **Deps/integration:** Consumed by `ifuncmain6pie.c`.
- **Risks/study notes:** Confirms cross-object reference stability.

### `sources/base-system/glibc/elf/initfirst.c`
- **Purpose:** Test loading `firstobj.so` and invoking `foo`.
- **Key symbols:** `dlopen`, `dlsym`, function-pointer call.
- **Deps/integration:** Exercises init/constructor behavior around `firstobj`.
- **Risks/study notes:** Straightforward failure-path reporting.

### `sources/base-system/glibc/elf/interp.c`
- **Purpose:** Emits `.interp` section string with runtime linker path.
- **Key symbols/config:** `__invoke_dynamic_linker__` in section `.interp`, value `RUNTIME_LINKER`.
- **Deps/integration:** Used in ELF generation/linking pipeline.
- **Risks/study notes:** Critical to executable interpreter metadata correctness.

### `sources/base-system/glibc/elf/lateglobal.c`
- **Purpose:** Tests late global symbol availability via nested `dlopen`.
- **Key symbols:** loads `ltglobmod1.so` then `ltglobmod2.so`, invokes `foo`.
- **Deps/integration:** Works with `ltglobmod1.c`/`ltglobmod2.c`.
- **Risks/study notes:** Confirms global namespace updates and cleanup.

### `sources/base-system/glibc/elf/ldconfig-parse.c`
- **Purpose:** Parser for `ldconfig` config files including `include` glob directives.
- **Key symbols:** `ldconfig_parse_config`, `ldconfig_parse_config_1`, `parse_conf_include`.
- **Deps/integration:** Part of `ldconfig` front-end; callbacks feed directory entries.
- **Risks/study notes:** No quoting in format, comment stripping is simple; recursive includes and chroot handling are key complexity.

### `sources/base-system/glibc/elf/ldconfig.c`
- **Purpose:** Main `ldconfig` utility: parse options, scan dirs/libs, maintain symlinks, build cache.
- **Key symbols/config:** option flags (`-p/-v/-N/-X/-r/-C/-f/-n/-l/-c/-i`), `search_dir`, `create_links`, `skip_dso_based_on_name`, hwcaps handling.
- **Deps/integration:** Integrates parser, ELF reader, cache subsystems, hwcaps directories.
- **Risks/study notes:** High-complexity operational code (symlink logic, chroot, stale-link cleanup, duplicate resolution); key maintenance hotspot.

### `sources/base-system/glibc/elf/ldd.bash.in`
- **Purpose:** Shell implementation of `ldd` using runtime linker tracing env vars.
- **Key symbols/config:** `LD_TRACE_LOADED_OBJECTS`, `LD_WARN`, `LD_BIND_NOW`, optional `LD_DEBUG=unused`, `RTLDLIST`.
- **Deps/integration:** Invokes candidate loader with `--verify`; handles options/help/version.
- **Risks/study notes:** Uses `eval` in controlled composition; non-ELF path intentionally minimal (`nonelf` stub).

### `sources/base-system/glibc/elf/libc-dl-profstub.c`
- **Purpose:** Profiling wrappers/hooks for shared-library call-count profiling.
- **Key symbols:** `_dl_mcount_wrapper` (compat), `_dl_mcount_wrapper_check`.
- **Deps/integration:** Uses `GLRO(dl_mcount)` and loader globals (`GL(dl_profile_map)`).
- **Risks/study notes:** ABI compatibility section guarded by `SHLIB_COMPAT`; must preserve symbol versioning.

### `sources/base-system/glibc/elf/libc-dl_find_object.c`
- **Purpose:** libc forwarder for dynamic loader object-location API.
- **Key symbols:** `_dl_find_object`.
- **Deps/integration:** Delegates to `GLRO(dl_find_object)` implementation in loader.
- **Risks/study notes:** Thin wrapper; ABI surface point.

### `sources/base-system/glibc/elf/libc-early-init.h`
- **Purpose:** Declares libc early-initialization interfaces used by loader/startup.
- **Key symbols:** `_dl_call_libc_early_init`, `__libc_early_init`.
- **Deps/integration:** Bridge between ld.so and libc initialization lifecycle.
- **Risks/study notes:** Comment documents nuanced `initial` semantics across namespaces/static dlopen.

### `sources/base-system/glibc/elf/libc_early_init.c`
- **Purpose:** Implements early libc initialization steps.
- **Key symbols:** `__libc_early_init`, `__ctype_init`, `__pthread_early_init`, `__getrandom_early_init`, `__ptmalloc_init`.
- **Deps/integration:** Runs before user constructors; sets single-threaded flags.
- **Risks/study notes:** Ordering-sensitive; changes can affect startup safety globally.

### `sources/base-system/glibc/elf/liborigin-mod.c`
- **Purpose:** Minimal test DSO exporting `foo`.
- **Key symbols:** `foo(void)`.
- **Deps/integration:** Used in ORIGIN/path tests.
- **Risks/study notes:** None beyond symbol presence.

### `sources/base-system/glibc/elf/libtracemod1-1.c`
- **Purpose:** Empty trace-test module placeholder.
- **Integration:** Built/loaded only to create mapping/dependency events.
- **Risks/study notes:** No runtime logic.

### `sources/base-system/glibc/elf/libtracemod2-1.c`
- Same role as `libtracemod1-1.c`: empty placeholder module for trace/loading scenarios.

### `sources/base-system/glibc/elf/libtracemod3-1.c`
- Same role: empty module used for loader trace test topology.

### `sources/base-system/glibc/elf/libtracemod4-1.c`
- Same role: empty module, load/unload event generation only.

### `sources/base-system/glibc/elf/libtracemod5-1.c`
- Same role: empty module for trace/dependency matrix.

### `sources/base-system/glibc/elf/link.h`
- **Purpose:** Public ABI header for runtime linker/debugger/audit interfaces.
- **Key symbols:** `ElfW` macro family, `r_debug`, `r_debug_extended`, `link_map`, `dl_phdr_info`, audit hooks (`la_*`).
- **Deps/integration:** Central contract among ld.so, debuggers, audit DSOs, and user-space tooling.
- **Risks/study notes:** ABI-critical; struct layout stability and conditional GNU extensions are essential.

### `sources/base-system/glibc/elf/loadfail.c`
- **Purpose:** Verifies failed `dlopen` of bad object does not corrupt previously loaded set.
- **Key symbols:** loads `testobj1..5`, then `failobj.so`; expects `h==NULL`; closes all.
- **Deps/integration:** Uses failing DSO from `failobj.c`.
- **Risks/study notes:** Good cleanup-path regression guard.

### `sources/base-system/glibc/elf/loadtest.c`
- **Purpose:** Stress test random load/unload cycles and link-map consistency.
- **Key symbols/config:** `TEST_ROUNDS=1000`, arrays `testobjs`/`tests`, `MAPS` via `_r_debug`.
- **Deps/integration:** Exercises many `testobj*.so` variants and symbol calls.
- **Risks/study notes:** Relies on internal `link_map` fields (`l_type`, `l_direct_opencount`); catches lifecycle leaks/regressions.

### `sources/base-system/glibc/elf/ltglobmod1.c`
- **Purpose:** Provides `bar()` for late-global-resolution tests.
- **Key symbols:** `bar -> 42`.
- **Deps/integration:** Loaded globally by `ltglobmod2` and main test.
- **Risks/study notes:** Baseline provider.

### `sources/base-system/glibc/elf/ltglobmod2.c`
- **Purpose:** Tests symbol resolution of undefined `bar` after loading provider globally.
- **Key symbols:** `foo()` does internal `dlopen("ltglobmod1.so", RTLD_GLOBAL)` then calls `bar`.
- **Deps/integration:** Called from `lateglobal.c`.
- **Risks/study notes:** Asserts dynamic namespace propagation behavior.

### `sources/base-system/glibc/elf/markermodMARKER-VALUE.c`
- **Purpose:** Template source for generated marker DSOs/functions.
- **Key symbols/config:** compile-time macros `MARKER`, `VALUE`; function returns `VALUE`.
- **Deps/integration:** Build system instantiates multiple marker modules.
- **Risks/study notes:** Requires strict macro definitions at compile time.

### `sources/base-system/glibc/elf/multiload.c`
- **Purpose:** Ensures same DSO loaded via different path spellings yields same handle/object.
- **Key symbols:** four `dlopen` calls to equivalent `testobj1.so` paths; handle equality check.
- **Deps/integration:** Path canonicalization and loader cache behavior.
- **Risks/study notes:** Path/working-directory assumptions must match test harness.

### `sources/base-system/glibc/elf/neededobj1.c`
- **Purpose:** Base dependency leaf (`c_function`).
- **Integration:** Needed graph tests (`neededtest*`).
- **Risks/study notes:** None; provides symbol anchor.

### `sources/base-system/glibc/elf/neededobj2.c`
- **Purpose:** Mid-layer dependency (`b_function` calls `c_function`).
- **Integration:** Builds transitive chain for load/unload refcount tests.
- **Risks/study notes:** Simple call-through.

### `sources/base-system/glibc/elf/neededobj3.c`
- **Purpose:** Higher-level dependency (`a_function` calls `b` and `c`).
- **Integration:** Used in `neededtest` load sequences.
- **Risks/study notes:** Models multi-edge dependencies.

### `sources/base-system/glibc/elf/neededobj4.c`
- **Purpose:** Additional layer (`d_function` calls `a/b/c`).
- **Integration:** Used by `neededtest3` for larger dependency graph.
- **Risks/study notes:** Useful for unload-order complexity.

### `sources/base-system/glibc/elf/neededobj5.c`
- **Purpose:** Base for rename/missing-dependency scenario in `neededtest4`.
- **Key symbols:** `a1_function`.
- **Integration:** Dependency of `neededobj6`.
- **Risks/study notes:** File rename in test exercises loader file lookup/caching.

### `sources/base-system/glibc/elf/neededobj6.c`
- **Purpose:** Calls into `a1_function` via `a2_function`.
- **Integration:** Target DSO for `neededtest4` dependency-break test.
- **Risks/study notes:** Sensitive to dependent library availability.

### `sources/base-system/glibc/elf/neededtest.c`
- **Purpose:** Verifies load/unload/refcount behavior for `neededobj1/2/3`.
- **Key symbols:** `check_loaded_objects` scans `_r_debug` link_map with expected set.
- **Deps/integration:** Uses `dlopen/dlclose` sequencing and basename comparison.
- **Risks/study notes:** Depends on internal `l_type`/`l_direct_opencount`; robust regression detector.

### `sources/base-system/glibc/elf/neededtest2.c`
- **Purpose:** Alternate order/refcount scenario for `neededobj2/3`.
- **Key symbols:** same `check_loaded_objects` helper pattern.
- **Deps/integration:** Tests repeated opens and mixed close order.
- **Risks/study notes:** Exposes reference-count bugs.

### `sources/base-system/glibc/elf/neededtest3.c`
- **Purpose:** Larger dependency DAG load/unload test (`neededobj2/3/4`).
- **Key symbols:** same link-map inspection.
- **Deps/integration:** Exercises transitive retention while parents close.
- **Risks/study notes:** Detects incorrect dependency pruning.

### `sources/base-system/glibc/elf/neededtest4.c`
- **Purpose:** Tests behavior when a needed DSO is renamed away, then restored.
- **Key symbols:** `rename(old,new)`, `dlopen("neededobj6.so")` expected fail, later `neededobj1.so` load.
- **Deps/integration:** Uses `dirname(argv[0])` to build paths.
- **Risks/study notes:** Filesystem side effects; harness must isolate/restore artifacts.

### `sources/base-system/glibc/elf/next.c`
- **Purpose:** Tests `RTLD_NEXT` for both successful and failing `dlsym`.
- **Key symbols:** `successful_rtld_next_test`, `failing_rtld_next_use`.
- **Deps/integration:** Uses test-driver wrapper and modules `nextmod1/2`.
- **Risks/study notes:** Ensures failed `RTLD_NEXT` returns NULL cleanly.

### `sources/base-system/glibc/elf/nextmod1.c`
- **Purpose:** Implements `RTLD_NEXT` lookup calls.
- **Key symbols:** `successful_rtld_next_test`, `failing_rtld_next_use`, anti-tailcall dummy var.
- **Deps/integration:** Called by `next.c`; relies on `nextmod2` for next definition.
- **Risks/study notes:** Tail-call prevention is important to avoid self-resolution artifacts.

### `sources/base-system/glibc/elf/nextmod2.c`
- **Purpose:** Downstream definition returned by `RTLD_NEXT`.
- **Key symbols:** `successful_rtld_next_test` returns `42`.
- **Deps/integration:** Confirms next-object resolution.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/nextmod3.c`
- **Purpose:** Defines versioned symbol variants for `foo`.
- **Key symbols:** `.symver` for `foo@v1`, `foo@v2`, `foo@@@v3`.
- **Deps/integration:** Uses `nextmod3.map` version script.
- **Risks/study notes:** Symbol-version syntax is linker-sensitive.

### `sources/base-system/glibc/elf/nextmod3.map`
- **Purpose:** Version script chain (`v1 -> v2 -> v3`), exports `foo` in `v3`.
- **Deps/integration:** Applied when linking `nextmod3`.
- **Risks/study notes:** Controls default version binding semantics.

### `sources/base-system/glibc/elf/nodel2mod1.c`
- **Purpose:** Destructor behavior test module where destructor exits process.
- **Key symbols:** `foo` calls `exit(0)`, destructor `bar` calls `foo`, `baz`.
- **Deps/integration:** Used by nodelete/reldep-style lifecycle tests.
- **Risks/study notes:** Destructor side effects intentionally extreme.

### `sources/base-system/glibc/elf/nodel2mod2.c`
- **Purpose:** Constructor calls external `baz`.
- **Key symbols:** constructor `xxx`.
- **Deps/integration:** Paired with module defining `baz`; tests ctor dependency behavior.
- **Risks/study notes:** Startup ordering-sensitive.

### `sources/base-system/glibc/elf/nodel2mod3.c`
- **Purpose:** Minimal DSO with global `x`.
- **Integration:** Loaded in `nodelete2.c`.
- **Risks/study notes:** No logic; lifecycle-only.

### `sources/base-system/glibc/elf/nodelete.c`
- **Purpose:** Verifies `-z nodelete`, `RTLD_NODELETE`, and nodelete-through-dependency semantics.
- **Key symbols:** signal handler with `sigsetjmp/siglongjmp`, checks variables after `dlclose`.
- **Deps/integration:** Uses `nodelmod1/2/3/4`.
- **Risks/study notes:** Segfault-catching test style is brittle but effective for unload detection.

### `sources/base-system/glibc/elf/nodelete2.c`
- **Purpose:** Simple load/close behavior test with `nodel2mod3.so`.
- **Key symbols:** `dlopen`, `dlclose`, exits `1` unconditionally after close.
- **Deps/integration:** Likely expects destructor/exit interactions in dependency chain.
- **Risks/study notes:** Intentional non-zero exit pattern indicates harness-specific expected outcome.

### `sources/base-system/glibc/elf/nodelmod1.c`
- **Purpose:** Nodelete test module with `var1` and destructor side-effect flag.
- **Key symbols:** `var1`, destructor sets external `fini_ran`.
- **Deps/integration:** Checked by `nodelete.c`.
- **Risks/study notes:** Confirms destructor suppression when object retained.

### `sources/base-system/glibc/elf/nodelmod2.c`
- **Purpose:** Similar to `nodelmod1` for RTLD_NODELETE path.
- **Key symbols:** `var2`, destructor sets `fini_ran`.
- **Deps/integration:** Loaded with `RTLD_NODELETE` in test.
- **Risks/study notes:** Same as above.

### `sources/base-system/glibc/elf/nodelmod3.c`
- **Purpose:** Exposes address of variable from dependency module.
- **Key symbols:** `addr()` returns `&var_in_mod4`.
- **Deps/integration:** Used to test nodelete inheritance across dependency (`nodelmod4`).
- **Risks/study notes:** Pointer liveness after close is key assertion.

### `sources/base-system/glibc/elf/nodelmod4.c`
- **Purpose:** Dependency module holding `var_in_mod4` + destructor flag.
- **Key symbols:** global var and destructor updates `fini_ran`.
- **Deps/integration:** Referenced through `nodelmod3`.
- **Risks/study notes:** Tracks whether dependency got unloaded.

### `sources/base-system/glibc/elf/nodlopen.c`
- **Purpose:** Ensures a particular DSO cannot be opened.
- **Key symbols:** `dlopen("nodlopenmod.so")` expected `NULL`.
- **Deps/integration:** Negative test for `DF_1_NOOPEN`-style restrictions.
- **Risks/study notes:** Depends on linker flags of target module.

### `sources/base-system/glibc/elf/nodlopen2.c`
- **Purpose:** Same as `nodlopen.c` for second module.
- **Key symbols:** `dlopen("nodlopenmod2.so")` expected fail.
- **Deps/integration:** Additional no-open case with dependency.
- **Risks/study notes:** Same.

### `sources/base-system/glibc/elf/nodlopenmod.c`
- **Purpose:** Minimal module (`a=42`) used as no-open target/dependency.
- **Integration:** Used in nodlopen tests.
- **Risks/study notes:** No runtime logic.

### `sources/base-system/glibc/elf/nodlopenmod2.c`
- **Purpose:** Module referencing external `a` and exporting `foo`.
- **Key symbols:** `foo() -> a`.
- **Deps/integration:** Couples with `nodlopenmod.c`.
- **Risks/study notes:** Resolution depends on loading policy.

### `sources/base-system/glibc/elf/noload.c`
- **Purpose:** Tests `RTLD_NOLOAD` semantics for loaded/unloaded objects.
- **Key symbols:** checks `testobj1.so` (already dependency) and `testobj5.so` before/after regular load.
- **Deps/integration:** Uses `dlopen`, `dlclose`, `mtrace`.
- **Risks/study notes:** Confirms no-load probe behavior and refcount handling.

### `sources/base-system/glibc/elf/order.c`
- **Purpose:** Constructor/destructor order test (writes `4`/`5`).
- **Key symbols:** `init` ctor, `fini` dtor, `dep1` call.
- **Deps/integration:** Part of ordered output sequence tests across dependent modules.
- **Risks/study notes:** Output ordering is timing-sensitive but deterministic under harness.

### `sources/base-system/glibc/elf/order2.c`
- **Purpose:** Destructor-order test with multiple dlopened modules and final main dtor output.
- **Key symbols:** loads `order2mod1.so` global + `order2mod2.so`; destructor prints `5`.
- **Deps/integration:** Paired with `order2mod1..4`.
- **Risks/study notes:** Validates unload ordering and cross-module dependency teardown.

### `sources/base-system/glibc/elf/order2mod1.c`
- **Purpose:** Module with destructor printing `'1'`.
- **Integration:** Sequence marker for order2 test.
- **Risks/study notes:** Output-only marker.

### `sources/base-system/glibc/elf/order2mod2.c`
- **Purpose:** Constructor triggers `foo/bar` dependency usage; destructor prints `'2'`.
- **Key symbols:** `init`, `fini`.
- **Deps/integration:** Depends on `order2mod3/4`.
- **Risks/study notes:** Ensures dependency edges are realized before unload-order checks.

### `sources/base-system/glibc/elf/order2mod3.c`
- **Purpose:** Provides `bar`, destructor marker `'4'`.
- **Integration:** Called by other order2 modules.
- **Risks/study notes:** Marker role.

### `sources/base-system/glibc/elf/order2mod4.c`
- **Purpose:** Provides `foo` using `bar`, destructor marker `'3'`.
- **Integration:** Dependency chain in order2 tests.
- **Risks/study notes:** Marker role for teardown sequence.

### `sources/base-system/glibc/elf/origtest.c`
- **Purpose:** Tests `${ORIGIN}` token expansion in `dlopen` path.
- **Key symbols:** `dlopen("${ORIGIN}/testobj1.so")`, `dlsym("obj1func1")`.
- **Deps/integration:** Validates runtime path substitution.
- **Risks/study notes:** Depends on loader `$ORIGIN` handling and executable location.

### `sources/base-system/glibc/elf/pathoptobj.c`
- **Purpose:** Simple function used in path option tests.
- **Key symbols:** `in_renamed(a) -> a-10`.
- **Deps/integration:** Likely loaded via renamed path tests.
- **Risks/study notes:** None.

### `sources/base-system/glibc/elf/pldd-xx.c`
- **Purpose:** Class-generic implementation for `pldd` process map extraction (`CLASS` 32/64).
- **Key symbols:** `find_mapsXX`, synthetic `E(link_map)/E(r_debug)` structs, auxv parsing.
- **Deps/integration:** Included twice by `pldd.c`; reads `/proc/<pid>/mem`, dynamic section, `r_debug`.
- **Risks/study notes:** High-risk low-level remote-memory parsing; must match target ABI layout.

### `sources/base-system/glibc/elf/pldd.c`
- **Purpose:** `pldd` utility entry point: attach to process threads, read auxv/mem, list loaded DSOs.
- **Key symbols:** thread attach loop via `ptrace`, `get_process_info`, `wait_for_ptrace_stop`.
- **Deps/integration:** Includes `pldd-xx.c` for 32/64 logic; uses `/proc/<pid>`.
- **Risks/study notes:** Privilege/race sensitive; thread-stop correctness crucial.

### `sources/base-system/glibc/elf/preloadtest.c`
- **Purpose:** Verifies preload interposition behavior via `preload(42)` expected `92`.
- **Key symbols:** `preload` from `testobj.h`, local `foo`.
- **Deps/integration:** Used with `LD_PRELOAD` test setup.
- **Risks/study notes:** Outcome depends on preload library ordering.

### `sources/base-system/glibc/elf/readelflib.c`
- **Purpose:** ELF parser used by `ldconfig` to derive SONAME/flags/ISA properties.
- **Key symbols:** `process_elf_file`, PT scanning (`PT_DYNAMIC`, `PT_INTERP`, `PT_GNU_PROPERTY`), `DT_SONAME`.
- **Deps/integration:** Called from `readlib.c`; integrates GNU property parsing via `read_gnu_property`.
- **Risks/study notes:** Bounds-check macros are safety-critical; malformed-ELF robustness area.

### `sources/base-system/glibc/elf/readlib.c`
- **Purpose:** Front-end file classifier for `ldconfig` (ELF/a.out/linker scripts/GDB extension files).
- **Key symbols:** `process_file`, `is_gdb_extension_file`, `process_elf_file` include.
- **Deps/integration:** Used during directory scans in `ldconfig.c`.
- **Risks/study notes:** Must avoid false-positive errors on scripts/extensions and handle stale symlinks cleanly.

### `sources/base-system/glibc/elf/reldep.c`
- **Purpose:** Tests retained dependency after closing one handle and state reset after full unload.
- **Key symbols:** loads `reldepmod1` + `reldepmod2`, checks `some_var` via `call_me`.
- **Deps/integration:** Core relative-dependency lifecycle regression.
- **Risks/study notes:** Validates implicit dependency pinning and reinitialization.

### `sources/base-system/glibc/elf/reldep2.c`
- **Purpose:** Similar dependency test using `dlsym(RTLD_DEFAULT,"foo")` in secondary module.
- **Key symbols:** `reldepmod3` + reopen behavior.
- **Deps/integration:** Exercises global-scope symbol lookup path.
- **Risks/study notes:** Verifies reopen sees preserved state when still referenced.

### `sources/base-system/glibc/elf/reldep3.c`
- **Purpose:** Tests dependency when second module internally `dlopen`s first each call.
- **Key symbols:** uses `reldepmod4`.
- **Deps/integration:** Distinguishes explicit load/unload inside callee.
- **Risks/study notes:** Ensures state resets when module truly unloaded.

### `sources/base-system/glibc/elf/reldep4.c`
- **Purpose:** Repeated load/unload loop for two modules with symbol dependency.
- **Key symbols/config:** loop 3 times, `RTLD_NOW|RTLD_GLOBAL`.
- **Deps/integration:** Uses `reldep4mod1/2` (and variant pair in build matrix).
- **Risks/study notes:** Catches refcount leaks/regressions over repeated cycles.

### `sources/base-system/glibc/elf/reldep4mod1.c`
- **Purpose:** Provides `foo()` for reldep4 test.
- **Integration:** Dependency provider.
- **Risks/study notes:** None.

### `sources/base-system/glibc/elf/reldep4mod2.c`
- **Purpose:** Defines `bar()` calling external `foo`.
- **Integration:** Consumer in dependency pair.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/reldep4mod3.c`
- **Purpose:** Alternate provider copy of `foo()`.
- **Integration:** Build/test variant usage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/reldep4mod4.c`
- **Purpose:** Alternate consumer copy of `bar()->foo()`.
- **Integration:** Build/test variant usage.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/reldep5.c`
- **Purpose:** Ensures implicit dependency keeps provider usable after provider handle close.
- **Key symbols:** `bar` from `reldepmod6` calls `call_me` in `reldepmod5`.
- **Deps/integration:** Opens both modules, closes provider first, re-calls function.
- **Risks/study notes:** Tests dependency retention through relocation edges.

### `sources/base-system/glibc/elf/reldep6.c`
- **Purpose:** Complex dependency and pointer-validity test under memory churn.
- **Key symbols/config:** `CHUNKS=1024`, `REPEAT=64`, `foopp`, `bar`, `baz`.
- **Deps/integration:** Uses modules `reldep6mod0..4`; validates function pointer/data references across unload and heap noise.
- **Risks/study notes:** Strong stress case for stale-pointer/relocation lifetime bugs.

### `sources/base-system/glibc/elf/reldep6mod0.c`
- **Purpose:** Provides `bar` calling libc `free(0)` and returning `40`.
- **Integration:** Used as dependency target in reldep6 scenario.
- **Risks/study notes:** Deliberately touches libc symbol resolution path.

### `sources/base-system/glibc/elf/reldep6mod1.c`
- **Purpose:** Defines `foo`, `baz`, weak reference `weak`.
- **Key symbols:** asm weak declaration for `weak`; `baz` depends on resolved `weak`.
- **Integration:** Interacts with overriding `weak` in other module.
- **Risks/study notes:** Weak-binding behavior is central test axis.

### `sources/base-system/glibc/elf/reldep6mod2.c`
- **Purpose:** Exports function pointer variable `foop` initialized to `foo`.
- **Integration:** Indirect reference chain for pointer-liveness tests.
- **Risks/study notes:** Data relocation correctness is key.

### `sources/base-system/glibc/elf/reldep6mod3.c`
- **Purpose:** Exports `foopp = &foop`.
- **Integration:** Adds pointer indirection layer for reldep6.
- **Risks/study notes:** Detects dangling pointer issues after unload/reload.

### `sources/base-system/glibc/elf/reldep6mod4.c`
- **Purpose:** Alternate definitions `foo=10`, `weak=30`.
- **Integration:** Supplies weak symbol used by `reldep6mod1` logic.
- **Risks/study notes:** Verifies correct binding override and call targets.

### `sources/base-system/glibc/elf/reldep7.c`
- **Purpose:** Tests weak symbol coexistence across two globally loaded DSOs.
- **Key symbols:** obtains `mod1_bar`/`mod2_bar` function pointers and calls before/after closing one handle.
- **Deps/integration:** Uses `reldep7mod1`/`reldep7mod2`.
- **Risks/study notes:** Checks isolation of each DSO’s internal weak binding.

### `sources/base-system/glibc/elf/reldep7mod1.c`
- **Purpose:** Defines weak `foo` returning `1`; `mod1_bar` calls it.
- **Integration:** One side of weak-binding test pair.
- **Risks/study notes:** Weak attribute behavior is test-critical.

### `sources/base-system/glibc/elf/reldep7mod2.c`
- **Purpose:** Defines weak `foo` returning `2`; `mod2_bar` calls it.
- **Integration:** Counterpart in weak-binding coexistence test.
- **Risks/study notes:** Ensures symbol resolution does not incorrectly merge.

### `sources/base-system/glibc/elf/reldep8.c`
- **Purpose:** Lifecycle test loading `reldep8mod3.so`, then `dlclose`, then `abort`.
- **Integration:** Expected exit behavior likely comes from constructors/destructors in dependency chain.
- **Risks/study notes:** Harness interprets abnormal control flow intentionally.

### `sources/base-system/glibc/elf/reldep8mod1.c`
- **Purpose:** Module with destructor calling `exit(0)` through `foo`.
- **Integration:** Used to validate destructor execution path.
- **Risks/study notes:** Aggressive destructor side effect.

### `sources/base-system/glibc/elf/reldep8mod2.c`
- **Purpose:** Constructor invokes external `baz`.
- **Integration:** Triggers dependency callback on load.
- **Risks/study notes:** Constructor ordering-sensitive.

### `sources/base-system/glibc/elf/reldep8mod3.c`
- **Purpose:** Minimal module (`int x`) to anchor dependency chain.
- **Integration:** Loaded by `reldep8.c`.
- **Risks/study notes:** None.

### `sources/base-system/glibc/elf/reldep9.c`
- **Purpose:** Similar lifecycle/abort test with different constructor/destructor topology.
- **Integration:** Loads `reldep9mod3.so`.
- **Risks/study notes:** Designed to expose order bugs in init/fini processing.

### `sources/base-system/glibc/elf/reldep9mod1.c`
- **Purpose:** Module combining destructor (`bar`) and constructor (`destr`) interactions.
- **Key symbols:** destructor exits via `foo`; constructor calls external `baz`.
- **Integration:** Used in reldep9 ordering scenario.
- **Risks/study notes:** Constructor/destructor side effects intentionally strong.

### `sources/base-system/glibc/elf/reldep9mod2.c`
- **Purpose:** Provides `baz()`.
- **Integration:** Dependency target for `reldep9mod1` constructor.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/reldep9mod3.c`
- **Purpose:** Minimal anchor module (`int x`).
- **Integration:** Entry DSO in `reldep9`.
- **Risks/study notes:** None.

### `sources/base-system/glibc/elf/reldepmod1.c`
- **Purpose:** Provider module with stateful global `some_var` and `foo()`.
- **Integration:** Core dependency-state target in `reldep*` tests.
- **Risks/study notes:** Used to detect state reset vs retention across unload/refcount changes.

### `sources/base-system/glibc/elf/reldepmod2.c`
- **Purpose:** `call_me` directly calls external `foo`.
- **Integration:** Straight dependency consumer.
- **Risks/study notes:** Baseline for direct relocation binding.

### `sources/base-system/glibc/elf/reldepmod3.c`
- **Purpose:** `call_me` resolves `foo` via `dlsym(RTLD_DEFAULT)`.
- **Integration:** Tests global-scope lookup dependency behavior.
- **Risks/study notes:** Runtime lookup error path included.

### `sources/base-system/glibc/elf/reldepmod4.c`
- **Purpose:** `call_me` does nested `dlopen`/`dlsym`/`dlclose` of `reldepmod1`.
- **Integration:** Exercises per-call load/unload and handle lifecycle.
- **Risks/study notes:** Useful for reentrancy and cleanup regressions.

### `sources/base-system/glibc/elf/reldepmod5.c`
- **Purpose:** Simple `foo` provider returning 42.
- **Integration:** Used by `reldepmod6`/`reldep5`.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/reldepmod6.c`
- **Purpose:** Exports `bar` that calls external `call_me`.
- **Integration:** Consumer module in implicit dependency test.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/elf/resolvfail.c`
- **Purpose:** Repeatedly verifies failed `dlsym` returns NULL and sets `dlerror`.
- **Key symbols/config:** loop 10,000 iterations for stability.
- **Deps/integration:** Uses loaded `testobj1.so`.
- **Risks/study notes:** Good regression test for error-state handling consistency.

### `sources/base-system/glibc/elf/restest1.c`
- **Purpose:** Confirms distinct DSOs with same symbol name can produce different behavior.
- **Key symbols:** load `testobj1.so` and `testobj1_1.so`, call `obj1func1`.
- **Deps/integration:** Verifies resolver/cache separation by object.
- **Risks/study notes:** Expects deterministic outputs `42` and `72`.

### `sources/base-system/glibc/elf/restest2.c`
- **Purpose:** Tests `RTLD_NEXT` interposition by overriding `getpid`.
- **Key symbols:** local `getpid` wrapper, `dlsym(RTLD_NEXT,"getpid")`, global `pid/pid2`.
- **Deps/integration:** Ensures main calls override path then next-chain function.
- **Risks/study notes:** Sensitive to symbol binding model and compiler optimizations.

### `sources/base-system/glibc/elf/rtld-Rules`
- **Purpose:** Specialized make rules to build `rtld-libc.a` and per-subdir `rtld-*.os`.
- **Key symbols/config:** `rtld-subdirs`, `rtld-modules`, recursive `rtld-subdir-make`, `rtld-CFLAGS` hardening disables.
- **Deps/integration:** Build-system glue between `elf/Makefile` and subdir makefiles.
- **Risks/study notes:** Complex conditional make logic; easy to break incremental/dependency handling.

### `sources/base-system/glibc/elf/rtld-debugger-interface.txt`
- **Purpose:** Spec document for runtime linker debugger rendezvous/probe interfaces.
- **Key symbols:** `r_debug`, `r_debug_extended`, state transitions, probe names (`map_*`, `reloc_*`, etc.).
- **Deps/integration:** Conceptual contract used by debuggers and tracing tools.
- **Risks/study notes:** Essential reference when changing link-map/debug-notification behavior.

