# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-linux-generic

Source group: `group-002204-2ab026bac9b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-ia64
- **Purpose:** Historical change log for IA-64 while it lived in `ports`; records migration into main `sysdeps` and ongoing cleanup/fixes up to Feb 2014.
- **Important symbols/config:** Frequent churn in `setjmp/longjmp` paths, `dl-*` loader/TLS macros (`ELF_PTR_TO_FDESC`, `GET_ADDR_*`), `kernel-features.h` `__ASSUME_*` gates, `nptl/lowlevellock.h` futex macros, and many `libm-test-ulps` updates.
- **Dependencies:** Tight coupling to Linux ABI headers (`bits/*`, `sys/ptrace.h`, `sigcontext`), NPTL abilists, dynamic loader internals, and architecture assembly stubs.
- **Integration role:** Shows how IA-64 was normalized to glibc mainline conventions (hidden defs, configure `.ac`, generated abilists, moved files from `elf/` splits, reduced local divergence).
- **Risks:** Very high risk around ABI-sensitive structs (`sigcontext`, ptrace/procfs types), hand-written asm offsets, and symbol version/abilist updates; historical include-path moves can break archaeology if old paths are assumed.
- **Study notes:** Treat this as migration evidence, not current behavior spec. For code tracing, prioritize final moved targets in `sysdeps/ia64` and `sysdeps/unix/sysv/linux/ia64`.

## sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-linux-generic
- **Purpose:** History of `linux/generic` syscall/header scaffolding in ports before it moved to main tree.
- **Important symbols/config:** `bits/typesizes.h` macro evolution (`__FSWORD_T_TYPE`, `__SYSCALL_{U,}LONG_TYPE`, `__OFF_T_MATCHES_OFF64_T`), `bits/fcntl.h` consolidation to `bits/fcntl-linux.h`, and `wordsize-32/syscalls.list` additions.
- **Dependencies:** Generic Linux syscall wrappers plus per-wordsize glue (`wordsize-32`), shared kernel UAPI constants, and header policy alignment with common `bits/*` implementations.
- **Integration role:** Acts as architecture-neutral substrate reused by ports; establishes baseline wrappers/headers later specialized by arch-specific sysdeps.
- **Risks:** Header layout and type-size macros are easy ABI footguns; stale assumptions about direct definitions (pre-include of `bits/fcntl-linux.h`) can cause duplicate/incorrect constants.
- **Study notes:** Use as provenance for why generic Linux headers centralize definitions; for modern behavior, inspect current `sysdeps/unix/sysv/linux/generic`.

## sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-m68k
- **Purpose:** Detailed evolution of m68k (including ColdFire vs m680x0 split) during ports era, then move to mainline in 2014.
- **Important symbols/config:** Heavy activity in `kernel-features.h` `__ASSUME_*`, m68k/ColdFire syscall/asm macros (`PCREL_OP`, `SYSCALL_ERROR_*`), NPTL low-level locking/futex macros, and extensive libm/FPU correctness + `libm-test-ulps` updates.
- **Dependencies:** Linux ABI headers (`bits/fcntl.h`, `bits/mman.h`, `siginfo`, `ucontext`), loader/trampoline code, TLS/NPTL internals, and architecture-specific assembly calling conventions.
- **Integration role:** Documents major port-hardening: ColdFire enablement, TLS/NPTL support, context switching, ABI list generation, and systematic cleanup for main-tree standards.
- **Risks:** High sensitivity in asm/CFI, signal/ucontext layouts, and floating-point environment behavior across CPU variants; copying code between ColdFire and m680x0 paths is error-prone.
- **Study notes:** When researching regressions, always identify sub-variant (`coldfire` vs `m680x0`) first; many changes are variant-conditional and not globally applicable.

## sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-microblaze
- **Purpose:** Tracks initial microblaze bring-up (large 2013 import) plus cleanup before upstream relocation in 2014.
- **Important symbols/config:** Bootstrapped nearly full arch stack (`dl-machine`, TLS, setjmp/longjmp, nptl, syscall stubs, abilists); later fixes include IPC wrapper include-source correction (alpha -> arm), redundant file removal, and lowlevellock macro return fixes.
- **Dependencies:** Reuse of generic/other-arch Linux wrappers (notably ARM for `msgctl/semctl/shmctl`), NPTL metadata, dynamic loader hooks, and architecture atomic/sysdep headers.
- **Integration role:** Represents transition from minimal/new port to maintainable glibc-first layout with generated abilists and normalized symbol visibility.
- **Risks:** New-port code has concentration risk in syscall ABI wrappers and loader/TLS paths; wrong borrowed include source (as seen in IPC fix) can silently skew ABI behavior.
- **Study notes:** Treat the March 2013 mass-add as baseline snapshot; subsequent entries identify immediate correctness fixes worth prioritizing in audit.

## sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-mips
- **Purpose:** Long, dense history of MIPS port maturation (ABIs, loader, atomics, NPTL, syscalls) up to move to mainline in 2014.
- **Important symbols/config:** Core themes include multi-ABI handling (`o32/n32/n64`), NaN2008 support (`_FPU_NAN2008`, loader sonames/cache IDs), `sysdep.h` syscall macro rewrites, `dl-lookup`/`dl-machine` evolution, and extensive abilist/symbol-version adjustments.
- **Dependencies:** Deep coupling to Linux kernel ABI quirks, MIPS ISA modes (including MIPS16), soft-fp/hard-fp variants, dynamic linker internals, and generated syscall tables.
- **Integration role:** Shows convergence from port-specific divergence to shared glibc mechanisms while preserving MIPS ABI complexity and runtime loader semantics.
- **Risks:** Extremely high regression risk in syscall restart/error conventions, symbol versioning, NaN encoding compatibility, and relocation logic; tiny macro changes can break one ABI variant only.
- **Study notes:** Any investigation must pin ABI + float mode + NaN mode first; otherwise conclusions from changelog entries are likely to be misapplied.

## sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-powerpc
- **Purpose:** History for soft-float PowerPC32 ports (`nofpu`, `soft-fp`, and 405/440/464/476 tuned dirs) before merge into main tree.
- **Important symbols/config:** `nofpu` fenv/libm behavior, `soft-fp/sfp-machine.h` exception semantics (`_FP_QNANNEGATEDP`, `FP_TRAPPING_EXCEPTIONS`), processor-specific string/memory asm routines, and nptl abilist growth.
- **Dependencies:** Linux PPC32 no-FPU context switching (`getcontext/setcontext/swapcontext`), soft-fp runtime support, platform detection (`dl-procinfo`), and arch-tuned memcpy/memset families.
- **Integration role:** Captures specialization for embedded soft-float PPC plus eventual directory migration to standard `sysdeps/powerpc*` hierarchy.
- **Risks:** Subtle correctness risk in simulated FP exception state, signal/context restore on no-FPU cores, and cacheline-tuned asm routines per CPU family.
- **Study notes:** Keep distinction between generic powerpc and `powerpc32/nofpu` paths; many entries are soft-float specific and should not be generalized to hard-float PPC.

