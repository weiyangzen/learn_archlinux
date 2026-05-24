# Research: sources/base-system/glibc/sysdeps/aarch64/tst-sme-za-disable-fail.c

Source group: `group-002621-2169e9337c22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/Implies`
- **Purpose:** Declares AArch64 sysdeps inheritance: 64-bit word size and IEEE754 formats for `long double`/`double`/`float`.
- **Key config:** `wordsize-64`, `ieee754/ldbl-128`, `ieee754/dbl-64`, `ieee754/flt-32`.
- **Integration:** Drives sysdeps selection in glibc build resolution.
- **Risks/notes:** ABI-critical; wrong imply chain would mis-select math/ABI implementations.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/Makefile`
- **Purpose:** AArch64 subdir-specific build wiring for rtld/elf/misc/malloc/support/math/gmon/csu.
- **Key symbols/config:** Enables `long-double-fcts`; adds BTI/GCS/TLSDESC/SME/GCS-tagging routines and many architecture tests (`tst-audit*`, `tst-vpcs`, `tst-sme-*`, `tst-ifunc-*`).
- **Dependencies:** Links generated const headers (`dl-link.sym`, `rtld-global-offsets.sym`, `tlsdesc.sym`), ties tests to helper modules and specific objects (`clone3.o`, `__arm_za_disable.o`).
- **Integration role:** Central manifest connecting architecture sources to generic glibc subdir build system.
- **Risks/notes:** Mis-scoped `ifeq ($(subdir),...)` can silently omit runtime-hardening code or tests.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/Versions`
- **Purpose:** Version script fragment for AArch64-specific symbol versioning.
- **Key symbols:** Places `_mcount` in `GLIBC_2.18`.
- **Integration:** Works with `mcount.c` compatibility logic.
- **Risks/notes:** Symbol version mismatches break backward ABI compatibility.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/__alloc_gcs.c`
- **Purpose:** Allocates and validates Guarded Control Stack (GCS) memory region.
- **Key symbols/config:** `__alloc_gcs`, `map_shadow_stack` syscall wrapper, `GCS_MAX_SIZE`, `GCS_ALTSTACK_RESERVE`, token/cap validation.
- **Dependencies:** `aarch64-gcs.h`, `INLINE_SYSCALL_CALL`, `__munmap`, kernel `map_shadow_stack`.
- **Integration role:** Supplies context-switchable GCS pointer/metadata for features requiring shadow stack semantics.
- **Risks/notes:** Strongly depends on kernel token format assumptions; validation failure returns `NULL`.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/__arm_za_disable.S`
- **Purpose:** Internal routine to save/disable SME ZA state and clear `tpidr2_el0`.
- **Key symbols:** `__libc_arm_za_disable`, SME HWCAP2 bit check, TPIDR2 layout checks, fail-fast via `__libc_fatal`.
- **Dependencies:** `sysdep.h`, `rtld-global-offsets.h`, `_rtld_global_ro`/`_dl_hwcap2`, SME instructions via `.inst`.
- **Integration role:** Called by setjmp/longjmp and SME-sensitive paths to sanitize ZA across control transfers.
- **Risks/notes:** Aborts on unknown TPIDR2 extensions; intentionally strict for correctness/security.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/__longjmp.S`
- **Purpose:** Restores saved execution context for `longjmp` on AArch64.
- **Key symbols:** Restores GPR/FPR sets, optional `PTR_DEMANGLE`, probes, GCS reconciliation using `JB_GCSPR`, branch via `br x30`.
- **Dependencies:** `jmpbuf-offsets.h`, `pointer_guard.h`, `sysdep.h` macros (`CHKFEAT_X16`, GCS ops), optional ZA disable call.
- **Integration role:** Core nonlocal jump implementation with SME/GCS hardening hooks.
- **Risks/notes:** Complex GCS scan/pop logic is correctness-critical; jmpbuf layout coupling is tight.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/__mtag_tag_region.S`
- **Purpose:** Applies MTE tags over aligned memory region without zeroing.
- **Key symbols:** `__libc_mtag_tag_region`, small/medium/long paths, optional `dc gva` ZVA path.
- **Dependencies:** Built only with `USE_MTAG`; requires ARMv8.5-A memtag.
- **Integration role:** Used by malloc debug/tagging paths and libc mtag APIs.
- **Risks/notes:** Assumes 16-byte alignment and size granularity; misuse can cause faults or partial tagging.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/__mtag_tag_zero_region.S`
- **Purpose:** Combined tagging + zeroing variant for MTE-enabled regions.
- **Key symbols:** `__libc_mtag_tag_zero_region`, `stzg/stz2g`, optional `dc gzva`.
- **Dependencies:** `USE_MTAG`, memtag ISA extensions.
- **Integration role:** Optimized building block for allocator initialization under MTE.
- **Risks/notes:** Same alignment/size contract as tag-only function.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/aarch64-gcs.h`
- **Purpose:** GCS declarations and runtime feature detection helper.
- **Key symbols:** `struct gcs_record`, `__alloc_gcs`, `has_gcs()` via `chkfeat`.
- **Dependencies:** Inline asm feature probe (`hint 40`).
- **Integration role:** Shared header for GCS allocation/userspace checks.
- **Risks/notes:** Feature probing is architecture-specific and depends on toolchain/kernel support semantics.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/abort-instr.h`
- **Purpose:** Defines architecture abort instruction macro.
- **Key symbols:** `ABORT_INSTRUCTION` as `brk #1000`.
- **Integration:** Used by generic assert/fatal paths.
- **Risks/notes:** Debug trap behavior relies on platform exception handling.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/bsd-_setjmp.c`
- **Purpose:** Stub note that `_setjmp` lives in `setjmp.S`.
- **Integration:** Avoids duplicate C implementation.
- **Risks/notes:** None beyond discoverability.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/bsd-setjmp.c`
- **Purpose:** Stub note that `setjmp` lives in `setjmp.S`.
- **Integration:** Same as above.
- **Risks/notes:** None.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/configure`
- **Purpose:** Autogenerated configure fragment implementing AArch64 feature probes.
- **Key config outputs:** `SUPPORT_STATIC_PIE`, `default-abi` (`lp64`/`lp64_be`), `have-test-bti`, `have-test-gcs`, optional `HAVE_AARCH64_BE`.
- **Dependencies:** Compiler/linker/readelf checks for `-mbranch-protection=*`, `-z force-bti`, `-z gcs=always`, ELF property notes.
- **Integration role:** Produces build-time config vars consumed by glibc make/config logic.
- **Risks/notes:** Generated file; edits should be in `configure.ac`. Toolchain false-negatives disable tests/hardening paths.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/configure.ac`
- **Purpose:** Source configure logic for AArch64 (pre-autoconf).
- **Key macros:** `LIBC_TRY_CC_AND_TEST_CC_OPTION`, `LIBC_LINKER_FEATURE`, `LIBC_CHECK_ELF_PROPERTY`.
- **Integration:** Canonical maintenance point for BTI/GCS build gating and endianness detection.
- **Risks/notes:** Changes require regenerating `configure`; logic controls security-feature test enablement.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/cpu-features.h`
- **Purpose:** Defines AArch64 CPU feature structure and MIDR parsing helpers.
- **Key symbols:** `struct cpu_features` (`midr_el1`, `zva_size`, `bti`, `mte_state`, `sve`, `mops`), CPU-identification macros.
- **Dependencies:** Consumed by loader CPU init/diagnostics and dispatch logic.
- **Integration role:** Shared schema for runtime arch feature decisions.
- **Risks/notes:** Any field layout change impacts loader ABI-internal data users.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/crti.S`
- **Purpose:** Emits prologues for `.init`/`.fini` sections and defines `_init`/`_fini`.
- **Key symbols:** `call_weak_fn`, PAC prologue (`paciasp`), weak/hidden preinit hook handling.
- **Integration:** Paired with `crtn.S` epilogues; participates in legacy DT_INIT/DT_FINI flow.
- **Risks/notes:** Startup/teardown ABI-sensitive; must match unwind/PAC expectations.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/crtn.S`
- **Purpose:** Emits `.init`/`.fini` epilogues.
- **Key symbols:** `ldp x29,x30`, `autiasp`, `ret`.
- **Integration:** Completes frames opened by `crti.S`.
- **Risks/notes:** PAC unwind mismatch here can break process startup/finalization.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-audit-check.h`
- **Purpose:** Restricts accepted rtld-audit ABI version on AArch64.
- **Key logic:** `_dl_audit_check_version` accepts only `LAV_CURRENT`.
- **Integration:** Prevents unsafe older layout use (`La_aarch64_regs/retval` mismatch).
- **Risks/notes:** Intentional incompatibility with old audit modules to avoid UB.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-bti.c`
- **Purpose:** Loader-side BTI enforcement/protection logic.
- **Key symbols:** `_dl_bti_protect`, `_dl_bti_check`, failure/warning reporters.
- **Dependencies:** `link_map` machine flags, tunable `dl_aarch64_bti`, `mprotect/mmap`.
- **Integration role:** Applies BTI to executable segments and enforces dependency compatibility policy.
- **Risks/notes:** Enforcement can abort load; kernel-mapped binaries tolerate `mprotect` failures.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-diagnostics-cpu.c`
- **Purpose:** Prints AArch64 CPU diagnostics from ld.so.
- **Key outputs:** global feature fields and per-CPU observed/requested IDs, `midr_el1`, `dczid_el0`.
- **Dependencies:** `dl_iterate_cpu`, GLRO feature state, `HWCAP_CPUID`.
- **Integration role:** Debug/introspection path for loader decisions.
- **Risks/notes:** Reads privileged-like registers as allowed in EL0; output depends on kernel exposure.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-dtprocnum.h`
- **Purpose:** Defines number of AArch64 processor-specific dynamic tags.
- **Key symbol:** `DT_THISPROCNUM = DT_AARCH64_NUM`.
- **Integration:** Used in dynamic section parsing bounds.
- **Risks/notes:** Must match ELF constants.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-gcs.c`
- **Purpose:** Loader policy enforcement for Guarded Control Stack compatibility.
- **Key symbols:** `_dl_gcs_check`, policy enum values 0..3, fail/warn helpers, enable/lock failure reporters.
- **Dependencies:** `link_map` `l_mach.gcs`, tunable `dl_aarch64_gcs`, dlopen mode flags.
- **Integration role:** Validates startup/dlopen dependency sets against GCS policy.
- **Risks/notes:** Optional mode can downgrade global GCS state; enforced mode aborts on any unmarked object.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-irel.h`
- **Purpose:** Static IFUNC/IRELATIVE relocation helpers for AArch64.
- **Key symbols:** `elf_ifunc_invoke`, `elf_irela`, `__ifunc_arg_t` size assertions.
- **Dependencies:** `ldsodefs.h`, `sys/ifunc.h`, HWCAP fields in GLRO.
- **Integration role:** Resolves IFUNC in static binaries with extended resolver args.
- **Risks/notes:** Static assertions guard ABI drift; unexpected relocation type is fatal.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-link.sym`
- **Purpose:** Generates constants for audit register/retval struct sizes/offsets.
- **Key symbols:** `DL_SIZEOF_RG/RV`, offsets for x0/v0/sp/lr/vpcs fields.
- **Integration:** Consumed by assembly trampolines/profiling paths.
- **Risks/notes:** Struct layout mismatch would corrupt audit handoff.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-lookupcfg.h`
- **Purpose:** Overrides unmap behavior for AArch64 dynamic loader.
- **Key symbols:** `DL_UNMAP_IS_SPECIAL`, `DL_UNMAP(map) -> _dl_unmap`.
- **Dependencies:** `tlsdesc.c` custom unmap implementation.
- **Integration role:** Ensures TLS descriptor tables are released with segments.
- **Risks/notes:** Missing special unmap would leak per-object descriptor resources.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-machine.h`
- **Purpose:** Core AArch64 dynamic relocation/runtime-setup implementation.
- **Key symbols:** match/load-address helpers, PLT setup, relocation handlers (`elf_machine_rela`, `elf_machine_lazy_rel`), IFUNC invocation, TLS reloc handling.
- **Dependencies:** many headers: TLS descriptors, CPU features init, relocation constants, link_map machine fields.
- **Integration role:** Architecture backbone for ld.so relocation and lazy binding.
- **Risks/notes:** High-risk file; relocation correctness/security (IFUNC, TLSDESC, variant PCS) depends on this logic.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-prop.h`
- **Purpose:** GNU property processing and runtime checks for BTI/GCS.
- **Key symbols:** `_rtld_main_check`, `_dl_open_check`, `_dl_process_gnu_property`.
- **Dependencies:** `dl-bti.c`, `dl-gcs.c`, `link_map` machine flags, property constants.
- **Integration role:** Connects ELF note parsing to loader policy and protection activation.
- **Risks/notes:** Ill-formed property handling stops processing; wrong parsing weakens hardening.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-start.S`
- **Purpose:** AArch64 ld.so entry sequence, including optional GCS enable/lock via `prctl`.
- **Key symbols:** `_start`, `_dl_start_user`, failure branches to `_dl_gcs_enable_failed/_lock_failed`.
- **Dependencies:** `rtld-global-offsets` for tunable offset, syscall numbers, `_dl_init`, `_dl_fini`.
- **Integration role:** Bootstraps dynamic loader then transfers control to program entry.
- **Risks/notes:** Early-start code is extremely sensitive; wrong GCS policy handling can prevent process startup.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-tlsdesc.S`
- **Purpose:** AArch64 assembly handlers for TLS descriptor calls (`return`, `undefweak`, `dynamic`).
- **Key symbols:** `_dl_tlsdesc_return`, `_dl_tlsdesc_undefweak`, `_dl_tlsdesc_dynamic`.
- **Dependencies:** `tlsdesc.sym` offsets, `__tls_get_addr`, PAC/CFI handling, heavy register save/restore.
- **Integration role:** Fast/slow-path runtime TLS resolution at call site.
- **Risks/notes:** Register preservation and frame correctness are critical for ABI and auditing/unwinding.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-tlsdesc.h`
- **Purpose:** Data structures/prototypes for TLSDESC machinery.
- **Key symbols:** `struct tlsdesc`, `tls_index`, `struct tlsdesc_dynamic_arg`.
- **Integration:** Shared by C and assembly TLSDESC code.
- **Risks/notes:** Layout is ABI-contract for runtime descriptor calls.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-trampoline.S`
- **Purpose:** PLT resolver/profiler trampolines (`_dl_runtime_resolve`, `_dl_runtime_profile`).
- **Key behavior:** Saves caller state, computes relocation index, calls `_dl_fixup`/`_dl_profile_fixup`, supports audit enter/exit ABI.
- **Dependencies:** `dl-link.h` generated offsets, audit structs, memcpy, PAC/CFI.
- **Integration role:** Dynamic lazy-binding hot path.
- **Risks/notes:** Any clobber/save mismatch causes hard-to-debug ABI breakage; performance-sensitive and security-sensitive.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/dl-tunables.list`
- **Purpose:** Defines AArch64 tunables.
- **Key tunables:** `glibc.cpu.name` (STRING), `glibc.cpu.aarch64_bti` (0..1), `glibc.cpu.aarch64_gcs` (0..3).
- **Integration:** Feeds loader policy decisions in BTI/GCS checks.
- **Risks/notes:** Incorrect bounds/defaults alter hardening behavior globally.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/e_sqrtl.c`
- **Purpose:** Software `long double` sqrt (`__ieee754_sqrtl`) using soft-fp quad ops.
- **Dependencies:** `soft-fp.h`, `quad.h`, rounding/exception macros, aliasing to `__sqrtl`.
- **Integration:** Supplies ldbl-128 math when hardware path not used.
- **Risks/notes:** Exception handling semantics rely on soft-fp machine glue (`sfp-machine.h`).

## FILE: `sources/base-system/glibc/sysdeps/aarch64/elf-initfini.h`
- **Purpose:** Enables DT_INIT/DT_FINI support.
- **Key symbol:** `#define ELF_INITFINI 1`.
- **Integration:** Loader/startup init-fini orchestration.
- **Risks/notes:** Minimal but ABI/startup relevant.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/hp-timing.h`
- **Purpose:** High-precision timing macros using virtual counter registers.
- **Key symbols:** `HP_TIMING_NOW` (`cntvct_el0`), `HP_TIMING_DIFF` using `cntfrq_el0`.
- **Dependencies:** disabled inline in rtld, common timing framework.
- **Integration:** Profiling/benchmark internals.
- **Risks/notes:** Assumes counter access and stable frequency; arithmetic scales by shifting to avoid overflow.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/jmpbuf-offsets.h`
- **Purpose:** Defines AArch64 `jmp_buf` slot indices and helper for SP extraction.
- **Key symbols:** `JB_*` indices, `JB_GCSPR` reuse slot, `_jmpbuf_sp`, `JB_FRAME_ADDRESS`.
- **Integration:** Used by setjmp/longjmp, unwind checks, pointer mangling support.
- **Risks/notes:** Tight coupling to public/internal jmpbuf composite layouts; documented reuse is fragile by design.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/jmpbuf-unwind.h`
- **Purpose:** Macros to decide whether `longjmp` unwinds past a frame.
- **Key symbols:** `_JMPBUF_UNWINDS*`, `__libc_unwind_longjmp`.
- **Dependencies:** `jmpbuf-offsets.h`, `_Unwind_GetCFA`.
- **Integration:** Cancellation/unwind logic.
- **Risks/notes:** SP-based comparisons must stay consistent with stack growth and mangling.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/ldsodefs.h`
- **Purpose:** Adds AArch64 audit callback members to rtld structures.
- **Key symbols:** `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS`.
- **Dependencies:** `La_aarch64_regs/retval` types.
- **Integration:** Enables architecture-specific audit hook dispatch.
- **Risks/notes:** Prototype drift breaks audit modules and trampoline calls.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/libc-mtag.h`
- **Purpose:** AArch64 libc-internal API for memory tagging operations.
- **Key symbols:** granule size, mmap flags (`PROT_MTE`), tag helpers (`__libc_mtag_address_get_tag`, `__libc_mtag_new_tag`), region functions.
- **Dependencies:** `USE_MTAG` gating and assembly instructions `ldg/gmi/irg`.
- **Integration role:** Core interface used by allocator/tagging subsystems.
- **Risks/notes:** Direct instruction usage requires correct CPU/toolchain support; fallback includes generic header.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/libc-start.c`
- **Purpose:** AArch64 override of generic `libc-start.c` for static startup CPU feature init.
- **Key symbols:** `ARCH_INIT_CPU_FEATURES()`.
- **Dependencies:** `cpu-features.c`, `ldsodefs.h`, static PIE visibility handling.
- **Integration:** Ensures CPU feature state initialized early in static executables.
- **Risks/notes:** Startup ordering-sensitive.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/libc-tls.c`
- **Purpose:** AArch64 override permitting direct `__tls_get_addr` in static binaries.
- **Key behavior:** Returns `dtv[1].pointer.val + ti_offset`.
- **Dependencies:** `THREAD_DTV`, `tls_index`.
- **Integration:** Simplifies static TLS access model for AArch64.
- **Risks/notes:** Assumes module 1 PT_TLS invariants for static link case.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/linkmap.h`
- **Purpose:** Defines `link_map_machine` extensions for AArch64 loader state.
- **Key fields:** `.plt`, `.tlsdesc_table`, `.bti_fail`, `.gcs`, `.bti`.
- **Integration:** Consumed by loader BTI/GCS/TLSDESC logic.
- **Risks/notes:** Field semantics are relied upon across multiple rtld components.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/machine-gmon.h`
- **Purpose:** AArch64 profiling glue for `mcount` internals.
- **Key symbols:** `_MCOUNT_DECL`, `MCOUNT` macro using caller address and return address.
- **Integration:** Works with `gmon/mcount.c` and symbol versioning.
- **Risks/notes:** Profiling ABI path must preserve calling convention expectations.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/math-tests-trap.h`
- **Purpose:** Declares trapping FP exception enablement support for tests.
- **Key config:** `EXCEPTION_ENABLE_SUPPORTED(EXCEPT) ((EXCEPT)==0)`.
- **Integration:** Math test harness behavior on AArch64.
- **Risks/notes:** Indicates traps generally unsupported; avoids false test expectations.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/math-use-builtins-ffs.h`
- **Purpose:** Selects builtin implementations for `ffs`/`ffsll`.
- **Key config:** `USE_FFS_BUILTIN`, `USE_FFSLL_BUILTIN`.
- **Integration:** Generic math/string bit utilities dispatch.
- **Risks/notes:** Minimal.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/mcount.c`
- **Purpose:** Wraps generic gmon `mcount` and handles `_mcount` symbol/version quirks.
- **Key symbols:** `versioned_symbol` for GLIBC_2.18 compatibility path.
- **Integration:** Aligns with `Versions` file.
- **Risks/notes:** Symbol version mistakes can break profiling linkage on older binaries.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/memchr.S`
- **Purpose:** SIMD-optimized `memchr`.
- **Key algorithm:** 16-byte chunk compare + nibble mask syndrome, `rbit/clz` to locate first hit.
- **Dependencies:** AArch64 SIMD, endian-specific handling.
- **Integration:** libc fast-path memory primitive.
- **Risks/notes:** Over-read avoidance logic (`cntrem` checks) is correctness-critical.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/memcmp.S`
- **Purpose:** Optimized `memcmp`/`bcmp`/`__memcmpeq`.
- **Key behavior:** Small/medium/large loops, SIMD-eor accumulation for large aligned path.
- **Dependencies:** unaligned access support, endian fixups.
- **Integration:** foundational compare primitive with aliases.
- **Risks/notes:** Return value sign correctness depends on byte-order fixups in final compare.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/memcpy.S`
- **Purpose:** Joint optimized implementation of `memcpy` and `memmove`.
- **Key behavior:** size-tiered copy; long-copy pipelined 64-byte loops; backward path for overlapping `memmove`.
- **Dependencies:** SIMD loads/stores, unaligned access assumptions.
- **Integration:** primary memory move primitive for libc.
- **Risks/notes:** Overlap detection and tail copy logic are high-risk for corruption if altered.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/memmove.c`
- **Purpose:** Marker noting `memmove` implemented in `memcpy.S`.
- **Integration:** source mapping/documentation only.
- **Risks/notes:** None.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/memrchr.S`
- **Purpose:** SIMD-optimized reverse character search.
- **Key algorithm:** similar nibble syndrome technique scanning backward.
- **Dependencies:** SIMD + endian conditionals.
- **Integration:** libc reverse scan primitive.
- **Risks/notes:** Boundary math around start pointer is subtle.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/memset.S`
- **Purpose:** SIMD-optimized `memset`.
- **Key behavior:** small/medium/large paths; optional `dc zva` zeroing acceleration when value is zero and ZVA is 64B.
- **Dependencies:** dczid-based runtime check unless `ZVA64_ONLY`.
- **Integration:** core fill primitive.
- **Risks/notes:** ZVA path correctness depends on alignment/count bias calculations.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/preconfigure`
- **Purpose:** Preconfigure machine normalization and TLS model selection.
- **Key config:** sets `base_machine/machine=aarch64`, `mtls_descriptor=desc`, `mtls_traditional=trad`.
- **Integration:** early sysdeps selection.
- **Risks/notes:** Wrong mapping can select incorrect TLS ABI paths.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/rawmemchr.S`
- **Purpose:** Implements `rawmemchr`; fast-special-cases `ch==0` by tailcalling `strlen`.
- **Dependencies:** `__memchr`, `__strlen`, preserved register assumptions.
- **Integration:** libc extension primitive.
- **Risks/notes:** Uses frame-light calling trick; relies on callee register preservation contract.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/rtld-global-offsets.sym`
- **Purpose:** Generates offset constants into rtld global structs for asm use.
- **Key symbols:** `GLRO_DL_HWCAP_OFFSET`, `GLRO_DL_HWCAP2_OFFSET`, `GL_DL_AARCH64_GCS_OFFSET`.
- **Integration:** consumed by startup/SME/GCS assembly code.
- **Risks/notes:** Struct layout drift without regen breaks runtime assembly reads.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/setjmp.S`
- **Purpose:** Implements `setjmp/_setjmp/__sigsetjmp`.
- **Key behavior:** saves callee regs/FPRs/SP/LR, pointer mangle, probes, ZA disable, GCS pointer capture into `JB_GCSPR`, signal-mask handoff.
- **Dependencies:** `jmpbuf-offsets.h`, `pointer_guard.h`, SME/GCS macros.
- **Integration role:** paired with `__longjmp.S`; central nonlocal-jump entrypoint.
- **Risks/notes:** jmpbuf ABI/layout coupling and security transforms (mangle/demangle) are critical.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/sfp-machine.h`
- **Purpose:** AArch64 soft-fp machine definition and exception mapping.
- **Key symbols:** word types, mul/div meat macros, NaN rules, rounding/exceptions, `FP_HANDLE_EXCEPTIONS` via hardware FP ops.
- **Dependencies:** `fenv.h`, `fpu_control.h`, soft-fp framework.
- **Integration:** used by software long-double math (e.g., `e_sqrtl.c`).
- **Risks/notes:** Exception synthesis via FP instructions is subtle and architecture-specific.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/sotruss-lib.c`
- **Purpose:** AArch64 implementations for sotruss PLT audit callbacks.
- **Key symbols:** `la_aarch64_gnu_pltenter`, `la_aarch64_gnu_pltexit`.
- **Dependencies:** generic `elf/sotruss-lib.c`, AArch64 audit structs.
- **Integration:** runtime tracing tool support.
- **Risks/notes:** Assumes no parameter rewrite needed (`framesizep=0`).

## FILE: `sources/base-system/glibc/sysdeps/aarch64/start.S`
- **Purpose:** Program entry `_start` for user binaries.
- **Key behavior:** sets initial frame, marshals args to `__libc_start_main`, handles PIC/static-pie `main` resolution.
- **Dependencies:** startup ABI conventions and `__libc_start_main`.
- **Integration role:** canonical process entry before C runtime.
- **Risks/notes:** Any calling-convention mismatch here is catastrophic at startup.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/stpcpy.S`
- **Purpose:** Builds `stpcpy` by reusing `strcpy.S` with `BUILD_STPCPY`.
- **Integration:** code-sharing wrapper.
- **Risks/notes:** Behavior parity depends on shared implementation correctness.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strchr.S`
- **Purpose:** SIMD-optimized `strchr`.
- **Key algorithm:** combined NUL/match syndrome mask to find earliest terminator-or-hit.
- **Dependencies:** SIMD, endian fixups.
- **Integration:** string search primitive.
- **Risks/notes:** Distinguishing match-before-NUL via syndrome bits is subtle.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strchrnul.S`
- **Purpose:** SIMD-optimized `strchrnul`.
- **Key behavior:** finds first target char or `'\0'`.
- **Dependencies:** SIMD scan loops.
- **Integration:** used by other string code and fallbacks.
- **Risks/notes:** Pointer masking for unaligned start must remain correct.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strcmp.S`
- **Purpose:** Optimized `strcmp` for aligned/misaligned strings.
- **Key techniques:** NUL detection trick with `x-1 & ~x & 0x80`, endian-aware shifts/reversals.
- **Dependencies:** scalar integer ops only, MTE-compatible access assumptions.
- **Integration:** core string compare primitive.
- **Risks/notes:** Misaligned path and syndrome-based first-difference detection are complex.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strcpy.S`
- **Purpose:** Shared high-performance implementation for `strcpy`/`stpcpy`.
- **Key behavior:** SIMD NUL detection and chunked copy; short-copy tails; optional test macro for page-cross path.
- **Dependencies:** SIMD, compile-time `BUILD_STPCPY`.
- **Integration:** key string copy primitive.
- **Risks/notes:** Tail handling writes full chunk then returns pointer; correctness depends on precise NUL location math.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strcspn.S`
- **Purpose:** Builds `strcspn` by compiling `strspn.S` with `USE_AS_STRCSPN`.
- **Integration:** code-sharing strategy.
- **Risks/notes:** Shared-table logic must correctly invert accept/reject semantics.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strlen.S`
- **Purpose:** SIMD-optimized `strlen`.
- **Key algorithm:** 16-byte scans with nibble mask and `rbit/clz`.
- **Dependencies:** SIMD, endian adjustments.
- **Integration:** foundational string length primitive.
- **Risks/notes:** Loop uses mixed `shrn/addhn` forms; maintain carefully for correctness/perf.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strncmp.S`
- **Purpose:** Optimized `strncmp` with limit-aware aligned/misaligned paths.
- **Key behavior:** hybrid byte and 8-byte comparison; complex syndrome/mask logic respecting `limit`.
- **Dependencies:** endian-specific macros and bit tricks.
- **Integration:** bounded string compare primitive.
- **Risks/notes:** Limit handling around partial words is error-prone; high regression risk.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strnlen.S`
- **Purpose:** SIMD-optimized bounded `strlen`.
- **Key behavior:** like `strlen` but clamps to `cntin`.
- **Dependencies:** SIMD and boundary-safe chunk progression.
- **Integration:** bounded string length primitive.
- **Risks/notes:** Must avoid over-read beyond permitted bound; careful `cntrem` gating included.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strrchr.S`
- **Purpose:** SIMD-optimized reverse search in C string.
- **Key behavior:** tracks latest char match while scanning forward until NUL.
- **Dependencies:** SIMD, dual masks for char/NUL.
- **Integration:** reverse char lookup primitive.
- **Risks/notes:** Two-phase loop state (`src_match/chr_match`) is subtle.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/strspn.S`
- **Purpose:** New (2025+) table-based `strspn`/`strcspn` implementation.
- **Key behavior:** Builds 256-bit membership table on stack, SIMD byte-classification loop.
- **Dependencies:** shared mode switch via `USE_AS_STRCSPN`; fallback early path for short reject set.
- **Integration:** replaces older string span logic with SIMD set-membership acceleration.
- **Risks/notes:** Stack table initialization and endian shifts are critical; early-path behavior differs between strspn/strcspn by design.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/support-address-diff.c`
- **Purpose:** Test-support IFUNC for pointer-difference semantics under MTE.
- **Key symbols:** `support_address_diff` resolver chooses `subp`-based impl when `HWCAP2_MTE`.
- **Dependencies:** `sys/ifunc.h`, auxv/hwcap helpers, `libc-pointer-arith.h`.
- **Integration:** support library utilities for tests.
- **Risks/notes:** Correctness tied to preserving top-byte tag semantics in comparisons.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/support-use-after-free.c`
- **Purpose:** Test-support helper normalizing freed pointers under MTE.
- **Key behavior:** IFUNC strips top-byte tag bits 59:56 when MTE available.
- **Dependencies:** HWCAP2 detection and IFUNC.
- **Integration:** malloc/use-after-free tests.
- **Risks/notes:** Only for test support; not a general allocator API.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/sysdep.h`
- **Purpose:** Central AArch64 sysdep macro header for asm and C glue.
- **Key symbols:** ENTRY/END macros with `bti c`, GCS instruction macros, automatic GNU property emission (BTI|PAC|GCS), profiling `CALL_MCOUNT`.
- **Dependencies:** generic sysdep, assembler environment.
- **Integration role:** Included by most AArch64 asm sources; enforces consistent ABI/security annotations.
- **Risks/notes:** Global impact file; macro changes affect nearly every assembly function.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tlsdesc.c`
- **Purpose:** Custom `_dl_unmap` to free TLS descriptor hash tables when unloading objects.
- **Dependencies:** `_dl_unmap_segments`, `htab_delete`.
- **Integration:** Activated via `dl-lookupcfg.h` special unmap hook.
- **Risks/notes:** Missing cleanup would leak; over-cleanup risks UAF if lifecycle wrong.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tlsdesc.sym`
- **Purpose:** Generates constants used by `dl-tlsdesc.S`.
- **Key symbols:** offsets for `tlsdesc` fields, DTV counter, `TLS_DTV_UNALLOCATED`, `TCBHEAD_DTV`.
- **Integration:** keeps C/asm structures synchronized.
- **Risks/notes:** Must be regenerated when structure layouts change.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-audit.h`
- **Purpose:** Maps generic audit test macros to AArch64 symbol/type names.
- **Key symbols:** `pltenter/pltexit` aliases, register/retval type aliases.
- **Integration:** shared audit test framework adaptation.
- **Risks/notes:** Minimal, but wrong mapping invalidates tests.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-audit26.c`
- **Purpose:** Validates LD_AUDIT correctness for large-struct return ABI path.
- **Key behavior:** Calls audited function, compares full struct payload.
- **Dependencies:** `tst-audit26mod.h`, support test driver.
- **Integration:** regression test for audit register save/restore ABI.
- **Risks/notes:** Specifically targets indirect-result (`x8`) sensitivity.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-audit26mod.c`
- **Purpose:** Test module implementation returning/checking large struct args.
- **Dependencies:** `abort`, shared header constants.
- **Integration:** callee side for `tst-audit26`.
- **Risks/notes:** Strict argument checks ensure audit path does not corrupt GPR args.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-audit26mod.h`
- **Purpose:** Shared types/constants for audit26 tests.
- **Key symbols:** `struct large_struct`, `set_large_struct`, `ARG1..ARG3`.
- **Integration:** used by test binary, module, and audit module.
- **Risks/notes:** Include guard name typo (`_TST_AUDIT27MOD_H`) appears cosmetic but unusual.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-audit27.c`
- **Purpose:** Validates audited floating-point argument/return ABI (`float/double/long double`).
- **Dependencies:** `tst-audit27mod.h`, support checks.
- **Integration:** regression for vector/FP register preservation in auditing path.
- **Risks/notes:** High-sensitivity to exact FP value transport.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-audit27mod.c`
- **Purpose:** Implements FP test functions that assert exact received args and return known values.
- **Integration:** callee for audit27 test.
- **Risks/notes:** Uses strict equality including long double constants; catches subtle ABI corruption.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-audit27mod.h`
- **Purpose:** Defines FP argument/return constants and prototypes for audit27.
- **Key config:** carefully chosen boundary constants (`FLT_MIN/MAX`, `DBL_TRUE_MIN`, large `long double` values).
- **Integration:** shared across test and modules.
- **Risks/notes:** Constants intentionally stress register lanes and precision handling.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-auditmod26.c`
- **Purpose:** LD_AUDIT module asserting GPR argument integrity and x8 resilience for large-struct return.
- **Key behavior:** checks `La_aarch64_regs`, clobbers `x8`, sets `framesizep=1024`.
- **Dependencies:** audit API (`la_version`, `la_objopen`, `la_aarch64_gnu_*`), test constants.
- **Integration:** active auditor for `tst-audit26`.
- **Risks/notes:** Designed to catch historical audit ABI bug around unsaved x8/indirect result.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-auditmod27.c`
- **Purpose:** LD_AUDIT module validating FP register save/restore on PLT enter/exit.
- **Key behavior:** asserts `v0..v7` inputs/returns for float/double/ldouble, deliberately clobbers vector regs.
- **Dependencies:** audit callbacks and test constants.
- **Integration:** active auditor for `tst-audit27`.
- **Risks/notes:** Strong regression detector for vector register corruption in trampoline/audit paths.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-ifunc-arg-1.c`
- **Purpose:** Tests external IFUNC resolver receives extended second argument (`__ifunc_arg_t`).
- **Key checks:** `_IFUNC_ARG_HWCAP` bit, hwcap fields 1..4, `__ifunc_hwcap` helper results.
- **Integration:** validates ABI for STT_GNU_IFUNC resolver signature.
- **Risks/notes:** Ensures backward-compatible handling when extended args exist.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-ifunc-arg-2.c`
- **Purpose:** Same as arg-1 but for hidden/local IFUNC path (IRELATIVE-like usage).
- **Integration:** checks consistency across symbol visibility cases.
- **Risks/notes:** Catches relocation-path-specific resolver argument regressions.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-ifunc-arg-3.c`
- **Purpose:** Unit tests for `__ifunc_hwcap` helper across varying `_size` payloads.
- **Key behavior:** verifies graceful fallback when fields absent.
- **Integration:** protects compatibility logic for evolving `__ifunc_arg_t`.
- **Risks/notes:** Important for forward/backward ABI robustness.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-ifunc-arg-4.c`
- **Purpose:** End-to-end IFUNC resolver using `__ifunc_hwcap` to choose implementation by `HWCAP2_POE`.
- **Integration:** functional smoke test for helper in real resolver.
- **Risks/notes:** Behavior depends on runtime hardware capability.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-clone.c`
- **Purpose:** Verifies ZA state is cleared in parent+child across `clone()`.
- **Dependencies:** SME skeleton helpers, `xclone/xwaitpid`.
- **Integration:** regression test for `__arm_za_disable` in clone path.
- **Risks/notes:** Requires SME-capable hardware/kernel.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-clone3.c`
- **Purpose:** Same ZA-clearance test for `clone3()`.
- **Key details:** links `clone3.o`, provides `_dl_hwcap2` and `__syscall_error` workaround.
- **Integration:** exercises non-public clone3 path.
- **Risks/notes:** More brittle due to custom linkage/runtime stubs.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-fork.c`
- **Purpose:** Tests ZA clear in parent and child after `fork()`.
- **Integration:** SME hygiene regression coverage for fork wrappers.
- **Risks/notes:** SME-only; unsupported otherwise.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-helper.h`
- **Purpose:** Low-level SME helper routines/macros for tests.
- **Key symbols:** `struct blk` (TPIDR2 layout), getters for `svcr/tpidr2/svl`, `start_za`, `load_za`, `set_tpidr2`.
- **Integration:** shared by all SME tests.
- **Risks/notes:** Encodes ABI layout assumptions for TPIDR2 block.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-jmp.c`
- **Purpose:** Deep test for SME state save/clear behavior with `setjmp/longjmp` and `getcontext/setcontext`.
- **Key behavior:** fills ZA matrix, verifies saved data and register state transitions.
- **Integration:** validates interaction of context APIs with `__libc_arm_za_disable`.
- **Risks/notes:** Heavy diagnostic test; timing/state-sensitive and SME-dependent.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-signal.c`
- **Purpose:** Verifies SME state handling through signal delivery context.
- **Key checks:** ZA clear in handler, presence of TPIDR2/ZA/ZT context records, restore behavior after handler.
- **Integration:** signal ABI/regstate coverage.
- **Risks/notes:** Relies on kernel signal frame extensions and magic constants.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-skeleton.c`
- **Purpose:** Common SME test scaffold.
- **Key behavior:** detects SME support, computes `svl`, allocates ZA buffer, exposes helpers `enable_sme_za_state` and `check_sme_za_state`.
- **Integration:** included by multiple SME tests via `run()` override pattern.
- **Risks/notes:** Any helper bug propagates across entire SME test suite.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-vfork.c`
- **Purpose:** Verifies ZA clear in parent+child across `vfork()`.
- **Integration:** complements fork/clone coverage.
- **Risks/notes:** Uses `_exit` in child as required for vfork safety.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-za-disable-fail.c`
- **Purpose:** Negative test ensuring `__libc_arm_za_disable` aborts on unknown TPIDR2 extensions.
- **Key behavior:** subprocess capture, expects `SIGABRT` and exact fatal message.
- **Integration:** validates fail-fast contract in SME disable routine.
- **Risks/notes:** Strict message matching may need updates if fatal text changes.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-sme-za-state.c`
- **Purpose:** Confirms ZA is cleared around `setjmp` and `longjmp`.
- **Integration:** focused functional test, simpler than `tst-sme-jmp`.
- **Risks/notes:** Relies on SME availability and deterministic state checks.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-vpcs-mod.S`
- **Purpose:** Variant PCS test module recording/restoring broad register state around variant call.
- **Key symbols:** `vpcs_call` (`.variant_pcs`), `vpcs_call_regs`.
- **Dependencies:** `tst-asm-helper.h`.
- **Integration:** support module for lazy-binding variant PCS register-clobber tests.
- **Risks/notes:** Manual save/restore sequences are extensive and easy to break.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/tst-vpcs.c`
- **Purpose:** Verifies lazy-binding variant PCS call does not clobber registers (except x16/x17 allowed).
- **Integration:** regression for `dl-machine` lazy relocation special-casing of variant PCS symbols.
- **Risks/notes:** Detects broad register ABI corruption in resolver path.

## FILE: `sources/base-system/glibc/sysdeps/aarch64/wordcopy.c`
- **Purpose:** Empty placeholder file.
- **Integration:** likely keeps sysdeps override slot available without extra implementation.
- **Risks/notes:** No functional content; worth checking if intentionally empty in upstream revisions.

