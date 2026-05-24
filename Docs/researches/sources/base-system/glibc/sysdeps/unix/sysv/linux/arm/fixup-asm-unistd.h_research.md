# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/fixup-asm-unistd.h

Source group: `group-003079-f46f7280996d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## group-003079-f46f7280996d Research Notes

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/Implies`
- **Purpose:** Declares sysdeps implication to include `arm/nptl` for this Linux/ARM branch.
- **Key symbols/config:** Single entry `arm/nptl`.
- **Dependencies/integration:** Pulls in NPTL threading/TLS behavior from ARM common NPTL layer.
- **Risks/study notes:** Tiny but critical for dependency graph; missing/incorrect implies can silently drop thread-related implementations.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/Makefile`
- **Purpose:** Subdir-specific build wiring for Linux/ARM objects, headers, tests, and ABI variants.
- **Key symbols/config:** Adds `aeabi_read_tp`, `libc-do-syscall`, `ioperm`, `sigrestorer`, `ucontext_i.sym`; enforces ABI set `soft hard`; thumb test override `-marm`.
- **Dependencies/integration:** Connects low-level syscall/TLS helper objects into `elf`, `rt`, `resolv`, `csu`, `nscd`, `nss`, etc.
- **Risks/study notes:** Cross-subdir object injection is easy to break; ABI-condition logic must match toolchain macros (`__ARM_PCS_VFP`) to avoid wrong multilib output.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/Versions`
- **Purpose:** Symbol version map for ARM Linux libc exports/private symbols.
- **Key symbols/config:** `GLIBC_2.4` I/O port APIs; `GLIBC_2.24` `recvmsg/sendmsg`; `GLIBC_PRIVATE` restorer/vDSO internals.
- **Dependencies/integration:** Works with `ioperm.c`, `libc_sigaction.c`, NPTL/vDSO users.
- **Risks/study notes:** Version-script mistakes are ABI breaks; private symbols are fragile internal contracts across libc/libpthread.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/____longjmp_chk.S`
- **Purpose:** Fortified `____longjmp_chk` with stack-frame validity checks before longjmp restore.
- **Key symbols/config:** `CALL_FAIL`, `CHECK_SP`, `longjmp_msg`, inclusion of `<__longjmp.S>`.
- **Dependencies/integration:** Uses `sigaltstack` syscall probe and `__fortify_fail`; integrates into FORTIFY runtime hardening.
- **Risks/study notes:** Assembly/CFI complexity is high; alt-stack boundary logic and PIC vs non-PIC paths are subtle and unwind-sensitive.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/aeabi_read_tp.S`
- **Purpose:** Implements `__aeabi_read_tp` TLS-pointer accessor for ARM EABI soft/hard runtime modes.
- **Key symbols/config:** `ARCH_HAS_HARD_TP`, thumb2 high-vector helper call, legacy kuser fallback.
- **Dependencies/integration:** Used by compiler-generated calls under `-mtp=soft`; tied to kernel/user helper ABI.
- **Risks/study notes:** Relies on old kuser helper address behavior on non-hard-TP paths; portability across hardened kernels is a known concern area.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/arch-syscall.h`
- **Purpose:** Auto-generated ARM syscall number table (`__NR_*`) consumed by syscall macros/wrappers.
- **Key symbols/config:** Large set including ARM-specific entries (`__NR_cacheflush`, `__NR_set_tls`) and time64 additions.
- **Dependencies/integration:** Used by `SYS_ify` in `sysdep.h` and generated/manual syscall wrappers.
- **Risks/study notes:** Generation drift vs kernel headers can cause silent mis-syscalls; needs periodic regeneration discipline.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/arm-features.h`
- **Purpose:** Linux/ARM extension of CPU feature probes.
- **Key symbols/config:** `ARM_HAVE_VFP` mapped to `GLRO(dl_hwcap) & HWCAP_ARM_VFP`.
- **Dependencies/integration:** Includes `ldsodefs.h` and then common ARM `arm-features.h`.
- **Risks/study notes:** Depends on dynamic loader hwcap initialization correctness; early-startup use must respect loader state.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/c++-types.data`
- **Purpose:** ABI type-signature map used by glibc C++ ABI checks/tools.
- **Key symbols/config:** Encodes typedef widths/signedness/manglings (`time_t:l`, `off_t:l`, etc.).
- **Dependencies/integration:** Supports ABI validation across builds/architectures.
- **Risks/study notes:** Any unintended type drift here indicates ABI break risk; especially watch 32-bit `time_t` transitions.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/clone.S`
- **Purpose:** ARM assembly wrapper for classic `clone` with child trampoline calling user function.
- **Key symbols/config:** Validates `fn`/`child_stack`; pushes `arg` and `fn` onto child stack; syscall then child `BLX(ip)` and `exit`.
- **Dependencies/integration:** Uses `SYS_ify(clone/exit)`, `__syscall_error`, and ABI register/stack rules.
- **Risks/study notes:** Stack alignment and argument marshalling are error-prone; unwind/cfi split parent-vs-child path is delicate.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/clone3.S`
- **Purpose:** ARM wrapper for `clone3` plus glibc-side function trampoline (`func(arg)`) in child.
- **Key symbols/config:** User API `(cl_args,size,func,arg)` vs kernel API `(cl_args,size)`.
- **Dependencies/integration:** Uses `SYS_ify(clone3/exit)`, error handling path shared style with clone wrapper.
- **Risks/study notes:** Newer syscall availability varies by kernel; wrapper assumes valid `clone_args` layout supplied by caller.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/dl-cache.h`
- **Purpose:** ARM-specific ld.so.cache flag compatibility logic for soft/hard-float transition.
- **Key symbols/config:** `_dl_cache_check_flags(flags)` accepts ABI-specific or unmarked `FLAG_ELF_LIBC6`.
- **Dependencies/integration:** Consumed by dynamic loader cache parsing (`ldconfig.h`, then generic `dl-cache.h`).
- **Risks/study notes:** Relaxed acceptance for unmarked binaries is compatibility-friendly but can hide packaging ABI mistakes.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/dl-machine.h`
- **Purpose:** Linux-specific extension for ARM dynamic relocation machinery.
- **Key symbols/config:** `CLEAR_CACHE(BEG,END)` via `INTERNAL_SYSCALL_CALL(cacheflush, ...)`.
- **Dependencies/integration:** Includes common ARM `sysdeps/arm/dl-machine.h`.
- **Risks/study notes:** Instruction-cache coherency is correctness-critical for reloc/JIT-like writes; syscall semantics must match kernel behavior.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/fixup-asm-unistd.h`
- **Purpose:** Normalizes irregular ARM kernel syscall names for glibc use.
- **Key symbols/config:** Defines `__NR_cacheflush` and `__NR_set_tls` from `__ARM_NR_*` when missing.
- **Dependencies/integration:** Used during syscall constant ingestion/generation.
- **Risks/study notes:** Typoed comment (“iregular”) is harmless; logic is important to avoid missing syscall IDs on variant headers.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/getcontext.S`
- **Purpose:** Saves execution context (`ucontext_t`) including GPRs, signal mask, and optional FP/iWMMXt state.
- **Key symbols/config:** Uses offsets from `ucontext_i.h`; probes hwcaps for VFP/iWMMXt save.
- **Dependencies/integration:** Calls `__sigprocmask`; shares conventions with `setcontext.S`/`swapcontext.S`/`makecontext.c`.
- **Risks/study notes:** Feature-conditional coprocessor save/restore paths are architecture-sensitive; mismatch with restore logic causes corruption.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/ioperm.c`
- **Purpose:** Compatibility stubs for x86-style port I/O APIs on ARM.
- **Key symbols/config:** `ioperm/iopl` return `ENOSYS`; `in*/out*` no-op/zero return; `compat_symbol` at `GLIBC_2.4`.
- **Dependencies/integration:** Linked only under `SHLIB_COMPAT(libc, GLIBC_2_4, GLIBC_2_30)`.
- **Risks/study notes:** Preserves ABI but functionality absent; callers relying on side effects may fail subtly after ignored `in/out`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/kernel-features.h`
- **Purpose:** ARM/Linux kernel capability assumptions and syscall-behavior quirks by kernel version.
- **Key symbols/config:** Undefines/defines `__ASSUME_*`, maps `__NR_fadvise64_64`, clone behavior, endian-specific SysV IPC mode quirk.
- **Dependencies/integration:** Extends generic `kernel-features.h`; drives conditional fast paths in libc.
- **Risks/study notes:** Wrong `__LINUX_KERNEL_VERSION` assumptions create runtime regressions on old kernels (notably futex/mlock2/copy_file_range).

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/kernel_stat.h`
- **Purpose:** Defines kernel-facing `struct kernel_stat` and conversion feature macros.
- **Key symbols/config:** 16-bit dev/padding layout, timespec fields, `STAT_*`/`XSTAT_*` compatibility flags.
- **Dependencies/integration:** Used by stat-family translation layers.
- **Risks/study notes:** Layout exactness is ABI-critical; any mismatch breaks stat data interpretation.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/ldsodefs.h`
- **Purpose:** ARM/Linux dynamic loader ELF header validation overrides, including float-ABI gating.
- **Key symbols/config:** `EXTRA_OSABI ELFOSABI_ARM_AEABI`, `VALID_FLOAT_ABI`, expanded `VALID_ELF_HEADER` and accepted OSABI set.
- **Dependencies/integration:** Overrides macros from generic `ldsodefs.h` for loader object acceptance.
- **Risks/study notes:** Overly strict checks break legacy binaries; overly lax checks may load incompatible hard/soft-float objects.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/libc-do-syscall.S`
- **Purpose:** Thumb-mode out-of-line syscall helper (`__libc_do_syscall`) preserving unwind correctness.
- **Key symbols/config:** Expects syscall number in `ip`, moves to `r7`, executes `swi 0x0`.
- **Dependencies/integration:** Called by `INTERNAL_SYSCALL_RAW` thumb C inline-asm path in `sysdep.h`.
- **Risks/study notes:** Exists specifically to avoid frame-pointer/register constraints in Thumb; removal breaks cancellation/unwinding reliability.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/libc_sigaction.c`
- **Purpose:** ARM-specific `sigaction` restorer handling glue before including generic Linux implementation.
- **Key symbols/config:** `SA_RESTORER`, `SET_SA_RESTORER`, `RESET_SA_RESTORER`, extern default restorer trampolines.
- **Dependencies/integration:** Couples with `sigrestorer.S`; then includes `sysdeps/unix/sysv/linux/libc_sigaction.c`.
- **Risks/study notes:** Restorer pointer/flag handling is kernel ABI-sensitive; mistakes can crash on signal return.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/localplt.data`
- **Purpose:** Declares allowed local PLT entries for ARM checks.
- **Key symbols/config:** `calloc/free/malloc/raise/realloc` in libc and `matherr` in libm.
- **Dependencies/integration:** Used by glibc PLT audit tooling/tests.
- **Risks/study notes:** Outdated entries can cause false positives/negatives in PLT hygiene tests.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/makecontext.c`
- **Purpose:** Builds a runnable user context stack/register frame for `makecontext`.
- **Key symbols/config:** `NREG_ARGS=4`; 8-byte stack alignment logic; sets `arm_pc`, `arm_sp`, `arm_lr=__startcontext`, `arm_r4=uc_link`.
- **Dependencies/integration:** Paired with `getcontext/setcontext/swapcontext` and `__startcontext` in `setcontext.S`.
- **Risks/study notes:** Variadic argument and alignment handling are easy bug sources; assumes int-sized argument ABI semantics.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/profil-counter.h`
- **Purpose:** Signal-handler hook for statistical profiling counter increments.
- **Key symbols/config:** `__profil_counter` calls `profil_count(sigcontext_get_pc(scp))`; compatibility export for old symbol.
- **Dependencies/integration:** Uses `sigcontextinfo.h` and `shlib-compat.h`.
- **Risks/study notes:** Explicit anti-sibcall asm barrier prevents context clobber; removing it risks corrupt signal frame behavior.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/readelflib.c`
- **Purpose:** ARM-aware library scanner logic for `ldconfig`/cache flagging across ELF32/ELF64.
- **Key symbols/config:** `process_elf_file` chooses parser by class; maps ARM EABI float flags to `FLAG_ARM_LIBHF/LIBSF`; AArch64 to `FLAG_AARCH64_LIB64`.
- **Dependencies/integration:** Includes generic `elf/readelflib.c` twice with macro renaming for 32/64.
- **Risks/study notes:** Transitional “unmarked object” handling is compatibility-critical; wrong flags lead to loader cache misselection.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/setcontext.S`
- **Purpose:** Restores full user context and transfers control; also provides `__startcontext` continuation helper.
- **Key symbols/config:** Restores VFP/iWMMXt conditionally, signal mask via `__sigprocmask`, then GPR/SP/LR/PC reload.
- **Dependencies/integration:** Symmetric counterpart to `getcontext.S`; used by `makecontext` and `swapcontext`.
- **Risks/study notes:** Register restore ordering and Thumb/ARM mode interaction are fragile; any offset drift from `ucontext_i.h` is catastrophic.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/shlib-versions`
- **Purpose:** Defines default symbol baseline and runtime linker soname per float ABI.
- **Key symbols/config:** `DEFAULT GLIBC_2.4`; hard-float uses `ld-linux-armhf.so.3`, soft-float uses `ld-linux.so.3`.
- **Dependencies/integration:** Build-time selection tied to `HAVE_ARM_PCS_VFP`.
- **Risks/study notes:** Wrong loader name breaks process startup entirely for that ABI.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/sigcontextinfo.h`
- **Purpose:** Minimal accessor helper extracting PC from ARM `ucontext_t`.
- **Key symbols/config:** `sigcontext_get_pc(ctx) -> ctx->uc_mcontext.arm_pc`.
- **Dependencies/integration:** Consumed by profiling/signal instrumentation paths.
- **Risks/study notes:** Very small but architecture-field-name dependent; struct changes would ripple.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/sigrestorer.S`
- **Purpose:** Provides default signal restorer trampolines for non-RT and RT sigreturn paths with unwind metadata.
- **Key symbols/config:** `__default_sa_restorer`, `__default_rt_sa_restorer`, custom CFI macros, offsets 32/160.
- **Dependencies/integration:** Used by `libc_sigaction.c` when app does not supply `SA_RESTORER`.
- **Risks/study notes:** Signal frame/unwind annotations are tricky; wrong offsets can break debuggers/unwinding and signal returns.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/single-thread.h`
- **Purpose:** Selects global-variable based single-thread detection mode.
- **Key symbols/config:** `#define SINGLE_THREAD_BY_GLOBAL`.
- **Dependencies/integration:** Defers to next `single-thread.h` implementation.
- **Risks/study notes:** Affects fast-path checks across libc; correctness depends on synchronized global state updates.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/swapcontext.S`
- **Purpose:** Implements `swapcontext` by saving current context then activating target context.
- **Key symbols/config:** Calls `__getcontext`, patches saved LR/PC/SP, jumps to `__setcontext`.
- **Dependencies/integration:** Directly coupled with `getcontext`/`setcontext` layout semantics.
- **Risks/study notes:** Relies on `__getcontext` return convention (`0` on initial save); any convention drift breaks coroutine-like flows.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/syscall.S`
- **Purpose:** Variadic `syscall()` entry for ARM EABI register convention.
- **Key symbols/config:** Moves syscall number to `r7`, shuffles args incl. stack-loaded extras, checks `-4095..-1` error range.
- **Dependencies/integration:** Uses `syscall_error` path from sysdep framework.
- **Risks/study notes:** Explicitly warns unreliable with 64-bit args; callers using mixed-width varargs are a known pitfall.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/syscall_cancel.S`
- **Purpose:** Architecture-specific cancellable syscall entry for pthread cancellation points.
- **Key symbols/config:** `__syscall_cancel_arch_start/end` markers; checks `TCB_CANCELED_BITMASK`; 6-arg syscall issue.
- **Dependencies/integration:** Works with NPTL cancellation machinery and `__syscall_do_cancel`.
- **Risks/study notes:** Start/end labels are ABI for async-cancel window handling; changing them can break cancellation correctness.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/syscalls.list`
- **Purpose:** Table for generating syscall wrappers/aliases with ARM-specific syscall names.
- **Key symbols/config:** Maps legacy `*32` syscalls and direct socket syscalls; includes calling signatures.
- **Dependencies/integration:** Input to glibc syscall stub generation pipeline.
- **Risks/study notes:** Signature/name mismatches lead to wrong wrapper prototypes or runtime argument corruption.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/sysdep.S`
- **Purpose:** ARM/Linux syscall error trampoline implementation.
- **Key symbols/config:** `__syscall_error` negates `r0` then includes common Unix ARM error-setting tail.
- **Dependencies/integration:** Backend for assembly `PSEUDO` stubs when `SYSCALL_ERROR_HANDLER` is external.
- **Risks/study notes:** Small but central to errno behavior; incorrect negation/error path breaks all syscall wrappers.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/sysdep.h`
- **Purpose:** Core ARM/Linux syscall/TLS/vDSO macro layer for both C and assembly.
- **Key symbols/config:** `SYS_ify`, `PSEUDO*` macros, `DO_CALL/DOARGS/UNDOARGS`, thumb `INTERNAL_SYSCALL_RAW` via `__libc_do_syscall`, `GET_TLS`, vDSO names, clone3 wrapper flag.
- **Dependencies/integration:** Foundational include used by most ARM syscall and low-level runtime code.
- **Risks/study notes:** Highest integration risk file; macro changes have broad blast radius across calling convention, unwinding, cancellation, and error semantics.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/time64-compat.h`
- **Purpose:** Marks ARM ABI mode where 64-bit time support is non-default compatibility path.
- **Key symbols/config:** `#define TIME64_NON_DEFAULT`.
- **Dependencies/integration:** Used by time ABI compatibility selection in generic code.
- **Risks/study notes:** Signals transitional ABI behavior; important when auditing Y2038/time_t migration paths on 32-bit ARM.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/tls.h`
- **Purpose:** Linux/ARM TLS initialization glue on top of common ARM NPTL TLS definitions.
- **Key symbols/config:** `TLS_INIT_TP(tcbp)` issues `set_tls` syscall via `INTERNAL_SYSCALL_CALL`.
- **Dependencies/integration:** Includes `sysdeps/arm/nptl/tls.h` and `sysdep.h`; used in thread startup.
- **Risks/study notes:** Early-init path must avoid errno reliance; failure semantics here directly affect thread creation stability.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/ucontext_i.sym`
- **Purpose:** Generates assembler constants for `ucontext_t/mcontext_t` field offsets and signal constants.
- **Key symbols/config:** `UCONTEXT_*`, `MCONTEXT_*`, `SIG_BLOCK`, `SIG_SETMASK`.
- **Dependencies/integration:** Consumed by context assembly files (`getcontext/setcontext/swapcontext`).
- **Risks/study notes:** Must stay synchronized with `<sys/ucontext.h>` layout; stale generated offsets cause silent memory/register corruption.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/vfork.S`
- **Purpose:** ARM `vfork` wrapper with special handling for shared parent/child stack during syscall prologue.
- **Key symbols/config:** Saves `r7` in `ip` to avoid stack-shared corruption; syscall then standard error test.
- **Dependencies/integration:** Uses `SYS_ify(vfork)`, `SYSCALL_ERROR`, and aliases `vfork/__libc_vfork`.
- **Risks/study notes:** Comment documents real race/corruption hazard with default DO_CALL push; this custom path is easy to regress if refactored.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/xstatver.h`
- **Purpose:** Defines ARM/Linux compatibility version constants for `xstat`/`xmknod` interfaces.
- **Key symbols/config:** `_STAT_VER_*`, `_MKNOD_VER_*`, defaults to Linux variants.
- **Dependencies/integration:** Used by compatibility wrappers dispatching struct-stat/mknod ABI versions.
- **Risks/study notes:** Version constants are ABI contracts; wrong defaults can break old binaries’ struct translation paths.

