# Research: sources/base-system/glibc/sysdeps/or1k/math-tests-snan-payload.h

Source group: `group-002842-7ac70513c3de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/or1k/Implies`
- Purpose: Declares sysdeps assumptions for OpenRISC (`or1k`).
- Important symbols/config: `wordsize-32`, `ieee754/dbl-64`, `ieee754/flt-32`.
- Dependencies: glibc sysdeps resolution mechanism.
- Integration role: Selects 32-bit ABI and IEEE-754 float model variants during build.
- Risks: If ABI/FP assumptions diverge from toolchain/hardware, subtle ABI/math breakage follows.
- Study notes: Treat as architecture capability contract, not executable logic.

### FILE: `sources/base-system/glibc/sysdeps/or1k/Makefile`
- Purpose: or1k-specific build knobs.
- Important symbols/config: `ASFLAGS-.os += -fPIC`; `sysdep-rtld-routines += dl-start` when `subdir=elf`.
- Dependencies: glibc make fragments and rtld build rules.
- Integration role: Ensures PIC objects and inclusion of `dl-start` in dynamic linker objects.
- Risks: Missing `dl-start` inclusion would break rtld entry path.
- Study notes: Key file for ensuring loader startup object is linked correctly.

### FILE: `sources/base-system/glibc/sysdeps/or1k/__longjmp.S`
- Purpose: OpenRISC `__longjmp` restore path.
- Important symbols/config: `ENTRY(__longjmp)`, restores saved regs from `jmp_buf`, forces return value nonzero (`r4==0 -> 1`), jumps via saved `r9`.
- Dependencies: `<bits/setjmp.h>`, register layout shared with `setjmp.S`.
- Integration role: Runtime half of setjmp/longjmp ABI pair.
- Risks: Any mismatch with saved register ordering corrupts control flow/stack.
- Study notes: Verify offsets against `setjmp.S` and `jmpbuf-offsets.h`.

### FILE: `sources/base-system/glibc/sysdeps/or1k/bsd-_setjmp.S`
- Purpose: BSD alias note.
- Important symbols/config: Comment-only: `_setjmp` implemented in `setjmp.S`.
- Dependencies: Build includes this placeholder.
- Integration role: Documents source-of-truth location for BSD variant.
- Risks: None in code; risk is discoverability only.
- Study notes: Real implementation is shared.

### FILE: `sources/base-system/glibc/sysdeps/or1k/bsd-setjmp.S`
- Purpose: BSD alias note.
- Important symbols/config: Comment-only: `setjmp` implemented in `setjmp.S`.
- Dependencies: Build includes this placeholder.
- Integration role: Keeps expected file presence while sharing implementation.
- Risks: None operational.
- Study notes: No separate behavior here.

### FILE: `sources/base-system/glibc/sysdeps/or1k/configure`
- Purpose: Autoconf-generated local fragment.
- Important symbols/config: Only comment header shown.
- Dependencies: Generated from `configure.ac`.
- Integration role: Placeholder hook for or1k configure-time logic.
- Risks: Manual edits are lost/regenerated.
- Study notes: Actual intent is in `configure.ac` + top-level autoconf macros.

### FILE: `sources/base-system/glibc/sysdeps/or1k/configure.ac`
- Purpose: Source configure fragment for or1k.
- Important symbols/config: `GLIBC_PROVIDES`.
- Dependencies: Top-level `aclocal.m4` and glibc configure framework.
- Integration role: Minimal architecture hook; likely relies on broader defaults.
- Risks: Sparse local checks means assumptions are enforced elsewhere.
- Study notes: Keep in sync with `preconfigure` architecture detection.

### FILE: `sources/base-system/glibc/sysdeps/or1k/dl-machine.h`
- Purpose: Core OpenRISC rtld relocation/PLT/TLS machine logic.
- Important symbols/config: `ELF_MACHINE_NAME`, `elf_machine_matches_host`, GOT helpers, `elf_machine_runtime_setup`, `elf_machine_rela`, `elf_machine_lazy_rel`, relocation type handling (`R_OR1K_*`), `ELF_MACHINE_USER_ADDRESS_MASK`.
- Dependencies: ELF headers, rtld internals (`link_map`, `RESOLVE_MAP`, `D_PTR`, TLS macros, `_dl_fixup` path).
- Integration role: Architecture backend used by dynamic linker for startup, symbol resolution, lazy binding, IFUNC, COPY and TLS relocations.
- Risks: Relocation bugs are high-impact (loader crashes, silent corruption, TLS misaddressing). Mis-handled IFUNC/TLS bootstrap paths are especially sensitive.
- Study notes: Read alongside `dl-start.S`, `dl-trampoline.S`, and binutils OR1K relocation semantics.

### FILE: `sources/base-system/glibc/sysdeps/or1k/dl-start.S`
- Purpose: rtld entry assembly (`_start`) for OpenRISC.
- Important symbols/config: Argument counting on initial stack, PIC GOT setup (`r16`), call `_dl_start`, then `_dl_init`, then jump to user entry with `_dl_fini` in register.
- Dependencies: `sysdep.h`, rtld globals (`_rtld_local`, `_dl_argc`, `_dl_argv`, `_dl_fini`).
- Integration role: Bridges kernel entry -> dynamic linker init -> user program entry.
- Risks: Stack/argc/envp setup errors break all dynamically linked processes.
- Study notes: Control transfer uses ABI return register conventions; verify with `start.S`.

### FILE: `sources/base-system/glibc/sysdeps/or1k/dl-trampoline.S`
- Purpose: PLT resolver trampoline `_dl_runtime_resolve`.
- Important symbols/config: Saves caller state, calls `_dl_fixup(map=r12, reloc=r11)`, restores args, jumps to resolved target.
- Dependencies: `sysdep.h`, `_dl_fixup`, PLT slot layout from binutils.
- Integration role: Lazy binding fast path for first-call symbol resolution.
- Risks: Register save/restore mistakes cause hard-to-debug call corruption.
- Study notes: Assumes specific ABI contract: `r11` relocation index/target handoff, `r12` link_map.

### FILE: `sources/base-system/glibc/sysdeps/or1k/fpu_control.h`
- Purpose: Defines FPU control-word interface for hard/soft float builds.
- Important symbols/config: `_FPU_RESERVED`, `_FPU_DEFAULT`, `_FPU_IEEE`, `_FPU_GETCW`, `_FPU_SETCW`, `fpu_control_t`.
- Dependencies: `__or1k_hard_float__` compile-time feature, SPR 20 (FPCSR).
- Integration role: Used by fenv/math code to query/set rounding/exceptions behavior.
- Risks: Hard-float/soft-float macro mismatch gives wrong runtime semantics.
- Study notes: Documents bit layout clearly; exceptions enable bit is `EE`.

### FILE: `sources/base-system/glibc/sysdeps/or1k/jmpbuf-offsets.h`
- Purpose: Internal offsets into `__jmp_buf`.
- Important symbols/config: `__JMP_BUF_SP`, `JB_FRAME_ADDRESS`.
- Dependencies: Must match assembly save format.
- Integration role: Enables generic checked-longjmp/unwind helpers to inspect saved SP.
- Risks: Offset drift breaks stack safety checks.
- Study notes: Keep synchronized with `setjmp.S` slot 0 = `r1` (SP).

### FILE: `sources/base-system/glibc/sysdeps/or1k/jmpbuf-unwind.h`
- Purpose: Unwind predicates/macros based on saved jmpbuf SP.
- Important symbols/config: `_JMPBUF_UNWINDS`, `_JMPBUF_UNWINDS_ADJ`, `_JMPBUF_CFA_UNWINDS_ADJ`, `__libc_unwind_longjmp`.
- Dependencies: `setjmp.h`, `unwind.h`, `jmpbuf-offsets.h`.
- Integration role: Exception/unwind infrastructure decides whether longjmp crosses frames.
- Risks: Wrong comparison direction or adjustment can mis-handle cleanup/unwind.
- Study notes: Stack-down architecture is encoded by address comparisons.

### FILE: `sources/base-system/glibc/sysdeps/or1k/ldsodefs.h`
- Purpose: Adds OR1K audit hook members to rtld arch interface.
- Important symbols/config: `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS`.
- Dependencies: `Elf32_Sym`, `La_or1k_regs`, `La_or1k_retval`, `include_next <ldsodefs.h>`.
- Integration role: Enables LA_* audit callbacks for PLT enter/exit on or1k.
- Risks: ABI signature mismatch would break auditing modules.
- Study notes: This is glue for `sotruss-lib.c` and `tst-audit.h`.

### FILE: `sources/base-system/glibc/sysdeps/or1k/libc-tls.c`
- Purpose: TLS access helper override for or1k.
- Important symbols/config: `__tls_get_addr(tls_index *ti)` returns `THREAD_DTV()[1].pointer.val + ti_offset`.
- Dependencies: `csu/libc-tls.c`, `<dl-tls.h>`, thread DTV layout.
- Integration role: Supports TLS variable address resolution, including static binaries per comment.
- Risks: Assumes module 1 for static case; invalid assumptions would misaddress TLS.
- Study notes: Simpler than generic resolver due to architecture/linker constraints stated in comment.

### FILE: `sources/base-system/glibc/sysdeps/or1k/machine-gmon.h`
- Purpose: Profiling hook definitions for `_mcount`.
- Important symbols/config: `_MCOUNT_DECL`, `MCOUNT` macro forwarding to `__mcount_internal`.
- Dependencies: Compiler instrumentation behavior, `__builtin_return_address`.
- Integration role: Integrates gprof-style call-graph profiling for or1k.
- Risks: Profiling depends on ABI correctness at call sites.
- Study notes: Comments indicate GCC provides caller return address directly.

### FILE: `sources/base-system/glibc/sysdeps/or1k/math-tests-snan-payload.h`
- Purpose: Test configuration for signaling-NaN payload behavior.
- Important symbols/config: `SNAN_TESTS_PRESERVE_PAYLOAD 0`.
- Dependencies: glibc math test harness.
- Integration role: Adjusts expected test outcomes on or1k FP behavior.
- Risks: If hardware/compiler behavior changes, tests may mask regressions or fail unexpectedly.
- Study notes: Explicitly encodes “payload not preserved.”

### FILE: `sources/base-system/glibc/sysdeps/or1k/math-tests-trap.h`
- Purpose: Test configuration for exception-trap enablement.
- Important symbols/config: `EXCEPTION_ENABLE_SUPPORTED(EXCEPT) ((EXCEPT) == 0)`.
- Dependencies: `<fenv.h>`, math test framework.
- Integration role: Declares that enabling traps is effectively unsupported (except no-op case).
- Risks: Trap-related tests are constrained; real trap support changes require this update.
- Study notes: Useful when triaging test skips/failures for FE_* exceptions.

### FILE: `sources/base-system/glibc/sysdeps/or1k/memusage.h`
- Purpose: Stack-pointer accessor for memusage profiling.
- Important symbols/config: `GETSP()` reads register `r1`.
- Dependencies: `uintptr_t`, generic `sysdeps/generic/memusage.h`.
- Integration role: Supplies arch-specific SP primitive consumed by generic profiler logic.
- Risks: Inline asm register assumption must match ABI.
- Study notes: Very small but foundational for profiling accuracy.

### FILE: `sources/base-system/glibc/sysdeps/or1k/preconfigure`
- Purpose: Early architecture canonicalization in configure flow.
- Important symbols/config: `case "$machine" in or1k*)`, sets `base_machine=or1k`, `machine=or1k`, `with_fp_cond="defined __or1k_hard_float__"`.
- Dependencies: glibc preconfigure pipeline, compiler predefined macros.
- Integration role: Normalizes machine tuple and floating-point capability condition.
- Risks: Mis-detection causes wrong sysdeps selection.
- Study notes: Primary place where hard-float compile condition is wired.

### FILE: `sources/base-system/glibc/sysdeps/or1k/setjmp.S`
- Purpose: Implements `_setjmp`, `setjmp`, `__sigsetjmp`.
- Important symbols/config: `_setjmp` passes second arg `0`, `setjmp` passes `1`; `__sigsetjmp` saves callee/essential registers to buffer then jumps `__sigjmp_save`.
- Dependencies: `bits/setjmp.h`, `sysdep.h`, paired with `__longjmp.S`.
- Integration role: Nonlocal jump state capture with optional signal-mask save behavior.
- Risks: Saved register set incompleteness or offset mismatch breaks longjmp correctness.
- Study notes: Register slots map directly to `__longjmp` restore sequence.

### FILE: `sources/base-system/glibc/sysdeps/or1k/sfp-machine.h`
- Purpose: Soft-float machine definitions for or1k.
- Important symbols/config: word-size types, `_FP_MUL_MEAT_*`, `_FP_DIV_MEAT_*`, NaN selection macros, rounding/exceptions masks, hard-float FPCSR sync macros, `_FP_TININESS_AFTER_ROUNDING 0`.
- Dependencies: glibc soft-fp framework macros (`_FP_*`, `umul_ppmm`), optional hard-float SPR access.
- Integration role: Governs software FP arithmetic behavior and exception handling semantics.
- Risks: NaN/rounding/exception policy bugs cause numerics divergence; comment flags `_FP_CHOOSENAN` as uncertain.
- Study notes: This file is a high-value target for cross-arch math conformance review.

### FILE: `sources/base-system/glibc/sysdeps/or1k/sotruss-lib.c`
- Purpose: or1k-specific PLT tracing callbacks for `sotruss`.
- Important symbols/config: `HAVE_ARCH_PLTENTER/PLTEXIT`, `la_or1k_gnu_pltenter`, `la_or1k_gnu_pltexit`, calls `print_enter/print_exit`.
- Dependencies: `elf/sotruss-lib.c`, audit ABI structs.
- Integration role: Emits runtime symbol call tracing with arch register views.
- Risks: Incorrect register mapping would print misleading traces.
- Study notes: `pltenter` returns `sym->st_value`; frame copy skipped (`*framesizep=0`).

### FILE: `sources/base-system/glibc/sysdeps/or1k/stackinfo.h`
- Purpose: Stack model constants for or1k.
- Important symbols/config: `_STACK_GROWS_DOWN 1`, `DEFAULT_STACK_PROT_PERMS (PROT_READ|PROT_WRITE|PROT_EXEC)`.
- Dependencies: `<elf.h>` and stack setup logic.
- Integration role: Informs libc/rtld assumptions about stack direction and default permissions.
- Risks: Default executable stack is a security-sensitive baseline if `PT_GNU_STACK` absent.
- Study notes: Important for hardening discussions and toolchain PT_GNU_STACK behavior.

### FILE: `sources/base-system/glibc/sysdeps/or1k/start.S`
- Purpose: Program canonical entry (`ENTRY_POINT`) before `__libc_start_main`.
- Important symbols/config: pulls `argc/argv` from stack, forwards `rtld_fini` from `r3` to `r8`, resolves `main` (PIC/non-PIC), pushes stack_end arg, clears FP/LR (`r2`,`r9`), jumps to `__libc_start_main`.
- Dependencies: `sysdep.h`, `entry.h`, libc startup ABI.
- Integration role: User executable startup glue for both static/dynamic contexts.
- Risks: Argument/register setup bugs break every process startup.
- Study notes: Complements `dl-start.S`; together define handoff chain kernel -> rtld -> libc start.

### FILE: `sources/base-system/glibc/sysdeps/or1k/sysdep.h`
- Purpose: Assembly helper macros for or1k sysdeps.
- Important symbols/config: `ENTRY/END`, `ASM_SIZE_DIRECTIVE`, `CALL_MCOUNT` (PIC/non-PIC profiling paths), local label macro `L(name)`.
- Dependencies: generic `sysdep.h`, `<features.h>`, assembler context flags.
- Integration role: Shared macro layer used by most or1k assembly sources.
- Risks: Macro errors propagate to all asm entry/CFI/profiling behaviors.
- Study notes: `CALL_MCOUNT` preserves/restores key regs around `_mcount`.

### FILE: `sources/base-system/glibc/sysdeps/or1k/thread_pointer.h`
- Purpose: Returns thread pointer register.
- Important symbols/config: `__thread_pointer()` reads `r10`.
- Dependencies: ABI assignment of TLS thread pointer to `r10`.
- Integration role: Primitive used by TLS access code.
- Risks: Register convention changes would break TLS globally.
- Study notes: Minimal wrapper around one instruction.

### FILE: `sources/base-system/glibc/sysdeps/or1k/tininess.h`
- Purpose: FP underflow tininess policy constant.
- Important symbols/config: `TININESS_AFTER_ROUNDING 0`.
- Dependencies: math/soft-fp policy consumers.
- Integration role: Indicates tininess detected before rounding.
- Risks: Policy mismatch can affect edge-case IEEE underflow behavior.
- Study notes: Consistent with `sfp-machine.h` `_FP_TININESS_AFTER_ROUNDING 0`.

### FILE: `sources/base-system/glibc/sysdeps/or1k/tst-audit.h`
- Purpose: Test-time mapping for audit callback names/types.
- Important symbols/config: aliases `pltenter/pltexit`, `La_regs`, `La_retval`, `int_retval`.
- Dependencies: or1k audit ABI types.
- Integration role: Lets generic audit tests bind to or1k naming conventions.
- Risks: Alias drift breaks audit tests, not production runtime directly.
- Study notes: Companion to `ldsodefs.h` and `sotruss-lib.c`.

### FILE: `sources/base-system/glibc/sysdeps/or1k/utmp-size.h`
- Purpose: Architecture-specific structure size constants.
- Important symbols/config: `UTMP_SIZE 392`, `LASTLOG_SIZE 296`.
- Dependencies: glibc utmp/lastlog ABI compatibility checks.
- Integration role: Ensures fixed-size record expectations for or1k with 64-bit `time_t`.
- Risks: Wrong constants break binary compatibility and file parsing.
- Study notes: Comment notes reduced padding vs other 64-bit-time_t architectures.

