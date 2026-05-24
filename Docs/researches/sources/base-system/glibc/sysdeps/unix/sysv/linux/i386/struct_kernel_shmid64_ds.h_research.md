# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/struct_kernel_shmid64_ds.h

Source group: `group-003094-ba19859eee91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/Implies`
- **Purpose:** Declares sysdeps inheritance for Linux i386.
- **Key config:** Pulls in `unix/sysv/linux/x86` plus `i386/nptl`.
- **Integration:** Determines which generic/arch layers are searched before this directory.
- **Risk:** Wrong ordering here silently changes which implementations/macros win.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/Makefile`
- **Purpose:** i386-specific build wiring by subdir.
- **Key config:** `default-abi := 32`; adds routines like `ioperm`, `iopl`, `vm86`, `libc-do-syscall*`, `divdi3`, `sysdep`.
- **Integration:** Injects arch files into `misc/io/stdlib/csu/rt` builds and test `tst-bz21269`.
- **Risk:** Subdir-conditional entries are easy to miss; missing a routine can break link/runtime paths.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/Versions`
- **Purpose:** Symbol version script fragment for i386 Linux libc exports.
- **Key symbols:** `ioperm/iopl/vm86`, `modify_ldt`, `*stat64` family, private `__modify_ldt`, `__uname`.
- **Integration:** Governs ABI compatibility and symbol version placement.
- **Risk:** Moving symbols between versions is ABI-breaking.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/____longjmp_chk.S`
- **Purpose:** Fortified checked longjmp implementation.
- **Key logic:** Demangles saved SP/PC (`PTR_DEMANGLE`), validates stack direction/altstack bounds, calls `__fortify_fail` on unsafe jump.
- **Dependencies:** `pointer_guard.h`, `jmpbuf-offsets.h`, `__NR_sigaltstack`, probe macros.
- **Integration:** Backend for `__longjmp_chk`; hardening path for `_FORTIFY_SOURCE`.
- **Risk:** Very sensitive to ABI/jmp_buf offsets and CFI correctness.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/arch-syscall.h`
- **Purpose:** Auto-generated syscall number table (`__NR_*`) for i386.
- **Integration:** Canonical numeric source for wrappers/macros in this sysdeps tree.
- **Risk:** Drift vs kernel UAPI causes wrong syscall dispatch; regeneration discipline matters.
- **Study note:** Includes modern syscalls/time64 variants and legacy entries simultaneously.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/brk.c`
- **Purpose:** i386 wrapper selection for `brk`.
- **Key config:** Disables sysenter in `BUILD_PIE_DEFAULT` static PIE startup.
- **Integration:** Includes shared Linux `brk.c` with i386 override macro.
- **Risk:** Startup path must avoid unavailable `%gs:SYSINFO_OFFSET` access.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/c++-types.data`
- **Purpose:** ABI type-signature map used for C++ tests/compat checks.
- **Key content:** Encodes typedef layouts (`size_t`, `off_t`, pthread types, etc.) as compact signatures.
- **Integration:** Guards ABI/type stability across toolchains/architectures.
- **Risk:** Any mismatch indicates ABI drift.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/clone.S`
- **Purpose:** i386 `clone` wrapper that starts child at user function.
- **Key logic:** Validates `fn`/`stack`, builds child stack frame/alignment, performs syscall, child calls `fn(arg)` then `exit`.
- **Dependencies:** syscall ABI registers, `SYS_ify`, CFI handling.
- **Integration:** Core threading/process primitive for legacy `clone` path.
- **Risk:** Stack alignment/unwind boundaries are delicate.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/clone3.S`
- **Purpose:** i386 `clone3` wrapper with user callback trampoline.
- **Key logic:** Validates `cl_args` and `func`, preserves regs over syscall, child aligns stack and calls callback then exits.
- **Integration:** Newer clone API support with arch-specific call convention adaptation.
- **Risk:** Requires precise preserved-register assumptions and child/parent split handling.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/configure`
- **Purpose:** Generated configure fragment.
- **Key config:** Forces `libc_cv_gcc_unwind_find_fde=yes`.
- **Integration:** Build-time feature cache for i386 unwind behavior.
- **Risk:** Manual edits lost (generated file).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/configure.ac`
- **Purpose:** Source autoconf fragment producing above configure cache setting.
- **Integration:** Keeps i386 unwind expectation stable at configure time.
- **Risk:** Wrong value impacts unwind-dependent features.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/dl-sysdep.h`
- **Purpose:** Dynamic linker i386 syscall entry policy.
- **Key config:** `NEED_DL_SYSINFO=1`; defines default `_dl_sysinfo_int80` stub.
- **Integration:** Lets rtld choose between AT_SYSINFO/vDSO vs int80 fallback.
- **Risk:** Early-loader environment constraints; wrong default can break startup.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/dl-writev.h`
- **Purpose:** i386 rtld writev syscall behavior specialization.
- **Key config:** Disables sysenter for static PIE startup.
- **Integration:** Pulls generic Linux `dl-writev.h` with arch startup override.
- **Risk:** Same early `%gs` dependency hazard as other startup files.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/getcontext.S`
- **Purpose:** Save current `ucontext_t`.
- **Key logic:** Saves callee-saved regs/EIP/ESP/FS, FPU env, and signal mask via `sigprocmask`.
- **Dependencies:** offsets from `ucontext_i.h`, syscall ABI.
- **Integration:** Part of `ucontext` API set (`getcontext/makecontext/swapcontext/setcontext`).
- **Risk:** Deprecated API but still ABI-visible; small layout errors are catastrophic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/kernel-features.h`
- **Purpose:** Kernel-version feature gating overrides for i386.
- **Key config:** Undefines direct socket syscall assumptions before 4.3; SysV IPC direct syscall assumptions before 5.1; sets `__ASSUME_CLONE_BACKWARDS`.
- **Integration:** Controls wrapper fallback logic at compile-time.
- **Risk:** Wrong assumptions lead to ENOSYS/runtime regressions on older kernels.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/kernel_stat.h`
- **Purpose:** Defines kernel-visible `struct stat` translation shape for i386.
- **Key config:** Marks which stat/stat64 paths match kernel structs; padding and nsec capability flags.
- **Integration:** Used by xstat/stat conversion code paths.
- **Risk:** Layout mismatch corrupts metadata fields silently.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/ld.abilist`
- **Purpose:** Dynamic linker ABI export list for i386 `ld-linux.so.2`.
- **Key symbols:** `_r_debug`, `__tls_get_addr`, rseq metadata symbols.
- **Integration:** ABI contract for runtime linker object.
- **Risk:** Any unintended symbol change affects debuggers/loaders.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/ldconfig.h`
- **Purpose:** i386 inherits generic `ldconfig` config.
- **Integration:** No arch override beyond inclusion.
- **Risk:** Minimal; serves as explicit hook point.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libBrokenLocale.abilist`
- **Purpose:** ABI list for `libBrokenLocale`.
- **Key symbol:** `__ctype_get_mb_cur_max`.
- **Integration:** Preserves tiny compatibility surface.
- **Risk:** Removing symbol breaks legacy binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libanl.abilist`
- **Purpose:** ABI placeholder list for `libanl`.
- **Key symbol:** version placeholder only.
- **Integration:** Maintains historical SONAME/version presence.
- **Risk:** Mostly packaging/compat break risk.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libc-do-syscall-int80.S`
- **Purpose:** Static-PIE-safe six-arg syscall helper forcing `int $0x80`.
- **Key config:** `#ifndef SHARED`, `I386_USE_SYSENTER 0`, aliases implementation name.
- **Integration:** Alternate backend selected by `sysdep.h` for static libc units.
- **Risk:** Must stay in sync with main helper calling convention.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libc-do-syscall.S`
- **Purpose:** Out-of-line helper for 6-argument syscalls.
- **Key logic:** Saves/restores callee-saved regs; loads `%ebx/%edi/%ebp` from struct; executes `ENTER_KERNEL`.
- **Integration:** Supports inline `INTERNAL_SYSCALL(...,6,...)` macros in C.
- **Risk:** Register convention mismatch would break many wrappers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libc.abilist`
- **Purpose:** Massive exported libc symbol/version ABI manifest for i386.
- **Integration:** Ground truth for ABI compliance tests and symbol map generation checks.
- **Risk:** Any accidental removal/version move is severe ABI regression.
- **Study note:** Shows long-lived compatibility from `GLIBC_2.0` through modern tags and time64 additions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libc_malloc_debug.abilist`
- **Purpose:** ABI list for malloc-debug interfaces.
- **Key symbols:** hooks (`__malloc_hook` etc.), `mtrace/mcheck`, modern sized-free exports.
- **Integration:** Keeps debug allocator ABI stable even as internals evolve.
- **Risk:** Hook symbols are legacy but still compatibility-sensitive.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libc_sigaction.c`
- **Purpose:** i386-specific `sigaction` glue around generic Linux implementation.
- **Key logic:** `SET_SA_RESTORER`/`RESET_SA_RESTORER`; defines exact `__restore`/`__restore_rt` trampolines (`int $0x80` with strict instruction sequences).
- **Dependencies:** `ldsodefs.h`, `dl_sysinfo_dso`, kernel sigreturn syscalls.
- **Integration:** Crucial for signal return and debugger (GDB) trampoline recognition.
- **Risk:** Instruction/name changes can break backtracing and signal handling.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libdl.abilist`
- **Purpose:** ABI placeholders for `libdl`.
- **Integration:** Preserves historical version nodes.
- **Risk:** Mostly symbol-version continuity.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libm.abilist`
- **Purpose:** i386 math library ABI manifest across many versions/functions.
- **Integration:** Defines exported math surface and versioning (scalar, complex, TS 18661 families).
- **Risk:** Very high ABI sensitivity; large area increases accidental drift risk.
- **Study note:** Useful map of when each math family entered glibc.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libnsl.abilist`
- **Purpose:** ABI list for legacy NIS/YP/NIS+ `libnsl`.
- **Integration:** Keeps old network info service APIs available for compatibility.
- **Risk:** Legacy code paths; mostly stability/maintenance burden.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libpthread.abilist`
- **Purpose:** Placeholder-only ABI list for historical `libpthread` SONAME/version nodes.
- **Integration:** Important since pthread symbols moved into libc in newer glibc, but compatibility nodes remain.
- **Risk:** Version-node regressions affect old binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libresolv.abilist`
- **Purpose:** ABI manifest for resolver library exports.
- **Key symbols:** legacy resolver internals and newer `ns_*` APIs.
- **Integration:** Compatibility contract for DNS/resolver consumers.
- **Risk:** Internal-looking symbols are still ABI commitments.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/librt.abilist`
- **Purpose:** ABI placeholders for historical `librt`.
- **Integration:** Preserves version node continuity after libc integration changes.
- **Risk:** Mostly compatibility bookkeeping.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libthread_db.abilist`
- **Purpose:** ABI list for thread debugging library (`libthread_db`).
- **Integration:** Contract used by debuggers to inspect pthread state.
- **Risk:** Breakage impacts debugging tooling, not just app runtime.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/libutil.abilist`
- **Purpose:** Placeholder ABI for `libutil`.
- **Integration:** Maintains expected version symbol presence.
- **Risk:** Low complexity, high compatibility importance.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/localplt.data`
- **Purpose:** Local PLT policy expectations for i386.
- **Key config:** Documents `R_386_GLOB_DAT` expectations for specific symbols.
- **Integration:** Used by ABI/linker checks to enforce/allow relocation forms.
- **Risk:** Binutils behavior changes can invalidate assumptions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/makecontext.S`
- **Purpose:** Build a runnable context for `ucontext` API.
- **Key logic:** Sets target EIP/ESP, copies variadic args to new stack, installs exit trampoline that calls `__setcontext` or `exit`.
- **Dependencies:** `ucontext_i.h`, hidden jumps to libc internals.
- **Integration:** Completes coroutine-style user context creation.
- **Risk:** Stack math/alignment and PIC return-trampoline correctness are fragile.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/pointer_guard.h`
- **Purpose:** i386 pointer mangling/demangling policy.
- **Key logic:** XOR with thread `pointer_guard` from `%gs`, rotate by 9 bits (32-bit pointer case); rtld uses generic fallback early.
- **Integration:** Used by setjmp/longjmp and other hardened pointer storage.
- **Risk:** Any mismatch between mangle/demangle corrupts control flow.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/setcontext.S`
- **Purpose:** Restore a saved `ucontext_t`.
- **Key logic:** Sets signal mask, restores FPU env/FS/registers/stack, returns into saved EIP.
- **Dependencies:** `sigprocmask` syscall and `ucontext` offsets.
- **Integration:** Context switching counterpart to `getcontext`.
- **Risk:** Restoring execution state is highly sensitive; CFI boundaries intentionally split.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/shlib-versions`
- **Purpose:** Declares dynamic linker soname mapping.
- **Key config:** `ld=ld-linux.so.2`.
- **Integration:** Determines interpreter path embedded in linked binaries.
- **Risk:** Wrong value prevents executable startup.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/sigcontextinfo.h`
- **Purpose:** Helper to extract PC from `ucontext_t`.
- **Key symbol:** `sigcontext_get_pc` returns `gregs[REG_EIP]`.
- **Integration:** Used in signal-related generic code requiring arch-specific PC access.
- **Risk:** Depends on correct `ucontext_t`/`REG_EIP` definitions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/startup.h`
- **Purpose:** Startup-time syscall mechanism override for static libc main path.
- **Key config:** Forces `I386_USE_SYSENTER 0` before including next header.
- **Integration:** Protects earliest startup from unavailable vDSO/TLS-based entry.
- **Risk:** Critical for static startup reliability.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/struct_kernel_msqid64_ds.h`
- **Purpose:** i386-compatible kernel SysV message queue struct shape.
- **Key layout:** split high/low time fields, IPC perm + limits/pids/unused words.
- **Integration:** Used for `msgctl` ABI translation.
- **Risk:** Layout mismatch causes data corruption across kernel boundary.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/struct_kernel_semid64_ds.h`
- **Purpose:** i386-compatible kernel semaphore struct shape.
- **Key layout:** split time fields, `sem_nsems`, reserved slots.
- **Integration:** Used for `semctl` conversions.
- **Risk:** Same kernel/userspace struct ABI fragility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/struct_kernel_shmid64_ds.h`
- **Purpose:** i386-compatible kernel shared-memory struct shape.
- **Key layout:** split times, segment size/attach count/pids.
- **Integration:** Used in `shmctl` translation paths.
- **Risk:** Incorrect widths/padding break SysV IPC metadata handling.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/swapcontext.S`
- **Purpose:** Save current context and switch to another.
- **Key logic:** Saves regs/FS/FPU/sigmask to old context, installs new sigmask, restores new context state and returns there.
- **Integration:** Atomic-like user context switch primitive.
- **Risk:** Signal-mask and register restore order must remain exact.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/syscall.S`
- **Purpose:** Generic variadic `syscall(2)` implementation for i386.
- **Key logic:** Uses macro machinery to marshal up to 6 args, executes kernel entry, maps `-4095..-1` to error path.
- **Dependencies:** `sysdep.h` register/save macros.
- **Integration:** Fallback/raw syscall interface used by libc and apps.
- **Risk:** Central correctness point for raw syscall ABI behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/syscall_cancel.S`
- **Purpose:** Cancellable syscall entry for NPTL cancellation points.
- **Key logic:** Checks thread cancel bit, either jumps to `__syscall_do_cancel` or issues 6-arg `int $0x80`; exposes start/end labels for unwinding/cancel machinery.
- **Integration:** Bridges pthread cancellation semantics with low-level syscall path.
- **Risk:** Using vDSO is intentionally avoided due to PC-range expectations; changing this breaks cancellation unwinding.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/syscalls.list`
- **Purpose:** Declarative syscall-wrapper generation map for i386 quirks.
- **Key content:** 32-bit uid/gid syscall names (`*32`), special `modify_ldt`, `vm86` version aliases, personalities.
- **Integration:** Feeds build-time wrapper generation/version aliasing.
- **Risk:** Wrong alias/version annotations create ABI inconsistencies.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/sysdep.c`
- **Purpose:** Shared syscall error handler target.
- **Key symbol:** `__syscall_error(int error)` with `regparm(1)`; sets `errno` and returns `-1`.
- **Integration:** All asm syscall stubs branch here on kernel error range.
- **Risk:** Calling convention must match asm assumptions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/sysdep.h`
- **Purpose:** Core i386 Linux syscall ABI macro layer (asm and C).
- **Key config:** `SYS_ify`, `I386_USE_SYSENTER` selection, `ENTER_KERNEL`, push/pop arg marshalling macros, inline `INTERNAL_SYSCALL` families, out-of-line 6-arg helper contract.
- **Dependencies:** generic Linux/i386 sysdep headers, `dl-sysdep.h`, TLS offsets.
- **Integration:** Foundational header used by most wrappers in this directory.
- **Risk:** Highest-impact file; subtle macro changes can break many syscalls, PIC/non-PIC, static/shared, and cancellation behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/time64-compat.h`
- **Purpose:** Marks ABI mode for time64 support on non-default ABI.
- **Key config:** `#define TIME64_NON_DEFAULT`.
- **Integration:** Guides dual-ABI time symbol handling.
- **Risk:** Incorrect marking causes wrong symbol selection for time_t transitions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/tst-bz21269.c`
- **Purpose:** Regression test for i386 `sigaction` `sa_restorer` bug (BZ#21269).
- **Key logic:** Manipulates LDT/GDT (`modify_ldt`, `set_thread_area`) with a helper thread and futex sync to provoke synchronous fault path, validates signal trampoline behavior via `sigsetjmp/siglongjmp`.
- **Dependencies:** raw `syscall`, atomics, futex, thread/test support harness.
- **Integration:** Guards correctness of `libc_sigaction.c` restorer handling under segmentation edge cases.
- **Risk:** Architecture/kernel-specific and timing-sensitive; can be flaky on unsupported kernels/features.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/ucontext_i.sym`
- **Purpose:** Generates assembler constants/offsets for `ucontext_t` fields.
- **Key symbols:** `oEIP/oESP/oEBX/...`, signal mask offsets, stack/link offsets.
- **Integration:** Consumed by context-switch assembly files to avoid hardcoded struct offsets.
- **Risk:** Must stay synchronized with headers; mismatch breaks context APIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/i386/vfork.S`
- **Purpose:** i386 `vfork` syscall wrapper.
- **Key logic:** Pops return PC, performs `int $0x80`, restores return address and applies error-range check.
- **Integration:** Exports `vfork`, `__vfork`, and `__libc_vfork` aliases.
- **Risk:** Tiny hand-written sequence; CFI/return-address handling must remain exact.

