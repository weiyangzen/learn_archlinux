# Research: sources/base-system/glibc/sysdeps/powerpc/tst-cache-ppc-static-dlopen.c

Source group: `group-002848-7dc7925d290f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/Makefile`
- Purpose: PowerPC sysdeps build/test wiring per glibc subdir (`elf`, `setjmp`, `csu`, `misc`, etc.).
- Key symbols/config: adds `dl-machine`/`hwcapinfo` to rtld/libc objects; defines test modules (`mod-tlsopt-powerpc`, `mod-cache-ppc`); toggles tests by `build-shared` and `multi-arch`.
- Dependencies/integration: drives module/test artifacts used by TLS, cache-line, IFUNC, and hwcap validation tests.
- Risks/study notes: many conditionals; behavior differs substantially across static/shared and multi-arch builds, so test coverage must be read with those gates in mind.

### `sources/base-system/glibc/sysdeps/powerpc/Versions`
- Purpose: ABI symbol version map for PowerPC-specific exports in `libm`, `libc`, and `ld`.
- Key symbols/config: versions jump APIs at `GLIBC_2.3.4`; loader symbols for hwcap parsing at `GLIBC_2.23` and `GLIBC_2.39`.
- Dependencies/integration: must match alias/versioned_symbol usage in C sources (`hwcapinfo.c`, longjmp family).
- Risks/study notes: version mismatches can break backward compatibility silently at link/runtime.

### `sources/base-system/glibc/sysdeps/powerpc/abort-instr.h`
- Purpose: architecture abort primitive.
- Key symbols/config: `ABORT_INSTRUCTION` emits illegal opcode `.long 0`.
- Dependencies/integration: consumed by generic abort/assert paths.
- Risks/study notes: assumes ISA guarantee that opcode 0 traps.

### `sources/base-system/glibc/sysdeps/powerpc/dl-diagnostics-cpu.c`
- Purpose: prints PowerPC CPU feature/cache diagnostics from rtld state.
- Key symbols/config: `_dl_diagnostics_cpu`, `print_hwcap_value`, `print_cache_geometry_value`; uses `AT_HWCAP{,2,3,4}` and cache auxv tags.
- Dependencies/integration: depends on `__dl_hwcap_info`, `GLRO(dl_hwcap*)`, `GLRO(dl_auxv)`.
- Risks/study notes: output formatting/parsing is string-based; if hwcap tables diverge from kernel auxv semantics diagnostics degrade.

### `sources/base-system/glibc/sysdeps/powerpc/dl-lookupcfg.h`
- Purpose: PowerPC relocation/fixup value policy for dynamic symbol lookup.
- Key symbols/config: `DL_FIXUP_*` macros; special function descriptor handling for ppc64 ELFv1 (`__WORDSIZE==64 && _CALL_ELF==1`).
- Dependencies/integration: used in dynamic linker relocation/audit bind-now paths.
- Risks/study notes: ELFv1 descriptor updates (`fd_func`, `fd_toc`) are ABI-critical; subtle bugs affect lazy/bind-now correctness.

### `sources/base-system/glibc/sysdeps/powerpc/dl-procinfo.c`
- Purpose: defines global storage for PowerPC CPU features and cache line size.
- Key symbols/config: `_dl_powerpc_cpu_features`, `_dl_cache_line_size`, heavy `PROCINFO_DECL`/`SHARED` macro modes.
- Dependencies/integration: included in multiple compilation modes (declaration vs initializer fragments).
- Risks/study notes: intentionally unusual inclusion pattern; easy to misread as standalone TU.

### `sources/base-system/glibc/sysdeps/powerpc/dl-tls.c`
- Purpose: PowerPC wrapper around generic rtld TLS logic.
- Key symbols/config: includes `elf/dl-tls.c`; `strong_alias(__tls_get_addr, __tls_get_addr_opt)` when shared.
- Dependencies/integration: aligns with loader symbol versioning (`Versions` entry for `__tls_get_addr_opt`).
- Risks/study notes: alias existence affects linker TLS optimization fallbacks and test expectations.

### `sources/base-system/glibc/sysdeps/powerpc/dl-tls.h`
- Purpose: PowerPC TLS ABI constants and relocation math.
- Key symbols/config: `tls_index`, `TLS_TP_OFFSET=0x7000`, `TLS_DTV_OFFSET=0x8000`, `TLS_TPREL_VALUE`, `TLS_DTPREL_VALUE`.
- Dependencies/integration: used by linker/rtld TLS resolution and inline asm tests.
- Risks/study notes: offsets are ABI contract; wrong values break all TLS accesses.

### `sources/base-system/glibc/sysdeps/powerpc/dl-tunables.list`
- Purpose: declares PowerPC glibc tunables.
- Key symbols/config: `glibc.cpu.cached_memopt` (int 0..1), `glibc.cpu.hwcaps` (string).
- Dependencies/integration: consumed by tunables framework at startup.
- Risks/study notes: tunables influence CPU dispatch behavior; validation bounds are minimal for string option.

### `sources/base-system/glibc/sysdeps/powerpc/elf-initfini.h`
- Purpose: enables DT_INIT/DT_FINI handling.
- Key symbols/config: `#define ELF_INITFINI 1`.
- Dependencies/integration: rtld init/fini control flow.
- Risks/study notes: tiny file but controls constructor/destructor compatibility semantics.

### `sources/base-system/glibc/sysdeps/powerpc/fpu_control.h`
- Purpose: PowerPC floating-point control-word API/macros.
- Key symbols/config: soft-float stubs; hard-float masks, `_FPU_GETCW/_FPU_SETCW`, rounding extraction with ISA 3.0 (`mffsl`) and runtime CPU detection.
- Dependencies/integration: used by fenv/math code paths and tests.
- Risks/study notes: inline asm and CPU feature probing are architecture/compiler sensitive; SPE explicitly unsupported.

### `sources/base-system/glibc/sysdeps/powerpc/gccframe.h`
- Purpose: PowerPC unwind register count definition.
- Key symbols/config: `DWARF_FRAME_REGISTERS 77`, then includes generic frame header.
- Dependencies/integration: exception/unwind metadata interpretation.
- Risks/study notes: wrong count breaks unwind for nontrivial frames.

### `sources/base-system/glibc/sysdeps/powerpc/hwcapinfo.c`
- Purpose: preprocesses auxv hwcap/platform into TCB-friendly values and CPU feature struct.
- Key symbols/config: `__tcb_parse_hwcap_and_convert_at_platform`; fills backward ISA bits; packs `hwcap/hwcap2` and `hwcap3/hwcap4`.
- Dependencies/integration: uses `_dl_string_platform`, `init_cpu_features`, `GLRO(dl_hwcap*)`; exports versioned loader symbols and static weak aliases.
- Risks/study notes: central ABI bridge for GCC builtins + rtld; versioned symbol evolution (`GLIBC_2.23`, `2.39`) must stay aligned with `Versions`.

### `sources/base-system/glibc/sysdeps/powerpc/hwcapinfo.h`
- Purpose: maps `AT_PLATFORM` strings to internal platform IDs.
- Key symbols/config: platform enum-like macros (`POWER4`..`POWER11`, `ppc970`, etc.), `_dl_string_platform`.
- Dependencies/integration: used by hwcap init/tests and any platform-derived dispatch logic.
- Risks/study notes: string parsing is strict; new platform strings require updates here and corresponding feature plumbing.

### `sources/base-system/glibc/sysdeps/powerpc/ifunc-sel.h`
- Purpose: inline asm helpers for IFUNC selector tests.
- Key symbols/config: `ifunc_sel`, `ifunc_one`; LR-relative address materialization and global-based branch selection.
- Dependencies/integration: used by elf IFUNC test suite to validate resolver mechanics.
- Risks/study notes: relies on specific PPC ABI register conventions and relocation forms.

### `sources/base-system/glibc/sysdeps/powerpc/jmpbuf-offsets.h`
- Purpose: canonical indices/layout constants for PowerPC `__jmp_buf`.
- Key symbols/config: `JB_GPR1/JB_LR/...`, per-wordsize `JB_SIZE`, vector-save slots and shared CR/VRSAVE positions on ppc64.
- Dependencies/integration: consumed by asm and C longjmp/setjmp/unwind helpers.
- Risks/study notes: layout mismatch is catastrophic (state restore corruption).

### `sources/base-system/glibc/sysdeps/powerpc/jmpbuf-unwind.h`
- Purpose: unwind predicates/helpers for longjmp interactions.
- Key symbols/config: `_JMPBUF_UNWINDS*`, `_jmpbuf_sp`, `PTR_DEMANGLE`, `__libc_unwind_longjmp`.
- Dependencies/integration: integrates setjmp state with libgcc unwind CFA checks.
- Risks/study notes: pointer mangling/demangling correctness is security- and correctness-critical.

### `sources/base-system/glibc/sysdeps/powerpc/ldsodefs.h`
- Purpose: extends rtld audit hook struct members for PowerPC PLT enter/exit ABIs.
- Key symbols/config: `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS` for ppc32/ppc64/ppc64v2.
- Dependencies/integration: included before generic `ldsodefs.h`; used by audit/sotruss paths.
- Risks/study notes: function signatures must exactly match `link.h` audit ABI variants.

### `sources/base-system/glibc/sysdeps/powerpc/libc-tls.c`
- Purpose: static-libc fallback `__tls_get_addr` for cases where linker TLS optimization is disabled.
- Key symbols/config: custom `__tls_get_addr (tls_index*)` using `THREAD_DTV` and `TLS_DTV_OFFSET`.
- Dependencies/integration: complements linker option `--no-tls-get-addr-optimize`; ties to `dl-tls.h`.
- Risks/study notes: comment references misspelled option name but intent is compatibility with non-optimized TLS sequences.

### `sources/base-system/glibc/sysdeps/powerpc/locale-defines.sym`
- Purpose: generates assembler constants for locale struct offsets.
- Key symbols/config: `LOCALE_CTYPE_TOLOWER/TOUPPER`, `LOCALE_DATA_VALUES`, `SIZEOF_VALUES`.
- Dependencies/integration: produced during build for asm consumers.
- Risks/study notes: hard dependency on `localeinfo.h` struct layout.

### `sources/base-system/glibc/sysdeps/powerpc/longjmp.c`
- Purpose: AltiVec/VMX-aware longjmp/siglongjmp implementation with versioned exports.
- Key symbols/config: `__vmx__libc_siglongjmp`, aliases to `__libc_longjmp`, versioned `_longjmp/longjmp/siglongjmp@GLIBC_2.3.4`.
- Dependencies/integration: cooperates with unwind and signal mask restoration.
- Risks/study notes: symbol alias/version graph is dense; mistakes can break old binaries or internal hidden refs.

### `sources/base-system/glibc/sysdeps/powerpc/machine-gmon.h`
- Purpose: PowerPC profiling (`mcount`) declarations.
- Key symbols/config: `_MCOUNT_DECL`, `MCOUNT` empty macro, `__mcount_internal`.
- Dependencies/integration: gmon/profiling instrumentation backend.
- Risks/study notes: register-preservation expectations are architecture-specific.

### `sources/base-system/glibc/sysdeps/powerpc/math-tests-snan-cast.h`
- Purpose: disables sNaN cast behavior tests on affected GCC/PowerPC toolchains.
- Key symbols/config: `SNAN_TESTS_TYPE_CAST 0`.
- Dependencies/integration: math test harness configuration.
- Risks/study notes: documents known compiler non-IEEE behavior (PR56828), so some compliance checks are intentionally skipped.

### `sources/base-system/glibc/sysdeps/powerpc/math-use-builtins-ffs.h`
- Purpose: selects builtin `ffs` usage policy.
- Key symbols/config: `USE_FFS_BUILTIN 1`, `USE_FFSLL_BUILTIN` only on `__powerpc64__`.
- Dependencies/integration: math/bit-ops optimized paths.
- Risks/study notes: 32-bit fallback path behavior may differ in performance.

### `sources/base-system/glibc/sysdeps/powerpc/mod-cache-ppc.c`
- Purpose: test module validating `_dl_cache_line_size` equals kernel auxv `AT_DCACHEBSIZE`.
- Key symbols/config: `test_cache(int *errnop)`; reads `GLRO(dl_cache_line_size)` and `getauxval`.
- Dependencies/integration: loaded by cache tests (`tst-cache-ppc*`).
- Risks/study notes: explicit errno workaround references historical bug (BZ #20802).

### `sources/base-system/glibc/sysdeps/powerpc/mod-tlsopt-powerpc.c`
- Purpose: shared test module for TLS GD optimization to thread-pointer-relative form.
- Key symbols/config: `__thread foo` (`global-dynamic`), `tls_get_addr_opt_test`, arch-specific asm to obtain TLS descriptor argument.
- Dependencies/integration: used by `tst-tlsopt-powerpc`; relies on `dl-tls.h` `tls_index` layout.
- Risks/study notes: highly toolchain/ABI dependent; failure may indicate old binutils or relocation changes.

### `sources/base-system/glibc/sysdeps/powerpc/novmx-longjmp.c`
- Purpose: compatibility longjmp for pre-VMX ABI (`GLIBC_2.0` compat symbols).
- Key symbols/config: `__novmx__libc_siglongjmp`, compat_symbol mappings for `_longjmp/longjmp/siglongjmp`.
- Dependencies/integration: only built under shared + compatibility window conditions.
- Risks/study notes: legacy path complexity is isolated by preprocessor guards; easy to break if guards change.

### `sources/base-system/glibc/sysdeps/powerpc/novmx-sigjmp.c`
- Purpose: compatibility `sigjmp_save` for non-VMX setjmp ABI.
- Key symbols/config: `__novmx__sigjmp_save`.
- Dependencies/integration: shared libc + compat gated; pairs with `novmxsetjmp.h` and novmx longjmp code.
- Risks/study notes: minimal logic but part of legacy ABI chain.

### `sources/base-system/glibc/sysdeps/powerpc/novmxsetjmp.h`
- Purpose: private legacy setjmp/longjmp ABI definitions (non-VMX).
- Key symbols/config: legacy `JB_*` sizes/layout, `__novmx__jmp_buf_tag`, prototypes/hidden protos.
- Dependencies/integration: used by novmx compatibility source files and asm implementations.
- Risks/study notes: not exported but ABI-frozen internally for old symbol versions.

### `sources/base-system/glibc/sysdeps/powerpc/preconfigure`
- Purpose: generated shell fragment selecting PowerPC sysdeps subdir and auto-detecting `submachine`.
- Key symbols/config: machine mapping (`powerpc64le`, `powerpc64*`, `powerpc*`); rejects `gnuspe`; parses compiler output for `.machine`/`mcpu`.
- Dependencies/integration: feeds configure-time sysdeps resolution.
- Risks/study notes: brittle text scraping; must stay synced with available `sysdeps/powerpc/*` directories.

### `sources/base-system/glibc/sysdeps/powerpc/preconfigure.ac`
- Purpose: autoconf source for the same preconfigure logic.
- Key symbols/config: same machine/submachine detection and SPE rejection via `AC_MSG_ERROR`.
- Dependencies/integration: source of generated `preconfigure`.
- Risks/study notes: edits should be done here, not in generated file.

### `sources/base-system/glibc/sysdeps/powerpc/rtld-global-offsets.sym`
- Purpose: emits constants for offsets inside `rtld_global_ro`.
- Key symbols/config: offsets for `_dl_hwcap`, `_dl_hwcap2`, `_dl_cache_line_size`.
- Dependencies/integration: used by asm/startup code needing direct rtld-global field access.
- Risks/study notes: struct layout drift requires regeneration and coordinated asm updates.

### `sources/base-system/glibc/sysdeps/powerpc/sigjmp.c`
- Purpose: VMX-capable `sigjmp_save` implementation.
- Key symbols/config: `__vmx__sigjmp_save`, strong alias to `__sigjmp_save`.
- Dependencies/integration: used by standard `sigsetjmp` macro flow.
- Risks/study notes: intentionally mirrors generic logic with PowerPC symbol strategy.

### `sources/base-system/glibc/sysdeps/powerpc/sotruss-lib.c`
- Purpose: PowerPC `sotruss` PLT tracing hooks.
- Key symbols/config: ABI-select macros for ppc32/ppc64/ppc64v2; implements `la_*_gnu_pltenter/pltexit`.
- Dependencies/integration: includes generic `elf/sotruss-lib.c`, uses audit register/retval structs.
- Risks/study notes: ABI switch on `_CALL_ELF` is critical; wrong variant yields invalid register interpretation.

### `sources/base-system/glibc/sysdeps/powerpc/string-fza.h`
- Purpose: zero/equality byte-detection primitives for string routines.
- Key symbols/config: uses `__builtin_cmpb` on `_ARCH_PWR6`; otherwise includes generic fallback.
- Dependencies/integration: feeds optimized string algorithm building blocks.
- Risks/study notes: ISA-gated optimization; fallback correctness depends on generic implementation parity.

### `sources/base-system/glibc/sysdeps/powerpc/sysdep.h`
- Purpose: architecture-wide low-level definitions for PowerPC (notably assembler naming helpers).
- Key symbols/config: includes `bits/hwcap.h`, defines `PPC_FEATURE_970`, register name macros, endian word offsets, `ASM_SIZE_DIRECTIVE`.
- Dependencies/integration: foundational header for many asm/C sysdeps files.
- Risks/study notes: pervasive impact; any macro changes can cascade across assembly sources.

### `sources/base-system/glibc/sysdeps/powerpc/test-arith.c`
- Purpose: comprehensive FP behavior test harness (results + exception flags + rounding modes), with strong focus on sqrt edge correctness.
- Key symbols/config: pattern generator (`pattern_t`, `pattern_fill`), `optests[]`, exception tables, `check_op`, randomized `check_sqrt`.
- Dependencies/integration: uses `fenv`, `math`, and libm globals (`_LIB_VERSION`).
- Risks/study notes: dense bit-pattern logic is hard to audit; random component adds stochastic coverage but can complicate reproducibility.

### `sources/base-system/glibc/sysdeps/powerpc/test-arithf.c`
- Purpose: float-precision instantiation of `test-arith.c`.
- Key symbols/config: sets `tocheck_t=float`, exponent/mantissa sizes, `FUNC(x)=x##f`.
- Dependencies/integration: compile-time include reuse of shared harness.
- Risks/study notes: inherits all harness complexity; only precision/type parameters differ.

### `sources/base-system/glibc/sysdeps/powerpc/test-get_hwcap-static.c`
- Purpose: static-build variant of hwcap/platform-in-TCB test.
- Key symbols/config: `STATIC_TST_HWCAP 1`, then includes `test-get_hwcap.c`.
- Dependencies/integration: validates static path where rtld symbols may not initialize identically.
- Risks/study notes: thin wrapper; behavior fully defined in included file.

### `sources/base-system/glibc/sysdeps/powerpc/test-get_hwcap.c`
- Purpose: verifies HWCAP/HWCAP2/AT_PLATFORM copied into TCB for main and spawned thread.
- Key symbols/config: `check_tcbhwcap`, register-based TP reads, hardcoded TCB offsets, ISA-backfill logic mirrored from `hwcapinfo.c`.
- Dependencies/integration: uses `getauxval`, `hwcapinfo.h`, pthread test scaffolding; non-static build also includes `dl-procinfo.c`.
- Risks/study notes: duplicated conversion logic can drift from production; inline asm with fixed offsets is fragile across ABI/layout changes.

### `sources/base-system/glibc/sysdeps/powerpc/test-gettimebase.c`
- Purpose: sanity test for `__ppc_get_timebase()` read validity and monotonic change.
- Key symbols/config: reads three samples; expects all different.
- Dependencies/integration: uses `<sys/platform/ppc.h>` intrinsic interface.
- Risks/study notes: strict inequality across consecutive reads may be timing-sensitive on unusual environments.

### `sources/base-system/glibc/sysdeps/powerpc/thread_pointer.h`
- Purpose: defines `__thread_pointer()` accessor.
- Key symbols/config: thread register binding (`r13` on ppc64, `r2` on ppc32).
- Dependencies/integration: low-level TLS/runtime internals.
- Risks/study notes: register convention is ABI-bound; wrong register breaks TLS universally.

### `sources/base-system/glibc/sysdeps/powerpc/tst-cache-ppc-static-dlopen.c`
- Purpose: static executable test that `dlopen`ed module can validate cache-line info.
- Key symbols/config: `dlopen("mod-cache-ppc.so")`, `dlsym("test_cache")`, then execute.
- Dependencies/integration: bridges static main + dynamic module path.
- Risks/study notes: sensitive to runtime library path/test harness env setup.

### `sources/base-system/glibc/sysdeps/powerpc/tst-cache-ppc-static.c`
- Purpose: static variant of cache-line test by direct source inclusion.
- Key symbols/config: includes `tst-cache-ppc.c` and `mod-cache-ppc.c`.
- Dependencies/integration: single-binary static test composition.
- Risks/study notes: include-based composition can mask ODR-like issues if reused elsewhere.

### `sources/base-system/glibc/sysdeps/powerpc/tst-cache-ppc.c`
- Purpose: base test driver calling `test_cache`.
- Key symbols/config: `do_test` forwards `&errno`.
- Dependencies/integration: shared between dynamic and static cache tests.
- Risks/study notes: correctness delegated almost entirely to `mod-cache-ppc.c`.

### `sources/base-system/glibc/sysdeps/powerpc/tst-set_ppr.c`
- Purpose: validates `__ppc_set_ppr_*` APIs set expected Program Priority Register thread priority bits.
- Key symbols/config: ISA gate via `PPC_FEATURE_ARCH_2_06`; inline asm `mfppr`/`mfppr32`; expected priorities (very_low/low/med_low/med).
- Dependencies/integration: requires `<sys/platform/ppc.h>` and hardware support.
- Risks/study notes: architecture-conditional expectations (`_ARCH_PWR8` for very_low) and privilege/ISA availability can skip/fail test.

### `sources/base-system/glibc/sysdeps/powerpc/tst-stack-align.h`
- Purpose: PowerPC-specific stack-alignment initializer for generic stack-align test.
- Key symbols/config: `TEST_STACK_ALIGN_INIT()` creates 16-byte-aligned struct and checks alignment.
- Dependencies/integration: overlays generic `tst-stack-align.h` via `include_next`.
- Risks/study notes: assumes vector-alignment requirement; diagnostic print aids ABI regressions.

### `sources/base-system/glibc/sysdeps/powerpc/tst-tlsifunc-static.c`
- Purpose: static variant wrapper for IFUNC+TLS/TCB test.
- Key symbols/config: `TST_TLSIFUNC_STATIC 1`, includes `tst-tlsifunc.c`.
- Dependencies/integration: exercises static resolver behavior differences.
- Risks/study notes: inherits all core logic from included file.

### `sources/base-system/glibc/sysdeps/powerpc/tst-tlsifunc.c`
- Purpose: tests IFUNC resolvers accessing TLS and TCB platform value correctly.
- Key symbols/config: `__ifunc` definitions for `foo` and `tcb_test`, TLS var `bar/bar_gd`, TP-based platform read via fixed offset.
- Dependencies/integration: touches resolver init hooks, TLS GD model, and platform-in-TCB contract.
- Risks/study notes: several conditional expectations depend on static/PIC/hidden-reloc macros; hardcoded offsets are brittle.

### `sources/base-system/glibc/sysdeps/powerpc/tst-tlsopt-powerpc.c`
- Purpose: driver for TLS optimization test function in module.
- Key symbols/config: `do_test` calls `tls_get_addr_opt_test`.
- Dependencies/integration: paired with `mod-tlsopt-powerpc.c`.
- Risks/study notes: pass/fail reflects linker/binutils TLS optimization support as much as glibc behavior.

### `sources/base-system/glibc/sysdeps/powerpc/utmp-size.h`
- Purpose: fixed ABI size constants for utmp/lastlog on this arch.
- Key symbols/config: `UTMP_SIZE 384`, `LASTLOG_SIZE 292`.
- Dependencies/integration: used in ABI checks/compat code for record layout expectations.
- Risks/study notes: constants must stay synchronized with struct packing rules and historical ABI.

