# Research: sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod12.cc

Source group: `group-002279-ed071c1cad73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/elf/tst-audit24d.c`
- **Purpose:** Main test for LD_AUDIT `la_symbind` behavior with bind-now semantics; verifies auditor can rewrite selected symbol bindings.
- **Key symbols/config:** Calls `tst_audit24dmod1_func1/func2`, `tst_audit24dmod2_func1`; expects results `1, 32, 10`.
- **Deps/integration + risks/study notes:** Relies on `tst-auditmod24d.so` and module graph; if audit replacement fails, callees abort, so failures are hard-stop and good for catching missed interposition.

### `sources/base-system/glibc/elf/tst-audit24dmod1.c`
- **Purpose:** Test DSO with one always-aborting function and one chained call to mod3.
- **Key symbols/config:** `_Noreturn tst_audit24dmod1_func1` calls `abort`; `tst_audit24dmod1_func2` returns `2 + tst_audit24dmod3_func1()`.
- **Deps/integration + risks/study notes:** Designed so auditor must intercept unsafe path; extra `;;` is harmless style noise.

### `sources/base-system/glibc/elf/tst-audit24dmod2.c`
- **Purpose:** Second DSO in call chain for audit24d.
- **Key symbols/config:** `_Noreturn tst_audit24dmod2_func1` calls `tst_audit24dmod4_func1` then aborts.
- **Deps/integration + risks/study notes:** Requires auditor to replace symbol to avoid abort path; validates inter-module binding control.

### `sources/base-system/glibc/elf/tst-audit24dmod3.c`
- **Purpose:** Third DSO; provides one aborting target and one benign function.
- **Key symbols/config:** `_Noreturn tst_audit24dmod3_func1` aborts; `tst_audit24dmod3_func2` returns `4`.
- **Deps/integration + risks/study notes:** Used by mod1 to test `refcook/defcook`-sensitive interception.

### `sources/base-system/glibc/elf/tst-audit24dmod4.c`
- **Purpose:** Leaf aborting module in audit24d graph.
- **Key symbols/config:** `_Noreturn tst_audit24dmod4_func1` aborts.
- **Deps/integration + risks/study notes:** Serves as “must-never-run” fallback to prove rewrite correctness.

### `sources/base-system/glibc/elf/tst-audit25.h`
- **Purpose:** Shared output-verification helper for audit25 tests.
- **Key symbols/config:** `compare_output(buffer,length,ref,reflen)` reads captured stderr lines, checks exact count and one-to-one membership.
- **Deps/integration + risks/study notes:** Uses glibc support wrappers (`xfmemopen`, `xgetline`); strict line count/order-insensitive membership means unexpected extra logging fails test.

### `sources/base-system/glibc/elf/tst-audit25a.c`
- **Purpose:** Driver for LD_AUDIT + LD_BIND_NOW flag interaction, variant A.
- **Key symbols/config:** `--restart` mode executes call sites; parent mode sets `LD_AUDIT=tst-auditmod25.so`, runs subprocess twice (with/without `LD_BIND_NOW=1`) and checks `la_symbind` flag outputs.
- **Deps/integration + risks/study notes:** Assumes specific link-time lazy/now mix (not in this file) and expected breadth-first resolution ordering under `LD_BIND_NOW`.

### `sources/base-system/glibc/elf/tst-audit25b.c`
- **Purpose:** Same framework as 25a, but different lazy/now layout expectations.
- **Key symbols/config:** Captures stderr and compares expected `la_symbind: <symbol> <0|1>` lines for two runs (default and `LD_BIND_NOW=1`).
- **Deps/integration + risks/study notes:** Sensitive to build flags of main/mod1/mod2; validates both NOPLT flags and symbol-resolution order changes.

### `sources/base-system/glibc/elf/tst-audit25mod1.c`
- **Purpose:** Module for audit25: creates dependency from mod1 to mod3.
- **Key symbols/config:** `tst_audit25mod1_func1` calls `tst_audit25mod3_func1`; `func2` empty.
- **Deps/integration + risks/study notes:** Gives auditor observable bind events for direct and transitive calls.

### `sources/base-system/glibc/elf/tst-audit25mod2.c`
- **Purpose:** Module for audit25: creates dependency from mod2 to mod4.
- **Key symbols/config:** `tst_audit25mod2_func1` calls mod4 function; `func2` empty.
- **Deps/integration + risks/study notes:** Used to distinguish lazy/now behavior in second branch of dependency graph.

### `sources/base-system/glibc/elf/tst-audit25mod3.c`
- **Purpose:** Leaf module for audit25 mod1 path.
- **Key symbols/config:** `tst_audit25mod3_func1` no-op.
- **Deps/integration + risks/study notes:** Exists only to produce bind events.

### `sources/base-system/glibc/elf/tst-audit25mod4.c`
- **Purpose:** Leaf module for audit25 mod2 path.
- **Key symbols/config:** `tst_audit25mod4_func1` no-op.
- **Deps/integration + risks/study notes:** Used for bind-event and NOPLT-flag verification.

### `sources/base-system/glibc/elf/tst-audit28.c`
- **Purpose:** Verifies `<dlfcn.h>` APIs remain usable when audit module is active.
- **Key symbols/config:** Opens pseudo-name `"mapped to libc"` and confirms same handle as `xdlopen(LIBC_SO, ... RTLD_NOLOAD)`.
- **Deps/integration + risks/study notes:** Depends on auditor `la_objsearch` remapping logic in `tst-auditmod28.so`.

### `sources/base-system/glibc/elf/tst-audit8.c`
- **Purpose:** Reuses `../io/pwd.c` test body in audit test context.
- **Key symbols/config:** Pure include-wrapper.
- **Deps/integration + risks/study notes:** Behavior determined by included source and build flags; wrapper itself has no local logic.

### `sources/base-system/glibc/elf/tst-audit9.c`
- **Purpose:** Basic audit/TLS interaction test via `dlopen` + `dlsym`.
- **Key symbols/config:** Loads `$ORIGIN/tst-auditmod9b.so`, calls `f`, returns `fp()-1`.
- **Deps/integration + risks/study notes:** Expected zero return if module-local TLS increments correctly.

### `sources/base-system/glibc/elf/tst-auditlogmod-1.c`
- **Purpose:** Auditor variant that logs load event.
- **Key symbols/config:** `la_version` writes `"info: tst-auditlogmod-1.so loaded"` then returns `LAV_CURRENT`.
- **Deps/integration + risks/study notes:** Minimal callback surface isolates module-load sequencing behavior.

### `sources/base-system/glibc/elf/tst-auditlogmod-2.c`
- **Purpose:** Same as variant 1 with distinct marker string.
- **Key symbols/config:** `la_version` emits variant-2 load line.
- **Deps/integration + risks/study notes:** Helps validate multi-auditor ordering/selection.

### `sources/base-system/glibc/elf/tst-auditlogmod-3.c`
- **Purpose:** Third load-logging auditor variant.
- **Key symbols/config:** `la_version` emits variant-3 load line.
- **Deps/integration + risks/study notes:** Useful for list-order and duplication tests.

### `sources/base-system/glibc/elf/tst-auditmany.c`
- **Purpose:** Main executable for many-auditors cookie test.
- **Key symbols/config:** `main` returns 0; test logic runs inside auditors.
- **Deps/integration + risks/study notes:** Not using support harness is intentional; pass/fail comes from auditor exits/logs.

### `sources/base-system/glibc/elf/tst-auditmanymod.h`
- **Purpose:** Shared template implementing auditor cookie validation.
- **Key symbols/config:** `la_objopen` prints map/cookie info, checks `map == (link_map*)*cookie`; `la_objclose` exits with failure if prior errors.
- **Deps/integration + risks/study notes:** Requires `MOD` macro per instantiation; uses stdout flushes for deterministic logs.

### `sources/base-system/glibc/elf/tst-auditmanymod1.c`
- **Purpose:** Auditor instance `MOD 1`.
- **Key symbols/config:** `#define MOD 1` + include template.
- **Deps/integration + risks/study notes:** Behavior fully inherited from template; distinguishes logs by MOD id.

### `sources/base-system/glibc/elf/tst-auditmanymod2.c`
- **Purpose:** Auditor instance `MOD 2`.
- **Key symbols/config:** Macro-only wrapper.
- **Deps/integration + risks/study notes:** Same template risks (cookie mismatch checks) apply.

### `sources/base-system/glibc/elf/tst-auditmanymod3.c`
- **Purpose:** Auditor instance `MOD 3`.
- **Key symbols/config:** Macro instantiation.
- **Deps/integration + risks/study notes:** Supports scale test for many auditors.

### `sources/base-system/glibc/elf/tst-auditmanymod4.c`
- **Purpose:** Auditor instance `MOD 4`.
- **Key symbols/config:** Macro instantiation.
- **Deps/integration + risks/study notes:** Same shared logic.

### `sources/base-system/glibc/elf/tst-auditmanymod5.c`
- **Purpose:** Auditor instance `MOD 5`.
- **Key symbols/config:** Macro instantiation.
- **Deps/integration + risks/study notes:** Same shared logic.

### `sources/base-system/glibc/elf/tst-auditmanymod6.c`
- **Purpose:** Auditor instance `MOD 6`.
- **Key symbols/config:** Macro instantiation.
- **Deps/integration + risks/study notes:** Same shared logic.

### `sources/base-system/glibc/elf/tst-auditmanymod7.c`
- **Purpose:** Auditor instance `MOD 7`.
- **Key symbols/config:** Macro instantiation.
- **Deps/integration + risks/study notes:** Same shared logic.

### `sources/base-system/glibc/elf/tst-auditmanymod8.c`
- **Purpose:** Auditor instance `MOD 8`.
- **Key symbols/config:** Macro instantiation.
- **Deps/integration + risks/study notes:** Same shared logic.

### `sources/base-system/glibc/elf/tst-auditmanymod9.c`
- **Purpose:** Auditor instance `MOD 9`.
- **Key symbols/config:** Macro instantiation.
- **Deps/integration + risks/study notes:** Same shared logic.

### `sources/base-system/glibc/elf/tst-auditmod-tlsdesc.c`
- **Purpose:** Minimal DT_AUDIT module for TLS descriptor scenarios.
- **Key symbols/config:** `la_version` returns `LAV_CURRENT`.
- **Deps/integration + risks/study notes:** Smoke auditor; useful to ensure mere presence does not break TLSDESC modules.

### `sources/base-system/glibc/elf/tst-auditmod-tlsdesc2.c`
- **Purpose:** Reproducer/fix-test for loading TLS-using modules from auditor context (bug 32412).
- **Key symbols/config:** In `la_version`, loops over `tst-tlsmod17a1..19.so`, `dlopen`+`dlsym`+call to force TLS allocation; exits on error.
- **Deps/integration + risks/study notes:** Stresses early allocator/DTV resize path before main malloc switch.

### `sources/base-system/glibc/elf/tst-auditmod1.c`
- **Purpose:** Full-feature demo auditor printing all major callbacks.
- **Key symbols/config:** Implements `la_version/activity/objsearch/objopen/preinit/objclose/symbind32/64`, plus arch-specific `pltenter/pltexit` via `tst-audit.h`.
- **Deps/integration + risks/study notes:** Compile-time arch guard enforces port-specific hook definitions; mostly observational/logging.

### `sources/base-system/glibc/elf/tst-auditmod11.c`
- **Purpose:** Auditor for path rewrite in test 11.
- **Key symbols/config:** `la_objsearch` rewrites exact `"tst-audit11mod2.so"` to `"$ORIGIN/tst-audit11mod2.so"`.
- **Deps/integration + risks/study notes:** Verifies auditor can force ORIGIN-based resolution for one target.

### `sources/base-system/glibc/elf/tst-auditmod12.c`
- **Purpose:** Auditor for suffix-based path rewrite test.
- **Key symbols/config:** If searched name ends with `"tst-audit12mod2.so"`, returns `"$ORIGIN/tst-audit12mod3.so"`.
- **Deps/integration + risks/study notes:** Tests matching on full/relative names, not just exact basename.

### `sources/base-system/glibc/elf/tst-auditmod17.c`
- **Purpose:** Minimal auditor for DT_AUDIT not linked against libc scenario.
- **Key symbols/config:** `la_version` returns passed version.
- **Deps/integration + risks/study notes:** Intentionally tiny to isolate dynamic linker behavior.

### `sources/base-system/glibc/elf/tst-auditmod18.c`
- **Purpose:** Verbose callback-coverage auditor for `dlmopen` interactions.
- **Key symbols/config:** Prints callback names in all standard hooks; returns bind flags in `la_objopen`; provides class-conditional `la_symbind32/64`.
- **Deps/integration + risks/study notes:** Ensures callback flow remains valid across namespaces.

### `sources/base-system/glibc/elf/tst-auditmod19a.c`
- **Purpose:** Minimal LAV_CURRENT auditor for test 19a.
- **Key symbols/config:** `la_version` only.
- **Deps/integration + risks/study notes:** Baseline comparator auditor.

### `sources/base-system/glibc/elf/tst-auditmod19b.c`
- **Purpose:** Auditor that logs symbol bindings for test 19b.
- **Key symbols/config:** `la_objopen` enables bind-to/from; `la_symbind32/64` prints `"la_symbind: <sym>"`.
- **Deps/integration + risks/study notes:** Output-based validation of bind events.

### `sources/base-system/glibc/elf/tst-auditmod20.c`
- **Purpose:** Ensures failed `dlopen`/`dlmopen` in auditor context do not spuriously succeed.
- **Key symbols/config:** `check()` attempts nonexistent loads and aborts if non-NULL; invoked in `la_activity(LA_ACT_CONSISTENT)` and `la_preinit`.
- **Deps/integration + risks/study notes:** Exercises error paths during sensitive loader phases.

### `sources/base-system/glibc/elf/tst-auditmod21a.c`
- **Purpose:** Tests static TLS usability in audit modules (including libc TLS users).
- **Key symbols/config:** IE TLS vars `tls_var0/1`, extern `tls_var2/3` from mod21b; callbacks verify values and call `isspace`.
- **Deps/integration + risks/study notes:** Validates TLS init/order across auditor and dependent module, plus libc TLS safety during callbacks.

### `sources/base-system/glibc/elf/tst-auditmod21b.c`
- **Purpose:** TLS variable provider for audit21.
- **Key symbols/config:** IE TLS vars `tls_var2`, `tls_var3=0x20`.
- **Deps/integration + risks/study notes:** No callbacks; acts as cross-DSO TLS storage backing 21a checks.

### `sources/base-system/glibc/elf/tst-auditmod22.c`
- **Purpose:** Checks DT_AUDIT handling of vDSO objects.
- **Key symbols/config:** `la_objopen` detects vDSO by either `l_addr==0 && linux-gate.so*` or `l_addr==AT_SYSINFO_EHDR`, logs match.
- **Deps/integration + risks/study notes:** Linux-specific assumptions; accommodates architecture naming differences.

### `sources/base-system/glibc/elf/tst-auditmod23.c`
- **Purpose:** Auditor exercising cookie lifecycle by storing heap metadata per object.
- **Key symbols/config:** `la_objopen` allocates `map_desc_t`, stores in `*cookie`; `la_objclose` reads/logs it; `la_activity` logs flag/cookie address.
- **Deps/integration + risks/study notes:** No free in `la_objclose` (likely intentional for short-lived test), so process-lifetime leak acceptable.

### `sources/base-system/glibc/elf/tst-auditmod24.h`
- **Purpose:** Shared assertion helper for bind-now flag checks.
- **Key symbols/config:** `test_symbind_flags(flags)` aborts unless `LA_SYMB_NOPLTENTER|LA_SYMB_NOPLTEXIT` present.
- **Deps/integration + risks/study notes:** Centralizes strict expectation for bind-now-advertised symbols.

### `sources/base-system/glibc/elf/tst-auditmod24a.c`
- **Purpose:** Auditor for 24a/24c validating bind-now flags and selective function replacement.
- **Key symbols/config:** Cookie assignment in `la_objopen`; `la_symbind32/64` rewrites func1/mod2 bindings and checks flags for bind-now paths.
- **Deps/integration + risks/study notes:** Macro-configurable names (`TEST_NAME/MOD/FUNC`) enable reuse; strict aborts catch unexpected symbol flow.

### `sources/base-system/glibc/elf/tst-auditmod24b.c`
- **Purpose:** Auditor variant where secondary interception happens from mod1->mod2 path.
- **Key symbols/config:** For main refcookie, rewrites mod1 func1; for mod1 refcookie + mod2 defcookie, checks flags then rewrites mod2 func1.
- **Deps/integration + risks/study notes:** Tests non-main caller bind-now flag propagation.

### `sources/base-system/glibc/elf/tst-auditmod24c.c`
- **Purpose:** Macro-based reuse of 24a logic under different test naming.
- **Key symbols/config:** `TEST_NAME "tst-audit24c"`, `TEST_MOD "tst-audit24a"`, then includes `tst-auditmod24a.c`.
- **Deps/integration + risks/study notes:** Compile-time composition; keeps behavior aligned across related tests.

### `sources/base-system/glibc/elf/tst-auditmod24d.c`
- **Purpose:** Auditor for `tst-audit24d` with deeper module graph and mixed interception policy.
- **Key symbols/config:** Cookie map for main/mod1/mod2/mod3/mod4; `la_symbind` rewrites top-level mod1/mod2 calls and mod1->mod3 bind (with `test_symbind_flags`).
- **Deps/integration + risks/study notes:** Contains hardcoded `"tst-audit24dmod.so"` name for cookie 4 path (likely test-specific naming detail to review if failures occur).

### `sources/base-system/glibc/elf/tst-auditmod25.c`
- **Purpose:** Auditor emitting per-symbol NOPLT-flag state for audit25a/b comparisons.
- **Key symbols/config:** Cookie assignments by module name prefix; `la_symbind32/64` prints `"la_symbind: <sym> <0|1>"` excluding dlsym-origin binds.
- **Deps/integration + risks/study notes:** `AUDIT25MOD3_COOKIE` and `MOD1_COOKIE` share value (same for mod4/mod2), intentionally grouping semantics by branch.

### `sources/base-system/glibc/elf/tst-auditmod28.c`
- **Purpose:** Stress `<dlfcn.h>` API correctness from inside audit `la_version`.
- **Key symbols/config:** Exercises `dlopen/dlsym/dlerror/dlvsym/dlinfo/dladdr/dladdr1/_dl_find_object/dlmopen`; `la_objsearch` maps `"mapped to libc"` to `LIBC_SO`.
- **Deps/integration + risks/study notes:** Uses support failure recorder + `_exit(1)` bridge since auditor failure state is separate from main test.

### `sources/base-system/glibc/elf/tst-auditmod9a.c`
- **Purpose:** Auditor with TLS state mutation in `la_activity`.
- **Key symbols/config:** `__thread int var`; `la_activity` increments it.
- **Deps/integration + risks/study notes:** Small regression check for auditor TLS availability.

### `sources/base-system/glibc/elf/tst-auditmod9b.c`
- **Purpose:** Simple TLS-using module for audit9.
- **Key symbols/config:** `__thread int a`; `f()` increments/returns it.
- **Deps/integration + risks/study notes:** Expected first-call return drives `tst-audit9` pass condition.

### `sources/base-system/glibc/elf/tst-auxobj-dlopen.c`
- **Purpose:** BZ#16272 regression: auxiliary filter object symbol resolution through `dlopen`.
- **Key symbols/config:** Opens `tst-filterobj-aux.so`, checks `get_text` and `get_text2` exact strings.
- **Deps/integration + risks/study notes:** Confirms filtee and auxiliary-object symbol dispatch correctness.

### `sources/base-system/glibc/elf/tst-auxobj.c`
- **Purpose:** Same auxiliary filter resolution test, but direct link-time calls.
- **Key symbols/config:** Calls `get_text/get_text2` from `tst-filterobj-filtee.h`; verifies expected strings.
- **Deps/integration + risks/study notes:** Complements dlopen variant by testing regular relocation path.

### `sources/base-system/glibc/elf/tst-auxv.c`
- **Purpose:** Validates `getauxval` failure/success errno semantics and `AT_EXECFN`.
- **Key symbols/config:** Expects `getauxval(AT_NULL)` -> NULL + `errno=ENOENT`; `AT_EXECFN` matches `argv[0]` if present.
- **Deps/integration + risks/study notes:** Handles absent `AT_EXECFN` gracefully (skip).

### `sources/base-system/glibc/elf/tst-auxvalmod.c`
- **Purpose:** Wrapper to test `getauxval` with controlled errno propagation.
- **Key symbols/config:** `getauxval_wrapper(type, errnop)` sets/restores errno through call.
- **Deps/integration + risks/study notes:** Useful for cross-language/cross-DSO tests where direct errno handling is harder.

### `sources/base-system/glibc/elf/tst-big-note-lib.S`
- **Purpose:** Generates DSO with huge `PT_NOTE` (~8 MiB) for stack-overflow regression.
- **Key symbols/config:** `.note.big` section with `NOTE_SIZE 8*1024*1024`.
- **Deps/integration + risks/study notes:** Targets old `open_verify` stack behavior (bug 20419).

### `sources/base-system/glibc/elf/tst-big-note.c`
- **Purpose:** Runtime harness for big-note regression.
- **Key symbols/config:** No logic besides return 0; bug triggers from linkage/load.
- **Deps/integration + risks/study notes:** Must run from `elf` dir per comment; purely load-time test.

### `sources/base-system/glibc/elf/tst-bz26577-minstack.c`
- **Purpose:** BZ#26577 regression from minimal-stack thread invoking `dlopen` on huge-phnum DSO.
- **Key symbols/config:** Creates `PTHREAD_STACK_MIN`-like thread (`support_small_thread_stack_size(true)`), expects `dlopen` returns NULL.
- **Deps/integration + risks/study notes:** Verifies no stack overflow from old alloca(phdr-table) paths.

### `sources/base-system/glibc/elf/tst-bz26577.c`
- **Purpose:** Full two-mode BZ#26577 test: `dlopen` and `LD_PRELOAD` startup with reduced stack.
- **Key symbols/config:** Uses restart/subprocess model, sets RLIMIT_STACK to `EVIL_PHNUM*sizeof(Phdr)+1MB`, checks child not SIGSEGV.
- **Deps/integration + risks/study notes:** Crafted `tst-bz26577-mod.so` must match expected phnum; kernel/rlimit behavior is part of test assumptions.

### `sources/base-system/glibc/elf/tst-create_format1.c`
- **Purpose:** Unit tests for `_dl_exception_create_format`.
- **Key symbols/config:** Macro `TEST` checks formatted strings/object names; subprocess verifies invalid format conversion causes fatal error and expected stderr.
- **Deps/integration + risks/study notes:** Includes architecture-width-specific expectations for `%lx/%zx`.

### `sources/base-system/glibc/elf/tst-debug1.c`
- **Purpose:** Ensures `dlopen` rejects debug-only ELF (`objcopy --only-keep-debug`) object.
- **Key symbols/config:** `dlopen("tst-debug1mod1.so")` must fail.
- **Deps/integration + risks/study notes:** Simple gate to prevent loader accepting non-runtime ELF artifacts.

### `sources/base-system/glibc/elf/tst-decorate-maps.c`
- **Purpose:** Validates `/proc/self/maps` VMA anon-name decoration for glibc thread stacks/malloc regions.
- **Key symbols/config:** Spawns default/user-stack threads, uses barriers, parses map tags (`pthread stack`, `pthread user stack`, `malloc arena`, `malloc`), compares counts.
- **Deps/integration + risks/study notes:** Requires `/proc` and kernel support for `PR_SET_VMA_ANON_NAME`; expected arena count provided via argv prepare hook.

### `sources/base-system/glibc/elf/tst-deep1.c`
- **Purpose:** RTLD_DEEPBIND behavior test.
- **Key symbols/config:** Defines `xyzzy/back`, dlopens mod2 with `RTLD_DEEPBIND`, calls `foo()` and mod2 `bar()`, returns sum.
- **Deps/integration + risks/study notes:** Integration with mod1/mod2/mod3 checks symbol-preference and interposition boundaries.

### `sources/base-system/glibc/elf/tst-deep1mod1.c`
- **Purpose:** Provides `foo` and `baz` implementations for deepbind test.
- **Key symbols/config:** `foo` returns 1, `baz` returns 20, prints trace.
- **Deps/integration + risks/study notes:** Works with mod2/mod3 to expose symbol lookup ordering.

### `sources/base-system/glibc/elf/tst-deep1mod2.c`
- **Purpose:** Deepbind-loaded module exporting `bar` and alternate `back`.
- **Key symbols/config:** `bar` returns `baz()+xyzzy()`; local `back` returns -1.
- **Deps/integration + risks/study notes:** Double semicolon stylistic only; deepbind decides which `baz/xyzzy/back` are used.

### `sources/base-system/glibc/elf/tst-deep1mod3.c`
- **Purpose:** Alternate providers for `baz/xyzzy` in deepbind graph.
- **Key symbols/config:** `baz` calls external `back`; `xyzzy` returns 0.
- **Deps/integration + risks/study notes:** Supports verifying cross-DSO call chains under `RTLD_DEEPBIND`.

### `sources/base-system/glibc/elf/tst-dl-cache-long-path.c`
- **Purpose:** Regression for ld.so.cache lookup with very long cached paths and small thread stacks.
- **Key symbols/config:** Builds deep dir path >256 bytes, runs `ldconfig`, dlopens `libtst-dl-path-buf-mod.so` from cache (main + min-stack thread).
- **Deps/integration + risks/study notes:** Requires writable config/cache paths in test env; validates scratch-buffer spill and stack safety.

### `sources/base-system/glibc/elf/tst-dl-debug-exclude.sh`
- **Purpose:** Shell test for `LD_DEBUG` category exclusion (`-cat`) and ordering.
- **Key symbols/config:** Runs target with `LD_DEBUG_OUTPUT`, greps for presence/absence of `file=` and `tls:` under different specs.
- **Deps/integration + risks/study notes:** Depends on debug output format stability; sequential-option precedence is explicitly asserted.

### `sources/base-system/glibc/elf/tst-dl-debug-protect.sh`
- **Purpose:** Wrapper to run program with `LD_DEBUG=security` and check expected pattern.
- **Key symbols/config:** Accepts args from Makefile, captures debug file, handles exit `77` unsupported.
- **Deps/integration + risks/study notes:** Failure mode is simple grep mismatch; prints full output for diagnostics.

### `sources/base-system/glibc/elf/tst-dl-hash.c`
- **Purpose:** Differential tests for loader hash implementations vs simple reference versions.
- **Key symbols/config:** Compares `_dl_new_hash`/`_dl_elf_hash` against `__simple_*` on random and fill-pattern strings across many lengths/iterations.
- **Deps/integration + risks/study notes:** Heavy randomized loop; good for correctness drift but can be runtime-costly.

### `sources/base-system/glibc/elf/tst-dl-hwcaps_split.c`
- **Purpose:** Unit tests for hwcaps splitting/masking and containment helpers.
- **Key symbols/config:** Tests `_dl_hwcaps_split*` and `_dl_hwcaps_contains`; includes `dl-hwcaps_split.c` directly for loader-built object mismatch.
- **Deps/integration + risks/study notes:** Covers empty/colon-edge cases and masked selection semantics.

### `sources/base-system/glibc/elf/tst-dl-is_dso.c`
- **Purpose:** Verifies `_dl_is_dso` filename heuristic.
- **Key symbols/config:** Confirms ABI names (`LIBC_SO`, `LD_SO`) and versioned forms (`libc-2.12.so`, `ld-2.12.so`) recognized.
- **Deps/integration + risks/study notes:** Small heuristic guard to prevent naming regressions.

### `sources/base-system/glibc/elf/tst-dl-iter-static.c`
- **Purpose:** Static-executable regression for `dl_iterate_phdr` (BZ#16046).
- **Key symbols/config:** Callback counts unnamed entry (`dlpi_name==""`); expects exactly once.
- **Deps/integration + risks/study notes:** Static-only behavior focus.

### `sources/base-system/glibc/elf/tst-dl-llp-stack.c`
- **Purpose:** Ensures long `--library-path` does not overflow loader startup stack under reduced RLIMIT_STACK.
- **Key symbols/config:** Constructs large synthetic path list, lowers stack limit, `posix_spawn`s restart child; handles `E2BIG` as UNSUPPORTED.
- **Deps/integration + risks/study notes:** Kernel exec-size policy affects supportability; explicitly documented.

### `sources/base-system/glibc/elf/tst-dl-path-buf-mod.c`
- **Purpose:** Trivial DSO payload for path-buffer tests.
- **Key symbols/config:** `tst_dl_path_buf_mod_value` returns fixed `0xaabbccddu`.
- **Deps/integration + risks/study notes:** Used to verify successful load/resolution.

### `sources/base-system/glibc/elf/tst-dl-path-buf.c`
- **Purpose:** Exercises loader scratch-buffer allocation/free across success/failure paths and stack-constrained threads.
- **Key symbols/config:** Tests basic/nonexistent/overlong `dlopen`, mmap-tag leak check via `/proc/self/maps`, malloc-backend stress loop, min-stack thread run.
- **Deps/integration + risks/study notes:** Requires `/proc`; optional mmap-backend check gated by VMA naming support.

### `sources/base-system/glibc/elf/tst-dl-printf-static.c`
- **Purpose:** Compares `_dl_dprintf` formatting output against `snprintf`.
- **Key symbols/config:** Pipe-based `TEST` macro checks signed/unsigned/hex for int/long boundaries.
- **Deps/integration + risks/study notes:** Static/internal loader printf correctness guard.

### `sources/base-system/glibc/elf/tst-dl_find_object-mod1.c`
- **Purpose:** Test module exporting data/function for `_dl_find_object` suite.
- **Key symbols/config:** `mod1_data`, `mod1_function` (non-tail-call pattern).
- **Deps/integration + risks/study notes:** Non-tail-call ensures unwind info use.

### `sources/base-system/glibc/elf/tst-dl_find_object-mod2.c`
- **Purpose:** Similar module plus exported pointer to `_dl_find_object`.
- **Key symbols/config:** `mod2_data`, `mod2_function`, `find_object = _dl_find_object`.
- **Deps/integration + risks/study notes:** Used to validate callable API from dlopened object/static-dlopen scenarios.

### `sources/base-system/glibc/elf/tst-dl_find_object-mod3.c`
- **Purpose:** Larger-data variant module for layout diversity.
- **Key symbols/config:** `mod3_data[4096]`, `mod3_function`.
- **Deps/integration + risks/study notes:** Helps test map-boundary logic under varying mapping sizes.

### `sources/base-system/glibc/elf/tst-dl_find_object-mod4.c`
- **Purpose:** Additional small-layout module for threads/basic tests.
- **Key symbols/config:** `mod4_data`, `mod4_function`.
- **Deps/integration + risks/study notes:** Part of open/close churn set.

### `sources/base-system/glibc/elf/tst-dl_find_object-mod5.c`
- **Purpose:** Medium/large layout variant.
- **Key symbols/config:** `mod5_data[4096]`, `mod5_function`.
- **Deps/integration + risks/study notes:** Adds mapping diversity.

### `sources/base-system/glibc/elf/tst-dl_find_object-mod6.c`
- **Purpose:** Large layout variant.
- **Key symbols/config:** `mod6_data[4096]`, `mod6_function`.
- **Deps/integration + risks/study notes:** Used in rapid load/unload race checks.

### `sources/base-system/glibc/elf/tst-dl_find_object-mod7.c`
- **Purpose:** Small module used as long-lived verification target.
- **Key symbols/config:** `mod7_data`, `mod7_function`.
- **Deps/integration + risks/study notes:** Continuously queried by checker threads.

### `sources/base-system/glibc/elf/tst-dl_find_object-mod8.c`
- **Purpose:** Temporary-object module in concurrency test.
- **Key symbols/config:** `mod8_data`, `mod8_function`.
- **Deps/integration + risks/study notes:** Exercised through random open/close loop.

### `sources/base-system/glibc/elf/tst-dl_find_object-mod9.c`
- **Purpose:** Temporary-object module in concurrency test.
- **Key symbols/config:** `mod9_data`, `mod9_function`.
- **Deps/integration + risks/study notes:** Same role as mod8 for variability.

### `sources/base-system/glibc/elf/tst-dl_find_object-static.c`
- **Purpose:** Static-build flavor of `_dl_find_object` tests.
- **Key symbols/config:** Defines `FOR_STATIC`, includes shared body `tst-dl_find_object.c`.
- **Deps/integration + risks/study notes:** Disables dynamic-only checks via `FOR_STATIC`.

### `sources/base-system/glibc/elf/tst-dl_find_object-threads.c`
- **Purpose:** Parallel stress test for `_dl_find_object` under concurrent dlopen/dlclose.
- **Key symbols/config:** Verification threads repeatedly check known mappings while main thread randomly opens/closes temp modules until timed stop.
- **Deps/integration + risks/study notes:** Focused on race safety and stale-address handling after unload.

### `sources/base-system/glibc/elf/tst-dl_find_object.c`
- **Purpose:** Core functional tests for `_dl_find_object` map/unwind metadata.
- **Key symbols/config:** `from_map` expected-builder, `check` comparer, initial checks (main/rtld/libc), dlopen/dlclose/nodelete cases, cross-DSO call via exported function pointer.
- **Deps/integration + risks/study notes:** Handles contiguous/non-contiguous map nuance; includes optional sframe assertions.

### `sources/base-system/glibc/elf/tst-dlclose-lazy-mod1.c`
- **Purpose:** Direct module for lazy-binding-during-dlclose regression (bug 30425).
- **Key symbols/config:** `exported_function(call_it)` optionally calls weak `lazily_bound_exported_function`.
- **Deps/integration + risks/study notes:** Designed so lazy bind happens late (during other module destructor).

### `sources/base-system/glibc/elf/tst-dlclose-lazy-mod2.c`
- **Purpose:** Indirect module triggering interposed call in ctor/dtor.
- **Key symbols/config:** Constructor calls `exported_function(0)`; destructor calls `exported_function(1)`; local version aborts if interposition fails.
- **Deps/integration + risks/study notes:** Verifies symbols remain bindable while closing DSOs.

### `sources/base-system/glibc/elf/tst-dlclose-lazy.c`
- **Purpose:** End-to-end test for bug 30425.
- **Key symbols/config:** `xdlopen("...mod1.so", RTLD_GLOBAL|RTLD_LAZY)` then `xdlclose(handle)` to run destructor sequence.
- **Deps/integration + risks/study notes:** Success criterion is no crash during close-time lazy bind.

### `sources/base-system/glibc/elf/tst-dlmodcount.c`
- **Purpose:** Checks `dlpi_adds/dlpi_subs` monotonic updates from `dl_iterate_phdr`.
- **Key symbols/config:** Callback validates struct size and increment behavior across load/unload events.
- **Deps/integration + risks/study notes:** Uses wraparound-safe `leq`; exits with explicit codes on invariant violation.

### `sources/base-system/glibc/elf/tst-dlmopen-dlerror-mod.c`
- **Purpose:** Helper DSO verifying `dlerror` integrity after failures in separate namespace.
- **Key symbols/config:** `call_dlsym`/`call_dlopen` ensure first error message content and second `dlerror()==NULL`.
- **Deps/integration + risks/study notes:** Uses `FAIL_EXIT1` because support failure aggregation is not shared across namespaces.

### `sources/base-system/glibc/elf/tst-dlmopen-dlerror.c`
- **Purpose:** Driver for dlmopen+dlerror corruption regression.
- **Key symbols/config:** `xdlmopen` helper module; iterates increasing missing-symbol names to vary error string allocation sizes.
- **Deps/integration + risks/study notes:** Targets cross-namespace allocator misuse patterns.

### `sources/base-system/glibc/elf/tst-dlmopen-gethostbyname-mod.c`
- **Purpose:** Helper module triggering NSS lookup after dlmopen.
- **Key symbols/config:** Configures `hosts: files`, calls `gethostbyname("localhost")`.
- **Deps/integration + risks/study notes:** Regression for bug 27646 (`dlerror_run` path) where missing NSS symbol used to terminate process.

### `sources/base-system/glibc/elf/tst-dlmopen-gethostbyname.c`
- **Purpose:** Driver for bug 27646 namespace/NSS regression.
- **Key symbols/config:** `xdlmopen` helper and invoke `call_gethostbyname`.
- **Deps/integration + risks/study notes:** Pass is “no crash/abort”.

### `sources/base-system/glibc/elf/tst-dlmopen-twice-mod1.c`
- **Purpose:** First module in repeated dlmopen/dlclose/dlmopen libc-init regression.
- **Key symbols/config:** ctor/dtor log lines; large static `16MiB` allocation to perturb load addresses.
- **Deps/integration + risks/study notes:** Helps ensure second run hits different mapping scenario.

### `sources/base-system/glibc/elf/tst-dlmopen-twice-mod2.c`
- **Purpose:** Second module performing libc-dependent runtime check.
- **Key symbols/config:** `run_check` calls `isalpha('a')` after logging; ctor/dtor log load/unload.
- **Deps/integration + risks/study notes:** Detects incomplete libc init in new namespaces.

### `sources/base-system/glibc/elf/tst-dlmopen-twice.c`
- **Purpose:** Repeated/nested new-namespace regression test (bugs 29528/29600).
- **Key symbols/config:** Recursive `recurse(depth)` alternates loading mod1 then mod2 and executing `run_check`.
- **Deps/integration + risks/study notes:** Depth chosen under default namespace limit tunable.

### `sources/base-system/glibc/elf/tst-dlmopen1.c`
- **Purpose:** Basic namespace identity test for `dlmopen`.
- **Key symbols/config:** Validates libc handle in `LM_ID_BASE`, opens module in `LM_ID_NEWLM`, checks non-base namespace, calls module `foo(ns)`.
- **Deps/integration + risks/study notes:** Exercises `dlinfo(RTLD_DI_LMID)` and cleanup behavior.

### `sources/base-system/glibc/elf/tst-dlmopen1mod.c`
- **Purpose:** Companion module validating constructor count and libc namespace from inside new namespace.
- **Key symbols/config:** ctor increments `cnt`; `foo(ns2)` checks `dlopen(LIBC_SO, NOLOAD)` LMID equals `ns2` and `cnt==1`.
- **Deps/integration + risks/study notes:** Ensures no duplicate ctor runs and proper per-namespace libc handle.

### `sources/base-system/glibc/elf/tst-dlmopen2.c`
- **Purpose:** Namespace allocation stress test across rounds.
- **Key symbols/config:** Opens `DL_NNS-1` modules via `LM_ID_NEWLM`, tracks uniqueness of returned LMIDs, then closes all; repeats 10 rounds.
- **Deps/integration + risks/study notes:** Detects duplicate/invalid namespace assignment and reuse bugs.

### `sources/base-system/glibc/elf/tst-dlmopen3.c`
- **Purpose:** Minimal new-namespace load without unload.
- **Key symbols/config:** Single `dlmopen` call; intentionally no `dlclose`.
- **Deps/integration + risks/study notes:** Useful for shutdown/finalization path coverage.

### `sources/base-system/glibc/elf/tst-dlmopen4-nonpic.c`
- **Purpose:** Non-PIC wrapper for r_debug_extended test.
- **Key symbols/config:** `#define BUILD_FOR_NONPIC` then includes shared test.
- **Deps/integration + risks/study notes:** Enables copy-relocation specific assertions.

### `sources/base-system/glibc/elf/tst-dlmopen4-pic.c`
- **Purpose:** PIC wrapper for r_debug_extended test.
- **Key symbols/config:** `#define BUILD_FOR_PIC` include shared test.
- **Deps/integration + risks/study notes:** Enables direct `_r_debug` aliasing assertions.

### `sources/base-system/glibc/elf/tst-dlmopen4.c`
- **Purpose:** Tests `struct r_debug_extended`/`DT_DEBUG` behavior after creating new namespace.
- **Key symbols/config:** Finds debug address via `_DYNAMIC`, verifies version transitions (1->2), `r_next` namespace list, and PIC/non-PIC `_r_debug` semantics.
- **Deps/integration + risks/study notes:** Sensitive to debugger data-structure contract.

### `sources/base-system/glibc/elf/tst-dlopen-auditdup-auditmod.c`
- **Purpose:** Auditor reproducer for recursive `dlmopen` during audit activity (bug 31986).
- **Key symbols/config:** On seeing target module in `la_objopen`, later in `la_activity` re-opens it with recursion guard, checks constructor not yet run (`auditdupmod_status==0`) and relocation correctness.
- **Deps/integration + risks/study notes:** Strong invariants around constructor ordering during recursive loads.

### `sources/base-system/glibc/elf/tst-dlopen-auditdup.c`
- **Purpose:** Driver for audit-dup recursion test.
- **Key symbols/config:** `xdlopen` target module, reads `auditdupmod_status`, expects `2`.
- **Deps/integration + risks/study notes:** Requires paired auditor to be active; main assertion confirms both ctor and auditor updates occurred exactly once each.

### `sources/base-system/glibc/elf/tst-dlopen-auditdupmod.c`
- **Purpose:** Direct module reopened by auditor.
- **Key symbols/config:** Global `auditdupmod_status`, pointer alias for relocation check, ctor increments/status log, dtor enforces final status `2`.
- **Deps/integration + risks/study notes:** Catches premature constructor execution in auditor-triggered reopen.

### `sources/base-system/glibc/elf/tst-dlopen-constructor-null-mod1.c`
- **Purpose:** Constructor calls `dlopen(NULL)` to test that global-scope handle retrieval does not trigger unrelated constructors.
- **Key symbols/config:** Validates `dlsym(handle,"malloc")==malloc`, ensures `mod2_status` env not set, sets `mod1_status=1`.
- **Deps/integration + risks/study notes:** Mimics libglvnd pattern; exits on unexpected eager initialization.

### `sources/base-system/glibc/elf/tst-dlopen-constructor-null-mod2.c`
- **Purpose:** Module whose ctor should run only in normal init order, not due to `dlopen(NULL)`.
- **Key symbols/config:** ctor checks `mod1_status==1 && mod2_status==0`, sets env `mod2_status=constructed`, sets `mod2_status=1`.
- **Deps/integration + risks/study notes:** Cross-module state asserts constructor ordering guarantees.

### `sources/base-system/glibc/elf/tst-dlopen-constructor-null.c`
- **Purpose:** Main verification for constructor-null scenario.
- **Key symbols/config:** Asserts `mod1_status==1`, `mod2_status==1`, env var equals `"constructed"`.
- **Deps/integration + risks/study notes:** Final consistency check after shared object constructors run.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod1.c`
- **Purpose:** Non-NODELETE module intended to be marked NODELETE via relocation from mod2.
- **Key symbols/config:** Global `may_finalize_mod1`; destructor fails if called before flag set.
- **Deps/integration + risks/study notes:** Sentinel for “premature finalization” regressions.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod10.c`
- **Purpose:** Helper that constructor-loads mod11 and closes in destructor.
- **Key symbols/config:** `handle = dlopen("...mod11.so")` in ctor.
- **Deps/integration + risks/study notes:** Builds indirect load path for unique-symbol NODELETE propagation case.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod11.cc`
- **Purpose:** Second unique-symbol module (indirectly loaded) referencing symbol from mod9.
- **Key symbols/config:** `extern template unique_symbol<9>`; `global_function_mod11` returns value; destructor guarded by `may_finalize_mod11`.
- **Deps/integration + risks/study notes:** Reference should mark mod9 NODELETE via unique symbol binding.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod12.cc`
- **Purpose:** First module in DT_NEEDED unique-symbol pair; defines unique symbol without using it.
- **Key symbols/config:** `template struct unique_symbol<12>`; destructor guard flag.
- **Deps/integration + risks/study notes:** Initially not NODELETE until referenced by mod13.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod13.cc`
- **Purpose:** Second module in DT_NEEDED unique-symbol pair; references mod12 unique symbol.
- **Key symbols/config:** `extern template unique_symbol<12>`; `global_function_mod13`; destructor guard.
- **Deps/integration + risks/study notes:** Should trigger NODELETE marking of mod12.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod13.h`
- **Purpose:** Inline helper producing function-local static for unique symbol style scenarios.
- **Key symbols/config:** `third_function_with_local_static` returns address of local static.
- **Deps/integration + risks/study notes:** Utility header for related NODELETE/unique-symbol tests.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod14.cc`
- **Purpose:** Module that must retain NODELETE after failed dlopen of dependent graph.
- **Key symbols/config:** `template unique_symbol<14>`; destructor checks `may_finalize_mod14`.
- **Deps/integration + risks/study notes:** Loaded with `RTLD_NODELETE` and later challenged by failing load path.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod15.cc`
- **Purpose:** Helper referencing mod14 unique symbol; participates in failing graph.
- **Key symbols/config:** `global_function_mod15` uses `unique_symbol<14>`; destructor always errors (should never fully load/unload cleanly).
- **Deps/integration + risks/study notes:** Ensures test catches unintended completion paths.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod16.c`
- **Purpose:** Guaranteed relocation-failure module.
- **Key symbols/config:** References undefined `undefined_mod16` in `global_function_mod16`.
- **Deps/integration + risks/study notes:** Failure trigger to test rollback while preserving prior NODELETE marks.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod17.c`
- **Purpose:** Top-level DSO carrying DT_NEEDED chain into failing relocation scenario.
- **Key symbols/config:** No code; dependency graph is the test.
- **Deps/integration + risks/study notes:** Loader graph behavior, not runtime function logic, is under test.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod2.c`
- **Purpose:** NODELETE helper with relocation dependency to mod1.
- **Key symbols/config:** Extern `may_finalize_mod1`; destructor checks guard.
- **Deps/integration + risks/study notes:** Relocation to already-loaded mod1 should promote mod1 to NODELETE.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod3.c`
- **Purpose:** Non-NODELETE base module for local-scope propagation case.
- **Key symbols/config:** Global `may_finalize_mod3`; destructor guard.
- **Deps/integration + risks/study notes:** Later referenced through mod4/mod5 graph to test indirect promotion.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod4.c`
- **Purpose:** Intermediate DT_NEEDED helper depending on mod3.
- **Key symbols/config:** Extern `may_finalize_mod3`; destructor guard.
- **Deps/integration + risks/study notes:** Part of dependency chain proving NODELETE propagation through intermediates.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod5.c`
- **Purpose:** NODELETE module depending (via graph + relocation) on mod3.
- **Key symbols/config:** Extern `may_finalize_mod3`; destructor guard.
- **Deps/integration + risks/study notes:** Should cause mod3 to remain loaded despite closes.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod6.cc`
- **Purpose:** Unique-symbol definition module (case 3).
- **Key symbols/config:** `template unique_symbol<6>`; destructor guard `may_finalize_mod6`.
- **Deps/integration + risks/study notes:** Not NODELETE by itself until referenced by mod7.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod7.cc`
- **Purpose:** Unique-symbol reference module (case 3).
- **Key symbols/config:** `extern template unique_symbol<6>`; `global_function_mod7`; destructor guard.
- **Deps/integration + risks/study notes:** Reference should promote mod6 NODELETE; mod7 remains closeable.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod8.c`
- **Purpose:** Constructor-loaded helper that brings in mod9.
- **Key symbols/config:** ctor `dlopen("...mod9.so")`, destructor `dlclose(handle)`.
- **Deps/integration + risks/study notes:** Builds non-DT_NEEDED shared-local-scope setup.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc-mod9.cc`
- **Purpose:** Unique-symbol definition module loaded indirectly.
- **Key symbols/config:** `template unique_symbol<9>`; destructor guard `may_finalize_mod9`.
- **Deps/integration + risks/study notes:** Later referenced by mod11 to trigger NODELETE.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc.c`
- **Purpose:** Comprehensive NODELETE propagation/rollback test suite (6 scenarios).
- **Key symbols/config:** Sequentially loads/closes many modules, checks expected persistence or closure, verifies failed load message in case 6, sets finalize flags before exit.
- **Deps/integration + risks/study notes:** Heavy graph-dependent integration test; correctness is mostly destructor timing and no-early-finalization invariants.

### `sources/base-system/glibc/elf/tst-dlopen-nodelete-reloc.h`
- **Purpose:** C++ template that generates “unique” symbols for NODELETE tests.
- **Key symbols/config:** `template<int modid> struct unique_symbol { static int value; };`.
- **Deps/integration + risks/study notes:** `extern template` references across DSOs create binding relationships used by loader for NODELETE marking.

### `sources/base-system/glibc/elf/tst-dlopen-pie.c`
- **Purpose:** Ensures `dlopen` on PIE executable fails with correct diagnostic.
- **Key symbols/config:** Tries path to `tst-pie1` with `RTLD_LAZY` and `RTLD_NOW`, checks error substring.
- **Deps/integration + risks/study notes:** Prevents accidental acceptance of ET_DYN PIE as dlopen-able DSO.

### `sources/base-system/glibc/elf/tst-dlopen-self-container.c`
- **Purpose:** Container-flavor wrapper for “dlopen self must fail” test.
- **Key symbols/config:** Includes `tst-dlopen-self.c`.
- **Deps/integration + risks/study notes:** Behavior inherited from shared implementation.

### `sources/base-system/glibc/elf/tst-dlopen-self-pie.c`
- **Purpose:** PIE-flavor wrapper for “dlopen self must fail”.
- **Key symbols/config:** Includes `tst-dlopen-self.c`.
- **Deps/integration + risks/study notes:** Same logic; distinct build mode coverage.

### `sources/base-system/glibc/elf/tst-dlopen-self.c`
- **Purpose:** Verifies executable self-dlopen failure for bug 24900.
- **Key symbols/config:** `check_dlopen_failure(path)` expects null handle and message containing executable/PIE rejection; tests both `argv[0]` and `realpath(argv[0])`.
- **Deps/integration + risks/study notes:** Robust against message wording variants by checking two accepted substrings.

### `sources/base-system/glibc/elf/tst-dlopen-sgid-mod.c`
- **Purpose:** Placeholder DSO used in SGID environment-sanitization test.
- **Key symbols/config:** No code; load should fail in tested scenario.
- **Deps/integration + risks/study notes:** Existence alone is enough; behavior controlled by loader search path stripping.

### `sources/base-system/glibc/elf/tst-dlopen-sgid.c`
- **Purpose:** Bug 32976 test: `LD_LIBRARY_PATH` must be stripped/ignored for SGID subprocess.
- **Key symbols/config:** Creates temp libdir, sets `LD_LIBRARY_PATH`, copies libc + test DSO, invokes `support_capture_subprogram_self_sgid`, and in `alternative_main` checks env stripped and dlopen fails with ENOENT message.
- **Deps/integration + risks/study notes:** Can be UNSUPPORTED on `nosuid` filesystems where effective/real gid don’t differ.

### `sources/base-system/glibc/elf/tst-dlopen-tlsmodid-container.c`
- **Purpose:** Container variant of BZ#16634 executable-dlopen/TLS-slot regression.
- **Key symbols/config:** Computes `iconv` path at ctor, defines `TST_DLOPEN_TLSMODID_PATH` then includes shared header.
- **Deps/integration + risks/study notes:** Uses real installed binary to mimic container behavior.

### `sources/base-system/glibc/elf/tst-dlopen-tlsmodid-pie.c`
- **Purpose:** PIE variant of TLS-modid regression test.
- **Key symbols/config:** `TST_DLOPEN_TLSMODID_PATH "tst-dlopen-self-pie"` + include shared logic.
- **Deps/integration + risks/study notes:** Verifies repeated failing dlopen calls under TLS pressure.

### `sources/base-system/glibc/elf/tst-dlopen-tlsmodid.c`
- **Purpose:** Non-PIE variant of same regression.
- **Key symbols/config:** `TST_DLOPEN_TLSMODID_PATH "tst-dlopen-self"`.
- **Deps/integration + risks/study notes:** Shares thread/TLS stress harness.

### `sources/base-system/glibc/elf/tst-dlopen-tlsmodid.h`
- **Purpose:** Common body for tlsmodid tests.
- **Key symbols/config:** Repeatedly calls `dlopen(path)` expecting executable rejection; between calls creates/join threads to force TLS allocation.
- **Deps/integration + risks/study notes:** Reproduces historical surplus slotinfo exhaustion path while confirming graceful failure.

### `sources/base-system/glibc/elf/tst-dlopen-tlsreinit1.c`
- **Purpose:** Bug 31717 test: `dlopen` must not revert already-accessed TLS image.
- **Key symbols/config:** Opens mod1, checks exported `tlsreinitmod3_tested`, closes, then calls `isupper('@')` as libc TLS smoke check.
- **Deps/integration + risks/study notes:** Crash after close would indicate TLS reinit corruption.

### `sources/base-system/glibc/elf/tst-dlopen-tlsreinit2.c`
- **Purpose:** Variant of TLS reinit test with initially linked modules.
- **Key symbols/config:** Checks external `tlsreinitmod3_tested`, then libc TLS smoke via `isupper`.
- **Deps/integration + risks/study notes:** Covers non-dlopen-initialized path.

### `sources/base-system/glibc/elf/tst-dlopen-tlsreinit3.c`
- **Purpose:** Audit-enabled wrapper of tlsreinit1.
- **Key symbols/config:** Includes `tst-dlopen-tlsreinit1.c`.
- **Deps/integration + risks/study notes:** Ensures fix holds with `LD_AUDIT=tst-auditmod1.so`.

### `sources/base-system/glibc/elf/tst-dlopen-tlsreinit4.c`
- **Purpose:** Audit-enabled wrapper of tlsreinit2.
- **Key symbols/config:** Includes `tst-dlopen-tlsreinit2.c`.
- **Deps/integration + risks/study notes:** Same as above for linked-module variant.

### `sources/base-system/glibc/elf/tst-dlopen-tlsreinitmod1.c`
- **Purpose:** Marker/anchor module that causes mod2/mod3 load.
- **Key symbols/config:** No code; linkage/dependencies carry behavior.
- **Deps/integration + risks/study notes:** Underlinked dependencies are intentional for scenario construction.

### `sources/base-system/glibc/elf/tst-dlopen-tlsreinitmod2.c`
- **Purpose:** Constructor-driven trigger into mod3 logic.
- **Key symbols/config:** ctor logs then calls underlinked external `call_tlsreinitmod3`.
- **Deps/integration + risks/study notes:** Validates constructor-time cross-DSO invocation in TLS-sensitive state.

### `sources/base-system/glibc/elf/tst-dlopen-tlsreinitmod3.c`
- **Purpose:** Core bug 31717 reproducer logic.
- **Key symbols/config:** TLS var `tlsreinitmod3_state` transitions 1->2 before self-`dlopen`; constructor sets `tlsreinitmod3_constructed`; tail verifies state preserved, closes self, sets `tlsreinitmod3_tested=true`.
- **Deps/integration + risks/study notes:** Uses `_exit(1)` in errors due to dynamic context; includes weak split-function barrier to avoid compiler TLS-address caching.

### `sources/base-system/glibc/elf/tst-dlopenfail-2.c`
- **Purpose:** Regression for unrelated dlopen stability after failed NODELETE-involved load.
- **Key symbols/config:** Fails loading mod1 (missing dep), then loads tiny mod3 to detect dangling `dl_initfirst`/link_map crashes.
- **Deps/integration + risks/study notes:** `TEST_NO_MALLOPT` avoids allocator perturbation masking bug.

### `sources/base-system/glibc/elf/tst-dlopenfail.c`
- **Purpose:** Bug 20839 rollback test after failed dlopen with NODELETE object in graph.
- **Key symbols/config:** Failing load of mod1, successful load of mod2, verifies NODELETE object remains loaded but non-global, then promotes global and calls its function.
- **Deps/integration + risks/study notes:** Confirms rollback correctness without losing valid NODELETE state.

### `sources/base-system/glibc/elf/tst-dlopenfaillinkmod.c`
- **Purpose:** Empty helper module with unavailable SONAME at runtime.
- **Key symbols/config:** No code.
- **Deps/integration + risks/study notes:** Used to induce controlled dependency-load failures.

### `sources/base-system/glibc/elf/tst-dlopenfailmod1.c`
- **Purpose:** Module that cannot load due to missing dependency; references NODELETE graph too.
- **Key symbols/config:** Forces `libpthread` linkage, ctor would `_exit(1)` if ever run.
- **Deps/integration + risks/study notes:** Ctor-not-run property helps verify failure occurs before init.

### `sources/base-system/glibc/elf/tst-dlopenfailmod2.c`
- **Purpose:** Loadable module depending on NODELETE helper.
- **Key symbols/config:** Symbol reference to `no_delete_mod_function`; ctor logs invocation.
- **Deps/integration + risks/study notes:** Used post-failure to ensure loader state remains sane.

### `sources/base-system/glibc/elf/tst-dlopenfailmod3.c`
- **Purpose:** Empty module for second dlopenfail regression.
- **Key symbols/config:** No code.
- **Deps/integration + risks/study notes:** Small load used as crash canary.

### `sources/base-system/glibc/elf/tst-dlopenfailnodelmod.c`
- **Purpose:** NODELETE helper module used by dlopenfail tests.
- **Key symbols/config:** Exports `no_delete_mod_function` checking relocation-dependent pointers (`test_string_ptr`).
- **Deps/integration + risks/study notes:** Ensures relocated data remains valid when module kept resident.

### `sources/base-system/glibc/elf/tst-dlopenrpath.c`
- **Purpose:** Tests RPATH search behavior with dynamically created subdir artifact.
- **Key symbols/config:** Creates `test-subdir`, copies `firstobj.so` as `in-subdir.so`, ensures main `dlopen` fails but `foo()` in helper can open it.
- **Deps/integration + risks/study notes:** Uses `system("cp ...")`; environment/path assumptions could affect portability.

### `sources/base-system/glibc/elf/tst-dlopenrpathmod.c`
- **Purpose:** Helper for rpath test, performs `dlopen("in-subdir.so")`.
- **Key symbols/config:** `foo()` returns 0 on success else prints error and 1.
- **Deps/integration + risks/study notes:** Confirms RPATH context differs between caller locations/scopes.

