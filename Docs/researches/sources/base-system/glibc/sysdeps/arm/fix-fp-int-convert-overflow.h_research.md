# Research: sources/base-system/glibc/sysdeps/arm/fix-fp-int-convert-overflow.h

Source group: `group-002650-c58973e4ae85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/arm/Implies`
- **Purpose:** Declares ARM sysdeps inheritance: 32-bit word size with IEEE-754 `float`/`double` formats.
- **Key config:** `wordsize-32`, `ieee754/flt-32`, `ieee754/dbl-64`.
- **Integration/Risks:** Foundational selection inputs for build-time sysdeps resolution; wrong inheritance would miscompile ABI/layout-sensitive code.

### `sources/base-system/glibc/sysdeps/arm/Makefile`
- **Purpose:** ARM-specific build graph for libc/rtld/csu/gmon/rt, including EABI stubs, unwind helpers, TLSdesc code, and tests.
- **Key symbols/config:** `sysdep_routines`, `sysdep-dl-routines`, `aeabi_*`, `find_exidx`, `arm-unwind-resume`, TLS descriptor test flags (`-mtls-dialect`, `LD_BIND_NOW`).
- **Dependencies/Integration:** Ties sources in this directory into subdir-specific targets; builds `libgcc-stubs.a` from `aeabi_unwind_cpp_pr1`.
- **Risks/Notes:** Conditional test enablement depends on toolchain capability; mis-set `have-test-mtls-descriptor` can hide regressions.

### `sources/base-system/glibc/sysdeps/arm/Versions`
- **Purpose:** ARM symbol version map for libc exports.
- **Key symbols:** `__aeabi_*`, `__gnu_Unwind_Find_exidx`, `__gnu_mcount_nc`; version nodes `GLIBC_2.4`, `2.8`, `2.19`.
- **Integration/Risks:** ABI compatibility contract; incorrect versioning breaks old binaries/toolchains.

### `sources/base-system/glibc/sysdeps/arm/__longjmp.S`
- **Purpose:** ARM `__longjmp` restoring core regs and optional VFP/iWMMXt state, with pointer demangling.
- **Key symbols/config:** `PTR_DEMANGLE`, `JMP_BUF_REGLIST`, `LIBC_PROBE(longjmp*)`, `RTLD_GLOBAL_RO_DL_HWCAP_OFFSET`.
- **Dependencies:** `pointer_guard.h`, `bits/setjmp.h`, `arm-features.h`, rtld hwcap globals.
- **Integration/Risks:** Critical control-flow primitive; hwcap-gated FP/vector restore and pointer-guard correctness are security/robustness sensitive.

### `sources/base-system/glibc/sysdeps/arm/add_n.S`
- **Purpose:** Multi-precision limb add/sub core (`__mpn_add_n` / `__mpn_sub_n` via macro mode).
- **Key symbols:** `INITC`, `OPC`, `RETC`, loop unrolling by 1/2/4 limbs.
- **Dependencies/Integration:** Used by GMP-style internals in libc math/bignum paths.
- **Risks/Notes:** Carry propagation correctness and calling-convention preservation are key; tuned for ARM register pressure.

### `sources/base-system/glibc/sysdeps/arm/addmul_1.S`
- **Purpose:** `__mpn_addmul_1`: multiply one limb and accumulate into destination.
- **Key symbols:** `umlal`, carry chain in `r4/ip`.
- **Integration:** Primitive for big-integer multiplication routines.
- **Risks:** Arithmetic carry correctness and overlap assumptions; architecture performance varies.

### `sources/base-system/glibc/sysdeps/arm/aeabi_assert.c`
- **Purpose:** ARM EABI assert entrypoint wrapper.
- **Key symbols:** `__aeabi_assert` -> `__assert_fail`.
- **Integration/Risks:** ABI shim only; behavior delegates to libc assert machinery.

### `sources/base-system/glibc/sysdeps/arm/aeabi_atexit.c`
- **Purpose:** ARM EABI atexit wrapper.
- **Key symbols:** `__aeabi_atexit` forwarding to `__cxa_atexit`.
- **Integration/Risks:** ABI interop for C++ destructors/shared library unload paths.

### `sources/base-system/glibc/sysdeps/arm/aeabi_errno_addr.c`
- **Purpose:** EABI accessor for `errno`.
- **Key symbols:** `__aeabi_errno_addr` returning `volatile int *`.
- **Integration/Risks:** TLS/errno model bridge; must match ABI expectations.

### `sources/base-system/glibc/sysdeps/arm/aeabi_lcsts.c`
- **Purpose:** Defines EABI-mandated link-time constants and stdio globals.
- **Key symbols/config:** many `__aeabi_*` constants, `__aeabi_stdin/out/err`, `.preinit_array` setup hook.
- **Dependencies:** std headers (`errno`, `locale`, `signal`, `stdio`, etc.).
- **Integration/Risks:** Cross-lib portability for EABI apps; preinit ordering and hidden visibility matter.

### `sources/base-system/glibc/sysdeps/arm/aeabi_localeconv.c`
- **Purpose:** EABI wrapper for locale conversion info.
- **Key symbols:** `__aeabi_localeconv` -> `__localeconv`.
- **Integration/Risks:** Thin ABI shim.

### `sources/base-system/glibc/sysdeps/arm/aeabi_math.c`
- **Purpose:** Exports EABI math constants as hidden globals.
- **Key symbols:** `__aeabi_HUGE_VAL`, `__aeabi_INFINITY`, `__aeabi_NAN`, etc.
- **Integration/Risks:** ABI constant availability for toolchains/runtime objects.

### `sources/base-system/glibc/sysdeps/arm/aeabi_mb_cur_max.c`
- **Purpose:** EABI entrypoint for multibyte max length.
- **Key symbols:** `__aeabi_MB_CUR_MAX` returns `MB_CUR_MAX`.
- **Integration/Risks:** Locale-dependent wrapper; relies on libc locale internals.

### `sources/base-system/glibc/sysdeps/arm/aeabi_memclr.c`
- **Purpose:** EABI memory clear wrapper.
- **Key symbols:** `__aeabi_memclr`, aliases `__aeabi_memclr4/8`.
- **Integration/Risks:** ABI argument-order adaptation to `memset`.

### `sources/base-system/glibc/sysdeps/arm/aeabi_memcpy.c`
- **Purpose:** EABI memory copy wrapper.
- **Key symbols:** `__aeabi_memcpy`, aliases `__aeabi_memcpy4/8`.
- **Integration/Risks:** ABI return-value/aliasing constraints handled in wrapper.

### `sources/base-system/glibc/sysdeps/arm/aeabi_memmove.c`
- **Purpose:** EABI overlapping copy wrapper.
- **Key symbols:** `__aeabi_memmove`, aliases `__aeabi_memmove4/8`.
- **Integration/Risks:** Thin shim over `memmove`.

### `sources/base-system/glibc/sysdeps/arm/aeabi_memset.c`
- **Purpose:** EABI `memset` wrapper with ARM argument order.
- **Key symbols:** `__aeabi_memset`, aliases `__aeabi_memset4/8`.
- **Integration/Risks:** ABI adaptation.

### `sources/base-system/glibc/sysdeps/arm/aeabi_sighandlers.S`
- **Purpose:** Defines EABI signal pseudo-function constants.
- **Key symbols:** `__aeabi_SIG_DFL=0`, `__aeabi_SIG_IGN=1`, `__aeabi_SIG_ERR=-1`.
- **Integration/Risks:** Symbol/type semantics must match ABI spec exactly.

### `sources/base-system/glibc/sysdeps/arm/aeabi_unwind_cpp_pr1.c`
- **Purpose:** Dummy personality routines for libc/rtld objects built with exceptions but not linked to libgcc_eh.
- **Key symbols:** `__aeabi_unwind_cpp_pr0/pr1/pr2` (abort outside rtld).
- **Integration/Risks:** Must remain “never executed” in normal paths; accidental invocation aborts.

### `sources/base-system/glibc/sysdeps/arm/arm-features.h`
- **Purpose:** ARM feature macro policy layer.
- **Key config:** `ARM_HAVE_VFP`, `ARM_ASSUME_NO_IWMMXT`, `ARM_ALWAYS_BX`, `ARM_BX_ALIGN_LOG2`.
- **Integration/Risks:** Governs compile-time vs runtime feature assumptions across asm/C.

### `sources/base-system/glibc/sysdeps/arm/arm-ifunc.h`
- **Purpose:** ARM ifunc helper macros for libc/libm.
- **Key symbols:** `arm_libc_ifunc_redirected`, `arm_libm_ifunc`, hidden def macro.
- **Dependencies/Integration:** Uses `ifunc-init.h`; feeds hwcap-driven resolver generation.
- **Risks:** Resolver signatures/visibility must match linker expectations.

### `sources/base-system/glibc/sysdeps/arm/arm-mcount.S`
- **Purpose:** Profiling hooks (`__gnu_mcount_nc`) plus legacy compatibility entrypoints.
- **Key symbols/config:** `__mcount_arm_compat`, `_mcount`, `mcount`, `compat_symbol`, GCC/SHLIB compat gates.
- **Integration:** Used when code is built/probed with profiling instrumentation.
- **Risks:** Stack/register preservation strictness is critical; legacy compatibility complexity is high.

### `sources/base-system/glibc/sysdeps/arm/arm-unwind-resume.S`
- **Purpose:** Tail-call wrapper for `_Unwind_Resume` to preserve ARM unwinder assumptions.
- **Key symbols:** `_Unwind_Resume`, `__unwind_link_get_resume`.
- **Integration/Risks:** Must not introduce non-tail-call frame artifacts; unwind correctness sensitive.

### `sources/base-system/glibc/sysdeps/arm/backtrace.c`
- **Purpose:** ARM `backtrace` implementation via unwind-link indirection.
- **Key symbols:** `__backtrace`, `backtrace_helper`, shared-mode `unwind_getgr/getip`.
- **Dependencies:** `unwind-link.h` dynamic resolver of libgcc unwind APIs.
- **Risks:** Depends on unwind availability; top/bottom frame trimming heuristics may vary by toolchain.

### `sources/base-system/glibc/sysdeps/arm/bsd-_setjmp.S`
- **Purpose:** BSD `_setjmp` tail-calls `__sigsetjmp(...,0)`.
- **Key symbols:** `_setjmp`, hidden def.
- **Integration/Risks:** Tail-call requirement prevents frame corruption during longjmp unwind.

### `sources/base-system/glibc/sysdeps/arm/bsd-setjmp.S`
- **Purpose:** BSD `setjmp` tail-calls `__sigsetjmp(...,1)`.
- **Key symbols:** `setjmp`.
- **Integration/Risks:** Same tail-call correctness constraint.

### `sources/base-system/glibc/sysdeps/arm/configure`
- **Purpose:** Generated ARM configure tests (static PIE, hard-float ABI, VFP D32, reloc/TLS assembler quirks).
- **Key config outputs:** `SUPPORT_STATIC_PIE`, `HAVE_ARM_PCS_VFP`, `HAVE_ARM_PCS_VFP_D32`, `ARM_PCREL_MOVW_OK`, test xfails.
- **Dependencies:** compiler, assembler, `readelf`, awk/grep.
- **Risks/Notes:** Toolchain-probing quality directly affects feature flags and test expectations.

### `sources/base-system/glibc/sysdeps/arm/configure.ac`
- **Purpose:** Source autoconf logic for `configure` above.
- **Key logic:** same cache checks and `LIBC_CONFIG_VAR` wiring.
- **Integration/Risks:** Authoritative editable source; drift with generated file should be avoided.

### `sources/base-system/glibc/sysdeps/arm/crti.S`
- **Purpose:** Prologues for `.init`/`.fini`, defines `_init/_fini`.
- **Key symbols/config:** `PREINIT_FUNCTION` (default `__gmon_start__`), optional weak call helper.
- **Integration:** Pairs with `crtn.S`; enables DT_INIT/DT_FINI behavior.
- **Risks:** ABI/section semantics are linker-sensitive.

### `sources/base-system/glibc/sysdeps/arm/crtn.S`
- **Purpose:** Epilogues for `.init`/`.fini`.
- **Key symbols:** pop/return sequences with `bx` on older interworking.
- **Integration/Risks:** Must match `crti.S` stack discipline exactly.

### `sources/base-system/glibc/sysdeps/arm/dl-irel.h`
- **Purpose:** Static IFUNC relocation handling for ARM.
- **Key symbols:** `ELF_MACHINE_IREL`, `elf_ifunc_invoke`, `elf_irel` expecting `R_ARM_IRELATIVE`.
- **Dependencies:** `ldsodefs.h`, `GLRO(dl_hwcap)`.
- **Risks:** Unexpected reloc types trigger fatal; static ifunc path correctness is loader-critical.

### `sources/base-system/glibc/sysdeps/arm/dl-lookupcfg.h`
- **Purpose:** ARM lookup config overrides dynamic loader unmap behavior.
- **Key symbols/config:** `DL_UNMAP_IS_SPECIAL`, `DL_UNMAP(map) -> _dl_unmap`.
- **Integration/Risks:** Ensures TLSdesc-table-aware unmap path is used.

### `sources/base-system/glibc/sysdeps/arm/dl-machine-rel.h`
- **Purpose:** Declares relocation format policy for ARM loader.
- **Key config:** `ELF_MACHINE_NO_RELA=1`, `ELF_MACHINE_PLT_REL=1`, `PLTREL=ElfW(Rel)`.
- **Integration/Risks:** Must match ABI relocation encoding (`Rel`, not `Rela`).

### `sources/base-system/glibc/sysdeps/arm/dl-machine.h`
- **Purpose:** Core ARM ELF dynamic relocation/runtime loader machine logic.
- **Key symbols/config:** `RTLD_START`, `elf_machine_rel/lazy_rel`, TLS desc handling, `R_ARM_PC24` fixup trampoline mapping, `ELF_MACHINE_USER_ADDRESS_MASK`.
- **Dependencies:** TLS/ifunc headers, loader globals, mmap/error helpers.
- **Integration:** Central relocation engine for rtld and lazy PLT binding.
- **Risks:** High-complexity, security-critical relocation math; PC24 out-of-range trampoline logic and TLSdesc paths are fragile hotspots.

### `sources/base-system/glibc/sysdeps/arm/dl-tlsdesc.S`
- **Purpose:** ARM assembly TLS descriptor resolver entrypoints (`return`, `undefweak`, dynamic slow path).
- **Key symbols:** `_dl_tlsdesc_return`, `_dl_tlsdesc_undefweak`, `_dl_tlsdesc_dynamic`.
- **Dependencies:** thread pointer macros, rtld hwcap offsets, `__tls_get_addr`.
- **Integration/Risks:** Must preserve call-preserved registers and VFP state; correctness/perf sensitive for all TLSdesc accesses.

### `sources/base-system/glibc/sysdeps/arm/dl-tlsdesc.h`
- **Purpose:** ARM TLS descriptor data structures and resolver prototypes.
- **Key symbols:** `struct tlsdesc`, `tls_index`, `struct tlsdesc_dynamic_arg`, resolver decls.
- **Integration/Risks:** Layout must match asm offsets (`tlsdesc.sym`) and relocation code.

### `sources/base-system/glibc/sysdeps/arm/dl-trampoline.S`
- **Purpose:** PLT runtime resolver/profiler trampolines.
- **Key symbols:** `_dl_runtime_resolve`, `_dl_runtime_profile`.
- **Dependencies:** `_dl_fixup`, `_dl_profile_fixup`, `_dl_audit_pltexit`, memcpy.
- **Integration/Risks:** ABI-sensitive stack/register choreography; auditing/profiling path is especially intricate.

### `sources/base-system/glibc/sysdeps/arm/elf-initfini.h`
- **Purpose:** Enables DT_INIT/DT_FINI support on ARM.
- **Key config:** `#define ELF_INITFINI 1`.
- **Integration/Risks:** Loader lifecycle behavior switch.

### `sources/base-system/glibc/sysdeps/arm/fclrexcpt.c`
- **Purpose:** ARM `feclearexcept`.
- **Key symbols:** `__feclearexcept`; VFP presence gate via `ARM_HAVE_VFP`.
- **Integration/Risks:** Soft-float/no-VFP returns failure unless no-op.

### `sources/base-system/glibc/sysdeps/arm/fedisblxcpt.c`
- **Purpose:** Disable FP exception traps.
- **Key symbols:** `fedisableexcept`, `FE_EXCEPT_SHIFT`.
- **Integration/Risks:** Returns previous mask; unsupported hardware yields `-1`.

### `sources/base-system/glibc/sysdeps/arm/feenablxcpt.c`
- **Purpose:** Enable FP exception traps.
- **Key symbols:** `feenableexcept`, post-write verification via reread FPSCR.
- **Integration/Risks:** Some VFPs don’t support traps; returns `-1` if bits can’t be set.

### `sources/base-system/glibc/sysdeps/arm/fegetenv.c`
- **Purpose:** Read FP environment.
- **Key symbols:** `__fegetenv`, weak alias `fegetenv`.
- **Integration/Risks:** Fails if no VFP.

### `sources/base-system/glibc/sysdeps/arm/fegetexcept.c`
- **Purpose:** Query enabled FP traps.
- **Key symbols:** `fegetexcept`.
- **Integration/Risks:** No VFP treated as all disabled.

### `sources/base-system/glibc/sysdeps/arm/fegetmode.c`
- **Purpose:** Read FP control mode (`femode_t`).
- **Key symbols:** `fegetmode`.
- **Integration/Risks:** No-VFP returns success with unchanged/default state semantics.

### `sources/base-system/glibc/sysdeps/arm/fegetround.c`
- **Purpose:** Get rounding mode.
- **Key symbols:** `__fegetround` using `get_rounding_mode`.
- **Integration/Risks:** Delegates no-VFP behavior to helper (`FE_TONEAREST` fallback).

### `sources/base-system/glibc/sysdeps/arm/feholdexcpt.c`
- **Purpose:** Save FP env and clear exceptions.
- **Key symbols:** `__feholdexcept`, helper `libc_feholdexcept_vfp`.
- **Integration/Risks:** Fails without VFP.

### `sources/base-system/glibc/sysdeps/arm/fenv_private.h`
- **Purpose:** Inlined ARM VFP private fenv operations and rm-context helpers.
- **Key symbols/config:** `libc_fesetround_vfp`, `libc_feupdateenv_test_vfp`, `HAVE_RM_CTX`, macro remaps when `!__SOFTFP__`.
- **Dependencies:** `fpu_control.h`, generic `fenv_private.h`.
- **Integration/Risks:** Central internal contract for math/fenv code; subtle NZCV preservation and trap-raising semantics are critical.

### `sources/base-system/glibc/sysdeps/arm/fesetenv.c`
- **Purpose:** Install FP environment, handling `FE_DFL_ENV`/`FE_NOMASK_ENV`.
- **Key symbols:** `__fesetenv`.
- **Integration/Risks:** Verifies trap-bit support on some VFPs; preserves reserved bits for predefined envs.

### `sources/base-system/glibc/sysdeps/arm/fesetexcept.c`
- **Purpose:** Set FP exception flags.
- **Key symbols:** `fesetexcept`.
- **Integration/Risks:** No-VFP path only succeeds for no-op.

### `sources/base-system/glibc/sysdeps/arm/fesetmode.c`
- **Purpose:** Install FP control mode while preserving status bits.
- **Key symbols/config:** `FPU_STATUS_BITS`, `fesetmode`.
- **Integration/Risks:** Ignores no-VFP; must preserve NZCV/IEEE status semantics.

### `sources/base-system/glibc/sysdeps/arm/fesetround.c`
- **Purpose:** Set rounding mode.
- **Key symbols:** `__fesetround`, `_FPU_MASK_RM`, helper call.
- **Integration/Risks:** Validates mode mask; no-VFP only allows `FE_TONEAREST`.

### `sources/base-system/glibc/sysdeps/arm/feupdateenv.c`
- **Purpose:** Restore env and re-raise pending exceptions.
- **Key symbols:** `__feupdateenv`, uses `__feraiseexcept`.
- **Integration/Risks:** Complex merge semantics; trap support mismatch can return failure.

### `sources/base-system/glibc/sysdeps/arm/fgetexcptflg.c`
- **Purpose:** Save exception flags subset.
- **Key symbols:** `fegetexceptflag`.
- **Integration/Risks:** Fails with no VFP.

### `sources/base-system/glibc/sysdeps/arm/find_exidx.c`
- **Purpose:** Implement `__gnu_Unwind_Find_exidx` using glibc object lookup.
- **Key symbols:** `GLRO(dl_find_object)`, `dlfo_eh_frame`, `dlfo_eh_count`.
- **Integration/Risks:** Supports ARM EHABI unwinder integration across DSOs.

### `sources/base-system/glibc/sysdeps/arm/fix-fp-int-convert-overflow.h`
- **Purpose:** Declares workaround need flags for FP->int overflow conversion bugs.
- **Key config:** enables fix for float/double -> long long; others disabled.
- **Integration/Risks:** Ensures standards-compliant exceptions where old gcc/libgcc behavior is wrong.

### `sources/base-system/glibc/sysdeps/arm/fpu_control.h`
- **Purpose:** ARM FPSCR bit definitions and get/set macros.
- **Key symbols/config:** `_FPU_MASK_*`, `_FPU_RESERVED`, `_FPU_IEEE`, `_FPU_GETCW/_FPU_SETCW`; special `_LIBC_TEST`/`__SOFTFP__` behavior.
- **Integration/Risks:** Shared by all fenv code; inline asm variants must match ABI/multilib constraints.

### `sources/base-system/glibc/sysdeps/arm/fraiseexcpt.c`
- **Purpose:** Raise specific FP exceptions by executing crafted FP ops.
- **Key symbols:** `__feraiseexcept`; coprocessor mnemonics to avoid direct VFP instruction dependency.
- **Integration/Risks:** Ordering intentionally controls signal behavior; hardware/toolchain variability is a risk.

### `sources/base-system/glibc/sysdeps/arm/framestate.c`
- **Purpose:** Empty placeholder.
- **Integration/Risks:** Indicates no ARM-specific override needed here.

### `sources/base-system/glibc/sysdeps/arm/fsetexcptflg.c`
- **Purpose:** Restore selected FP exception flags.
- **Key symbols:** `fesetexceptflag`.
- **Integration/Risks:** No-VFP no-op/failure policy mirrors other fenv functions.

### `sources/base-system/glibc/sysdeps/arm/ftestexcept.c`
- **Purpose:** Test current FP exception flags.
- **Key symbols:** `__fetestexcept`.
- **Integration/Risks:** No-VFP returns 0 by design.

### `sources/base-system/glibc/sysdeps/arm/gcc-compat.h`
- **Purpose:** ARM-specific minimum GCC compatibility version policy.
- **Key config:** `GCC_COMPAT_VERSION` set to 4.5 hard-float or 4.1 EABI soft.
- **Integration/Risks:** Influences symbol compat gates and build assumptions.

### `sources/base-system/glibc/sysdeps/arm/gccframe.h`
- **Purpose:** ARM unwind pseudo-register count for generic gcc frame code.
- **Key config:** `FIRST_PSEUDO_REGISTER 27`.
- **Integration/Risks:** Must match backend unwind expectations.

### `sources/base-system/glibc/sysdeps/arm/get-rounding-mode.h`
- **Purpose:** Inline helper to read rounding mode.
- **Key symbols:** `get_rounding_mode`, `_FPU_MASK_RM`, `ARM_HAVE_VFP`.
- **Integration/Risks:** Used by `fegetround` and math internals.

### `sources/base-system/glibc/sysdeps/arm/jmpbuf-unwind.h`
- **Purpose:** jmpbuf-unwind predicates for exception cleanup/longjmp interactions.
- **Key symbols:** `_JMPBUF_UNWINDS*`, `_jmpbuf_sp`, `PTR_DEMANGLE`.
- **Integration/Risks:** Security and correctness rely on pointer demangling consistency.

### `sources/base-system/glibc/sysdeps/arm/ldbl-classify-compat.h`
- **Purpose:** Enables compatibility exports for long-double classification on no-ldbl-support builds.
- **Key config:** `LDBL_CLASSIFY_COMPAT 1`.
- **Integration/Risks:** ABI compatibility shim.

### `sources/base-system/glibc/sysdeps/arm/ldsodefs.h`
- **Purpose:** Adds ARM audit callback members to loader arch structs.
- **Key symbols:** `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS`.
- **Integration/Risks:** Must match `La_arm_regs/retval` ABI and auditing trampoline usage.

### `sources/base-system/glibc/sysdeps/arm/libc-aeabi_read_tp.S`
- **Purpose:** Includes shared `aeabi_read_tp` implementation for libc variant.
- **Integration/Risks:** Wrapper include pattern; keeps source deduplicated.

### `sources/base-system/glibc/sysdeps/arm/libc-tls.c`
- **Purpose:** ARM libc TLS runtime support; static `__tls_get_addr` fast path.
- **Key symbols:** `__tls_get_addr(tls_index*)`.
- **Dependencies:** `THREAD_DTV`, `dl-tls.h`.
- **Integration/Risks:** Assumes static binaries have module 1 TLS; wrong assumptions would crash TLS accesses.

### `sources/base-system/glibc/sysdeps/arm/linkmap.h`
- **Purpose:** ARM-specific `link_map_machine` fields.
- **Key symbols:** `plt` address, `tlsdesc_table` pointer.
- **Integration/Risks:** Consumed by loader relocation/unmap paths.

### `sources/base-system/glibc/sysdeps/arm/machine-gmon.h`
- **Purpose:** ARM profiling declarations and naming policy.
- **Key symbols:** `_MCOUNT_DECL`, `mcount_internal`, `MCOUNT` empty macro.
- **Integration/Risks:** Couples with `arm-mcount.S`.

### `sources/base-system/glibc/sysdeps/arm/math-tests-trap.h`
- **Purpose:** Math test config for exception-trap support.
- **Key config:** `EXCEPTION_ENABLE_SUPPORTED(EXCEPT) ((EXCEPT)==0)`.
- **Integration/Risks:** Encodes conservative expectation that ARM VFP trap enable may be unsupported.

### `sources/base-system/glibc/sysdeps/arm/math-use-builtins-sqrt.h`
- **Purpose:** Controls `sqrt` builtin usage by ABI mode.
- **Key config:** builtin on for hard-float (`sqrt`, `sqrtf`), off for softfp and long/f128 variants.
- **Integration/Risks:** Affects codegen/perf and correctness paths.

### `sources/base-system/glibc/sysdeps/arm/memcpy.S`
- **Purpose:** Highly optimized ARM `memcpy` (aligned/misaligned paths, optional preload).
- **Key symbols/config:** `PLD`, `CALGN`, endian `PULL/PUSH`, `ARM_ALWAYS_BX` handling.
- **Integration:** Core libc hot path; also used by other routines.
- **Risks:** Extremely branchy asm; correctness on boundary/alignment/Thumb interwork is critical.

### `sources/base-system/glibc/sysdeps/arm/memmove.S`
- **Purpose:** Optimized `memmove`, including overlap-aware backward copy; dispatches to `memcpy` when safe.
- **Key symbols:** overlap check via pointer delta, mirrored aligned/misaligned backward engines.
- **Integration/Risks:** Another core hot path; overlap and alignment logic must be exact.

### `sources/base-system/glibc/sysdeps/arm/memset.S`
- **Purpose:** Optimized ARM `memset`.
- **Key symbols:** alignment prologue, replicated byte pattern, unrolled stores.
- **Integration/Risks:** Core routine; off-by-one and store ordering issues would be severe.

### `sources/base-system/glibc/sysdeps/arm/pointer_guard.h`
- **Purpose:** ARM pointer mangling/demangling macros for C/asm, rtld vs libc/shared/static contexts.
- **Key symbols:** `PTR_MANGLE*`, guards `__pointer_chk_guard(_local)`.
- **Integration/Risks:** Security primitive used by setjmp/longjmp and other pointer-stored state.

### `sources/base-system/glibc/sysdeps/arm/preconfigure`
- **Purpose:** Generated preconfigure logic for ARM machine subdir selection and early flags.
- **Key config:** temporary `-fno-unwind-tables`, arch detection (`armv7/armv6t2/...`), endianness subdir, `with_fp_cond`.
- **Integration/Risks:** Incorrect detection routes wrong sysdeps directory.

### `sources/base-system/glibc/sysdeps/arm/preconfigure.ac`
- **Purpose:** Source autoconf for preconfigure above.
- **Key logic:** same ARM arch/endianness selection and unwind-table workaround.
- **Integration/Risks:** Editable source of platform selection policy.

### `sources/base-system/glibc/sysdeps/arm/rt-aeabi_unwind_cpp_pr1.c`
- **Purpose:** Reuses `aeabi_unwind_cpp_pr1.c` for librt build context.
- **Integration/Risks:** Keeps ABI stubs consistent across libc/librt.

### `sources/base-system/glibc/sysdeps/arm/rt-arm-unwind-resume.S`
- **Purpose:** Reuses ARM unwind resume asm for librt.
- **Integration/Risks:** Ensures identical tail-call unwind behavior.

### `sources/base-system/glibc/sysdeps/arm/rtld-global-offsets.sym`
- **Purpose:** Generates assembler constants for rtld global-ro offsets.
- **Key symbol:** `RTLD_GLOBAL_RO_DL_HWCAP_OFFSET`.
- **Integration/Risks:** Consumed by asm (`setjmp/longjmp/tlsdesc`) for hwcap lookup; offset mismatch is fatal.

### `sources/base-system/glibc/sysdeps/arm/setfpucw.c`
- **Purpose:** Set user-requested FPU control bits while preserving reserved bits.
- **Key symbols:** `__setfpucw`, `_FPU_RESERVED`.
- **Risk note:** Code computes `new_fpscr` but writes `_FPU_SETCW (fpscr)`; this looks suspicious (likely intended `new_fpscr`), worth targeted audit.
- **Integration:** Used in startup/math control setup.

### `sources/base-system/glibc/sysdeps/arm/setjmp.S`
- **Purpose:** ARM `__sigsetjmp`: saves core regs + optional VFP/iWMMXt, pointer-mangles SP/LR, tail-calls `__sigjmp_save`.
- **Key symbols:** `PTR_MANGLE`, `JMP_BUF_REGLIST`, `LIBC_PROBE(setjmp)`.
- **Dependencies:** pointer guard, hwcap offsets, feature macros.
- **Risks:** Must remain ABI-perfect with `__longjmp`; state-save symmetry is critical.

### `sources/base-system/glibc/sysdeps/arm/sfp-machine.h`
- **Purpose:** Soft-fp backend tuning for ARM word ops and NaN behavior.
- **Key config:** `_FP_W_TYPE_SIZE 32`, multiply/divide meat macros, NaN selection policy.
- **Integration/Risks:** Impacts software floating-point correctness/perf on non-hardware paths.

### `sources/base-system/glibc/sysdeps/arm/sotruss-lib.c`
- **Purpose:** ARM-specific `sotruss` PLT enter/exit hooks.
- **Key symbols:** `la_arm_gnu_pltenter`, `la_arm_gnu_pltexit`.
- **Dependencies:** generic `elf/sotruss-lib.c`, ARM audit structs.
- **Risks:** Debug/tracing aid; ABI mismatch with audit structs would break tracing.

### `sources/base-system/glibc/sysdeps/arm/stackinfo.h`
- **Purpose:** Stack model constants for ARM.
- **Key config:** `_STACK_GROWS_DOWN=1`, `DEFAULT_STACK_PROT_PERMS` includes `PROT_EXEC`.
- **Integration/Risks:** Default executable stack assumption can be security-sensitive when PT_GNU_STACK absent.

### `sources/base-system/glibc/sysdeps/arm/stap-probe-machine.h`
- **Purpose:** SystemTap SDT arg constraint workaround.
- **Key config:** `STAP_SDT_ARG_CONSTRAINT nr`.
- **Integration/Risks:** Avoids known GCC/parser issues for ARM probe operands.

### `sources/base-system/glibc/sysdeps/arm/start.S`
- **Purpose:** ARM ELF process entry `_start`; sets up args and calls `__libc_start_main`.
- **Key symbols/config:** ABI attributes for 8-byte alignment, PIC/shared vs static `main` resolution.
- **Integration:** Primary crt startup path before `main`.
- **Risks:** Entry ABI/stack contract must be exact; any mismatch breaks all executables.

### `sources/base-system/glibc/sysdeps/arm/static-stubs.c`
- **Purpose:** Combines generic static unwind stubs with ARM EABI dummy personalities.
- **Key symbols:** includes `elf/static-stubs.c` and `aeabi_unwind_cpp_pr1.c`.
- **Integration/Risks:** Needed when using static-only libgcc to avoid unresolved EH symbols.

### `sources/base-system/glibc/sysdeps/arm/strlen.S`
- **Purpose:** ARM optimized `strlen` scanning words/bytes.
- **Key symbols:** endian-specific byte tests in loaded words.
- **Integration/Risks:** Hot path; unaligned-start and endian handling are correctness-critical.

### `sources/base-system/glibc/sysdeps/arm/sub_n.S`
- **Purpose:** Builds subtraction variant by macro-including `add_n.S`.
- **Key config:** `#define USE_AS_SUB_N`.
- **Integration/Risks:** Code sharing keeps add/sub symmetry.

### `sources/base-system/glibc/sysdeps/arm/submul_1.S`
- **Purpose:** `__mpn_submul_1` primitive (multiply then subtract with carry/borrow).
- **Key symbols:** `umull`, carry adjustments on borrow.
- **Integration/Risks:** Bignum correctness primitive.

### `sources/base-system/glibc/sysdeps/arm/sysdep.h`
- **Purpose:** Central ARM sysdep macro layer for asm/C (arch feature derivation, entry macros, TLS access, PC-rel loads).
- **Key symbols/config:** `ARCH_HAS_BX/BLX/HARD_TP`, `ENTRY/END`, `LDR_GLOBAL`, `LDST_PCREL`, `GET_TLS`, EABI unwind directives.
- **Integration:** Foundation for almost all ARM asm files here.
- **Risks:** Macro-level bug propagates widely; Thumb/ARM interwork and PIC addressing are sensitive.

### `sources/base-system/glibc/sysdeps/arm/test-fpucw.c`
- **Purpose:** Test wrapper forcing `_LIBC_TEST` behavior then including generic FP control test.
- **Integration/Risks:** Ensures test compiles with runtime-VFP-detection paths in softfp scenarios.

### `sources/base-system/glibc/sysdeps/arm/tlsdesc.c`
- **Purpose:** ARM `_dl_unmap` override to clean TLS descriptor hash tables.
- **Key symbols:** `_dl_unmap`, `map->l_mach.tlsdesc_table`, `htab_delete`.
- **Integration/Risks:** Prevents leaks/stale tables on `dlclose`; loader resource-management hook.

### `sources/base-system/glibc/sysdeps/arm/tlsdesc.sym`
- **Purpose:** Generates struct offset constants for TLSdesc asm.
- **Key symbols:** `TLSDESC_ARG`, `TLSDESC_GEN_COUNT`, `TLSDESC_MODID`, `TLSDESC_MODOFF`.
- **Integration/Risks:** Must match C struct layout in `dl-tlsdesc.h`.

### `sources/base-system/glibc/sysdeps/arm/tst-armtlsdescextlazy.c`
- **Purpose:** Test variant include for external-lazy TLSdesc case.
- **Integration/Risks:** Reuses local test body; behavior controlled by build flags/module linkage.

### `sources/base-system/glibc/sysdeps/arm/tst-armtlsdescextlazymod.c`
- **Purpose:** Module-side include for lazy external TLSdesc test.
- **Integration/Risks:** Shared implementation reuse.

### `sources/base-system/glibc/sysdeps/arm/tst-armtlsdescextnow.c`
- **Purpose:** Test variant include for external-now TLSdesc case.
- **Integration/Risks:** Uses same core as local test with `-z now` variant in Makefile.

### `sources/base-system/glibc/sysdeps/arm/tst-armtlsdescextnowmod.c`
- **Purpose:** Module-side include for external-now TLSdesc test.
- **Integration/Risks:** Shared module implementation.

### `sources/base-system/glibc/sysdeps/arm/tst-armtlsdescloc.c`
- **Purpose:** Base TLSdesc relocation test harness.
- **Key symbols:** `do_test`, `TEST_FUNCTION`, `getfoo`.
- **Integration/Risks:** Uses generic `test-skeleton.c`; validates runtime TLSdesc access path.

### `sources/base-system/glibc/sysdeps/arm/tst-armtlsdesclocmod.c`
- **Purpose:** DSO with TLS variables/functions used by TLSdesc tests.
- **Key symbols:** `__thread foo/bar`, `getfoo/setfoo/getbar/setbar`.
- **Risk note:** `setfoo`/`setbar` ignore argument and set to `1` (likely intentional for test simplicity).
- **Integration:** Loaded by corresponding test executables.

### `sources/base-system/glibc/sysdeps/arm/tst-audit.h`
- **Purpose:** ARM mappings for generic PLT audit tests.
- **Key symbols:** `pltenter/pltexit` aliases, register/retval type mappings.
- **Integration/Risks:** Keeps generic audit tests architecture-correct.

### `sources/base-system/glibc/sysdeps/arm/tst-gnu2-tls2.h`
- **Purpose:** ARM-specific augmentation for GNU2 TLS tests, verifying VFP register preservation across TLSdesc calls.
- **Key symbols/config:** `BEFORE_TLSDESC_CALL`, `AFTER_TLSDESC_CALL`, `HWCAP_ARM_VFP/VFPD32`, optional `SAVE_VFP_D32`.
- **Dependencies:** `getauxval`, HWCAP, endian/stdlib.
- **Risks:** Tight coupling to hardware capabilities and assembler support.

### `sources/base-system/glibc/sysdeps/arm/unwind-arch.h`
- **Purpose:** ARM customizations for dynamic loading of libgcc unwinder symbols.
- **Key config/symbols:** disables generic GETIP assumption, adds `_Unwind_VRS_Get` pointer field/init, declares `__unwind_link_get_resume`.
- **Integration/Risks:** Required for ARM EHABI-specific unwind APIs; symbol-resolution failure is fatal.

### `sources/base-system/glibc/sysdeps/arm/unwind-dw2-fde-glibc.c`
- **Purpose:** Legacy dummy DWARF2 unwind registration functions for ABI compatibility on ARM (which primarily uses setjmp/longjmp EH).
- **Key symbols:** `__register_frame*`, `__deregister_frame*`, `_Unwind_Find_FDE` (abort).
- **Integration/Risks:** Compatibility-only; accidental runtime use of `_Unwind_Find_FDE` aborts.

### `sources/base-system/glibc/sysdeps/arm/unwind-pe.c`
- **Purpose:** Empty placeholder.
- **Integration/Risks:** No ARM-specific override needed here.

### `sources/base-system/glibc/sysdeps/arm/unwind-resume.c`
- **Purpose:** ARM extension to generic unwind-resume forwarders, exposing resume target getter.
- **Key symbols:** `__unwind_link_get_resume`.
- **Integration/Risks:** Supports asm `_Unwind_Resume` wrapper.

### `sources/base-system/glibc/sysdeps/arm/unwind-resume.h`
- **Purpose:** ARM unwind-resume config for generic code.
- **Key config:** EABI `PERSONALITY_PROTO/ARGS`, `HAVE_ARCH_UNWIND_RESUME 1`.
- **Integration/Risks:** Prevents generic C `_Unwind_Resume` (must be asm tail-call on ARM).

### `sources/base-system/glibc/sysdeps/arm/unwind.h`
- **Purpose:** ARM EHABI public unwinder interface/types.
- **Key symbols:** `_Unwind_Control_Block`, `_Unwind_VRS_*`, `_Unwind_Backtrace`, `_Unwind_GetIP/_SetIP`.
- **Integration:** ABI surface used by compilers/runtime/unwind consumers.
- **Risks:** Public ABI header; binary compatibility and semantic correctness are mandatory.

### `sources/base-system/glibc/sysdeps/arm/utmp-size.h`
- **Purpose:** Architecture-specific fixed struct size constants.
- **Key config:** `UTMP_SIZE 384`, `LASTLOG_SIZE 292`.
- **Integration/Risks:** Impacts ABI/data-file compatibility for utmp/lastlog consumers.

