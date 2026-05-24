# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-aarch64

Source group: `group-002203-a4297b2276c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-aarch64`
- **Purpose:** Historical record of AArch64 port bring-up in `ports/` (2012–2014) before migration into main `sysdeps`.
- **Important symbols/config:** `PTR_MANGLE/PTR_DEMANGLE`, `LDST_PCREL/LDST_GLOBAL`, `elf_machine_rela`, `R_AARCH64_IRELATIVE`, `ELF_MACHINE_IRELA`, `FUTEX_*_REQUEUE_PI`, `ld-linux-aarch64_be.so.1`, ABI variant knobs in Linux `Makefile`.
- **Dependencies:** Heavy coupling to Linux syscall glue (`sysdep.h`, `clone.S`, `ioctl.S`), dynamic loader (`dl-machine.h`, `dl-irel.h`, `dl-trampoline.S`), NPTL low-level locks, and libm/fenv soft-fp paths.
- **Integration role:** Shows initial architecture enablement, then hardening for unwinding/CFI, IFUNC relocation handling, big-endian LP64 runtime loader naming, and ABI list/test data stabilization.
- **Risks:** Many changes are ABI- and loader-critical; regressions here would affect startup, TLS, setjmp/longjmp safety, cancellation/futex behavior, and symbol-version compatibility.
- **Study notes:** Treat as migration-era archaeology; for current behavior, follow top-level ChangeLog and current `sysdeps/aarch64` files post-2014 move.

## `sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-aix`
- **Purpose:** Short history of AIX port while in `ports/`; explicitly notes port removal.
- **Important symbols/config:** `_JMPBUF_UNWINDS` demangling contract, `bits/setjmp.h`, PowerPC `memset.c` divergence.
- **Dependencies:** Setjmp/unwind ABI and arch-specific string/memory routines.
- **Integration role:** Mostly maintenance fixes before complete deletion (`2011-11-29`).
- **Risks:** Low direct runtime relevance now; only useful for understanding past unwind ABI conventions.
- **Study notes:** Do not treat as active implementation guidance; AIX code path was removed.

## `sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-alpha`
- **Purpose:** Long-form history of Alpha port evolution, cleanup, and eventual move from `ports/` to core tree.
- **Important symbols/config:** `PTR_MANGLE/PTR_DEMANGLE`, `SYSCALL_ERROR_HANDLER` macro family, `skip_ifunc` loader changes, `__ASSUME_*` kernel feature toggles, NPTL `lowlevellock.h`, `lib*.abilist`, `TLS_*` macros.
- **Dependencies:** Linux syscall ABI wrappers, dynamic loader relocation paths, libm/fenv soft/hard FP code, NPTL threading primitives, symbol version scripts.
- **Integration role:** Captures shift from arch-local duplicated code to shared includes, IFUNC and TLS maturation, ABI list management, and syscall/kernel-assumption normalization.
- **Risks:** High historical risk surface in syscall/error paths, lock primitives, and loader relocations; subtle changes can break threading, cancellation, or ABI compatibility.
- **Study notes:** Useful for tracing why Alpha differs from generic paths; especially valuable when debugging inherited wrappers (`msgctl/semctl/shmctl`) and kernel-feature assumptions.

## `sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-am33`
- **Purpose:** Lifecycle log for AM33 Linux port from initial import to complete removal.
- **Important symbols/config:** `sysdep.h` syscall macro framework (`INTERNAL_SYSCALL*`, `PSEUDO*`), setjmp/jmpbuf offset split (`jmpbuf-offsets.h`, `jmpbuf-unwind.h`), fenv/tininess updates, `arch_minimum_kernel`.
- **Dependencies:** Linux syscall stubs, dynamic loader machine file, FPU exception environment implementation, old linuxthreads/nptl glue.
- **Integration role:** Documents early port construction, incremental correctness/cleanup, and final deletion (`2014-02-08`).
- **Risks:** Historical only; main risk is misreading removed-port behavior as current glibc policy.
- **Study notes:** Good reference for how deprecated ports were staged, modernized minimally, then retired.

## `sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-arm`
- **Purpose:** Extensive ARM port history covering old ABI to EABI convergence, loader/TLS work, syscall ABI shaping, and performance/multiarch evolution.
- **Important symbols/config:** `PTR_MANGLE`, `GET_TLS`, `BLX/BX` abstraction macros, `PC_OFS`, `LDST_PCREL`, `ARM_*` feature macros, `default-abi.make`, `HWCAP_*`, IFUNC relocation hooks, `libc-do-syscall.S`.
- **Dependencies:** Strong ties among `sysdep.h` asm macro layer, Linux syscall stubs, dynamic linker (`dl-machine`, `dl-tlsdesc`), NPTL low-level lock/cancel paths, EABI support files, and multiarch memcpy IFUNC dispatch.
- **Integration role:** Core record of ARM becoming first-class in-tree: EABI unification, removal of obsolete old-ABI branches, TLS/IFUNC enablement, futex/private lock semantics, and symbol/ABI bookkeeping.
- **Risks:** Very high sensitivity in assembler macros and loader code; tiny changes affect unwind correctness, syscall calling convention, TLS, and hard/soft-float ABI interoperability.
- **Study notes:** Use this log to understand design intent behind ARM macro indirection and why many files were moved/flattened during EABI consolidation (notably around 2012–2013).

## `sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-cris`
- **Purpose:** Brief record for CRIS port presence in `ports/`, then removal.
- **Important symbols/config:** `dl-machine.h` IFUNC skip parameter update, `_JMPBUF_UNWINDS` demangle signature, minimal `fcntl` constant sync.
- **Dependencies:** Dynamic loader relocation path and setjmp ABI plumbing.
- **Integration role:** Mostly administrative maintenance before deletion (`2012-02-21`).
- **Risks:** No active runtime impact in current tree; historical reference only.
- **Study notes:** Keep as a minimal example of deprecated-port maintenance trajectory.

## `sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-hppa`
- **Purpose:** Detailed PA-RISC (hppa) port maturation log: loader/fptr model, TLS/NPTL integration, syscall/asm correctness, and later cleanup.
- **Important symbols/config:** Function descriptor path (`dl-fptr.c/.h`), `dl-machine.h` relocation handling, `PTR_MANGLE`, `TLS_DTV_UNALLOCATED`, `TLS_TCB_AT_TP`, futex/lock macros (`FUTEX_*`, `lll_*`), CFI/unwind annotations in `sysdep.h`.
- **Dependencies:** Tight coupling of HPPA ABI mechanics (plabel/fdesc), Linux syscalls, NPTL lock/cancel internals, fenv/libm routines, and loader startup trampolines.
- **Integration role:** Shows transition from linuxthreads to NPTL, correction of low-level lock semantics, strengthening unwind metadata, and eventual port graduation from add-on conventions.
- **Risks:** Loader + lock + asm stack discipline changes are high-risk; errors can cause early process crashes, deadlocks, or unwinder breakage.
- **Study notes:** Prioritize studying `dl-machine`/`dl-fptr` and NPTL `lowlevellock` evolution together; hppa behavior is highly architecture-specific and less transferable from generic code paths.

