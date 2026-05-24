# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/tst-setjmp-bug21895-static.c

Source group: `group-002897-3e2519b7fb56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/Implies`
- Purpose: Declares this sysdeps layer implies 64-bit wordsize.
- Important symbols/config: `wordsize-64`.
- Dependencies/integration: Drives glibc sysdeps resolution so PPC64 picks 64-bit generic code paths.
- Risks/study notes: Very low risk; verify no conflicting `Implies` in neighboring sysdeps directories.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/Makefile`
- Purpose: PPC64-specific build flags, rtld safety flags, and subdir-specific tests/routines.
- Important symbols/config: `pic-ccflag=-fpic` for shared; `no-special-regs` (`-ffixed-*`, `-mno-altivec`, `-mno-vsx`, optional `-mabi=ibmlongdouble`); per-object `CFLAGS-*`; test entries for setjmp/ucontext.
- Dependencies/integration: Affects dynamic linker objects, `gmon` profiling object (`ppc-mcount`), `setjmp` and `stdlib` test suites.
- Risks/study notes: Misconfigured register restrictions can corrupt loader state; check that objects used in rtld never allocate FP/VMX regs.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/__longjmp-common.S`
- Purpose: Core PPC64 `__longjmp` implementation restoring full execution context.
- Important symbols/config: `PTR_DEMANGLE*`, `CHECK_SP`, `LIBC_PROBE(longjmp/longjmp_target)`, VMX save-area restoration (`JB_VRS`, `VRSAVE`), TOC restore via `FRAME_TOC_SAVE`.
- Dependencies/integration: Uses `jmpbuf-offsets.h` or `novmxsetjmp.h`, `pointer_guard.h`, runtime hwcap (`_dl_hwcap` or rtld ro globals), and ABI frame macros from `sysdep.h`.
- Risks/study notes: High complexity around VMX misalignment path and TOC/SP restoration; cross-check with `setjmp-common.S` field layout and compat variants.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/__longjmp.S`
- Purpose: Wrapper/dispatcher building libc and rtld variants of longjmp code.
- Important symbols/config: `strong_alias(__vmx__longjmp,__longjmp)`, optional `__NO_VMX__` compat build (`GLIBC_2_3` to `GLIBC_2_3_4`).
- Dependencies/integration: Includes `__longjmp-common.S` once or twice depending on build mode and symbol compatibility.
- Risks/study notes: ABI/versioned symbol correctness is critical; mismatched symbol mapping can break old binaries.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/addmul_1.S`
- Purpose: Multi-precision primitive `__mpn_addmul_1` (and template for submul).
- Important symbols/config: `USE_AS_SUBMUL` toggles `FUNC`, `ADDSUB`, `ADDSUBC`; unrolled limb loops with carry propagation.
- Dependencies/integration: Used by glibc’s bundled GMP-style long arithmetic helpers.
- Risks/study notes: Carry/borrow edge cases and loop partition branches (`b00/b01/b10/b11`) are audit points for correctness.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/bsd-_setjmp.S`
- Purpose: Placeholder noting implementation moved.
- Important symbols/config: Comment-only redirect to `setjmp-common.S`.
- Dependencies/integration: Historical filename retained for source layout compatibility.
- Risks/study notes: No code risk; confirm build system no longer expects function body here.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/bsd-setjmp.S`
- Purpose: Placeholder noting implementation moved.
- Important symbols/config: Comment-only redirect to `setjmp-common.S`.
- Dependencies/integration: Keeps legacy file presence.
- Risks/study notes: No runtime behavior.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/configure`
- Purpose: Generated configure fragment for PPC64 feature probes.
- Important symbols/config: Defines `HIDDEN_VAR_NEEDS_DYNAMIC_RELOC`; probes and conditionally defines `USE_PPC64_OVERLAPPING_OPD` and `USE_PPC64_NOTOC`.
- Dependencies/integration: Outputs `confdefs.h` macros that influence `sysdep.h` behavior (`OPD_ENT`, `NOTOC`).
- Risks/study notes: Toolchain-sensitive greps on assembler output; regressions likely when compiler syntax changes.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/configure.ac`
- Purpose: Autoconf source for PPC64 configure checks.
- Important symbols/config: Same checks as generated `configure` for overlapping `.opd` and `@notoc`.
- Dependencies/integration: Canonical edit point; regenerates `configure`.
- Risks/study notes: Keep `configure` and `configure.ac` semantically aligned; stale generated file can hide intended changes.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/crti.S`
- Purpose: Emits `.init`/`.fini` prologues and `_init`/`_fini` symbols.
- Important symbols/config: `PREINIT_FUNCTION` (default `__gmon_start__`), weak/hidden handling, optional `__ROP_PROTECT__` hash save.
- Dependencies/integration: Paired with `crtn.S`; linker uses `_init/_fini` for `DT_INIT/DT_FINI`.
- Risks/study notes: Prologue/epilogue frame consistency with `crtn.S` is critical.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/crtn.S`
- Purpose: Emits matching `.init`/`.fini` epilogues.
- Important symbols/config: Restores LR/stack, optional `hashchk` for ROP protection.
- Dependencies/integration: Must exactly match stack protocol set by `crti.S`.
- Risks/study notes: Any frame-size mismatch can corrupt init/fini call chain.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/dl-dtprocnum.h`
- Purpose: Declares count of PPC64 processor-specific dynamic tags.
- Important symbols/config: `DT_THISPROCNUM DT_PPC64_NUM`.
- Dependencies/integration: Loader dynamic tag parsing bounds.
- Risks/study notes: Low complexity, but wrong value breaks proc-specific tag indexing.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/dl-funcdesc.h`
- Purpose: Defines ELFv1 function descriptor shape.
- Important symbols/config: `Elf64_FuncDesc {fd_func, fd_toc, fd_aux}` under `_CALL_ELF != 2`.
- Dependencies/integration: Used by PLT/opd handling and irel relocation paths.
- Risks/study notes: Must match ABI exactly; wrong layout is catastrophic.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/dl-irel.h`
- Purpose: Static inline IFUNC relocation handlers for static binaries.
- Important symbols/config: `ELF_MACHINE_IRELA`, `elf_ifunc_invoke(GLRO(dl_hwcap))`, handlers for `R_PPC64_IRELATIVE` and `R_PPC64_JMP_IREL`.
- Dependencies/integration: Uses `dl-funcdesc.h` for ELFv1 JMP_IREL copy semantics.
- Risks/study notes: Unexpected reloc types abort via `__libc_fatal`; ensure relocation stream filtering is correct.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/dl-machine.c`
- Purpose: Out-of-line error/report helpers for relocation logic.
- Important symbols/config: `_dl_reloc_overflow`, `_dl_error_localentry` (ELFv2 only).
- Dependencies/integration: Called from `dl-machine.h` relocation/fixup paths.
- Risks/study notes: Diagnostic string building assumes buffer sufficiency; currently fixed-size with bounded additions.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/dl-machine.h`
- Purpose: Core PPC64 dynamic loader machine logic (startup, relocations, PLT, TLS, IFUNC, ABI handling).
- Important symbols/config: `elf_machine_matches_host`, `RTLD_START`, `elf_machine_runtime_setup`, `elf_machine_fixup_plt`, many `R_PPC64_*` relocation cases, ELFv1/ELFv2 split behavior, static PIE `ppc_init_fake_thread_pointer`.
- Dependencies/integration: Central integration point with rtld internals (`link_map`, `RESOLVE_MAP`, TLS macros, audit, profile, trampolines).
- Risks/study notes: Highest-risk file; relocation overflow checks, localentry optimization correctness, and cache-sync macros after code patching are key review zones.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/dl-trampoline.S`
- Purpose: PLT resolver trampolines for lazy binding and audit profiling.
- Important symbols/config: `_dl_runtime_resolve`, `_dl_profile_resolve`, large frame layouts, FP/VMX save-restore, `PPC64_LOAD_FUNCPTR`, optional `__ROP_PROTECT__`.
- Dependencies/integration: Works with `dl-machine.h` runtime setup and `_dl_fixup` / `_dl_profile_fixup` / `_dl_audit_pltexit`.
- Risks/study notes: ABI-preservation bugs are subtle; verify register save map against comments and ELFv1/v2 frame differences.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/hp-timing.h`
- Purpose: High-precision timestamp macro layer for PPC64.
- Important symbols/config: `hp_timing_t` (64-bit), `HP_TIMING_NOW` via `mfspr 268` on `_ARCH_PWR4` else `mftb`.
- Dependencies/integration: Included by generic timing helpers (`hp-timing-common.h`).
- Risks/study notes: Non-serialized read trades precision for speed; acceptable by design.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/lshift.S`
- Purpose: Multi-precision left-shift primitive `__mpn_lshift`.
- Important symbols/config: Returns carry-out in `r3` (`RETVAL`), heavy unrolling/branch partition by limb count mod 4.
- Dependencies/integration: Used by bignum arithmetic internals.
- Risks/study notes: Edge handling for small `N` and shift counts is branch-dense; unit tests should emphasize boundary sizes.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/memcpy.S`
- Purpose: Optimized PPC64 `memcpy` with short-copy and aligned/unaligned long-copy strategies.
- Important symbols/config: Multiple paths (`.L2`, `.L6`, aligned DW loops), endian-dependent shift/merge, `ENTRY_TOCLESS`, hidden builtin def.
- Dependencies/integration: libc hot path; built for general and possibly internal aliases via `MEMCPY` macro.
- Risks/study notes: Overlap is undefined by `memcpy`; correctness focus is alignment math and tail handling.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/memset.S`
- Purpose: Optimized PPC64 `memset` with byte/word/cache-line phases and zero-fill fast path.
- Important symbols/config: Uses `dl_cache_line_size` (`__GLRO`) and `dcbz` path when fill byte is zero.
- Dependencies/integration: Interacts with rtld global readonly data for cache line sizing.
- Risks/study notes: Cache-line assumptions are architecture-sensitive; see `rtld-memset.c` fallback rationale.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/mul_1.S`
- Purpose: Multi-precision primitive `__mpn_mul_1`.
- Important symbols/config: Limb multiply with carry chain (`mulld/mulhdu`, `adde/addze`) and unrolled loops.
- Dependencies/integration: Supports higher-level multiprecision operations.
- Risks/study notes: Arithmetic carry correctness and small-size branches are primary audit points.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/ppc-mcount.S`
- Purpose: PPC64 `_mcount` profiling hook implementation.
- Important symbols/config: Saves LR/frame, calls `__mcount_internal` via `NOTOC`, optional ROP hash operations.
- Dependencies/integration: Used when `PROF` builds enable `CALL_MCOUNT` in asm entry macros.
- Risks/study notes: Must preserve calling context; mismatched frame conventions break profiled binaries.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/rtld-memset.c`
- Purpose: Forces generic memset for rtld on PPCA2-related cache-line mismatch concerns.
- Important symbols/config: `#include <string/memset.c>`.
- Dependencies/integration: Overrides architecture asm path in rtld context.
- Risks/study notes: Performance tradeoff accepted for correctness/safety on atypical cache-line systems.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/setjmp-bug21895.c`
- Purpose: Shared-object half of regression test for static `dlopen` + setjmp/longjmp TOC handling.
- Important symbols/config: Global `jmp_buf jb`, function pointer `bar`, inline asm `GET_STACK_POINTER`.
- Dependencies/integration: Partner test binary sets `bar` via `dlsym` and expects `longjmp` TOC restoration behavior.
- Risks/study notes: Intentional infinite loops after control transfer; only valid under harness behavior.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/setjmp-common.S`
- Purpose: Core implementations of `setjmp`, `_setjmp`, `__sigsetjmp` with VMX/non-VMX modes.
- Important symbols/config: `PTR_MANGLE`, `LIBC_PROBE(setjmp)`, saving GPR/FPR/CR/LR/TOC, optional VMX state save, special `__GI__setjmp`/`__GI___sigsetjmp`.
- Dependencies/integration: Coupled tightly to `__longjmp-common.S`, jmpbuf offset headers, and SHARED/rtld symbol routing.
- Risks/study notes: Security and ABI sensitive; TOC save/restore behavior is central to bug 21895 class issues.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/setjmp.S`
- Purpose: Symbol/version wrapper selecting VMX and compat non-VMX setjmp families.
- Important symbols/config: `versioned_symbol`, `compat_symbol`, `__NO_VMX__`, aliasing for `__setjmp`.
- Dependencies/integration: Includes `setjmp-common.S` with different macro symbol names to emit multiple variants.
- Risks/study notes: Version script compatibility is critical for old binaries and mixed CPU capability environments.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/stackguard-macros.h`
- Purpose: Inline asm accessors for stack canary and pointer guard from TLS.
- Important symbols/config: `STACK_CHK_GUARD` loads from fixed TLS offset via `r13`; `POINTER_CHK_GUARD` uses `offsetof(tcbhead_t, pointer_guard)`.
- Dependencies/integration: Used by stack protector and pointer mangling logic.
- Risks/study notes: Offset assumptions must match TCB layout constants (`TLS_TCB_OFFSET`), otherwise silent security breakage.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/start.S`
- Purpose: CRT entry `_start` for PPC64 programs.
- Important symbols/config: `L(start_addresses)` table (main/init/fini slots), initial frame setup, branch to `__libc_start_main`.
- Dependencies/integration: Startup object (`crt1.o`) path; ties linker/ABI conventions to libc entry.
- Risks/study notes: Early ABI register usage (r1/r2/r13) must remain exact; CFI intentionally disabled for this object.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/strchr.S`
- Purpose: Optimized `strchr` scanning using word-wise zero/match detection.
- Important symbols/config: Uses `0xfefe...`/`0x7f7f...` trick, endian-specific byte index extraction, fallback handling around NUL.
- Dependencies/integration: Shares algorithmic pattern with `strlen`/`strcmp`; exports `index` weak alias.
- Risks/study notes: Endian-specific tail logic is tricky; verify behavior when `c == '\0'`.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/strcmp.S`
- Purpose: Optimized `strcmp` with aligned word compares and unaligned byte fallback.
- Important symbols/config: Zero-byte detection in `s1`, difference-bit isolation, endian-specific ordering logic.
- Dependencies/integration: libc core string routine, hidden builtin def.
- Risks/study notes: Signed/unsigned byte ordering and earliest-difference selection are subtle in LE/BE split paths.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/strlen.S`
- Purpose: Optimized `strlen` using doubleword scanning and zero-byte detection identities.
- Important symbols/config: Two detection methods, first-word masking for unaligned start, endian-specific final index extraction.
- Dependencies/integration: Base string primitive used pervasively.
- Risks/study notes: First-word mask correctness prevents out-of-bounds false positives; good target for fuzz/perf regression tests.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/submul_1.S`
- Purpose: Builds `__mpn_submul_1` by reusing `addmul_1.S`.
- Important symbols/config: `#define USE_AS_SUBMUL` then include template source.
- Dependencies/integration: Template-driven dual implementation reduces duplication.
- Risks/study notes: Any change in `addmul_1.S` affects both addmul and submul paths.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/sysdep.h`
- Purpose: PPC64 architecture macro backbone for assembly/C glue.
- Important symbols/config: Frame offsets (`FRAME_*`), entry/END/traceback macros, ELFv1/v2 function-pointer calling, syscall dispatch (`sc` vs `scv`), `NOTOC`, GLRO helpers.
- Dependencies/integration: Included across nearly every PPC64 asm source; controls ABI details, profiling hooks, and syscall wrappers.
- Risks/study notes: Central high-impact header; small macro changes can alter many objects and ABIs simultaneously.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/tst-audit.h`
- Purpose: Test macro indirection for PLT audit callback names/types per ABI.
- Important symbols/config: Maps `pltenter/pltexit`, `La_regs`, `La_retval` based on `_CALL_ELF`.
- Dependencies/integration: Consumed by audit tests to compile against ELFv1 or ELFv2 interfaces.
- Risks/study notes: Low runtime risk; compile-time ABI mapping correctness only.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/tst-setjmp-bug21895-static.c`
- Purpose: Main regression test executable for bug 21895 (static `dlopen` + longjmp TOC restore).
- Important symbols/config: `SET_TOC_TO_ZERO` inline asm writes caller TOC save slot (`24(sp)`), dynamic loading of `setjmp-bug21895.so`.
- Dependencies/integration: Uses `dlopen/dlsym`, connects to shared object’s `foo` and `bar` pointer, expects `longjmp` recovery to succeed.
- Risks/study notes: Platform/ABI-specific test; failure often indicates TOC restore regression in setjmp/longjmp path.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/tst-ucontext-ppc64-vscr.c`
- Purpose: Verifies `getcontext` captures VSCR correctly on supported POWER CPUs.
- Important symbols/config: `PPC_CPU_SUPPORTED` hwcap mask, altivec asm to set/read VSCR SAT bit, checks `ucp.uc_mcontext.v_regs->vscr`.
- Dependencies/integration: Depends on `getauxval`, `ucontext`, altivec support, and endian-aware VSCR word extraction.
- Risks/study notes: Hardware-feature-gated test; false negatives possible on unsupported CPU/hwcap reporting issues.

