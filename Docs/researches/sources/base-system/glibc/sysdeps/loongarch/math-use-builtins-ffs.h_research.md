# Research: sources/base-system/glibc/sysdeps/loongarch/math-use-builtins-ffs.h

Source group: `group-002761-769b4a2074af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/loongarch/Implies`
- **Purpose:** Declares LoongArch floating-point ABI baseline for glibc sysdeps selection.
- **Key config:** Implies `ieee754/ldbl-128`, `ieee754/dbl-64`, `ieee754/flt-32`.
- **Integration:** Drives which generic IEEE754 implementations are pulled into this arch tree.
- **Risks/study notes:** Hard-codes long double as 128-bit; check ABI expectations for ilp32/lp64 variants.

### `sources/base-system/glibc/sysdeps/loongarch/Makefile`
- **Purpose:** LoongArch-specific build/test wiring across `misc`, `elf`, and `csu`.
- **Key symbols/config:** Adds headers (`sys/asm.h`), rtld objects (`dl-tlsdesc`, `tlsdesc`, `dl-get-cpu-features`), const-header generators (`dl-link.sym`, `tlsdesc.sym`), test `tst-hwcap-tunables`, and conditional flags (`-mno-lsx`, `-mcmodel=medium`, PIC assembler flags).
- **Dependencies:** Consumes configure vars `loongarch-vec-com`, `have-cmodel-medium`; feeds rtld/tlsdesc/trampoline build.
- **Risks/study notes:** `-mno-lsx` for TLS tests is correctness-critical for register-preservation checks; medium code model in `*.oS` avoids large-app link failures.

### `sources/base-system/glibc/sysdeps/loongarch/__longjmp.S`
- **Purpose:** Restores saved context and performs non-local jump.
- **Key symbols:** `__longjmp`; pointer demangling via `PTR_DEMANGLE`; restores `ra/sp/x/fp/s0-s8` and `fs0-fs7` (unless soft-float); returns `a0 = (a1==0)?1:a1`.
- **Dependencies:** Layout must match `setjmp.S` save order and `__jmp_buf` definition.
- **Risks/study notes:** Any save/restore layout drift breaks unwinding and can cause silent corruption.

### `sources/base-system/glibc/sysdeps/loongarch/bsd-_setjmp.c`
- **Purpose:** Stub marker; `_setjmp` implementation is in assembly.
- **Integration:** Keeps BSD entrypoint mapping aligned to `setjmp.S`.
- **Risks/study notes:** No logic here; correctness depends entirely on `setjmp.S`.

### `sources/base-system/glibc/sysdeps/loongarch/bsd-setjmp.c`
- **Purpose:** Stub marker; `setjmp` implementation is in assembly.
- **Integration:** Documents delegation to shared LoongArch asm path.
- **Risks/study notes:** Same as above.

### `sources/base-system/glibc/sysdeps/loongarch/configure`
- **Purpose:** Generated configure fragment implementing LoongArch toolchain capability checks.
- **Key config outputs:** `HIDDEN_VAR_NEEDS_DYNAMIC_RELOC`, optional `SUPPORT_STATIC_PIE`, `have-cmodel-medium`, assembler vector support gate, optional `HAVE_LOONGARCH_VEC_COM`, `loongarch-vec-com`.
- **Dependencies:** Uses `$CC`, `$READELF`; enforces binutils new enough for vector asm.
- **Risks/study notes:** The vector-compiler test writes `conftest.c` but compiles `conftest.s`; this is odd and worth upstream verification.

### `sources/base-system/glibc/sysdeps/loongarch/configure.ac`
- **Purpose:** Source autoconf logic for the generated `configure` fragment.
- **Key checks:** static PIE relocation shape (`R_LARCH_RELATIVE`, no `INTERP`), `-mcmodel=medium`, vector asm, vector compiler support.
- **Integration:** Produces arch-specific `config_vars` consumed by Makefile conditionals.
- **Risks/study notes:** Same suspicious `conftest.c` vs compile `conftest.s` in compiler-vector check appears here too.

### `sources/base-system/glibc/sysdeps/loongarch/cpu-tunables.c`
- **Purpose:** Parses `GLIBC_TUNABLES=glibc.cpu.hwcaps=...` and mutates runtime hwcap mask for IFUNC dispatch.
- **Key symbols:** `TUNABLE_CALLBACK(set_hwcaps)`, macro `CHECK_GLIBC_IFUNC_CPU`, feature names `LSX/LASX/UAL`.
- **Dependencies:** `dl-tunables` parser, `cpu-features.h`, `GLRO(dl_larch_cpu_features)`, `GLRO(dl_hwcap)`.
- **Risks/study notes:** User overrides are masked by actual `AT_HWCAP` at end, preventing unsupported enablement; feature strings are case-sensitive.

### `sources/base-system/glibc/sysdeps/loongarch/dl-audit-check.h`
- **Purpose:** LoongArch rtld-audit ABI version acceptance check.
- **Key symbol:** `_dl_audit_check_version(lav)` returns `lav == LAV_CURRENT`.
- **Integration:** Used by dynamic linker audit module loading.
- **Risks/study notes:** Strict equality means no compatibility range handling.

### `sources/base-system/glibc/sysdeps/loongarch/dl-get-cpu-features.c`
- **Purpose:** Exposes pointer to global LoongArch cpu feature struct.
- **Key symbol:** `_dl_larch_get_cpu_features`.
- **Dependencies:** `GLRO(dl_larch_cpu_features)` from loader globals.
- **Integration:** Used by runtime selection code needing arch feature view.

### `sources/base-system/glibc/sysdeps/loongarch/dl-irel.h`
- **Purpose:** Static-binary IFUNC relocation support (`IRELATIVE`).
- **Key symbols:** `ELF_MACHINE_IRELA`, `elf_ifunc_invoke`, `elf_irela`.
- **Dependencies:** `__ifunc_arg_t`, `GLRO(dl_hwcap)`, relocation type `R_LARCH_IRELATIVE`.
- **Risks/study notes:** Any non-IRELATIVE in this path triggers fatal error; static link assumptions are strict.

### `sources/base-system/glibc/sysdeps/loongarch/dl-link.sym`
- **Purpose:** Generates assembler constants for audit register/retval struct sizes/offsets.
- **Key constants:** `DL_SIZEOF_*`, `DL_OFFSET_RG_*`, `DL_OFFSET_RV_*`, conditional vector offsets for hard-float.
- **Integration:** Consumed by `dl-trampoline.h` profiling trampolines.
- **Risks/study notes:** Must stay synchronized with `link.h` audit structs; mismatch corrupts stack/register marshaling.

### `sources/base-system/glibc/sysdeps/loongarch/dl-machine.h`
- **Purpose:** Core LoongArch dynamic linker machine layer: rtld entry, relocation, PLT/TLSdesc setup.
- **Key areas:** `RTLD_START` asm, `elf_machine_rela`, `elf_machine_lazy_rel`, `elf_machine_runtime_setup`, IFUNC invocation, TLS reloc kinds, LASX/LSX resolver selection.
- **Dependencies:** `dl-tlsdesc`, `dl-static-tls`, `dl-irel`, `cpu-features.c`, `link_map` fields.
- **Risks/study notes:** High-risk file for ABI/relocation correctness; profile/lazy paths must preserve registers and handle TLS desc eagerly.

### `sources/base-system/glibc/sysdeps/loongarch/dl-tls.h`
- **Purpose:** LoongArch TLS model constants and helper macros.
- **Key config:** `TLS_TP_OFFSET=0`, `TLS_DTV_OFFSET=0`, `tls_index`, `TLS_TPREL_VALUE`, `TLS_DTPREL_VALUE`, `TLS_DTV_UNALLOCATED`.
- **Integration:** Used by reloc handlers, `__tls_get_addr`, and TLSdesc routines.
- **Risks/study notes:** Offsets fixed at 0 are ABI assumptions; changing TCB layout requires coordinated updates.

### `sources/base-system/glibc/sysdeps/loongarch/dl-tlsdesc-dynamic.h`
- **Purpose:** Shared asm template implementing `_dl_tlsdesc_dynamic` fast/slow paths.
- **Key behavior:** Fast path checks generation counter + DTV allocation; slow path calls `__tls_get_addr`; saves/restores GP and FP/LSX/LASX state.
- **Dependencies:** Constants from `tlsdesc.sym`, macros from `sysdep.h`, optional vector modes.
- **Risks/study notes:** Extremely sensitive register-preservation logic; interacts directly with tests that verify no clobbering across desc calls.

### `sources/base-system/glibc/sysdeps/loongarch/dl-tlsdesc.S`
- **Purpose:** Defines TLSdesc entry functions and instantiates dynamic handlers (base + LSX + LASX variants).
- **Key symbols:** `_dl_tlsdesc_return`, `_dl_tlsdesc_undefweak`, `_dl_tlsdesc_dynamic[_lsx/_lasx]`.
- **Dependencies:** Includes `dl-tlsdesc-dynamic.h` multiple times with macro remapping.
- **Risks/study notes:** Macro include pattern is compact but brittle; cleanup `#undef`s are required to avoid cross-variant contamination.

### `sources/base-system/glibc/sysdeps/loongarch/dl-tlsdesc.h`
- **Purpose:** TLS descriptor structs/prototypes for LoongArch rtld.
- **Key types:** `struct tlsdesc`, `struct tlsdesc_dynamic_arg`; function declarations for static and dynamic handlers.
- **Dependencies:** `dl-tls.h`, shared-loader symbols (`link_map` in SHARED case).
- **Integration:** Contract between relocation logic and runtime resolver asm/C code.

### `sources/base-system/glibc/sysdeps/loongarch/dl-trampoline.S`
- **Purpose:** Instantiates PLT runtime resolver/profile trampolines for LASX, LSX, and baseline variants.
- **Key pattern:** Repeated include of `dl-trampoline.h` with variant macros.
- **Dependencies:** Hard-float vector availability and shared/non-shared build.
- **Risks/study notes:** Variant generation mirrors TLSdesc strategy; easy to regress if macro scoping breaks.

### `sources/base-system/glibc/sysdeps/loongarch/dl-trampoline.h`
- **Purpose:** Assembly bodies for `_dl_runtime_resolve` and `_dl_runtime_profile`.
- **Key behavior:** Saves call-clobbered state, calls `_dl_fixup` / `_dl_profile_fixup`, restores state, invokes resolved callee; profiling path marshals `La_loongarch_regs/retval`.
- **Dependencies:** `dl-link.h` generated offsets, audit hooks, vector/fp mode-specific save areas.
- **Risks/study notes:** Complex frame arithmetic and multi-path restore logic; highest risk is silent ABI register corruption under audit/profiling.

### `sources/base-system/glibc/sysdeps/loongarch/dl-tunables.list`
- **Purpose:** Declares LoongArch-specific tunable namespace.
- **Key config:** `glibc.cpu.hwcaps` of type `STRING`.
- **Integration:** Feeds tunables infra; parsed by `cpu-tunables.c`.
- **Risks/study notes:** String grammar/feature-name validation lives in callback, not schema.

### `sources/base-system/glibc/sysdeps/loongarch/e_sqrtl.c`
- **Purpose:** Software-emulated `long double` sqrt implementation.
- **Key symbols:** `__ieee754_sqrtl`, `libm_alias_finite(__sqrtl)`, soft-fp macros (`FP_*_Q`).
- **Dependencies:** soft-fp quad support, fenv exception handling glue.
- **Risks/study notes:** Applies when hardware path unavailable; exception semantics rely on soft-fp macro correctness.

### `sources/base-system/glibc/sysdeps/loongarch/fenv_private.h`
- **Purpose:** LoongArch fast inline replacements for generic fenv routines in libm.
- **Key symbols:** `libc_feholdexcept*`, `libc_fesetround*`, `libc_feupdateenv*`, RM context helpers; hard-float guarded.
- **Dependencies:** `fpu_control.h`, `fenv_libc.h`, exception mask macros.
- **Risks/study notes:** Subtle signal/exception behavior (`__feraiseexcept`) and enable-bit handling must match ABI; wrong mask math breaks IEEE exception delivery.

### `sources/base-system/glibc/sysdeps/loongarch/fpu_control.h`
- **Purpose:** Defines LoongArch FCSR bit layout and access macros.
- **Key config:** exception enables/flags, rounding mode constants, soft-float stubs, hard-float inline asm accessors, `_FCLASS_*` constants.
- **Dependencies:** compiler predefined `__loongarch_soft_float`, architecture FCSR alias behavior.
- **Risks/study notes:** Comments note fcsr1-3 alias fields of fcsr0; misuse of alias macros can desync expectations.

### `sources/base-system/glibc/sysdeps/loongarch/hp-timing.h`
- **Purpose:** High-precision timing primitive on LoongArch.
- **Key symbols:** `HP_TIMING_NOW` via `rdtime.d` (64-bit) or `rdtimel.w`/`rdtimeh.w` (32-bit), `hp_timing_t`.
- **Dependencies:** hardware time counter availability assumed.
- **Risks/study notes:** 32-bit compose expression should be reviewed carefully for correct high-half placement/sign behavior.

### `sources/base-system/glibc/sysdeps/loongarch/jmpbuf-offsets.h`
- **Purpose:** Arch helper macro for checked longjmp frame-address extraction.
- **Key symbol:** `JB_FRAME_ADDRESS(buf)` uses `_jmpbuf_sp`.
- **Integration:** Used by generic `____longjmp_chk`.
- **Risks/study notes:** Depends on pointer demangling correctness in unwind helper.

### `sources/base-system/glibc/sysdeps/loongarch/jmpbuf-unwind.h`
- **Purpose:** Defines unwinding predicates against `__jmp_buf`.
- **Key symbols:** `_JMPBUF_UNWINDS*`, `_jmpbuf_sp` (with `PTR_DEMANGLE`), `__libc_unwind_longjmp`.
- **Dependencies:** `setjmp` layout, pointer guard, `_Unwind_GetCFA`.
- **Risks/study notes:** Wrong demangle or index would break exception unwinding and stack checks.

### `sources/base-system/glibc/sysdeps/loongarch/ldsodefs.h`
- **Purpose:** Extends loader defs with LoongArch audit callback signatures.
- **Key symbols:** `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS`, forward decls for `La_loongarch_*`.
- **Integration:** Merges into generic `ldsodefs.h` via `#include_next`.
- **Risks/study notes:** Function signatures must match trampoline/register struct ABI exactly.

### `sources/base-system/glibc/sysdeps/loongarch/libc-tls.c`
- **Purpose:** LoongArch `__tls_get_addr` for static/non-optimized TLS access path.
- **Key behavior:** Returns `dtv[1].pointer.val + ti_offset + TLS_DTV_OFFSET`.
- **Dependencies:** `THREAD_DTV()`, assumption module id is 1 in static case.
- **Risks/study notes:** Minimal implementation relies on static-link invariants documented in comment.

### `sources/base-system/glibc/sysdeps/loongarch/linkmap.h`
- **Purpose:** Defines LoongArch `link_map_machine` payload.
- **Key fields:** `plt` address and `tlsdesc_table` pointer.
- **Integration:** Used by relocation/runtime setup and unmap cleanup.
- **Risks/study notes:** `tlsdesc_table` lifecycle managed in `tlsdesc.c`; leaks if not cleaned.

### `sources/base-system/glibc/sysdeps/loongarch/machine-gmon.h`
- **Purpose:** Arch profiling glue for `_mcount`.
- **Key symbols:** `_MCOUNT_DECL`, `MCOUNT` macro using `RETURN_ADDRESS(0)` and caller-passed `frompc`.
- **Dependencies:** `sysdep.h` return-address macro machinery.
- **Integration:** Hooks into gmon profiling infrastructure.

### `sources/base-system/glibc/sysdeps/loongarch/math-use-builtins-ffs.h`
- **Purpose:** Enables compiler builtins for `ffs`/`ffsll`.
- **Key config:** `USE_FFS_BUILTIN=1`, `USE_FFSLL_BUILTIN=1`.
- **Integration:** Affects math/libc bit-scan implementation choice.
- **Risks/study notes:** Assumes compiler builtin semantics/performance are acceptable on LoongArch.

### `sources/base-system/glibc/sysdeps/loongarch/preconfigure`
- **Purpose:** Generated early configure fragment to detect LoongArch ABI and float ABI.
- **Key outputs:** `LOONGARCH_ABI_GRLEN`, `LOONGARCH_ABI_FRLEN`, `machine=loongarch/{ilp32|lp64}`, `with_fp_cond`, TLS model knobs.
- **Dependencies:** CPP macros from compiler (`__loongarch_*`).
- **Risks/study notes:** Explicitly errors on single-float ABI (unsupported).

### `sources/base-system/glibc/sysdeps/loongarch/preconfigure.ac`
- **Purpose:** Autoconf source for the above preconfigure logic.
- **Key checks:** same ABI and float-ABI detection, same hard errors.
- **Integration:** Sets base machine and TLS style before deeper configure runs.
- **Risks/study notes:** Compiler macro detection is brittle if toolchain macro naming changes.

### `sources/base-system/glibc/sysdeps/loongarch/setjmp.S`
- **Purpose:** Implements `_setjmp`, `setjmp`, `__sigsetjmp`.
- **Key behavior:** `_setjmp` sets `a1=0`, `setjmp` sets `a1=1`; `__sigsetjmp` saves callee-saved GP + FP regs, mangles pointers when enabled; rtld path returns 0 directly, libc path branches to `__sigjmp_save`.
- **Dependencies:** Must pair with `__longjmp.S`; pointer guard and soft/hard-float ABI.
- **Risks/study notes:** Save order/size must stay synchronized with unwind helpers and longjmp restore.

### `sources/base-system/glibc/sysdeps/loongarch/sfp-machine.h`
- **Purpose:** LoongArch backend parameters for soft-fp arithmetic.
- **Key config:** word-size-specific multiply/divide “meat” macros, NaN policy, rounding/exception mapping to fenv bits, hard-float exception writeback.
- **Dependencies:** `fpu_control.h`, glibc soft-fp framework.
- **Risks/study notes:** Core numerical correctness file; any macro mismatch can produce architecture-specific IEEE divergence.

### `sources/base-system/glibc/sysdeps/loongarch/sotruss-lib.c`
- **Purpose:** LoongArch implementations of audit hooks used by `sotruss`.
- **Key symbols:** `la_loongarch_gnu_pltenter`, `la_loongarch_gnu_pltexit`; prints enter/exit info via generic helpers.
- **Dependencies:** `elf/sotruss-lib.c` support code and LoongArch audit struct layouts.
- **Integration:** Enables runtime call tracing on this arch.

### `sources/base-system/glibc/sysdeps/loongarch/start.S`
- **Purpose:** Program entry `_start` for LoongArch ELF, calling `__libc_start_main`.
- **Key behavior:** Moves `rtld_fini` into `a5`, resolves `main` (GOT or static PIE wrapper), extracts `argc/argv`, stack alignment, passes `stack_end`, calls `abort` if return.
- **Dependencies:** ABI register convention, static PIE relocation constraints.
- **Risks/study notes:** Early startup code is relocation-sensitive; static PIE path avoids pre-relocation GOT usage intentionally.

### `sources/base-system/glibc/sysdeps/loongarch/sysdep.h`
- **Purpose:** Fundamental LoongArch C/asm macro layer for pointer size, alignment, symbol access, call/tail forms.
- **Key config:** `PTRLOG`, `REG_ALIGN_C/ASM`, `LOAD_LOCAL/GLOBAL`, `LA_GOT`, `CALL`, `TAIL`, grlen split (32/64).
- **Dependencies:** `__loongarch_grlen` compile-time define from preconfigure.
- **Integration:** Widely included by arch asm/C for ABI-neutral source.
- **Risks/study notes:** Central coupling point; wrong macro here propagates across startup, rtld, setjmp, etc.

### `sources/base-system/glibc/sysdeps/loongarch/thread_pointer.h`
- **Purpose:** Defines `__thread_pointer()` via fixed register `$tp`.
- **Key symbol:** global register variable `__thread_self asm("$tp")`.
- **Integration:** Used by TLS runtime helpers/macros needing fast TP access.
- **Risks/study notes:** Assumes compiler honors fixed-register binding for this target.

### `sources/base-system/glibc/sysdeps/loongarch/tininess.h`
- **Purpose:** Sets IEEE underflow tininess detection mode.
- **Key config:** `TININESS_AFTER_ROUNDING 1`.
- **Integration:** Consumed by soft-fp math paths.
- **Risks/study notes:** Must align with architecture/libm expectations for underflow behavior.

### `sources/base-system/glibc/sysdeps/loongarch/tlsdesc.c`
- **Purpose:** Extends unmap path to release LoongArch TLS descriptor hash tables.
- **Key symbol:** `_dl_unmap(struct link_map *map)` calling `_dl_unmap_segments` then `htab_delete` on `l_mach.tlsdesc_table`.
- **Dependencies:** shared-loader-only tlsdesc table allocation.
- **Risks/study notes:** Memory/resource cleanup correctness; only active in `SHARED`.

### `sources/base-system/glibc/sysdeps/loongarch/tlsdesc.sym`
- **Purpose:** Generates asm constants for TLSdesc dynamic resolver offsets and sizes.
- **Key constants:** `TLSDESC_ARG`, `TLSDESC_GEN_COUNT`, `TLSDESC_MODID`, `TLSDESC_MODOFF`, `DTV_COUNTER`, `SIZE_OF_TCB`, etc.
- **Integration:** Consumed by `dl-tlsdesc-dynamic.h` asm.
- **Risks/study notes:** Offset drift vs C structs breaks resolver fast path.

### `sources/base-system/glibc/sysdeps/loongarch/tst-audit.h`
- **Purpose:** Test macro bindings for LoongArch audit callback names and struct fields.
- **Key mappings:** `pltenter/pltexit`, `La_regs/La_retval`, `int_retval`.
- **Integration:** Lets generic audit tests target this arch naming.
- **Risks/study notes:** Pure mapping layer; depends on ABI struct consistency.

### `sources/base-system/glibc/sysdeps/loongarch/tst-gnu2-tls2.h`
- **Purpose:** LoongArch-specific augmentation for TLSdesc relocation tests focused on register preservation.
- **Key behavior:** Saves/restores GP, FP, FCC, FCSR, LSX, LASX state around TLSdesc calls; validates no corruption; uses `AT_HWCAP` feature gating.
- **Dependencies:** `HAVE_LOONGARCH_VEC_COM`, `LOONGARCH_ABI_GRLEN`, hwcap bits.
- **Risks/study notes:** Test rigor directly reflects fragility of trampoline/TLSdesc asm save-restore paths.

### `sources/base-system/glibc/sysdeps/loongarch/tst-hwcap-tunables.c`
- **Purpose:** Tests `glibc.cpu.hwcaps` tunable effects on IFUNC selection.
- **Key behavior:** Respawns self with tailored `GLIBC_TUNABLES`, inspects `__libc_ifunc_impl_list("memcpy")`, verifies expected implementations enabled/disabled.
- **Dependencies:** `posix_spawn`, auxv `AT_HWCAP`, support test framework.
- **Risks/study notes:** Validates both negative filtering and default fallback (`__memcpy_aligned`) behavior.



