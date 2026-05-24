# Research: sources/base-system/glibc/sysdeps/microblaze/ldbl-classify-compat.h

Source group: `group-002814-42025d401e78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/Implies`
- **Purpose:** Declares sysdeps layering for MicroBlaze (`wordsize-32`, soft-fp IEEE-754 single/double support).
- **Key config:** `ieee754/soft-fp`, `ieee754/flt-32`, `ieee754/dbl-64`.
- **Dependencies/integration:** Drives glibc sysdeps resolution order during build; selects software FP code paths.
- **Risks/study notes:** Performance and ABI behavior depend on soft-fp assumptions; verify against hardware-FPU toolchain variants.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/Makefile`
- **Purpose:** Adds MicroBlaze-specific per-subdir build knobs.
- **Key config/symbols:** `CFLAGS-rtld.c += -Wno-uninitialized -Wno-unused`; `sysdep_routines += _mcount` (gmon), `backtrace_linux` (resource).
- **Dependencies/integration:** Hooks architecture files into profiling and backtrace builds.
- **Risks/study notes:** Warning suppressions can mask real rtld issues; ensure they are only workaround-grade.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/__longjmp.S`
- **Purpose:** Restores saved register context and returns to saved site for `__longjmp`.
- **Key symbols:** `ENTRY(__longjmp)`, saved regs loaded from `__jmp_buf` offsets, return value normalization (`val==0 => 1`).
- **Dependencies/integration:** Must match `setjmp.S` save layout exactly.
- **Risks/study notes:** Any jmp_buf layout drift breaks control transfer catastrophically; alignment and delay-slot semantics are critical.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/_mcount.S`
- **Purpose:** Profiling entry stub used by `-pg`/gmon.
- **Key symbols/config:** `_mcount`, saves/restores broad register set, calls `__mcount_internal`; SHARED path uses GOT/PLT.
- **Dependencies/integration:** Wired by `machine-gmon.h` + Makefile `gmon` stanza.
- **Risks/study notes:** Very ABI-sensitive (caller PC location, preserved registers); high overhead by design.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/abort-instr.h`
- **Purpose:** Defines trap instruction used for hard abort.
- **Key symbol:** `ABORT_INSTRUCTION asm ("brki r0, -1")`.
- **Dependencies/integration:** Used by generic abort/assert paths requiring architecture trap.
- **Risks/study notes:** Assumes instruction reliably faults on all MicroBlaze environments.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/asm-syntax.h`
- **Purpose:** Assembler syntax adapters/macros.
- **Key symbols:** `ALIGN(log)`, `R(r)` register macro, `L(label)` local label format.
- **Dependencies/integration:** Included by assembly-heavy code to normalize syntax usage.
- **Risks/study notes:** Macro mismatches can silently generate wrong directives/labels.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/backtrace.c`
- **Purpose:** Implements stack walking for `backtrace`.
- **Key symbols/logic:** `find_frame_creation`, `lookup_prev_stack_frame`, `__backtrace`; scans up to 1000 instructions for prologue pattern `addik r1,r1,imm`.
- **Dependencies/integration:** Depends on `_identify_sighandler` (Linux-specific helper) and frame-layout conventions.
- **Risks/study notes:** Heuristic unwind (prologue pattern search) is fragile with unusual compiler output/handwritten asm.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/backtrace_linux.c`
- **Purpose:** Detects signal-handler trampoline frames during unwind.
- **Key symbols:** `_identify_sighandler`; checks instruction signatures for `rt_sigreturn` trampoline and extracts `ucontext` regs.
- **Dependencies/integration:** Used by `backtrace.c` for accurate unwinding across signal frames.
- **Risks/study notes:** Hardcoded trampoline instruction pattern is kernel/ABI-coupled; breakage possible if trampoline encoding changes.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/bsd-_setjmp.S`
- **Purpose:** BSD `_setjmp` alias path to `sigsetjmp(...,0)`.
- **Key config:** `setjmp_name _setjmp`, `SAVEMASK 0`, includes shared `setjmp.S`.
- **Dependencies/integration:** Reuses common assembler implementation via macro parametrization.
- **Risks/study notes:** Behavior differences vs `setjmp` are entirely mask-save policy.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/bsd-setjmp.S`
- **Purpose:** BSD `setjmp` alias path to `sigsetjmp(...,1)`.
- **Key config:** `setjmp_name setjmp`, `SAVEMASK 1`, includes `setjmp.S`.
- **Dependencies/integration:** Same backend as `_setjmp`, different signal-mask semantics.
- **Risks/study notes:** Correctness hinges on `__sigjmp_save` contract.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/configure`
- **Purpose:** Generated configure fragment for MicroBlaze sysdeps.
- **Key config:** Defines `HIDDEN_VAR_NEEDS_DYNAMIC_RELOC` and `PIE_UNSUPPORTED`.
- **Dependencies/integration:** Output of `configure.ac`; feeds compile-time `confdefs.h`.
- **Risks/study notes:** Marking PIE unsupported is a toolchain workaround (GCC ICE note); revisit when minimum GCC moves forward.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/configure.ac`
- **Purpose:** Source Autoconf fragment driving MicroBlaze configure defines.
- **Key config:** `AC_DEFINE(HIDDEN_VAR_NEEDS_DYNAMIC_RELOC)`, `AC_DEFINE(PIE_UNSUPPORTED)`.
- **Dependencies/integration:** Regenerates `configure`.
- **Risks/study notes:** Policy-level ABI/build decision lives here; generated `configure` should not be edited directly.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/crti.S`
- **Purpose:** Provides `.init`/`.fini` section prologues and `_init`/`_fini` symbols.
- **Key symbols/config:** `PREINIT_FUNCTION` (default `__gmon_start__`), weak-call logic, GOT setup in `r20`.
- **Dependencies/integration:** Paired with `crtn.S` epilogues; linker emits `DT_INIT/DT_FINI`.
- **Risks/study notes:** Must preserve exact stack/register conventions expected by startup/teardown chain.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/crtn.S`
- **Purpose:** Supplies `.init`/`.fini` epilogues matching `crti.S` prologues.
- **Key symbols:** Restores `r15`, `r20`, stack; returns via `rtsd`.
- **Dependencies/integration:** Finalizes constructor/destructor call frames.
- **Risks/study notes:** Prologue/epilogue mismatch will corrupt init/fini execution.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/dl-machine.h`
- **Purpose:** Core MicroBlaze dynamic linker machine layer (relocations, loader entry, PLT behavior).
- **Key symbols/config:** `ELF_MACHINE_NAME`, `elf_machine_*` helpers, `RTLD_START` asm, relocation handlers (`R_MICROBLAZE_*`), TLS relocation handling, audit hook names.
- **Dependencies/integration:** Central integration with `ld.so`, `link_map`, relocation resolver, TLS and auditing infrastructure.
- **Risks/study notes:** Highest-risk file: relocation encoding, bootstrap path, and TLS semantics are subtle and security-critical.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/dl-trampoline.S`
- **Purpose:** Runtime PLT resolver trampolines.
- **Key symbols:** `_dl_runtime_resolve`, `_dl_runtime_profile`; save volatile regs, call fixup, jump to resolved target.
- **Dependencies/integration:** Called from lazy PLT entries; ties into `_dl_fixup`/`_dl_profile_fixup`.
- **Risks/study notes:** Register save set and argument marshalling must match resolver ABI exactly.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/elf-initfini.h`
- **Purpose:** Declares DT_INIT/DT_FINI support enabled for MicroBlaze loader.
- **Key config:** `#define ELF_INITFINI 1`.
- **Dependencies/integration:** Consumed by dynamic loader init/fini logic.
- **Risks/study notes:** Small but policy-relevant switch for legacy init/fini path support.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/gccframe.h`
- **Purpose:** GCC unwind frame tuning for architecture.
- **Key config:** `FIRST_PSEUDO_REGISTER 78`, then includes generic gccframe definitions.
- **Dependencies/integration:** Used in unwinder/frame code generation expectations.
- **Risks/study notes:** Register-count mismatch can break unwind metadata interpretation.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/jmpbuf-unwind.h`
- **Purpose:** Defines unwind checks/macros for `setjmp`/`longjmp` interaction with unwinder.
- **Key symbols:** `_JMPBUF_UNWINDS*`, `_jmpbuf_sp`, `PTR_DEMANGLE`, `__libc_unwind_longjmp`.
- **Dependencies/integration:** Bridges `jmp_buf` layout, pointer guard mangling, and `_Unwind_GetCFA`.
- **Risks/study notes:** Pointer mangling/demangling correctness is security-sensitive and ABI-sensitive.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/ldbl-classify-compat.h`
- **Purpose:** Enables long-double classification symbol compatibility when no true long-double support.
- **Key config:** `LDBL_CLASSIFY_COMPAT 1`.
- **Dependencies/integration:** Preserves ABI for `__finitel`/`__isinfl`/`__isnanl`.
- **Risks/study notes:** Compatibility shim; ensure it matches configured long-double model.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/ldsodefs.h`
- **Purpose:** Adds MicroBlaze-specific auditing callback members to loader defs.
- **Key symbols:** `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS` with `La_microblaze_*` structs.
- **Dependencies/integration:** Included before generic `ldsodefs.h` via `#include_next`.
- **Risks/study notes:** Struct signature drift breaks rtld-audit ABI.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/libc-tls.c`
- **Purpose:** Provides MicroBlaze TLS accessor behavior for static-link-friendly path.
- **Key symbols:** `__tls_get_addr` returning `THREAD_DTV()[1] + ti_offset`.
- **Dependencies/integration:** Includes generic `csu/libc-tls.c`; uses `dl-tls.h` dtv model.
- **Risks/study notes:** Assumes module index 1/static TLS presence as stated; nonstandard module expectations could fail.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/machine-gmon.h`
- **Purpose:** Profiling glue declarations for architecture-specific mcount.
- **Key symbols:** `__mcount_internal`, `_MCOUNT_DECL`, `MCOUNT` defined empty.
- **Dependencies/integration:** Works with `_mcount.S` and gmon framework.
- **Risks/study notes:** Empty `MCOUNT` relies on external asm hook path being present.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/preconfigure`
- **Purpose:** Generated preconfigure script fragment; detects endianness and rewrites machine triplet.
- **Key logic:** `AC_EGREP_CPP`-expanded little-endian test; sets `machine=microblaze/$endianness`.
- **Dependencies/integration:** Generated from `preconfigure.ac`, runs before full configure resolution.
- **Risks/study notes:** Generated shell is verbose/fragile to manual edits; source-of-truth is `.ac`.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/preconfigure.ac`
- **Purpose:** Autoconf source fragment for endianness split.
- **Key config:** Preprocessor check on `__BYTE_ORDER__`; maps to `microblaze/le` or `microblaze/be`.
- **Dependencies/integration:** Produces `preconfigure`.
- **Risks/study notes:** Correct endian routing is foundational for selecting right sysdeps subtree.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/setjmp.S`
- **Purpose:** Implements `__sigsetjmp` core and macro-based generation for `setjmp`/`_setjmp`.
- **Key symbols/logic:** Saves `r1,r2,r13..r31`; optional `SAVEMASK`; tail-call to `__sigjmp_save` (PIC uses GOT indirect call).
- **Dependencies/integration:** Paired with `__longjmp.S`; wrappers `bsd-setjmp.S` and `bsd-_setjmp.S`.
- **Risks/study notes:** PIC path avoids PLT due to `r20` constraints; easy place for subtle calling-convention regressions.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/sfp-machine.h`
- **Purpose:** Soft-fp machine parameters and arithmetic macro selection.
- **Key config:** 32-bit word type definitions, multiply/divide meat macros, NaN policy macros, tininess mode.
- **Dependencies/integration:** Consumed by glibc soft-fp IEEE implementations selected via `Implies`.
- **Risks/study notes:** Numeric edge-case behavior (NaN choice, rounding/tininess) is ABI-visible and test-sensitive.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/sotruss-lib.c`
- **Purpose:** MicroBlaze-specific sotruss auditing hooks implementation.
- **Key symbols:** `la_microblaze_gnu_pltenter`, `la_microblaze_gnu_pltexit`; defines `HAVE_ARCH_PLTENTER/EXIT`.
- **Dependencies/integration:** Includes generic `elf/sotruss-lib.c`, wired by audit interfaces in loader.
- **Risks/study notes:** Trace output relies on correct register struct field mapping.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/stackinfo.h`
- **Purpose:** Declares stack growth and default stack protection policy.
- **Key config:** `_STACK_GROWS_DOWN 1`; `DEFAULT_STACK_PROT_PERMS` includes `PROT_EXEC`.
- **Dependencies/integration:** Used by stack allocation/protection setup logic.
- **Risks/study notes:** Executable-by-default stack is a security concern unless overridden by `PT_GNU_STACK`.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/start.S`
- **Purpose:** Program entry `_start` for libc startup on MicroBlaze.
- **Key logic/symbols:** Parses initial stack, derives argc/argv/envp, calls `__libc_start_main` (PLT/GOT path for shared), defines `__data_start`.
- **Dependencies/integration:** Front door into libc init; ABI contract with kernel stack layout.
- **Risks/study notes:** Startup register/stack protocol errors are fatal and hard to debug.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/sysdep.h`
- **Purpose:** MicroBlaze assembler syscall/function helper macros.
- **Key symbols/config:** `ENTRY/END`, `CALL_MCOUNT`, `PSEUDO`, `ret`, `JUMPTARGET`, label conventions.
- **Dependencies/integration:** Common header for many architecture asm files.
- **Risks/study notes:** Macro-level ABI and PIC/profiling branching make this a high-leverage, high-risk include.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/thread_pointer.h`
- **Purpose:** Defines inline thread pointer accessor.
- **Key symbol:** `__thread_pointer()` reads `r21`.
- **Dependencies/integration:** TLS/runtime code expects `r21` as thread register.
- **Risks/study notes:** Any kernel/toolchain disagreement on TP register would break TLS globally.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/tst-audit.h`
- **Purpose:** Test mapping header for rtld-audit entry/exit tests.
- **Key config:** Binds generic test names to `la_microblaze_gnu_pltenter/pltexit` and MicroBlaze reg structs.
- **Dependencies/integration:** Used by architecture-agnostic audit test framework.
- **Risks/study notes:** Mostly mechanical; catches ABI/name mismatches in audit hooks.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/tst-file-align.h`
- **Purpose:** Architecture-specific expected max file alignment for tests.
- **Key config:** `ALIGN 0x8000`.
- **Dependencies/integration:** Consumed by file-alignment test cases.
- **Risks/study notes:** If linker/page alignment policies change, tests need coordinated update.

### FILE: `sources/base-system/glibc/sysdeps/microblaze/utmp-size.h`
- **Purpose:** Declares expected struct sizes for compatibility tests/ABI checks.
- **Key config:** `UTMP_SIZE 384`, `LASTLOG_SIZE 292`.
- **Dependencies/integration:** Used by generic size-check machinery.
- **Risks/study notes:** ABI guardrails; size drift indicates packing/definition changes with compatibility impact.

