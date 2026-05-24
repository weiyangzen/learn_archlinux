# Research: sources/base-system/glibc/sysdeps/m68k/math-use-builtins-ffs.h

Source group: `group-002771-e64b258aeb6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/m68k/Implies`
- Purpose: Declares inherited sysdeps traits for m68k selection.
- Key symbols/config: `wordsize-32`, `ieee754/dbl-64`, `ieee754/flt-32` indicate 32-bit ABI with IEEE-754 float/double formats.
- Integration role: Drives glibc sysdeps resolution so generic code picks the right word-size/FP implementations.
- Risks/study notes: Any ABI mismatch here would cascade into structure layout and math behavior across libc.

### `sources/base-system/glibc/sysdeps/m68k/Makefile`
- Purpose: m68k-specific build flags and subdir overrides.
- Key symbols/config: `m68k-syntax-flag` defaults to `-DMIT_SYNTAX`; `pic-ccflag=-fpic`; special `CFLAGS`/`ASFLAGS` for `csu`, `setjmp`, `elf`, `gmon`.
- Dependencies/integration: Affects assembly preprocessing (`asm-CPPFLAGS`), startup objects (`gcrt1.o`), setjmp frame-pointer assumptions, and rtld warning policy.
- Risks/study notes: Build correctness depends on syntax macro consistency and frame-pointer preservation for setjmp/unwind paths.

### `sources/base-system/glibc/sysdeps/m68k/Versions`
- Purpose: Architecture-specific symbol version map additions.
- Key symbols/config: Exposes `__divdi3/__moddi3/__udivdi3/__umoddi3` under `GLIBC_2.0` and `exp2l` under `libm GLIBC_2.1`.
- Integration role: Ensures ABI-stable exported symbol sets for dynamic linking compatibility.
- Risks/study notes: Version script mistakes break runtime symbol resolution for old binaries.

### `sources/base-system/glibc/sysdeps/m68k/__longjmp.c`
- Purpose: Restores saved machine context and jumps out of current stack to `setjmp` site.
- Key symbols/config: `__longjmp(__jmp_buf,int)` restores FP regs conditionally (`__HAVE_68881__`, `__HAVE_FPU__`, `__mcffpu__`), puts return value in `d0`, restores regs via `movem`, jumps via saved `a0`.
- Dependencies/integration: Coupled tightly to `setjmp.c` save layout and optional `CHECK_SP`.
- Risks/study notes: Any register-layout or calling-convention drift causes catastrophic control-flow corruption.

### `sources/base-system/glibc/sysdeps/m68k/abort-instr.h`
- Purpose: Defines trap instruction used for abort paths.
- Key symbols/config: `ABORT_INSTRUCTION asm ("illegal")`.
- Integration role: Used where libc wants guaranteed process crash.
- Risks/study notes: Assumes `illegal` reliably traps on all targeted m68k variants.

### `sources/base-system/glibc/sysdeps/m68k/asm-syntax.h`
- Purpose: Macro layer abstracting MIT vs Motorola m68k assembler syntaxes.
- Key symbols/config: Register/label helpers `R`, `L`; addressing macros `MEM*`; opcode aliases (`bcc/beq/...`, many `*.l/*.w` for Motorola mode).
- Dependencies/integration: Included by handwritten assembly to keep one source building across syntax dialects.
- Risks/study notes: Macro misuse can silently generate wrong addressing mode or branch mnemonics.

### `sources/base-system/glibc/sysdeps/m68k/backtrace.c`
- Purpose: m68k `backtrace` implementation using unwinder with frame-pointer fallback.
- Key symbols/config: `trace_arg`, `backtrace_helper`, DWARF reg 14 as `%fp`, uses `__libc_unwind_link_get`, `_Unwind_Backtrace`, `_Unwind_GetGR`, `_Unwind_GetCFA`.
- Dependencies/integration: Depends on libgcc unwinder hooks (`unwind-link.h`) and `__libc_stack_end` bounds for manual walk.
- Risks/study notes: Fallback stack walk requires valid frame pointers; mixed `-fomit-frame-pointer`/missing `.eh_frame` reduces accuracy.

### `sources/base-system/glibc/sysdeps/m68k/bsd-_setjmp.c`
- Purpose: BSD `_setjmp` entrypoint wrapper.
- Key symbols/config: Defines `BSD__SETJMP`, includes shared `setjmp.c`, exports hidden `_setjmp`.
- Dependencies/integration: Reuses same core implementation with `savemask=0` behavior.
- Risks/study notes: Behavior entirely controlled by preprocessor path in `setjmp.c`.

### `sources/base-system/glibc/sysdeps/m68k/bsd-setjmp.c`
- Purpose: BSD `setjmp` entrypoint wrapper.
- Key symbols/config: Defines `BSD_SETJMP`, includes shared `setjmp.c`.
- Dependencies/integration: Selects `savemask=1` path via macro configuration.
- Risks/study notes: Wrapper correctness hinges on shared file macro guards.

### `sources/base-system/glibc/sysdeps/m68k/configure`
- Purpose: Generated configure fragment for m68k.
- Key symbols/config: Appends `#define HIDDEN_VAR_NEEDS_DYNAMIC_RELOC 1` to `confdefs.h`.
- Dependencies/integration: Reflects `configure.ac`; consumed by conditional C code in build.
- Risks/study notes: Generated file; manual edits are non-authoritative and overwritten.

### `sources/base-system/glibc/sysdeps/m68k/configure.ac`
- Purpose: Source autoconf fragment defining m68k runtime-relocation property.
- Key symbols/config: `AC_DEFINE(HIDDEN_VAR_NEEDS_DYNAMIC_RELOC)`.
- Dependencies/integration: Produces generated `configure`; affects hidden/static variable access model in shared objects.
- Risks/study notes: Misdefining this could break PIC hidden-variable accesses.

### `sources/base-system/glibc/sysdeps/m68k/crti.S`
- Purpose: Prologues for `.init` and `.fini` sections (`_init`, `_fini`).
- Key symbols/config: Saves frame/GOT register, optionally calls `PREINIT_FUNCTION` (default `__gmon_start__`) weakly.
- Dependencies/integration: Paired with `crtn.S`; linker emits `DT_INIT/DT_FINI` from `_init/_fini`.
- Risks/study notes: Stack/register setup must match epilogues and ABI exactly.

### `sources/base-system/glibc/sysdeps/m68k/crtn.S`
- Purpose: Epilogues for `.init` and `.fini` sections.
- Key symbols/config: Restores `%a5`, unlinks frame, `rts` in both sections.
- Dependencies/integration: Completes `crti.S`-started function bodies via linker section concatenation.
- Risks/study notes: Any prologue/epilogue mismatch can corrupt init/fini control flow.

### `sources/base-system/glibc/sysdeps/m68k/dl-machine.h`
- Purpose: Core m68k ELF dynamic-loader machine hooks (startup, PLT, relocations, TLS classes).
- Key symbols/config: `ELF_MACHINE_NAME`, `elf_machine_dynamic/load_address`, `elf_machine_runtime_setup` (`got[1]/got[2]`), `RTLD_START`, `elf_machine_rela`, `elf_machine_lazy_rel`, TLS relocation handling.
- Dependencies/integration: Central to `ld.so` relocation and lazy binding; integrates with `dl-tls.h`, auditing (`ARCH_LA_PLTENTER/EXIT`), resolver macros.
- Risks/study notes: Highest-risk file for loader correctness/security; relocation type/addend semantics and COPY/TLS paths must remain exact.

### `sources/base-system/glibc/sysdeps/m68k/dl-tls.h`
- Purpose: m68k TLS data-model constants and relocation value formulas.
- Key symbols/config: `tls_index`, `TLS_TP_OFFSET=0x7000`, `TLS_DTV_OFFSET=0x8000`, `TLS_TPREL_VALUE`, `TLS_DTPREL_VALUE`, `__TLS_GET_ADDR`.
- Dependencies/integration: Used by dynamic linker relocation code and TLS accessor implementations.
- Risks/study notes: Offset constants are ABI-critical; wrong values break all thread-local accesses.

### `sources/base-system/glibc/sysdeps/m68k/dl-trampoline.S`
- Purpose: Assembly trampolines for lazy PLT binding and optional profiling/audit flow.
- Key symbols/config: `_dl_runtime_resolve`, `_dl_runtime_profile`; preserves/restores call context, calls `_dl_fixup`/`_dl_profile_fixup`/`_dl_audit_pltexit`, handles ColdFire differences and optional FP register save.
- Dependencies/integration: Tied to GOT slot setup from `dl-machine.h` and rtld audit/profiling interfaces.
- Risks/study notes: Extremely ABI-sensitive stack choreography; small offset mistakes break returns or audit hooks.

### `sources/base-system/glibc/sysdeps/m68k/elf-initfini.h`
- Purpose: Enables classic `DT_INIT/DT_FINI` handling.
- Key symbols/config: `#define ELF_INITFINI 1`.
- Integration role: Signals loader/startup code to support init/fini tags.
- Risks/study notes: Simple but globally visible behavior toggle.

### `sources/base-system/glibc/sysdeps/m68k/fpu_control.h`
- Purpose: Defines m68k FPU control-word masks/defaults and access macros.
- Key symbols/config: Exception mask bits, precision/rounding bits, `_FPU_DEFAULT`, `_FPU_IEEE`, `_FPU_GETCW/_FPU_SETCW`; ColdFire no-FPU path becomes no-op.
- Dependencies/integration: Used by floating-point environment setup and libm/fenv-related code.
- Risks/study notes: Rounding/exception defaults affect numerical behavior and long-double I/O assumptions.

### `sources/base-system/glibc/sysdeps/m68k/gccframe.h`
- Purpose: m68k unwind metadata tuning.
- Key symbols/config: `FIRST_PSEUDO_REGISTER 24`, then includes generic `gccframe.h`.
- Dependencies/integration: Shapes register numbering assumptions in frame unwinding support.
- Risks/study notes: Register count mismatch would desynchronize unwind interpretation.

### `sources/base-system/glibc/sysdeps/m68k/jmpbuf-unwind.h`
- Purpose: Defines how unwind logic interprets m68k `jmp_buf`.
- Key symbols/config: `_JMPBUF_UNWINDS*` macros, `_jmpbuf_sp` with `PTR_DEMANGLE`, `__libc_unwind_longjmp` alias.
- Dependencies/integration: Couples exception/unwind internals with pointer-guarded setjmp state.
- Risks/study notes: Pointer mangling/demangling must stay consistent with setjmp save path.

### `sources/base-system/glibc/sysdeps/m68k/ldsodefs.h`
- Purpose: Adds m68k-specific audit callback members to loader structures.
- Key symbols/config: `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS` for `m68k_gnu_pltenter/pltexit`.
- Dependencies/integration: Consumed by generic `ldsodefs.h` via `#include_next`.
- Risks/study notes: Signature mismatch breaks audit module ABI.

### `sources/base-system/glibc/sysdeps/m68k/libc-tls.c`
- Purpose: m68k TLS address helper implementation, including static-link case support note.
- Key symbols/config: `__tls_get_addr(tls_index*)` returns from `THREAD_DTV()` using `dtv[1]` + `ti_offset` + `TLS_DTV_OFFSET`.
- Dependencies/integration: Includes `csu/libc-tls.c` and `dl-tls.h`; used by TLS access reloc sequences.
- Risks/study notes: Assumes module layout invariant (`module 1` in static case); incorrect DTV indexing is fatal.

### `sources/base-system/glibc/sysdeps/m68k/math-use-builtins-ffs.h`
- Purpose: Chooses whether to use compiler builtins for `ffs`.
- Key symbols/config: `USE_FFS_BUILTIN=1` for 68020/30/40/60; otherwise 0; `USE_FFSLL_BUILTIN=0`.
- Dependencies/integration: Influences math/string helper implementation selection at compile time.
- Risks/study notes: Conservative `ffsll` disable may trade performance for portability.

### `sources/base-system/glibc/sysdeps/m68k/memchr.S`
- Purpose: Optimized m68k `memchr`.
- Key symbols/config: Word-at-a-time “magic bits” scan (`0xfefefeff`) with alignment prologue and byte-tail handling; ColdFire save/restore variants.
- Dependencies/integration: Uses `sysdep.h` + `asm-syntax.h` macros and exports `memchr` alias/hidden def.
- Risks/study notes: Hand-optimized bit trick correctness and boundary handling are key; subtle off-by-one risks.

### `sources/base-system/glibc/sysdeps/m68k/memcopy.h`
- Purpose: m68020-specific macro overrides for forward/backward word copying.
- Key symbols/config: Custom `WORD_COPY_FWD` and `WORD_COPY_BWD` unrolled switch/do-while forms tuned to 68020 overlap behavior.
- Dependencies/integration: Overrides generic memory copy internals when `__mc68020__`.
- Risks/study notes: Macro complexity is high; relies on exact pointer arithmetic and fallthrough semantics.

### `sources/base-system/glibc/sysdeps/m68k/preconfigure`
- Purpose: Generated preconfigure fragment canonicalizing m68k machine variants.
- Key symbols/config: Maps `m680?0` -> `m68k/m680x0/...`; probes `__mcoldfire__` via preprocessor for `m68k` and may set `with_fp_cond="defined __mcffpu__"`.
- Dependencies/integration: Guides sysdeps directory selection before full configure.
- Risks/study notes: Probe failure aborts configuration; generated from `.ac`.

### `sources/base-system/glibc/sysdeps/m68k/preconfigure.ac`
- Purpose: Source autoconf logic for m68k variant canonicalization.
- Key symbols/config: Same variant-detection logic as generated file with `AC_MSG_ERROR` on failure.
- Dependencies/integration: Produces `preconfigure`; determines whether coldfire vs m680x0 subtree is used.
- Risks/study notes: Wrong canonicalization selects incompatible assembly/sysdeps paths.

### `sources/base-system/glibc/sysdeps/m68k/rawmemchr.S`
- Purpose: Optimized unbounded-byte-search `rawmemchr`.
- Key symbols/config: Similar magic-bits longword scan as `memchr` but without length checks; returns pointer once match found.
- Dependencies/integration: `sysdep.h`/`asm-syntax.h`; defines hidden `__rawmemchr` and weak alias.
- Risks/study notes: Semantics assume target byte exists; if caller violates contract behavior may run past valid memory.

### `sources/base-system/glibc/sysdeps/m68k/setjmp.c`
- Purpose: Core m68k implementation for `__sigsetjmp`/BSD wrappers.
- Key symbols/config: Saves D1-D7, return address in A0 slot, A1-A5, caller FP/SP, optional FP regs; macro-selected function name and `savemask`.
- Dependencies/integration: Paired with `__longjmp.c`; in `rtld` path skips signal mask save.
- Risks/study notes: Precise jmpbuf layout contract is critical across all unwind/longjmp users.

### `sources/base-system/glibc/sysdeps/m68k/shlib-versions`
- Purpose: Shared-library baseline version mapping.
- Key symbols/config: `libgcc_s=2`.
- Integration role: Constrains expected `libgcc_s` SONAME/version compatibility.
- Risks/study notes: Loader/runtime failures if this baseline mismatches toolchain reality.

### `sources/base-system/glibc/sysdeps/m68k/sotruss-lib.c`
- Purpose: m68k concrete audit callbacks for `sotruss`.
- Key symbols/config: `la_m68k_gnu_pltenter/pltexit`, `HAVE_ARCH_PLTENTER/EXIT`, prints call/return info via `print_enter/print_exit`, returns `sym->st_value`.
- Dependencies/integration: Builds on generic `elf/sotruss-lib.c` and m68k audit ABI structs.
- Risks/study notes: Assumes specific stack layout (`regs->lr_sp` indexing); audit-only but ABI-sensitive.

### `sources/base-system/glibc/sysdeps/m68k/stackinfo.h`
- Purpose: Stack model metadata and SP access helpers.
- Key symbols/config: `_STACK_GROWS_DOWN=1`, `DEFAULT_STACK_PROT_PERMS` includes `PROT_EXEC`, `stackinfo_get_sp`, `stackinfo_sub_sp`.
- Dependencies/integration: Used by stack management/runtime checks in libc.
- Risks/study notes: Executable-stack default is permissive unless `PT_GNU_STACK` overrides.

### `sources/base-system/glibc/sysdeps/m68k/start.S`
- Purpose: ELF ABI process entry `_start` for m68k.
- Key symbols/config: Clears `%fp`; extracts `argc/argv`; pushes stack end and fini hook; sets up `main` and calls `__libc_start_main` (PIC/non-PIC paths); traps with `illegal` if returned.
- Dependencies/integration: Entry boundary between kernel/rtld and libc startup; cooperates with dynamic linker-provided `%a1`.
- Risks/study notes: Startup ABI must stay exact; argument/stack setup bugs fail all executables.

### `sources/base-system/glibc/sysdeps/m68k/strchr.S`
- Purpose: Optimized `strchr` for m68k.
- Key symbols/config: Magic-bits longword scanning checks both target byte and NUL termination; returns `NULL` when NUL seen before target.
- Dependencies/integration: Uses assembly macro layer; exports `index` weak alias.
- Risks/study notes: Correct dual-condition scanning (target vs NUL) is subtle and performance-driven.

### `sources/base-system/glibc/sysdeps/m68k/strchrnul.S`
- Purpose: Optimized `strchrnul` (find char or terminating NUL).
- Key symbols/config: Similar dual-check loop to `strchr`, but returns pointer to NUL instead of `NULL`.
- Dependencies/integration: Shared algorithmic style with other string search asm implementations.
- Risks/study notes: Same alignment/bit-trick edge risks as `strchr`, with different return contract.

### `sources/base-system/glibc/sysdeps/m68k/symbol-hacks.h`
- Purpose: m68k symbol-manipulation overrides layering.
- Key symbols/config: Includes `sysdeps/wordsize-32/divdi3-symbol-hacks.h` then `#include_next "symbol-hacks.h"`.
- Dependencies/integration: Injects 32-bit division helper symbol hacks before generic processing.
- Risks/study notes: Include-order dependency is intentional and fragile.

### `sources/base-system/glibc/sysdeps/m68k/sysdep.h`
- Purpose: m68k assembler support macros overriding generic sysdep behavior.
- Key symbols/config: `ENTRY/END`, profiling `CALL_MCOUNT`, syscall `PSEUDO`, PIC-aware `JUMPTARGET`.
- Dependencies/integration: Foundation header for many `.S` files, syscall stubs, and CFI metadata conventions.
- Risks/study notes: Macro-level ABI/CFI errors propagate widely across assembly objects.

### `sources/base-system/glibc/sysdeps/m68k/thread_pointer.h`
- Purpose: Defines `__thread_pointer()` accessor for m68k.
- Key symbols/config: External `__m68k_read_tp` and inline wrapper returning its value.
- Dependencies/integration: Used by TLS/runtime code needing fast TP access.
- Risks/study notes: Correctness depends on platform-specific implementation of `__m68k_read_tp`.

### `sources/base-system/glibc/sysdeps/m68k/tst-audit.h`
- Purpose: Test glue mapping generic audit test names to m68k-specific ABI fields.
- Key symbols/config: `pltenter/pltexit` aliases, `La_regs`, `La_retval`, `int_retval=lrv_d0`.
- Dependencies/integration: Enables architecture-agnostic test sources to compile for m68k.
- Risks/study notes: Incorrect mappings would create false test failures or missed regressions.

### `sources/base-system/glibc/sysdeps/m68k/unwind-arch.h`
- Purpose: m68k additions for dynamic loading of libgcc unwinder entry points.
- Key symbols/config: Enables `_Unwind_GetIP`, adds extra field for `_Unwind_GetGR` with dlsym init/mangling, `UNWIND_LINK_FRAME_STATE_FOR` default `0`.
- Dependencies/integration: Used by unwind-link framework and `backtrace.c` expectations.
- Risks/study notes: Runtime symbol lookup asserts; unwind functionality depends on libgcc exports availability.

### `sources/base-system/glibc/sysdeps/m68k/utmp-size.h`
- Purpose: Fixed struct size constants for m68k alignment.
- Key symbols/config: `UTMP_SIZE 382`, `LASTLOG_SIZE 292`.
- Dependencies/integration: Affects ABI compatibility for utmp/lastlog file format handling.
- Risks/study notes: These constants are data-format ABI, not tunables; changing breaks interoperability.

### `sources/base-system/glibc/sysdeps/m68k/wcpcpy_chk.c`
- Purpose: m68k-specific fortified `wcpcpy` because generic alignment assumption does not hold.
- Key symbols/config: `__wcpcpy_chk` copies with `destlen` countdown and calls `__chk_fail()` on overflow.
- Dependencies/integration: Part of `_FORTIFY_SOURCE` checked APIs.
- Risks/study notes: Explicitly documents and works around `__alignof__(wchar_t) != sizeof(wchar_t)` on this port.

### `sources/base-system/glibc/sysdeps/m68k/wordcopy.c`
- Purpose: Selects generic `string/wordcopy.c` for non-68020 builds.
- Key symbols/config: `#ifndef __mc68020__` include gate.
- Dependencies/integration: Complements `memcopy.h` where 68020 gets specialized macros.
- Risks/study notes: Architecture split must stay coherent so exactly one tuned path applies.

