# Research: sources/base-system/glibc/elf/tst-_dl_addr_inside_object.c

Source group: `group-002278-cb9b868d1e48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/elf/rtld.c`
- **Purpose:** Core runtime dynamic linker (`ld.so`) startup and orchestration path: self-relocation, env/CLI parsing, object mapping, relocation, TLS/security setup, auditing, debugger notifications, and handoff to user entry.
- **Key symbols/config:** `_dl_start`, `_dl_start_final`, `dl_main`, `process_envvars_*`, `handle_preload_list`, `load_audit_modules`, `init_tls`, `security_init`, `rtld_setup_main_map/phdr`; globals `_rtld_global`, `_rtld_global_ro`, `_dl_rtld_map`; modes (`rtld_mode_*`), `LD_*` controls, `DT_AUDIT/DT_DEPAUDIT`, vDSO setup, HP timing gates.
- **Dependencies/integration/risk notes:** Integrates almost every ELF loader subsystem (`dl-map`, relocator, TLS, tunables, audit, cache, debug). Extremely order-sensitive (pre/post relocation, early TLS before audit constructors, secure-mode env stripping, RELRO timing). High regression risk around namespace/audit/TLS interactions and stack/env/auxv rewriting when invoked as program.

### `sources/base-system/glibc/elf/rtld_static_init.c`
- **Purpose:** Partial initialization path for `ld.so` when used through static `dlopen` scenarios.
- **Key symbols/config:** `__rtld_static_init`, `_dlfcn_hook`, `_dl_lookup_direct` lookup of `_rtld_global_ro` (`GLIBC_PRIVATE` hashed identifiers).
- **Dependencies/integration/risk notes:** Writes only relocation-safe `rtld_global_ro` fields before full relocation; bridges static libc and dynamic loader hooks. Risk is ABI/layout drift in `_rtld_global_ro` and misuse of fields needing relocations.

### `sources/base-system/glibc/elf/setup-vdso.h`
- **Purpose:** Inline helper to synthesize a `link_map` for kernel-provided vDSO and register it with loader state.
- **Key symbols/config:** `setup_vdso`, `GLRO(dl_sysinfo_dso)`, `GLRO(dl_sysinfo_map)`, optional `GLRO(dl_sysinfo)`.
- **Dependencies/integration/risk notes:** Depends on ELF headers/program headers and namespace list insertion; asserts no PT_TLS. Critical for audit/object-list consistency and symbol lookup against vDSO.

### `sources/base-system/glibc/elf/simple-dl-hash.h`
- **Purpose:** Test/benchmark implementation of classic ELF hash.
- **Key symbols/config:** `__simple_dl_elf_hash`.
- **Dependencies/integration/risk notes:** Standalone helper mirroring real `dl-hash` behavior for validation/perf comparisons; not production path.

### `sources/base-system/glibc/elf/simple-dl-new-hash.h`
- **Purpose:** Test/benchmark implementation of GNU “new hash” style function.
- **Key symbols/config:** `__simple_dl_new_hash` (djb2-like loop).
- **Dependencies/integration/risk notes:** Used for correctness/perf experiments vs production `dl-new-hash`; not loader-critical directly.

### `sources/base-system/glibc/elf/sln.c`
- **Purpose:** Minimal symlink creation utility (`sln`) usable in recovery/bootstrap contexts.
- **Key symbols/config:** `makesymlink`, `makesymlinks`, CLI (`--help`, `--version`, `src dest|file`).
- **Dependencies/integration/risk notes:** Uses libc/stdio/stat/symlink APIs and gettext; validates destination not directory, removes old targets, parses batch file lines. Risks: simplistic parsing/whitespace handling and non-atomic replace semantics.

### `sources/base-system/glibc/elf/sofini.c`
- **Purpose:** Emits `.eh_frame` sentinel terminator word.
- **Key symbols/config:** `__FRAME_END__` in `.eh_frame`.
- **Dependencies/integration/risk notes:** Toolchain/unwind integration detail; tiny but correctness-critical for unwind table termination.

### `sources/base-system/glibc/elf/sotruss-lib.c`
- **Purpose:** Audit module backend for `sotruss`, tracing PLT call entries/exits with basic argument/return capture.
- **Key symbols/config:** `la_version`, `la_objopen`, `la_symbind{32,64}`, arch `la_*_pltenter/pltexit`, env controls (`SOTRUSS_*`), `fromlist/tolist`, `out_file`.
- **Dependencies/integration/risk notes:** Relies on rtld audit ABI and arch-specific register structs. Integration risk: architecture coverage gaps, bind-now reducing callback availability, output descriptor lifetime/side effects.

### `sources/base-system/glibc/elf/sotruss.sh`
- **Purpose:** Front-end shell wrapper configuring env and `LD_AUDIT` for `sotruss-lib.so`.
- **Key symbols/config:** Options `--from/--to/--output/--follow/--exit/--lib`, `SOTRUSS_*`, `LD_AUDIT`.
- **Dependencies/integration/risk notes:** Depends on installed audit library path template substitution. Risks are shell parsing edge cases and option ambiguity handling.

### `sources/base-system/glibc/elf/sprof.c`
- **Purpose:** Offline reader/reporter for shared-object profiling files (`*.profile`) producing flat profile, call graph, call pairs.
- **Key symbols/config:** Modes (`-p/-q/-c`), `load_shobj`, `load_profdata`, `read_symbols`, `count_*`, `add_arcs`, report generators; format validation against `gmon` headers.
- **Dependencies/integration/risk notes:** Depends on ELF metadata, `dlopen` map introspection, mmap/pread, optional `.gnu_debuglink`. Risks: stripped binaries reduce fidelity; extensive file-offset correctness checks mitigate malformed input.

### `sources/base-system/glibc/elf/static-stubs.c`
- **Purpose:** Provides unwind/cancellation stubs for static links to avoid `libgcc_eh` dependency.
- **Key symbols/config:** `_Unwind_Resume`, `__gcc_personality_v0` both `abort`.
- **Dependencies/integration/risk notes:** Includes fatal-path code; safe because these paths should be unreachable in intended static programs. Misuse leads to immediate abort.

### `sources/base-system/glibc/elf/stringtable.c`
- **Purpose:** Hash-based string interning and finalized serialized string table builder for `ld.so.cache` generation.
- **Key symbols/config:** `stringtable_add`, `stringtable_finalize`, `stringtable_rehash`, FNV-1a hash, suffix-sharing (“tail merging”) ordering.
- **Dependencies/integration/risk notes:** Used by `ldconfig` path/cache emitters; robust overflow checks and bounded-table guards. Risk centers on offset arithmetic/rehash correctness and deterministic serialization expectations.

### `sources/base-system/glibc/elf/stringtable.h`
- **Purpose:** Public interface/types for string table builder/finalizer/free routines.
- **Key symbols/config:** `struct stringtable_entry`, `struct stringtable`, `struct stringtable_finalized`, APIs `stringtable_add/finalize/free`.
- **Dependencies/integration/risk notes:** Shared contract for ldconfig/tests; offset field consumed downstream when emitting cache records.

### `sources/base-system/glibc/elf/stringtable_free.c`
- **Purpose:** Deallocator for `stringtable` structures (notably for tests).
- **Key symbols/config:** `stringtable_free`.
- **Dependencies/integration/risk notes:** Frees bucket chains and resets table to zero-init reusable state.

### `sources/base-system/glibc/elf/testobj.h`
- **Purpose:** Shared prototypes for ELF/audit/preload test DSOs.
- **Key symbols/config:** `preload`, `foo`, `objNfuncM` declarations.
- **Dependencies/integration/risk notes:** Keeps cross-test symbol signatures consistent for link/interposition scenarios.

### `sources/base-system/glibc/elf/testobj1.c`
- **Purpose:** Test DSO exposing simple functions and `preload` chain behavior via `RTLD_NEXT`.
- **Key symbols/config:** `obj1func1/2`, `preload`.
- **Dependencies/integration/risk notes:** Exercises symbol interposition stack among preloaded DSOs.

### `sources/base-system/glibc/elf/testobj1_1.c`
- **Purpose:** Alternate implementation variant for `obj1func1`.
- **Key symbols/config:** `obj1func1` calls `obj1func2`.
- **Dependencies/integration/risk notes:** Used to validate replacement/override behavior across builds.

### `sources/base-system/glibc/elf/testobj2.c`
- **Purpose:** Test DSO chaining to `obj1func1`, with `preload` passthrough and extra `p()` symbol.
- **Key symbols/config:** `obj2func1/2`, `preload`, `p`.
- **Dependencies/integration/risk notes:** Supports dependency-graph and symbol-resolution test cases.

### `sources/base-system/glibc/elf/testobj3.c`
- **Purpose:** Additional preload/interposition test DSO.
- **Key symbols/config:** `obj3func1/2`, `preload`.
- **Dependencies/integration/risk notes:** Similar role to other `testobj*` modules; broadens chain depth.

### `sources/base-system/glibc/elf/testobj4.c`
- **Purpose:** Additional function/preload test DSO variant.
- **Key symbols/config:** `obj4func1/2`, `preload`.
- **Dependencies/integration/risk notes:** Used in multi-DSO call/interposition ordering checks.

### `sources/base-system/glibc/elf/testobj5.c`
- **Purpose:** Additional function/preload test DSO variant.
- **Key symbols/config:** `obj5func1/2`, `preload`.
- **Dependencies/integration/risk notes:** Same integration pattern as `testobj3/4`.

### `sources/base-system/glibc/elf/testobj6.c`
- **Purpose:** Terminal preload implementation with observable output.
- **Key symbols/config:** `obj6func1/2`, `preload` prints and returns input.
- **Dependencies/integration/risk notes:** Useful to verify end-of-chain behavior and side-effect ordering.

### `sources/base-system/glibc/elf/tlsdeschtab.h`
- **Purpose:** Shared-mode helper for per-map TLS descriptor dynamic argument caching.
- **Key symbols/config:** `hash_tlsdesc`, `eq_tlsdesc`, `map_generation`, `_dl_make_tlsdesc_dynamic`.
- **Dependencies/integration/risk notes:** Uses internal hashtable and TLS slot-generation metadata; correctness affects TLSDESC relocations and DTV update behavior. Allocation failures are surfaced via `NULL`.

### `sources/base-system/glibc/elf/tst-_dl_addr_inside_object.c`
- **Purpose:** Unit tests boundary and wraparound behavior of `_dl_addr_inside_object`.
- **Key symbols/config:** Crafted `link_map`/`PT_LOAD` cases including edge over/underflow.
- **Dependencies/integration/risk notes:** Guards against address arithmetic bugs in loader object-range checks.

### `sources/base-system/glibc/elf/tst-absolute-sym-lib.c`
- **Purpose:** Helper DSO returning address of linker-script-defined absolute symbol.
- **Key symbols/config:** `get_absolute`, `extern char absolute`.
- **Dependencies/integration/risk notes:** Validates absolute symbol relocation/address handling.

### `sources/base-system/glibc/elf/tst-absolute-sym-lib.lds`
- **Purpose:** Linker script defining `absolute = 0x55aa`.
- **Key symbols/config:** absolute symbol assignment.
- **Dependencies/integration/risk notes:** Input artifact for absolute symbol test.

### `sources/base-system/glibc/elf/tst-absolute-sym.c`
- **Purpose:** Main test asserting `get_absolute()` returns absolute address `0x55aa`.
- **Key symbols/config:** `do_test`, `FAIL_EXIT1`.
- **Dependencies/integration/risk notes:** Regression check for BZ #19818.

### `sources/base-system/glibc/elf/tst-absolute-zero-lib.c`
- **Purpose:** DSO helper for absolute-zero symbol variant.
- **Key symbols/config:** `get_absolute`.
- **Dependencies/integration/risk notes:** Pairs with zero-valued linker-script symbol case.

### `sources/base-system/glibc/elf/tst-absolute-zero-lib.lds`
- **Purpose:** Linker script setting `absolute = 0`.
- **Key symbols/config:** zero absolute symbol.
- **Dependencies/integration/risk notes:** Input for BZ #23307 regression.

### `sources/base-system/glibc/elf/tst-absolute-zero.c`
- **Purpose:** Main test asserting returned absolute symbol pointer is null.
- **Key symbols/config:** `do_test`, `ref = 0`.
- **Dependencies/integration/risk notes:** Ensures zero absolute symbol handling is not offset-adjusted incorrectly.

### `sources/base-system/glibc/elf/tst-addr1.c`
- **Purpose:** Validates `dladdr` symbol-name resolution for `printf`.
- **Key symbols/config:** `dladdr`, checks for `printf/_IO_printf` or `__printfieee128`.
- **Dependencies/integration/risk notes:** Architecture/ABI-conditional expectations; catches symbol alias table ordering regressions.

### `sources/base-system/glibc/elf/tst-align.c`
- **Purpose:** Tests stack alignment behavior when calling into a DSO.
- **Key symbols/config:** `dlopen("tst-alignmod.so")`, `dlsym("in_dso")`.
- **Dependencies/integration/risk notes:** Depends on companion module constructor/destructor checks.

### `sources/base-system/glibc/elf/tst-align2.c`
- **Purpose:** Extended alignment test across constructors/destructors and forked child.
- **Key symbols/config:** `TEST_STACK_ALIGN`, pipe protocol (`A/B/C/D`), `in_dso`.
- **Dependencies/integration/risk notes:** Verifies destructor execution count/order and alignment in both main binary and DSO.

### `sources/base-system/glibc/elf/tst-align3.c`
- **Purpose:** Checks PT_LOAD alignment effect via aligned global in executable plus DSO load test.
- **Key symbols/config:** `bar` aligned, `do_load_test`, `is_aligned`.
- **Dependencies/integration/risk notes:** Complements loader segment alignment validation.

### `sources/base-system/glibc/elf/tst-alignmod.c`
- **Purpose:** DSO side of basic stack-alignment test.
- **Key symbols/config:** constructor/destructor with `TEST_STACK_ALIGN`, `in_dso`.
- **Dependencies/integration/risk notes:** Communicates failure via shared result pointer.

### `sources/base-system/glibc/elf/tst-alignmod2.c`
- **Purpose:** DSO side for advanced destructor/alignment IPC test.
- **Key symbols/config:** `in_dso(result,test_destructors,fd)`, destructor writes `C/D`.
- **Dependencies/integration/risk notes:** Tightly coupled to `tst-align2` pipe protocol.

### `sources/base-system/glibc/elf/tst-alignmod3.c`
- **Purpose:** DSO aligned-global checker for PT_LOAD alignment test.
- **Key symbols/config:** aligned `foo`, `do_load_test`.
- **Dependencies/integration/risk notes:** Called by `tst-align3`.

### `sources/base-system/glibc/elf/tst-array1-static.c`
- **Purpose:** Static variant wrapper of `tst-array1`.
- **Key symbols/config:** `#include "tst-array1.c"`.
- **Dependencies/integration/risk notes:** Reuses same constructor/array-order logic under static link mode.

### `sources/base-system/glibc/elf/tst-array1.c`
- **Purpose:** Verifies preinit/init/fini array ordering plus constructor/destructor priorities in executable.
- **Key symbols/config:** `.preinit_array`, `.init_array`, `.fini_array`, constructor/destructor priority `1000`.
- **Dependencies/integration/risk notes:** Canonical baseline for array-order semantics.

### `sources/base-system/glibc/elf/tst-array1.exp`
- **Purpose:** Expected stdout sequence for `tst-array1`.
- **Key symbols/config:** Ordered preinit→init→fini lines.
- **Dependencies/integration/risk notes:** Golden output for test harness comparison.

### `sources/base-system/glibc/elf/tst-array2.c`
- **Purpose:** Variant of array-order test source reuse.
- **Key symbols/config:** Includes `tst-array1.c`.
- **Dependencies/integration/risk notes:** Built with DSO dependency to compare combined init/fini ordering (see `.exp`/dep file).

### `sources/base-system/glibc/elf/tst-array2.exp`
- **Purpose:** Expected sequence including DSO constructor/array/destructor ordering.
- **Key symbols/config:** Interleaving of executable and DSO init/fini lines.
- **Dependencies/integration/risk notes:** Detects regressions in global init/fini order across dependency boundaries.

### `sources/base-system/glibc/elf/tst-array2dep.c`
- **Purpose:** DSO providing constructor/destructor and init/fini arrays for array-order tests.
- **Key symbols/config:** “DSO init/fini” prints and `.init_array/.fini_array`.
- **Dependencies/integration/risk notes:** Companion module for `tst-array2/4`.

### `sources/base-system/glibc/elf/tst-array3.c`
- **Purpose:** Another reuse variant of array test.
- **Key symbols/config:** includes `tst-array1.c`.
- **Dependencies/integration/risk notes:** Build-system-level scenario variation, same logical checks.

### `sources/base-system/glibc/elf/tst-array4.c`
- **Purpose:** Tests runtime `dlopen`/`dlclose` interaction with constructor/fini arrays.
- **Key symbols/config:** wraps `tst-array1` main (`array1_main`), opens `tst-array2dep.so`.
- **Dependencies/integration/risk notes:** Verifies DSO init/fini sequencing around explicit load/unload.

### `sources/base-system/glibc/elf/tst-array4.exp`
- **Purpose:** Expected output for `tst-array4` load/unload sequence.
- **Key symbols/config:** DSO init/fini appears between executable init/fini phases.
- **Dependencies/integration/risk notes:** Golden file for regression detection.

### `sources/base-system/glibc/elf/tst-array5-static.c`
- **Purpose:** Static wrapper for argv-passing preinit/init array test.
- **Key symbols/config:** includes `tst-array5.c`.
- **Dependencies/integration/risk notes:** Confirms behavior under static linking.

### `sources/base-system/glibc/elf/tst-array5-static.exp`
- **Purpose:** Expected static output (preinit + executable init).
- **Key symbols/config:** output includes executable basename.
- **Dependencies/integration/risk notes:** Golden output for static variant.

### `sources/base-system/glibc/elf/tst-array5.c`
- **Purpose:** Verifies argc/argv propagation into preinit/init array handlers in executable.
- **Key symbols/config:** function-pointer arrays typed `(int,char**)`, basename extraction from `argv[0]`.
- **Dependencies/integration/risk notes:** Checks ABI/convention for startup callbacks.

### `sources/base-system/glibc/elf/tst-array5.exp`
- **Purpose:** Expected output for dynamic variant including DSO init-array message.
- **Key symbols/config:** ordered preinit(exe) → init(DSO) → init(exe).
- **Dependencies/integration/risk notes:** Validates callback argument wiring and cross-object ordering.

### `sources/base-system/glibc/elf/tst-array5dep.c`
- **Purpose:** DSO init-array handler that inspects executable argv name.
- **Key symbols/config:** `.init_array` function with `(int,char**)`.
- **Dependencies/integration/risk notes:** Companion for `tst-array5`.

### `sources/base-system/glibc/elf/tst-asm-helper.h`
- **Purpose:** Test-only asm macros for GNU property notes when normal sysdep headers are unavailable.
- **Key symbols/config:** AArch64 `GNU_PROPERTY` macro, `FEATURE_1_*` flags (BTI/PAC/GCS).
- **Dependencies/integration/risk notes:** Used by assembly tests to emit `.note.gnu.property`; architecture-scoped.

### `sources/base-system/glibc/elf/tst-audit-tlsdesc-dlopen.c`
- **Purpose:** Tests TLSDESC + `DT_AUDIT` correctness with `dlopen` and thread access to TLS vars/functions.
- **Key symbols/config:** `xdlopen/xdlsym`, `xpthread_create`, checks `get_global*`, `get_local*`, `set_global2`.
- **Dependencies/integration/risk notes:** Exercises TLS allocation/isolation and audit namespace side effects.

### `sources/base-system/glibc/elf/tst-audit-tlsdesc-dlopen2.c`
- **Purpose:** Reproducer for bug 32412: auditor-triggered loading of TLS modules and DTV resizing.
- **Key symbols/config:** loop loads `tst-tlsmod17a*.so`, invokes symbol to force TLS allocation.
- **Dependencies/integration/risk notes:** Stresses namespace/TLS growth interactions under auditing.

### `sources/base-system/glibc/elf/tst-audit-tlsdesc-mod1.c`
- **Purpose:** TLS-using module #1 for TLSDESC audit tests.
- **Key symbols/config:** `__thread global1`, static `local1`, `get_global1/get_local1/set_global2`.
- **Dependencies/integration/risk notes:** Cross-DSO TLS reference to `global2` validates external TLS relocation.

### `sources/base-system/glibc/elf/tst-audit-tlsdesc-mod2.c`
- **Purpose:** TLS-using module #2 for TLSDESC audit tests.
- **Key symbols/config:** `__thread global2`, static `local2`, getters.
- **Dependencies/integration/risk notes:** Complements module #1 for multi-DSO TLS interactions.

### `sources/base-system/glibc/elf/tst-audit-tlsdesc.c`
- **Purpose:** Direct (non-dlopen) TLSDESC + audit TLS behavior test.
- **Key symbols/config:** extern TLS `global1/global2`, thread routine updates and validates.
- **Dependencies/integration/risk notes:** Ensures basic audited process/thread TLS semantics hold.

### `sources/base-system/glibc/elf/tst-audit1.c`
- **Purpose:** Test source reuse via inclusion of `../io/pwd.c`.
- **Key symbols/config:** compile-time include pattern.
- **Dependencies/integration/risk notes:** Primarily build/test wiring; behavior inherited from included source.

### `sources/base-system/glibc/elf/tst-audit11.c`
- **Purpose:** Tests versioned symbol binding when `la_objsearch` replaces a DSO path.
- **Key symbols/config:** `dlopen("$ORIGIN/tst-audit11mod1.so")`.
- **Dependencies/integration/risk notes:** Validates audit-induced remap still satisfies version requirements.

### `sources/base-system/glibc/elf/tst-audit11mod1.c`
- **Purpose:** Directly loaded module calling `f2` in dependent DSO.
- **Key symbols/config:** `f1 -> f2`.
- **Dependencies/integration/risk notes:** Enables versioned dependency resolution test path.

### `sources/base-system/glibc/elf/tst-audit11mod2.c`
- **Purpose:** Provides `f2` target for audit11 dependency chain.
- **Key symbols/config:** `f2` returns 42.
- **Dependencies/integration/risk notes:** Used with version script (`.map`) to enforce symbol versioning.

### `sources/base-system/glibc/elf/tst-audit11mod2.map`
- **Purpose:** Version script exporting `f2` in version node `V1`.
- **Key symbols/config:** `global: f2; local: *;`.
- **Dependencies/integration/risk notes:** Required for versioned lookup behavior in audit11.

### `sources/base-system/glibc/elf/tst-audit12.c`
- **Purpose:** Ensures symbol binding uses DSO replacement from `la_objsearch`.
- **Key symbols/config:** loads mod1, resolves `f1`, expects return `43`.
- **Dependencies/integration/risk notes:** Regression guard for replacement-object binding correctness.

### `sources/base-system/glibc/elf/tst-audit12mod1.c`
- **Purpose:** Caller module for replacement test (`f1 -> f2`).
- **Key symbols/config:** `f1`.
- **Dependencies/integration/risk notes:** Dependency target swapped by audit module.

### `sources/base-system/glibc/elf/tst-audit12mod2.c`
- **Purpose:** Original referenced DSO (returns 42) before audit replacement.
- **Key symbols/config:** `f2`.
- **Dependencies/integration/risk notes:** Baseline dependency replaced by mod3 in test scenario.

### `sources/base-system/glibc/elf/tst-audit12mod2.map`
- **Purpose:** Version script for mod2 symbol `f2` (`V1`).
- **Key symbols/config:** version node + export rules.
- **Dependencies/integration/risk notes:** Ensures versioned linkage behavior during replacement.

### `sources/base-system/glibc/elf/tst-audit12mod3.c`
- **Purpose:** Replacement DSO loaded by audit module, with `f2` returning 43.
- **Key symbols/config:** `f2`.
- **Dependencies/integration/risk notes:** Confirms audit path substitution effect.

### `sources/base-system/glibc/elf/tst-audit13.c`
- **Purpose:** Runtime harness for invalid audit-version handling (BZ#24122).
- **Key symbols/config:** simple PLT call (`puts`) to trigger audit callbacks if incorrectly accepted.
- **Dependencies/integration/risk notes:** Expects bad auditor to be ignored safely.

### `sources/base-system/glibc/elf/tst-audit13mod1.c`
- **Purpose:** Auditor intentionally returning `la_version=0` and aborting in all other hooks if called.
- **Key symbols/config:** full `la_*` callback set exits failure; arch `pltenter/pltexit`.
- **Dependencies/integration/risk notes:** Strong negative test that loader rejects incompatible auditor before invoking other hooks.

### `sources/base-system/glibc/elf/tst-audit14.c`
- **Purpose:** Minimal main program for DT_AUDIT test with one audit module.
- **Key symbols/config:** trivial `do_test`.
- **Dependencies/integration/risk notes:** Outcome validated through expected audit log file.

### `sources/base-system/glibc/elf/tst-audit14.exp`
- **Purpose:** Expected stderr/info line for one loaded audit module.
- **Key symbols/config:** `tst-auditlogmod-1.so loaded`.
- **Dependencies/integration/risk notes:** Golden text for harness.

### `sources/base-system/glibc/elf/tst-audit14a.c`
- **Purpose:** Source alias/variant of `tst-audit14`.
- **Key symbols/config:** includes base test file.
- **Dependencies/integration/risk notes:** Build permutation coverage.

### `sources/base-system/glibc/elf/tst-audit15.c`
- **Purpose:** Variant expecting two audit modules.
- **Key symbols/config:** includes `tst-audit14.c`.
- **Dependencies/integration/risk notes:** Multi-auditor load-order validation via `.exp`.

### `sources/base-system/glibc/elf/tst-audit15.exp`
- **Purpose:** Expected logs for two audit modules loaded.
- **Key symbols/config:** module 1 and 2 messages.
- **Dependencies/integration/risk notes:** Golden output.

### `sources/base-system/glibc/elf/tst-audit16.c`
- **Purpose:** Variant expecting three audit modules.
- **Key symbols/config:** includes `tst-audit14.c`.
- **Dependencies/integration/risk notes:** Tests larger audit list handling.

### `sources/base-system/glibc/elf/tst-audit16.exp`
- **Purpose:** Expected logs for three audit modules.
- **Key symbols/config:** module 1/2/3 load messages.
- **Dependencies/integration/risk notes:** Golden output.

### `sources/base-system/glibc/elf/tst-audit17.c`
- **Purpose:** DT_AUDIT test where audit module is not linked against libc.
- **Key symbols/config:** trivial `do_test`.
- **Dependencies/integration/risk notes:** Ensures loader tolerates lean auditor dependencies.

### `sources/base-system/glibc/elf/tst-audit18.c`
- **Purpose:** Validates audit callbacks in `dlmopen` scenarios via subprocess and log parsing.
- **Key symbols/config:** `--restart` flow, `xdlmopen` on `LIBC_SO` and test module, expected `la_*` names.
- **Dependencies/integration/risk notes:** Covers namespace creation plus callback coverage; parser-based validation can be brittle to output format changes.

### `sources/base-system/glibc/elf/tst-audit18mod.c`
- **Purpose:** Tiny module for `tst-audit18` secondary namespace loading.
- **Key symbols/config:** `foo` returns 10.
- **Dependencies/integration/risk notes:** Functional probe for `dlmopen` symbol resolution.

### `sources/base-system/glibc/elf/tst-audit19a.c`
- **Purpose:** Verifies no profiling relocation array allocated when auditor lacks PLT enter/exit hooks (BZ#15533).
- **Key symbols/config:** checks `link_map->l_reloc_result == NULL`.
- **Dependencies/integration/risk notes:** Prevents unnecessary profiling overhead/resource allocation.

### `sources/base-system/glibc/elf/tst-audit19b.c`
- **Purpose:** Ensures `la_symbind` activity with lazy resolution when auditor has PLT hooks.
- **Key symbols/config:** subprocess with `LD_AUDIT=tst-auditmod18b.so`, output scan for `la_symbind:` line.
- **Dependencies/integration/risk notes:** Detects hook invocation regressions; contains suspicious `startswith(... ) == 0` logic worth review.

### `sources/base-system/glibc/elf/tst-audit19bmod.c`
- **Purpose:** Function provider module for audit19b.
- **Key symbols/config:** `tst_audit18bmod1_func`.
- **Dependencies/integration/risk notes:** Target symbol expected in audit logs.

### `sources/base-system/glibc/elf/tst-audit2.c`
- **Purpose:** Tests that TLS is initialized early enough when loader calls interposed `calloc`.
- **Key symbols/config:** interposed `calloc`, TLS vars `magic[]`, `calloc_called`, `dlopen` trigger.
- **Dependencies/integration/risk notes:** Strong integration check of rtld TLS setup timing vs allocator interposition.

### `sources/base-system/glibc/elf/tst-audit20.c`
- **Purpose:** Placeholder harness for audit-module `dlopen` failure behavior.
- **Key symbols/config:** trivial `do_test`.
- **Dependencies/integration/risk notes:** Behavior validated by external test setup/audit module expectations.

### `sources/base-system/glibc/elf/tst-audit21.c`
- **Purpose:** Tests `LD_AUDIT` coexistence with static TLS model (`initial-exec`) across threads.
- **Key symbols/config:** `volatile __thread int out` with `tls_model("initial-exec")`, thread checks.
- **Dependencies/integration/risk notes:** Guards static TLS correctness under auditing.

### `sources/base-system/glibc/elf/tst-audit22.c`
- **Purpose:** Verifies DT_AUDIT and vDSO interaction/address consistency.
- **Key symbols/config:** `getauxval(AT_SYSINFO_EHDR)`, subprocess restart, parses `vdso:` and `vdso found:` lines.
- **Dependencies/integration/risk notes:** Handles arch case where vDSO `l_addr` may be zero; ensures auditor sees vDSO object.

### `sources/base-system/glibc/elf/tst-audit23.c`
- **Purpose:** Deep audit lifecycle test validating `la_activity`, `la_objopen`, `la_objclose` ordering and namespace semantics.
- **Key symbols/config:** restart flow, optional `--dlclose`, parsed object records (`lname/laddr/lmid/cookie`), expected object/namespace counts.
- **Dependencies/integration/risk notes:** Highly sensitive to callback ordering/contracts and special cases (vDSO, namespace deletion behavior noted in comments/bug 32068).

### `sources/base-system/glibc/elf/tst-audit23mod.c`
- **Purpose:** Extra module loaded in audit23 lifecycle test.
- **Key symbols/config:** `foo` returns 0.
- **Dependencies/integration/risk notes:** Provides non-libc object in base namespace for callback coverage.

### `sources/base-system/glibc/elf/tst-audit24a.c`
- **Purpose:** Tests `la_symbind` behavior with bind-now configuration.
- **Key symbols/config:** expects audited overrides to make `func1` return 1, `func2` return 2, and second module function return 10.
- **Dependencies/integration/risk notes:** Designed to fail if audit redirection/binding policy is wrong.

### `sources/base-system/glibc/elf/tst-audit24amod1.c`
- **Purpose:** Module whose `func1` aborts unless auditor rewrites binding; `func2` returns 2.
- **Key symbols/config:** `_Noreturn tst_audit24amod1_func1` abort.
- **Dependencies/integration/risk notes:** Negative-path sentinel for symbol-binding override correctness.

### `sources/base-system/glibc/elf/tst-audit24amod2.c`
- **Purpose:** Companion module with aborting function, expected to be redirected by audit logic.
- **Key symbols/config:** `_Noreturn tst_audit24amod2_func1` abort.
- **Dependencies/integration/risk notes:** Ensures bind-now/audit hooks truly intercept calls.

### `sources/base-system/glibc/elf/tst-audit24b.c`
- **Purpose:** Similar to 24a but for module lacking `.gnu.version` section.
- **Key symbols/config:** checks `func1 == 1`, `func2 == 2`.
- **Dependencies/integration/risk notes:** Ensures audit symbol binding works without version section metadata.

### `sources/base-system/glibc/elf/tst-audit24bmod1.c`
- **Purpose:** Module for 24b; baseline returns `-1` unless auditor remaps.
- **Key symbols/config:** `func1` returns -1, `func2` forwards to mod2.
- **Dependencies/integration/risk notes:** Detects whether audit path patches both direct and transitive calls.

### `sources/base-system/glibc/elf/tst-audit24bmod2.c`
- **Purpose:** Secondary module for 24b, returns -1 baseline.
- **Key symbols/config:** `tst_audit24bmod2_func1`.
- **Dependencies/integration/risk notes:** Supports transitive binding override checks.

### `sources/base-system/glibc/elf/tst-audit24c.c`
- **Purpose:** Reuses 24a test body but targets `LD_BIND_NOW=1` env-based configuration instead of link-time `-z now`.
- **Key symbols/config:** includes `tst-audit24a.c`.
- **Dependencies/integration/risk notes:** Confirms runtime bind-now path and link-time bind-now path behave equivalently for audit symbind.

