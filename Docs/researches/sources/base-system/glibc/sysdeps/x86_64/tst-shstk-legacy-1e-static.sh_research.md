# Research: sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1e-static.sh

Source group: `group-003230-13d2f547b66a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod6c.c`
- Purpose: rtld-audit module validating that `la_pltenter/la_pltexit` AVX/XMM register edits do not corrupt argument passing/return for `audit_test`.
- Key symbols/config: full audit hooks (`la_version`, `la_objopen`, `la_symbind*`, `pltenter`, `pltexit`), `check_avx()` via CPUID, `__AVX__` gating, explicit `vmovdqa` clobbers, `*framesizep = 1024`.
- Dependencies/integration: depends on `link.h` audit ABI (`La_regs`, `La_retval`, `tst-audit.h`) and a paired test executable calling `audit_test`.
- Risks/study: uses `abort()` for strict structural checks; fragile to ABI/layout changes in audit vector fields and to platform AVX capability.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod7a.c`
- Purpose/integration: wrapper reusing `tst-auditmod6a.c` to build another variant without duplicating logic.
- Key config: compile-time inclusion only.
- Risks/study: behavior entirely inherited from included file; variant differences come from build flags/link recipe, not source.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod7b.c`
- Purpose: second audit-module variant for AVX register preservation, with different expectations (initial regs zeroed, then modified).
- Key symbols/config: same audit hook surface as 6c; `pltenter` checks zero-initialized vector state then writes patterns; `pltexit` verifies transformed in-regs and zero return vector before overriding `lrv_vector0`.
- Dependencies/integration: glibc rtld audit ABI + AVX intrinsics/CPUID; tied to `audit_test` call path.
- Risks/study: strict memcmp-based register-shape assumptions; sensitive to ABI/microarch behavior and compiler ABI codegen.

### `sources/base-system/glibc/sysdeps/x86_64/tst-avx-aux.c`
- Purpose: AVX test body (`-mavx` side) ensuring 8 YMM args/return survive dynamic-linker interaction.
- Key symbols/config: `tst_avx_aux`, extern `avx_test`, `__AVX__` compile guard, return `77` when unsupported.
- Dependencies/integration: paired with `tst-avx.c` runtime feature gate and module `tst-avxmod.c`.
- Risks/study: memcmp on vector values assumes deterministic calling convention/register preservation.

### `sources/base-system/glibc/sysdeps/x86_64/tst-avx.c`
- Purpose: runtime dispatcher for AVX preservation test.
- Key symbols/config: `avx_enabled()` checks CPUID AVX+OSXSAVE and `xgetbv` XMM/YMM state bits; `do_test` returns `77` if unsupported.
- Dependencies/integration: calls `tst_avx_aux`; wired into `test-skeleton.c`.
- Risks/study: feature detection correctness is central; false positives/negatives can misclassify test outcome.

### `sources/base-system/glibc/sysdeps/x86_64/tst-avx512-aux.c`
- Purpose: AVX-512 aux test (`-mavx512`) validating ZMM arg/return preservation.
- Key symbols/config: `tst_avx512_aux`, extern `avx512_test`, `__AVX512F__` guard, unsupported => `77`.
- Dependencies/integration: invoked by `tst-avx512.c`; module side is `tst-avx512mod.c`.
- Risks/study: strict bitwise equality checks; relies on stable ABI for 8 ZMM arguments.

### `sources/base-system/glibc/sysdeps/x86_64/tst-avx512.c`
- Purpose: runtime gate for AVX-512 preservation test.
- Key symbols/config: `avx512_enabled()` checks AVX+OSXSAVE, CPUID leaf 7 `bit_AVX512F`, and `xgetbv` bits `0xe6` (XMM/YMM/ZMM state enabled).
- Dependencies/integration: calls `tst_avx512_aux`, uses `test-skeleton.c`.
- Risks/study: complex capability probe; mismatch with kernel XSAVE policy can alter expected skip/run behavior.

### `sources/base-system/glibc/sysdeps/x86_64/tst-avx512mod.c`
- Purpose: callee module validating received ZMM arguments and returning sentinel vector.
- Key symbols/config: `avx512_test` checks each `x0..x7` equals lane-fill 0..7, returns `0x12349876`.
- Dependencies/integration: linked against AVX512 aux caller.
- Risks/study: AVX512 compile guard means symbol absent without `__AVX512F__`; test harness must match build flags.

### `sources/base-system/glibc/sysdeps/x86_64/tst-avxmod.c`
- Purpose: AVX module analog of AVX512 mod test.
- Key symbols/config: `avx_test` validates eight YMM args, returns sentinel vector.
- Dependencies/integration: paired with `tst-avx-aux.c`.
- Risks/study: same strict ABI assumptions as other vector-preservation tests.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-1.c`
- Purpose: checks CET-enabled executable can link/use legacy DSOs.
- Key symbols/config: calls `in_dso_1` and `in_dso_2`, expects fixed magic return values.
- Dependencies/integration: depends on `tst-cet-legacy-mod-{1,2}.so` and glibc test driver.
- Risks/study: pure compatibility smoke test; failures only indicate linkage/runtime incompatibility, not root cause.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-10-static.c`
- Purpose/integration: static-build variant wrapper including `tst-cet-legacy-10.c`.
- Key config: source reuse via include.
- Risks/study: differences come from static link mode only.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-10.c`
- Purpose: validates `CPU_FEATURE_ACTIVE(SHSTK)` agrees with hardware state exposure via `_get_ssp()`.
- Key symbols/config: uses `<x86intrin.h>`, `<sys/platform/x86.h>`, returns success on consistency.
- Dependencies/integration: test-driver infrastructure; likely run under multiple CET enablement modes.
- Risks/study: checks coherence of two reporting paths, not full SHSTK functionality.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-10a-static.c`
- Purpose/integration: static variant of legacy-10 test via include.
- Risks/study: inherits semantics from base file.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-10a.c`
- Purpose/integration: additional build variant of legacy-10 (likely dynamic/non-default flags).
- Risks/study: semantic duplication; useful for matrix coverage.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-1a.c`
- Purpose: re-exec path test ensuring CET/legacy behavior survives `execl` relaunch.
- Key symbols/config: option `--restart`, `CMDLINE_OPTIONS`, argument-count checks (`2` or `5`), `check()` validates DSO return values.
- Dependencies/integration: support test framework with argv-mode driver; depends on loader invocation patterns.
- Risks/study: sensitive to harness argv conventions and loader-path layout.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-2.c`
- Purpose: CET executable `dlopen` of legacy module compatibility test.
- Key symbols/config: `dlopen("tst-cet-legacy-mod-1.so")`, `dlsym("in_dso_1")`, also checks linked `in_dso_2`.
- Dependencies/integration: `libdl`, module naming/path resolution.
- Risks/study: error text printed but not classified by CET reason here.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-2a.c`
- Purpose/integration: build variant wrapper for legacy-2.
- Risks/study: behavior inherited.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-3.c`
- Purpose: minimal function/module used in CET compatibility scenarios; returns PASS.
- Key symbols/config: exports `test()`, optionally builds standalone `do_test` unless `TEST_MODULE`.
- Dependencies/integration: reused by module/source dual-use pattern (`tst-cet-legacy-mod-4.c`).
- Risks/study: mostly scaffolding to probe loader/policy outcomes around identical code in different linkage contexts.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-4.c`
- Purpose: validates dlopen policy/error handling for IBT-incompatible legacy object.
- Key symbols/config: expects dlopen error substring `"rebuild shared object with IBT support enabled"` on failure; under `CET_IS_PERMISSIVE` verifies IBT/SHSTK inactive.
- Dependencies/integration: CPU feature macros + module `tst-cet-legacy-mod-4.so`.
- Risks/study: brittle on exact diagnostic text; policy-mode dependent.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-4a.c`
- Purpose/integration: variant include of legacy-4.
- Risks/study: matrix coverage wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-4b.c`
- Purpose/integration: another variant include of legacy-4.
- Risks/study: same semantics.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-4c.c`
- Purpose/integration: another variant include of legacy-4.
- Risks/study: same semantics.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-5.c`
- Purpose: tests SHSTK enforcement against two modules (one expected fail, one pass).
- Key symbols/config: `do_test_1(modname, fail)`, `cet_enabled = _get_ssp()!=0 && !CET_MAYBE_DISABLED`, checks error message substring for SHSTK failures.
- Dependencies/integration: macros `CET_IS_PERMISSIVE`/`CET_DISABLED_BY_ENV`, `dlopen+dlsym`.
- Risks/study: outcome conditioned by platform and env tunables; string-match diagnostics fragile.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-5a.c`
- Purpose/integration: variant include of legacy-5 test.
- Risks/study: controlled by build flags/module pairing.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-5b.c`
- Purpose/integration: variant include of legacy-5 test.
- Risks/study: same behavior class.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-6.c`
- Purpose: same structure as legacy-5 but for module set `6a/6b`, likely another SHSTK policy scenario.
- Key symbols/config: identical `do_test_1`, CET enable detection, expected failure text for SHSTK.
- Dependencies/integration: module names differ; otherwise same harness pattern.
- Risks/study: duplicate logic indicates importance of covering distinct module metadata/config combinations.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-6a.c`
- Purpose/integration: variant include of legacy-6.
- Risks/study: no unique logic.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-6b.c`
- Purpose/integration: variant include of legacy-6.
- Risks/study: no unique logic.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-7.c`
- Purpose: verifies legacy JIT-style executable code (`RET` in RWX page) works when built without CET branch protection.
- Key symbols/config: `xmmap` executable page, write opcode `0xc3`, call through function pointer.
- Dependencies/integration: `support/xunistd.h`; relies on mapping executable memory in test environment.
- Risks/study: assumes W+X mappings allowed in test setup; security policies may interfere.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-8.c`
- Purpose: inverse of legacy-7; with CET branch protection, legacy JIT code should fault when IBT active.
- Key symbols/config: same mmap+RET pattern, `EXPECTED_SIGNAL` is `SIGSEGV` if `CPU_FEATURE_ACTIVE(IBT)` else none; unsupported path when IBT inactive.
- Dependencies/integration: signal-aware test-driver.
- Risks/study: runtime behavior depends on IBT activation, not just hardware presence.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-9-static.c`
- Purpose/integration: static variant wrapper of legacy-9.
- Risks/study: same logic with static linking.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-9.c`
- Purpose: confirms GLIBC_TUNABLES disabling IBT/SHSTK allows legacy JIT code even with CET-enabled build.
- Key symbols/config: mmap+RET and successful return expected.
- Dependencies/integration: run harness must set `glibc.cpu.hwcaps=-IBT,-SHSTK`.
- Risks/study: test validity depends on external environment variable orchestration.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-1.c`
- Purpose: legacy DSO payload returning magic for compatibility tests.
- Key symbol: `in_dso_1() -> 0x1234678`.
- Integration/risk: consumed by several CET tests; trivial but acts as pass/fail sentinel.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-2.c`
- Purpose: second legacy DSO sentinel.
- Key symbol: `in_dso_2() -> 0xbadbeef`.
- Integration/risk: paired with mod-1 to validate mixed linked/dlopened paths.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-4.c`
- Purpose: builds module version of `tst-cet-legacy-3.c` by defining `TEST_MODULE`.
- Integration: strips standalone `do_test`, exports `test()` for dlopen scenarios.
- Risks/study: compile-time macro controls role switching.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-5.c`
- Purpose: module entry for CET legacy tests that calls external `foo()` in another DSO.
- Key symbol: `test()` invokes `foo` then returns 0.
- Integration/risk: validates cross-DSO init/symbol resolution under CET policies.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-5a.c`
- Purpose/integration: wrapper include for mod-5 variant.
- Risks/study: behavior from build metadata differences.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-5b.c`
- Purpose/integration: wrapper include for mod-5 variant.
- Risks/study: same as above.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-5c.c`
- Purpose: provider DSO exporting `foo()` with constructor-initialized state.
- Key symbols/config: `called` static, `init` constructor sets it, `foo` aborts if constructor didn’t run.
- Integration/risk: ensures module init order/constructor execution survives CET/dlopen path.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-6.c`
- Purpose: same as mod-5 for another module set.
- Key symbol: `test()` calls external `foo`.
- Integration/risk: likely checks alternate CET markings; code itself is neutral scaffolding.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-6a.c`
- Purpose/integration: wrapper include for mod-6 variant.
- Risks/study: variant via build flags.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-6b.c`
- Purpose/integration: wrapper include for mod-6 variant.
- Risks/study: variant via build flags.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-6c.c`
- Purpose: constructor/`foo()` checker (same pattern as 5c) for 6x scenario.
- Key symbols/config: `init` constructor, `foo` abort-on-missed-init.
- Integration/risk: tests module init semantics under different CET metadata combinations.

### `sources/base-system/glibc/sysdeps/x86_64/tst-cet-legacy-mod-6d.c`
- Purpose/integration: include wrapper for `tst-cet-legacy-mod-6c.c`.
- Risks/study: behavior equivalent, variant created by toolchain flags.

### `sources/base-system/glibc/sysdeps/x86_64/tst-glibc-hwcaps.c`
- Purpose: verifies glibc-hwcaps subdir resolver picks the best available x86-64-v{2,3,4} implementations.
- Key symbols/config: `compute_level()` using `__get_cpu_features` + `get_isa_level`, validates `marker2/3/4 == MIN(level,N)`.
- Dependencies/integration: relies on hwcaps marker DSOs and ELF GNU property ISA bits.
- Risks/study: correctness depends on CPU-feature detection and loader subdir selection policy.

### `sources/base-system/glibc/sysdeps/x86_64/tst-gnu2-tls2mod1.S`
- Purpose: regression test for TLSDESC resolver preserving `%rdi/%rsi/%rbx` across `_dl_tlsdesc_dynamic*` paths.
- Key symbols/config: `apply_tls` with stack realignment and tunable `OFFSET` (default 40), sentinel save/compare, TLS var `tls_var1` in `.tbss`, halts on corruption.
- Dependencies/integration: TLSDESC relocation machinery, CET endbr macros, FS-based TLS access.
- Risks/study: highly ABI/microarch sensitive; uses `hlt` for hard failure and depends on precise register conventions.

### `sources/base-system/glibc/sysdeps/x86_64/tst-platform-1.c`
- Purpose: checks `$PLATFORM` expansion in preload path chooses intended DSO.
- Key symbol: expects `preload()` to return `0x1234`.
- Integration: paired with `tst-platformmod-{1,2}.c` where one is decoy and one target.
- Risks/study: depends on runtime loader path/token expansion setup.

### `sources/base-system/glibc/sysdeps/x86_64/tst-platformmod-1.c`
- Purpose: decoy preload module.
- Key symbol: `preload() -> 0`.
- Integration/risk: verifies wrong platform-resolved module is not selected.

### `sources/base-system/glibc/sysdeps/x86_64/tst-platformmod-2.c`
- Purpose: expected preload module for success path.
- Key symbol: `preload() -> 0x1234`.
- Integration/risk: acts as selection oracle in platform-token test.

### `sources/base-system/glibc/sysdeps/x86_64/tst-plt-rewrite1.c`
- Purpose: functional test that PLT rewrite optimization still preserves behavior.
- Key symbols/config: calls `foo()`, expects string `"PLT rewrite works"`.
- Dependencies/integration: module `tst-plt-rewritemod1.c` with `foo->bar` call through PLT.
- Risks/study: black-box semantic check; does not inspect rewrite internals.

### `sources/base-system/glibc/sysdeps/x86_64/tst-plt-rewrite2.c`
- Purpose: tests PLT rewrite fallback when direct-branch displacement would overflow 32-bit range.
- Key symbols/config: global `func_p`, `func()` returns magic, `foo()` should preserve indirect correctness.
- Dependencies/integration: relies on module-side checks in `tst-plt-rewritemod2.c`.
- Risks/study: depends on linker/layout creating “too far” condition in test harness.

### `sources/base-system/glibc/sysdeps/x86_64/tst-plt-rewritemod1.c`
- Purpose: module target for rewrite1; `foo` calls `bar`.
- Key symbol: `bar` returns `"PLT rewrite works"`.
- Integration/risk: enabling rewrite from PLT-indirect to direct branch should not change result.

### `sources/base-system/glibc/sysdeps/x86_64/tst-plt-rewritemod2.c`
- Purpose: module for rewrite2 overflow case.
- Key symbols/config: `func_p` global, extern `func`; `foo` verifies both direct call and function-pointer call return sentinel.
- Integration/risk: ensures no unsafe rewrite when call target too far for rel32.

### `sources/base-system/glibc/sysdeps/x86_64/tst-quad1.c`
- Purpose: tiny driver calling `foo()`; used with assembly quad-relocation tests.
- Integration: linked against `tst-quadmod*.S`.
- Risks/study: behavior entirely in assembly module path.

### `sources/base-system/glibc/sysdeps/x86_64/tst-quad1pie.c`
- Purpose/integration: PIE variant including `tst-quad1.c`.
- Risks/study: exercises relocation behavior under PIE.

### `sources/base-system/glibc/sysdeps/x86_64/tst-quad2.c`
- Purpose/integration: alternate variant including same main.
- Risks/study: used with second module flavor (`quadmod2`).

### `sources/base-system/glibc/sysdeps/x86_64/tst-quad2pie.c`
- Purpose/integration: PIE wrapper for `tst-quad2.c`.
- Risks/study: relocation matrix coverage.

### `sources/base-system/glibc/sysdeps/x86_64/tst-quadmod1.S`
- Purpose: tests correctness of `.quad func + BIAS` data relocation and runtime subtraction before indirect jump.
- Key symbols/config: `BIAS` default `0x7fffffff`, `.data.rel`, functions `foo` and `func`, optional CET `endbr64`.
- Dependencies/integration: `foo` loads `.Ljmp`, subtracts bias, jumps to `func` which exits.
- Risks/study: relocation arithmetic edge-case focused; sensitive to linker/relocation semantics.

### `sources/base-system/glibc/sysdeps/x86_64/tst-quadmod1pie.S`
- Purpose: PIE-specific bias variant of quadmod1.
- Key config: defines `BIAS 0x7fff0000` then includes base assembly.
- Risks/study: ensures relocation math remains correct with PIE address model.

### `sources/base-system/glibc/sysdeps/x86_64/tst-quadmod2.S`
- Purpose: similar relocation test using `.data.rel.local`.
- Key symbols/config: local visibility data section and default `BIAS 0x7fff0000`.
- Dependencies/integration: checks local relocation handling differences from quadmod1.
- Risks/study: catches section/relocation-kind specific regressions.

### `sources/base-system/glibc/sysdeps/x86_64/tst-quadmod2pie.S`
- Purpose/integration: PIE build wrapper of quadmod2.
- Risks/study: no unique logic.

### `sources/base-system/glibc/sysdeps/x86_64/tst-rsi-strlen.c`
- Purpose: regression test that `strlen` implementation does not misuse `%rsi` state (forced 0 argument slot).
- Key symbols/config: `do_strlen(parameter_t *a, int zero, const CHAR *str)` passes zero in RSI, iterates all impls via `test-string.h`, compares length.
- Dependencies/integration: glibc string test framework (`FOR_EACH_IMPL`, `CALL`), page-sized buffer setup.
- Risks/study: catches calling-convention/register-assumption bugs in optimized asm strlen variants.

### `sources/base-system/glibc/sysdeps/x86_64/tst-rsi-wcslen.c`
- Purpose/integration: wide-char counterpart by defining `WIDE` and including `tst-rsi-strlen.c`.
- Risks/study: same register-ABI concern applied to `wcslen`.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1-extra.S`
- Purpose: intentionally legacy return-flow code (manual pop+jmp return) for SHSTK compatibility tests.
- Key symbols/config: function `legacy` adjusts stack and jumps to saved return address; no shadow-stack protocol.
- Dependencies/integration: consumed by multiple `tst-shstk-legacy-1*` tests.
- Risks/study: expected to fault when SHSTK strictly enforced.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1a-static.c`
- Purpose/integration: static wrapper for 1a test.
- Risks/study: build-mode coverage only.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1a.c`
- Purpose: verifies `legacy()` path can execute without segfault in permissive/disabled scenarios.
- Key symbol: `do_test` simply calls `legacy` and returns success.
- Dependencies/integration: test-driver harness.
- Risks/study: pass/fail highly dependent on external SHSTK enablement state.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1b-static.c`
- Purpose/integration: static wrapper for 1b.
- Risks/study: no unique logic.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1b.c`
- Purpose: expects legacy return-flow to segfault when SHSTK active.
- Key symbols/config: skips as unsupported if `!CPU_FEATURE_ACTIVE(SHSTK)`; `EXPECTED_SIGNAL` set accordingly.
- Dependencies/integration: signal-aware test-driver.
- Risks/study: depends on runtime SHSTK activation, not only CPU capability.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1c-static.c`
- Purpose/integration: static wrapper for 1c.
- Risks/study: inherited behavior.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1c.c`
- Purpose: SHSTK-disabled-tunable variant using same logic as 1a (`include "tst-shstk-legacy-1a.c"`).
- Integration: relies on harness/env setting `glibc.cpu.hwcaps=-SHSTK`.
- Risks/study: correctness depends on launcher exporting tunable.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1d-static.c`
- Purpose/integration: static wrapper for 1d.
- Risks/study: no unique logic.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1d.c`
- Purpose: checks legacy code execution from `.init_array` does not fault in allowed mode.
- Key symbols/config: `legacy_1` invoked via custom `init_array`, sets `done=1`.
- Dependencies/integration: constructor-time execution path coverage.
- Risks/study: can expose early-startup CET handling bugs; `done` is not asserted here (implicit crash/no-crash check).

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1e-static.c`
- Purpose/integration: static wrapper for 1e.
- Risks/study: no unique logic.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1e-static.sh`
- Purpose: launcher asserting 1e-static exits as either unsupported (77) or segfault (139) under `GLIBC_TUNABLES=...=SHSTK`.
- Dependencies/integration: shell harness around built binary path `${common_objpfx}elf/tst-shstk-legacy-1e-static`.
- Risks/study: assumes segfault exit code 139 mapping and specific tunable behavior.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1e.c`
- Purpose: expects `.init_array` legacy code to fault when SHSTK active.
- Key symbols/config: same init-array `legacy_1`, `do_test` returns unsupported if SHSTK inactive, else failure if no signal; `EXPECTED_SIGNAL` uses SHSTK predicate.
- Dependencies/integration: paired with `.sh` wrappers enforcing SHSTK tunable.
- Risks/study: startup-time signal timing can be subtle.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1e.sh`
- Purpose: dynamic launcher variant for 1e with test-program prefix.
- Integration: enforces SHSTK tunable and accepts only 77/139 outcomes.
- Risks/study: same shell exit-code assumptions.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1f.c`
- Purpose: baseline control test that simply succeeds.
- Integration role: likely paired to confirm harness/environment itself is fine.
- Risks/study: no feature checks; minimal diagnostic value alone.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1g.c`
- Purpose: signal-expected SHSTK test without calling `legacy()` directly in C path (likely fault injected elsewhere in build/run config).
- Key symbols/config: unsupported if SHSTK inactive, else expects SIGSEGV.
- Dependencies/integration: used with `tst-shstk-legacy-1g.sh`.
- Risks/study: outcome depends on external setup not shown in snippet.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-1g.sh`
- Purpose: launcher forcing `GLIBC_TUNABLES=...=SHSTK` and validating 77/139 status for 1g.
- Integration: wraps prefixed test binary invocation.
- Risks/study: status-code based oracle can miss nonstandard signal wrappers.

### `sources/base-system/glibc/sysdeps/x86_64/tst-shstk-legacy-mod-1.c`
- Purpose: module that runs `legacy` from `.init_array` (hidden symbol) for SHSTK legacy tests.
- Key config: explicit `.init_array` section pointer to `legacy`.
- Dependencies/integration: loaded by tests checking startup behavior with/without SHSTK.
- Risks/study: constructor-time legacy control-flow is precisely the compatibility edge case.

### `sources/base-system/glibc/sysdeps/x86_64/tst-split-dynreloc.c`
- Purpose: builds executable with non-contiguous `.rela.dyn` and `.rela.plt` (via custom section `.bar`) to test bind-now relocation processing.
- Key symbols/config: `bar` in custom section, prints `foo`/`bar`; includes `test-skeleton.c`.
- Dependencies/integration: paired linker script `tst-split-dynreloc.lds`.
- Risks/study: regression-focused on linker/rtld section iteration assumptions.

### `sources/base-system/glibc/sysdeps/x86_64/tst-split-dynreloc.lds`
- Purpose: linker script inserting `.bar` after `.rela.dyn` to force relocation-section split.
- Integration: consumed by `tst-split-dynreloc.c` build recipe.
- Risks/study: toolchain script compatibility influences test portability.

### `sources/base-system/glibc/sysdeps/x86_64/tst-sse.c`
- Purpose: SSE register preservation test across dynamic-linker call path.
- Key symbols/config: calls extern `sse_test` with eight XMM values; expects sentinel return vector.
- Dependencies/integration: module side `tst-ssemod.c`, test-skeleton harness.
- Risks/study: strict memcmp-based ABI validation of vector argument passing.

### `sources/base-system/glibc/sysdeps/x86_64/tst-ssemod.c`
- Purpose: SSE module verifying eight XMM args and returning known pattern.
- Key symbol: `sse_test`.
- Integration/risk: counterpart to `tst-sse.c`; failures pinpoint corruption in call/return vector state.

### `sources/base-system/glibc/sysdeps/x86_64/varshift.c`
- Purpose: non-multiarch build hook to provide `varshift` for ISA level >=2 dependencies.
- Key config: `#if MINIMUM_X86_ISA_LEVEL >= 2` then include `multiarch/varshift.c`.
- Integration: required by SSE4 string routines (`strspn-sse4`, etc.).
- Risks/study: compile-time ISA-level gating must align with dependent objects.

### `sources/base-system/glibc/sysdeps/x86_64/wcpcpy-generic.c`
- Purpose: C fallback part of split non-multiarch `wcpcpy` dispatch.
- Key config: includes `<wcsmbs/wcpcpy.c>` when `MINIMUM_X86_ISA_LEVEL <= 2`.
- Integration: complements `wcpcpy.S` optimized side.
- Risks/study: boundary condition at ISA level 2/3 is important for correct object selection.

### `sources/base-system/glibc/sysdeps/x86_64/wcpcpy.S`
- Purpose: assembly dispatch selecting AVX2/EVEX `wcpcpy` for ISA>=3.
- Key symbols/config: defines `WCPCPY __wcpcpy`, default impl macros, `isa-default-impl.h`, aliases/hidden defs.
- Integration: with generic C file forms full static dispatch strategy.
- Risks/study: defines dummy `DEFAULT_IMPL_V1` only to satisfy header contract.

### `sources/base-system/glibc/sysdeps/x86_64/wcpncpy-generic.c`
- Purpose: C fallback for `wcpncpy` in low ISA builds.
- Key config: includes `<wcsmbs/wcpncpy.c>` if ISA<=2.
- Integration/risk: paired with `wcpncpy.S`; ISA threshold correctness is critical.

### `sources/base-system/glibc/sysdeps/x86_64/wcpncpy.S`
- Purpose: optimized dispatch for `__wcpncpy` on ISA>=3.
- Key config: AVX2/EVEX default impl macros, alias/export setup.
- Integration/risk: same split-model as other wide-string routines.

### `sources/base-system/glibc/sysdeps/x86_64/wcscat-generic.c`
- Purpose: C fallback path for `wcscat` when ISA<=2.
- Key config: includes `<wcsmbs/wcscat.c>`.
- Integration/risk: pairs with assembly dispatcher `wcscat.S`.

### `sources/base-system/glibc/sysdeps/x86_64/wcscat.S`
- Purpose: `__wcscat` dispatch for ISA>=3 optimized implementations.
- Key symbols/config: AVX2/EVEX defaults + weak/hidden aliases.
- Integration/risk: consistent with non-multiarch static dispatch framework.

### `sources/base-system/glibc/sysdeps/x86_64/wcschr.S`
- Purpose: runtime-loader/non-multiarch dispatch for `__wcschr`.
- Key config: V1 SSE2, V3 AVX2, V4 EVEX default impls.
- Integration: uses `isa-default-impl.h`; exports hidden and weak aliases.
- Risks/study: shared between rtld and libc, so symbol visibility choices are important.

### `sources/base-system/glibc/sysdeps/x86_64/wcscmp.S`
- Purpose: dispatch wrapper for `__wcscmp`.
- Key config: default impls SSE2/AVX2/EVEX via `isa-default-impl.h`.
- Integration/risk: minimal glue but central to ISA-specific compare implementations.

### `sources/base-system/glibc/sysdeps/x86_64/wcscpy-generic.c`
- Purpose: low-ISA C implementation hook for `wcscpy`.
- Key config: includes `wcsmbs/wcscpy.c` when ISA<=1.
- Integration: paired with `wcscpy.S` (ISA>=2).
- Risks/study: note distinct threshold (<=1) unlike some other files.

### `sources/base-system/glibc/sysdeps/x86_64/wcscpy.S`
- Purpose: ISA>=2 optimized dispatcher for `__wcscpy`.
- Key config: V2 SSSE3, V3 AVX2, V4 EVEX defaults; aliases/hidden defs.
- Integration/risk: split with generic C file; threshold mismatch bugs would cause missing symbol or wrong impl.

### `sources/base-system/glibc/sysdeps/x86_64/wcslen.S`
- Purpose: dispatcher for `__wcslen` across ISA levels, used by rtld and libc.
- Key config: V1 SSE2, V2 SSE4.1, V3 AVX2, V4 EVEX; conditional hidden def at ISA level 2 for `wcsnlen` overflow fallback.
- Integration/risk: cross-file contract with `wcsnlen.S` (`__wcslen` name coupling) is critical.

### `sources/base-system/glibc/sysdeps/x86_64/wcsncat-generic.c`
- Purpose: C fallback part for `wcsncat` when ISA<=2.
- Key config: includes `<wcsmbs/wcsncat.c>`.
- Integration/risk: complements `wcsncat.S` dispatch.

### `sources/base-system/glibc/sysdeps/x86_64/wcsncat.S`
- Purpose: ISA>=3 assembly dispatch for `wcsncat`.
- Key config: AVX2/EVEX defaults only.
- Integration/risk: no explicit alias block shown; behavior depends on `isa-default-impl.h` macro expectations.

### `sources/base-system/glibc/sysdeps/x86_64/wcsncmp-generic.c`
- Purpose: low-ISA C path for `wcsncmp`.
- Key config: includes `wcsmbs/wcsncmp.c` for ISA<=2.
- Integration/risk: paired with `wcsncmp.S` high-ISA implementations.

### `sources/base-system/glibc/sysdeps/x86_64/wcsncmp.S`
- Purpose: ISA>=3 dispatch wrapper for `wcsncmp`.
- Key config: AVX2/EVEX defaults, placeholder `DEFAULT_IMPL_V1`.
- Integration/risk: relies on generic C file for ISA<=2 coverage.

### `sources/base-system/glibc/sysdeps/x86_64/wcsncpy-generic.c`
- Purpose: C fallback for `wcsncpy` at ISA<=2.
- Key config: includes `<wcsmbs/wcsncpy.c>`.
- Integration/risk: with `wcsncpy.S` forms full dispatch split.

### `sources/base-system/glibc/sysdeps/x86_64/wcsncpy.S`
- Purpose: `__wcsncpy` dispatcher for ISA>=3.
- Key config: AVX2/EVEX defaults + weak alias and hidden def.
- Integration/risk: standard split-model glue.

### `sources/base-system/glibc/sysdeps/x86_64/wcsnlen-generic.c`
- Purpose: minimal-ISA C implementation hook for `wcsnlen`.
- Key config: includes `wcsmbs/wcsnlen.c` only when ISA<=1.
- Integration/risk: pairs with `wcsnlen.S` for ISA>=2.

### `sources/base-system/glibc/sysdeps/x86_64/wcsnlen.S`
- Purpose: optimized dispatcher for `__wcsnlen` at ISA>=2 with explicit overflow fallback linkage to `__wcslen`.
- Key config: `OVERFLOW_STRLEN` differs for rtld vs libc (`HIDDEN_JUMPTARGET`), impls SSE4.1/AVX2/EVEX.
- Integration/risk: tight symbol contract with `wcslen.S`; visibility mistakes can break fallback path.

### `sources/base-system/glibc/sysdeps/x86_64/wcsrchr.S`
- Purpose: dispatch wrapper for `wcsrchr`.
- Key config: default impls SSE2/AVX2/EVEX.
- Integration/risk: simple glue via `isa-default-impl.h`.

### `sources/base-system/glibc/sysdeps/x86_64/wmemchr.S`
- Purpose: dispatch wrapper for `__wmemchr`.
- Key config: default impls SSE2/AVX2/EVEX; hidden + weak aliases.
- Integration/risk: used in rtld/non-multiarch contexts with symbol visibility controls.

### `sources/base-system/glibc/sysdeps/x86_64/wmemcmp.S`
- Purpose: dispatch hook for `__wmemcmp`.
- Key config: V1 SSE2, V3/V4 MOVBE-capable AVX2/EVEX impls.
- Integration/risk: MOVBE dependency encoded in impl choice; CPU-feature gating must be correct upstream.

### `sources/base-system/glibc/sysdeps/x86_64/wmemset.S`
- Purpose: marker stating implementation lives in `memset.S`.
- Integration: avoids duplicate implementation in this path.
- Risks/study: build system must correctly map symbol to shared memset backend.

### `sources/base-system/glibc/sysdeps/x86_64/wmemset_chk.S`
- Purpose: fortified bounds-check entry for `__wmemset_chk` (mainly static libc case).
- Key symbols/config: if `rcx < rdx` jump `__chk_fail`, else tail-jump `wmemset`; omitted in `SHARED` builds because defined elsewhere.
- Integration/risk: keeps libc.a from dragging larger fortified graph via shared object path.

### `sources/base-system/glibc/sysdeps/x86_64/wordcopy.c`
- Purpose: explicit stub note that x86-64 does not use generic wordcopy memory-copy routines.
- Integration: build placeholder/documentation hook.
- Risks/study: prevents accidental dependency on obsolete generic path.

### `sources/base-system/glibc/sysdeps/x86_64/x86-lp_size.h`
- Purpose: canonical LP size macro for x86-64 in C and asm contexts.
- Key config: `LP_SIZE` is `8` for assembler, `"8"` string in C preprocessor context.
- Integration/risk: used by low-level macros that need pointer-size constant formatting differences.

