# Research: sources/base-system/glibc/sysdeps/csky/thread_pointer.h

Source group: `group-002676-4a3203e53e46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/csky/Implies`
- **Purpose**: Declares sysdeps layering assumptions for C-SKY (`wordsize-32`, IEEE754 float/double formats).
- **Important symbols/config**: `wordsize-32`, `ieee754/flt-32`, `ieee754/dbl-64`.
- **Dependencies**: Glibc sysdeps resolver uses this to pull generic 32-bit and IEEE754 implementations.
- **Integration role**: Establishes baseline ABI/math model before arch-specific overrides.
- **Risks**: Hard-codes 32-bit; unsuitable for any future 64-bit C-SKY variant without sysdeps split.
- **Study notes**: Check how this affects selected `sysdeps/ieee754/*` codepaths for edge-case FP behavior.

### `sources/base-system/glibc/sysdeps/csky/Makefile`
- **Purpose**: Adds C-SKY-specific build flags/routines.
- **Important symbols/config**: `ASFLAGS-.os += $(pic-ccflag)`, `sysdep_routines += csky-mcount` (only in `gmon`).
- **Dependencies**: Glibc make fragments, profiling (`gmon`) subdir.
- **Integration role**: Ensures PIC-safe assembly objects and profiling stub inclusion.
- **Risks**: If `csky-mcount` is missing/outdated, profiling builds fail.
- **Study notes**: Cross-check with `machine-gmon.h` and actual `csky-mcount` implementation.

### `sources/base-system/glibc/sysdeps/csky/abort-instr.h`
- **Purpose**: Defines trap instruction for forced abort.
- **Important symbols/config**: `ABORT_INSTRUCTION asm ("bkpt")`.
- **Dependencies**: Used by generic abort/assert machinery.
- **Integration role**: Provides architecture-native crash primitive.
- **Risks**: Behavior may differ under debugger/kernel trap policy.
- **Study notes**: Verify whether `bkpt` guarantees SIGILL/SIGTRAP semantics expected by glibc tests.

### `sources/base-system/glibc/sysdeps/csky/bsd-_setjmp.S`
- **Purpose**: Redirect note; no implementation here.
- **Important symbols/config**: Comment points to `setjmp.S`.
- **Dependencies**: Relies on shared `setjmp.S`.
- **Integration role**: Keeps BSD naming variant wired to common implementation.
- **Risks**: Easy to miss during source navigation.
- **Study notes**: Inspect `setjmp.S` for actual ABI register save set.

### `sources/base-system/glibc/sysdeps/csky/bsd-setjmp.S`
- **Purpose**: Redirect note; no implementation here.
- **Important symbols/config**: Comment points to `setjmp.S`.
- **Dependencies**: Shared setjmp backend.
- **Integration role**: Alias/organizational shim for BSD `setjmp`.
- **Risks**: None by itself; all risk in target file.
- **Study notes**: Confirm symbol aliases during assembly/link stage.

### `sources/base-system/glibc/sysdeps/csky/configure`
- **Purpose**: Generated configure fragment forcing PIE unsupported for this target.
- **Important symbols/config**: Appends `#define PIE_UNSUPPORTED 1` to `confdefs.h`.
- **Dependencies**: Autoconf output from `configure.ac`; binutils bug 28672 context.
- **Integration role**: Prevents broken PIE builds in this arch/toolchain combination.
- **Risks**: Coarse global disable; may block PIE even on fixed/newer toolchains unless logic is refined elsewhere.
- **Study notes**: Track if upstream later gates this by detected binutils version.

### `sources/base-system/glibc/sysdeps/csky/configure.ac`
- **Purpose**: Source autoconf fragment for PIE disable.
- **Important symbols/config**: `AC_DEFINE(PIE_UNSUPPORTED)`.
- **Dependencies**: Top-level glibc autoconf generation.
- **Integration role**: Persistent policy source for generated `configure`.
- **Risks**: Same as generated file; broad disable.
- **Study notes**: Compare with other arches that use conditional PIE checks.

### `sources/base-system/glibc/sysdeps/csky/dl-machine.h`
- **Purpose**: Core C-SKY dynamic loader relocation/runtime-PLT logic.
- **Important symbols/config**:  
  `ELF_MACHINE_NAME`, `elf_machine_matches_host`, `elf_machine_dynamic`, `elf_machine_load_address`, `RTLD_START`, `elf_machine_runtime_setup`, `elf_machine_rela`, `elf_machine_lazy_rel`, TLS reloc handlers, `ARCH_LA_PLTENTER/EXIT`.
- **Dependencies**: `dl-*` loader internals, ELF relocation enums (`R_CKCORE_*`), `link_map_machine.plt`, auditing hooks, TLS framework.
- **Integration role**: Defines how ld.so boots, resolves symbols (eager/lazy), applies relocations, and supports audit/profiling hooks on C-SKY.
- **Risks**:  
  - Relocation correctness is architecture-critical; subtle bugs cause loader crashes/silent corruption.  
  - CK810/CK807 conditional instruction patching paths are high-risk for opcode encoding mistakes.  
  - Provided `RTLD_BOOTSTRAP` macro branch appears syntactically suspicious in snippet; verify full source around `elf_machine_type_class`.
- **Study notes**: Focus first on `R_CKCORE_RELATIVE`, `JUMP_SLOT`, TLS relocations, and startup asm (`RTLD_START`) register/stack conventions.

### `sources/base-system/glibc/sysdeps/csky/fpu_control.h`
- **Purpose**: Defines FP control/status bit layout and access macros for C-SKY.
- **Important symbols/config**: `_FPU_MASK_*`, `_FPU_RC_*`, `_FPU_DEFAULT`, `_FPU_GETCW/_SETCW`, `_FPU_GETFPSR/_SETFPSR`, `__csky_soft_float__`, `__CSKY__` path split.
- **Dependencies**: Hardware control register interface, soft-float/hard-float compiler defines, fdlibm expectations.
- **Integration role**: Used by libc/libm/fenv-style runtime FP environment handling.
- **Risks**: Divergent asm sequences by ISA version; wrong CPCR access ordering can break FP state reads/writes.
- **Study notes**: Validate reserved-bit masks and compare with kernel/uapi FP register definitions.

### `sources/base-system/glibc/sysdeps/csky/gccframe.h`
- **Purpose**: Sets C-SKY register count for unwind frame metadata.
- **Important symbols/config**: `FIRST_PSEUDO_REGISTER 71`.
- **Dependencies**: Includes generic `sysdeps/generic/gccframe.h`.
- **Integration role**: Informs exception unwinding/debug frame expectations.
- **Risks**: Mismatch with compiler backend register model can break unwinding.
- **Study notes**: Cross-check with GCC C-SKY port register numbering.

### `sources/base-system/glibc/sysdeps/csky/jmpbuf-unwind.h`
- **Purpose**: Implements longjmp/unwind frame relationship checks for C-SKY.
- **Important symbols/config**: `_JMPBUF_UNWINDS`, `_jmpbuf_sp`, `PTR_DEMANGLE`, `__libc_unwind_longjmp`.
- **Dependencies**: `setjmp.h`, `_Unwind_GetCFA`, pointer guard mangling conventions.
- **Integration role**: Ensures cancellation/exception/unwind logic can reason about saved SP in jmpbuf.
- **Risks**: Any SP slot/layout drift in `__jmp_buf` breaks unwinding safety checks.
- **Study notes**: Confirm `regs[0].__sp` layout against C-SKY `jmpbuf-offsets.h`/`setjmp.S`.

### `sources/base-system/glibc/sysdeps/csky/ldsodefs.h`
- **Purpose**: Extends dynamic linker audit interface structures for C-SKY PLT hooks.
- **Important symbols/config**: `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS`, forward decls `La_csky_regs/retval`.
- **Dependencies**: `elf.h`, `include_next <ldsodefs.h>`, audit ABI.
- **Integration role**: Injects arch-specific callback function pointers into loader state.
- **Risks**: Signature mismatch with audit modules causes runtime crashes.
- **Study notes**: Compare with `sysdeps/*/ldsodefs.h` on other 32-bit arches for consistency.

### `sources/base-system/glibc/sysdeps/csky/libc-tls.c`
- **Purpose**: Provides C-SKY override of `__tls_get_addr` behavior for static binaries.
- **Important symbols/config**: `__tls_get_addr (tls_index *ti)`, `THREAD_DTV()`, `dtv[1].pointer.val`.
- **Dependencies**: `csu/libc-tls.c`, `dl-tls.h`, TLS layout assumptions (module 1 in static case).
- **Integration role**: Fast-path TLS address computation without linker optimization dependence.
- **Risks**: Assumes module index semantics and PT_TLS presence; nonstandard toolchain/linker behavior could violate assumptions.
- **Study notes**: Verify against dynamic TLS paths and static-pie interactions.

### `sources/base-system/glibc/sysdeps/csky/linkmap.h`
- **Purpose**: Defines C-SKY-specific per-object loader machine state.
- **Important symbols/config**: `struct link_map_machine { Elf32_Addr plt; }`.
- **Dependencies**: Used by `link_map` in rtld internals.
- **Integration role**: Stores resolved PLT trampoline base used in lazy relocation.
- **Risks**: Minimal; wrong initialization affects lazy binding flow.
- **Study notes**: Track writes in `elf_machine_runtime_setup` and reads in `elf_machine_lazy_rel`.

### `sources/base-system/glibc/sysdeps/csky/machine-gmon.h`
- **Purpose**: Profiling (`gmon`) ABI glue for C-SKY.
- **Important symbols/config**: `mcount_internal` aliasing, `_MCOUNT_DECL`, `MCOUNT` empty override.
- **Dependencies**: `sysdep.h`, external asm stub because `__builtin_return_address(N!=0)` unsupported.
- **Integration role**: Connects compiler-inserted profiling hooks to arch-specific implementation.
- **Risks**: If asm stub/register save ABI is wrong, profiling corrupts call flow.
- **Study notes**: Inspect `csky-mcount` routine and prologue conventions.

### `sources/base-system/glibc/sysdeps/csky/preconfigure`
- **Purpose**: Generated preconfigure logic for ABI/floating-point mode detection.
- **Important symbols/config**: detects `__CSKYABI__`, `__CSKY_SOFT_FLOAT__`, `__CSKY_HARD_FLOAT_ABI__`; tests `-mfloat-abi=softfp`; defines `CSKYABI`, `CSKY_HARD_FLOAT`, `CSKY_HARD_FLOAT_ABI`; rejects ABI v1.
- **Dependencies**: Compiler predefines and option support; shell/autoconf runtime.
- **Integration role**: Selects sub-machine (`csky/abiv2`) and compile-time feature macros.
- **Risks**: Toolchain detection heuristics can misclassify older GCC variants; impacts ABI compatibility.
- **Study notes**: This is key for reproducible builds across GCC versions.

### `sources/base-system/glibc/sysdeps/csky/preconfigure.ac`
- **Purpose**: Autoconf source for the same ABI/FP detection policy.
- **Important symbols/config**: `AC_MSG_ERROR` on ABI1/unknown ABI, `AC_TRY_COMMAND`, `AC_DEFINE_UNQUOTED` macros.
- **Dependencies**: Autoconf regeneration pipeline.
- **Integration role**: Canonical editable source behind generated `preconfigure`.
- **Risks**: Logic drift if generated file updated without source change (or vice versa in downstream forks).
- **Study notes**: Edits should happen here, not in generated script.

### `sources/base-system/glibc/sysdeps/csky/sfp-machine.h`
- **Purpose**: Soft-fp backend tuning for C-SKY integer word operations and NaN policy.
- **Important symbols/config**: `_FP_W_TYPE_SIZE`, `_FP_MUL_MEAT_*`, `_FP_DIV_MEAT_*`, `_FP_CHOOSENAN`, `_FP_TININESS_AFTER_ROUNDING 0`.
- **Dependencies**: glibc soft-fp framework macros (`umul_ppmm`, fraction helpers).
- **Integration role**: Determines arithmetic core strategy and IEEE corner-case handling in software FP.
- **Risks**: Arithmetic macro mismatch can introduce silent numeric errors.
- **Study notes**: Compare tininess and NaN-choice policies with `tininess.h` and target IEEE requirements.

### `sources/base-system/glibc/sysdeps/csky/sotruss-lib.c`
- **Purpose**: C-SKY implementation of sotruss/audit PLT enter/exit callbacks.
- **Important symbols/config**: `HAVE_ARCH_PLTENTER/EXIT`, `la_csky_gnu_pltenter`, `la_csky_gnu_pltexit`, `print_enter/print_exit`.
- **Dependencies**: `elf/sotruss-lib.c` shared helpers; `La_csky_regs`/`La_csky_retval` ABI structs.
- **Integration role**: Enables runtime tracing of function calls/returns through PLT on C-SKY.
- **Risks**: Callback ABI drift breaks tracing; parameter attributes in snippet (`sym` marked unused but used) indicate minor hygiene issue.
- **Study notes**: Validate register extraction (`lr_reg[]`, `lrv_v0`) against calling convention docs.

### `sources/base-system/glibc/sysdeps/csky/sysdep.h`
- **Purpose**: Arch assembler helper macros (entry/exit/profiling/loop alignment).
- **Important symbols/config**: `ENTRY`, `END`, `CALL_MCOUNT` (PIC/non-PIC), `LABLE_ALIGN`, `PRE_BNEZAD`, `BNEZAD`, `__CK860__` specialization.
- **Dependencies**: Generic `sysdep.h`, assembler mode, profiling flags.
- **Integration role**: Shared low-level contract for C-SKY assembly sources across libc/rtld.
- **Risks**: Prologue instrumentation errors can clobber `lr/sp`; typo-like macro name `LABLE_ALIGN` is intentional but easy to misuse.
- **Study notes**: Review call graph for `_mcount` path and confirm stack restoration expectations.

### `sources/base-system/glibc/sysdeps/csky/thread_pointer.h`
- **Purpose**: Defines inline getter for thread pointer register.
- **Important symbols/config**: `__thread_pointer()` returns `r31`.
- **Dependencies**: TLS ABI register assignment.
- **Integration role**: Primitive used by TLS and thread-local runtime internals.
- **Risks**: If ABI/register assignment changes, TLS access breaks globally.
- **Study notes**: Confirm with kernel TLS setup and compiler TLS model assumptions.

### `sources/base-system/glibc/sysdeps/csky/tininess.h`
- **Purpose**: Sets tininess-detection policy macro.
- **Important symbols/config**: `TININESS_AFTER_ROUNDING 1`.
- **Dependencies**: FP exception/underflow handling code using this macro.
- **Integration role**: Influences IEEE underflow timing semantics in relevant math paths.
- **Risks**: Potential policy confusion with `sfp-machine.h`’s `_FP_TININESS_AFTER_ROUNDING 0` (likely different subsystems, but worth verifying).
- **Study notes**: Map which components consume each tininess macro.

### `sources/base-system/glibc/sysdeps/csky/tst-audit.h`
- **Purpose**: Test harness mapping for C-SKY audit callback names/types.
- **Important symbols/config**: `pltenter/pltexit` aliases, `La_regs`, `La_retval`, `int_retval`.
- **Dependencies**: Audit test framework and C-SKY `La_*` structs.
- **Integration role**: Adapts generic audit tests to C-SKY ABI naming/layout.
- **Risks**: Wrong return-value field mapping yields false test failures.
- **Study notes**: Ensure `lrv_reg[0]` matches integer return convention.

### `sources/base-system/glibc/sysdeps/csky/utmp-size.h`
- **Purpose**: Declares struct-size constants for utmp/lastlog ABI compatibility.
- **Important symbols/config**: `UTMP_SIZE 384`, `LASTLOG_SIZE 292`.
- **Dependencies**: Glibc login/accounting ABI checks.
- **Integration role**: Preserves fixed binary layout expectations across toolchains/releases.
- **Risks**: Size drift would break on-disk compatibility and cross-libc interoperability.
- **Study notes**: Cross-check with actual packed struct definitions for C-SKY ABI/padding rules.

