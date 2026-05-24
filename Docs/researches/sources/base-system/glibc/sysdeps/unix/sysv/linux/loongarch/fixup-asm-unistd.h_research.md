# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/fixup-asm-unistd.h

Source group: `group-003099-089cd13391e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/Implies`
- **Purpose:** Declares that this Linux/LoongArch sysdeps layer implies `loongarch/nptl` support.
- **Important symbols/config:** Single dependency line: `loongarch/nptl`.
- **Dependencies:** glibc sysdeps resolver.
- **Integration role:** Pulls in thread/NPTL architecture pieces automatically.
- **Risks/study notes:** Small but critical wiring file; wrong implication would silently select wrong thread backend.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/Makefile`
- **Purpose:** LoongArch-specific build rules and ABI variant gating.
- **Important symbols/config:** `abi-variants := ilp32s ilp32d lp64s lp64d`; per-ABI preprocessor conditions; `gen-as-const-headers += ucontext_i.sym`.
- **Dependencies:** Top-level glibc make logic, `default-abi` from configure.
- **Integration role:** Ensures only known ABI combinations build and generates ucontext offset constants.
- **Risks/study notes:** Misdetected `default-abi` fails hard; ABI condition macros must match compiler predefined macros exactly.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/clone.S`
- **Purpose:** Assembly wrapper for legacy `clone`.
- **Important symbols/config:** `__clone`, `__thread_start`, `__NR_clone`, `__NR_exit`, `__syscall_error`.
- **Dependencies:** LoongArch syscall ABI, stack alignment macros, errno path.
- **Integration role:** Bridges glibc `clone()` API (function+arg trampoline) to kernel syscall argument order.
- **Risks/study notes:** Manual stack/register shuffling is fragile; child path assumes saved fn/arg layout and correct alignment.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/clone3.S`
- **Purpose:** Assembly wrapper for `clone3`.
- **Important symbols/config:** `__clone3`, `__thread_start3`, `__NR_clone3`, `__NR_exit`.
- **Dependencies:** Kernel `clone3` ABI and cancellation/error glue.
- **Integration role:** Provides function-trampoline variant on top of `clone3(struct clone_args*, size, fn, arg)`.
- **Risks/study notes:** Relies on register state continuity for `a2/a3` into child trampoline; invalid argument handling only checks null pointers.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/configure`
- **Purpose:** Generated configure fragment implementing ABI detection and install dir selection.
- **Important symbols/config:** `arch_minimum_kernel`, `libc_cv_loongarch_int_abi`, `libc_cv_loongarch_float_abi`, `default-abi`, `libc_cv_slibdir`, `libc_cv_rtlddir`.
- **Dependencies:** Autoconf runtime tests via preprocessor output and grep.
- **Integration role:** Sets ABI-specific loader/lib paths and minimum kernel constraints.
- **Risks/study notes:** Generated file; edit `configure.ac` instead. `ilp32` bumps minimum kernel to `6.19.0`, which is a compatibility gate worth validating in distro policy.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/configure.ac`
- **Purpose:** Source autoconf logic for LoongArch ABI/dir setup.
- **Important symbols/config:** `AC_EGREP_CPP` tests for integer and float ABI; `LIBC_CONFIG_VAR([default-abi], ...)`; `LIBC_SLIBDIR_RTLDDIR(...)`.
- **Dependencies:** glibc autoconf macros and compiler predefined macros.
- **Integration role:** Canonical ABI detection logic feeding build-time and install-time path layout.
- **Risks/study notes:** ABI detection assumes macro patterns remain stable across toolchains.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/cpu-features.c`
- **Purpose:** Initializes runtime CPU feature state for LoongArch.
- **Important symbols/config:** `init_cpu_features`, `GLRO(dl_larch_cpu_features).hwcap`, tunable callback `set_hwcaps`, THP tunable default on LP64.
- **Dependencies:** loader globals (`dl_hwcap`), tunables framework.
- **Integration role:** Seeds hwcap data used by IFUNC/hwcaps decisions; sets ELF THP policy default.
- **Risks/study notes:** Tunable ordering matters; THP default override applies only if user didn’t preinitialize tunable.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/cpu-features.h`
- **Purpose:** Declares LoongArch CPU feature struct/access macros.
- **Important symbols/config:** `struct cpu_features { uint64_t hwcap; }`, `SUPPORT_UAL/LSX/LASX`, `RTLD_SUPPORT_*`.
- **Dependencies:** `sys/auxv.h`, loader readonly globals via `GLRO`.
- **Integration role:** Common feature test interface for libc/rtld codepaths.
- **Risks/study notes:** Only hwcap bitmask modeled; future feature expansion may need struct growth and ABI-safe handling.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/dl-cache.h`
- **Purpose:** LoongArch-specific dynamic loader cache flag checks and system dir expansion.
- **Important symbols/config:** `_DL_CACHE_DEFAULT_ID`, `_dl_cache_check_flags`, `add_system_dir` macro with `/lib64` and `/lib64/sf`.
- **Dependencies:** `ldconfig.h`, generic `dl-cache.h`, `add_dir`.
- **Integration role:** Filters cache entries by float ABI and broadens search roots for LoongArch libdir variants.
- **Risks/study notes:** Path rewriting macro is subtle; currently oriented to 64-bit dirs only.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/dl-procinfo.c`
- **Purpose:** Defines/declares `_dl_larch_cpu_features` storage depending on build mode.
- **Important symbols/config:** Conditional `PROCINFO_DECL`, `SHARED`, `IS_IN(ldconfig)` handling.
- **Dependencies:** Inclusion model of glibc loader build.
- **Integration role:** Provides central CPU feature object for rtld/libc access.
- **Risks/study notes:** Macro-driven multi-mode inclusion is easy to break with refactors.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/dl-sysdep.c`
- **Purpose:** LoongArch dynamic loader sysdep composition unit.
- **Important symbols/config:** Includes `cpu-tunables.c` before generic Linux `dl-sysdep.c`.
- **Dependencies:** `sysdeps/loongarch/cpu-tunables.c`, generic dl sysdep.
- **Integration role:** Injects LoongArch CPU tunable logic into rtld startup path.
- **Risks/study notes:** Include-order is intentional; moving includes can change init behavior.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/fixup-asm-unistd.h`
- **Purpose:** Normalizes syscall-number header exposure by removing legacy stat calls.
- **Important symbols/config:** `#undef __NR_fstat`, `#undef __NR_newfstatat`.
- **Dependencies:** Upstream `<asm/unistd.h>` definitions and generic stat dispatch code.
- **Integration role:** Forces glibc internals toward `statx` path on this arch.
- **Risks/study notes:** Requires kernel/userspace expectations aligned with `statx` availability.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/getcontext.S`
- **Purpose:** Saves current user context (`getcontext`).
- **Important symbols/config:** Saves preserved regs + PC; syscall `rt_sigprocmask(SIG_BLOCK, NULL, ...)`.
- **Dependencies:** `ucontext-macros.h`, generated offsets (`ucontext_i.h`), syscall error helper.
- **Integration role:** Part of ucontext API implementation used by cooperative context switching.
- **Risks/study notes:** Only intended preserved-state semantics; signal mask capture depends on syscall success.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/gettimeofday.c`
- **Purpose:** Enables LoongArch64 IFUNC path for `gettimeofday`, then includes generic Linux implementation.
- **Important symbols/config:** `USE_IFUNC_GETTIMEOFDAY` under `__loongarch64`.
- **Dependencies:** Generic `sysdeps/unix/sysv/linux/gettimeofday.c`.
- **Integration role:** Allows vDSO/optimized resolver selection on LoongArch64.
- **Risks/study notes:** 32-bit LoongArch path differs; test coverage should include both word sizes.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/ldd-rewrite.sed`
- **Purpose:** Rewrites `RTLDLIST` in `ldd` to include all LoongArch ABI loader names.
- **Important symbols/config:** sed regex emits `lp64d lp64s ilp32d ilp32s` loader variants.
- **Dependencies:** ldd script generation pipeline.
- **Integration role:** Ensures runtime linker probing for all ABI flavors.
- **Risks/study notes:** Dense regex/backrefs are hard to maintain; subtle breakage likely if loader naming changes.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/libc-start.c`
- **Purpose:** LoongArch override of libc startup for static (non-shared) path.
- **Important symbols/config:** `ARCH_INIT_CPU_FEATURES()` macro bound to `init_cpu_features`.
- **Dependencies:** `cpu-features.c`, `csu/libc-start.c`, PIE visibility handling.
- **Integration role:** Ensures CPU features initialized early during libc process bootstrap.
- **Risks/study notes:** Static PIE visibility pragmas are relocation-sensitive.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/localplt.data`
- **Purpose:** Arch-specific exceptions for local PLT checks.
- **Important symbols/config:** Allows PLT for `calloc/free/malloc/realloc`.
- **Dependencies:** `scripts/check-localplt.awk`.
- **Integration role:** Prevents false positives where interposition is required.
- **Risks/study notes:** Keep minimal; overly broad exemptions hide performance/security regressions.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/makecontext.c`
- **Purpose:** Builds a new user context (`makecontext`) with register/stack argument setup.
- **Important symbols/config:** `_Static_assert(LARCH_REG_NARGS == 8)`, sets `S1=func`, `S2=uc_link`, PC=`__start_context`.
- **Dependencies:** `ucontext_t` layout, varargs ABI, alignment mask `ALMASK`.
- **Integration role:** Companion to `setcontext/swapcontext` for cooperative coroutines.
- **Risks/study notes:** Stack argument placement and alignment are ABI-critical; large `argc` path needs careful testing.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/pointer_guard.h`
- **Purpose:** Pointer mangling/demangling macros for hardening.
- **Important symbols/config:** `PTR_MANGLE/PTR_DEMANGLE`, local guard (`__pointer_chk_guard_local`) vs global (`__pointer_chk_guard`), XOR scheme.
- **Dependencies:** rtld/libc/libpthread build context macros.
- **Integration role:** Protects stored code/data pointers against simple corruption/reuse attacks.
- **Risks/study notes:** XOR-only obfuscation is lightweight; correctness depends on consistent guard source per linkage mode.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/readelflib.c`
- **Purpose:** LoongArch ELF inspection for `ldconfig`-style processing.
- **Important symbols/config:** `SUPPORTED_ELF_FLAGS`, float ABI extraction from `e_flags`, clears `EF_LARCH_OBJABI_V1`.
- **Dependencies:** ELF headers/macros, generic `elf/readelflib.c` included for 32/64.
- **Integration role:** Validates candidate DSOs and tags cache flags with ABI compatibility.
- **Risks/study notes:** Rejects unknown flag combinations; toolchain flag drift can cause libraries to be ignored.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/setcontext.S`
- **Purpose:** Restores a context and transfers execution (`setcontext`), plus trampoline `__start_context`.
- **Important symbols/config:** Restores regs/PC from `ucontext`, applies `rt_sigprocmask(SIG_SETMASK, ...)`.
- **Dependencies:** `ucontext-macros.h`, syscall layer, `__setcontext`.
- **Integration role:** Core context-resume primitive used by coroutine/ucontext API.
- **Risks/study notes:** Assumes synchronous switching model; argument registers may be undefined unless context created via `makecontext`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/shlib-versions`
- **Purpose:** Maps LoongArch ABI variants to default GLIBC symbol baseline and dynamic loader soname.
- **Important symbols/config:** `DEFAULT GLIBC_2.44` for ilp32*; `GLIBC_2.36` for lp64*; `ld-linux-loongarch-*.so.1`.
- **Dependencies:** ABI macros `LOONGARCH_ABI_GRLEN/FRLEN`.
- **Integration role:** Controls ABI-specific loader naming and symbol version floor.
- **Risks/study notes:** Version-floor split implies ABI maturity differences; packaging/toolchain must match.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/sigcontextinfo.h`
- **Purpose:** Helper to read program counter from signal `ucontext`.
- **Important symbols/config:** `sigcontext_get_pc(const ucontext_t*) -> uc_mcontext.__pc`.
- **Dependencies:** `sys/ucontext.h`.
- **Integration role:** Used by generic signal/backtrace logic needing PC extraction.
- **Risks/study notes:** Thin wrapper; only valid as long as kernel ucontext layout field names stay consistent.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/swapcontext.S`
- **Purpose:** Saves current context and switches to another (`swapcontext`).
- **Important symbols/config:** Saves preserved regs/PC to `oucp`, sets mask via `rt_sigprocmask`, restores target context and jumps.
- **Dependencies:** `ucontext-macros.h`, syscall/error helpers.
- **Integration role:** Atomic save+switch primitive for user-level threading/coroutines.
- **Risks/study notes:** Error path returns via `__syscall_error`; correctness hinges on exact register ordering and stack handling.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/syscall_cancel.S`
- **Purpose:** Architecture-specific cancellable syscall wrapper.
- **Important symbols/config:** `__syscall_cancel_arch`, bounds markers `__syscall_cancel_arch_start/end`, `TCB_CANCELED_BITMASK`, fallback to `__syscall_do_cancel`.
- **Dependencies:** thread descriptor constants, pthread cancellation machinery.
- **Integration role:** Implements deferred-cancellation check around raw syscall issue.
- **Risks/study notes:** Must preserve calling convention used by higher-level cancellation stubs; wrong register shuffle breaks syscalls.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/sysdep.S`
- **Purpose:** Central syscall error handlers in assembly.
- **Important symbols/config:** `__syscall_error`, `__syscall_set_errno`, error range check `[-4095,-1]`, TLS errno storage.
- **Dependencies:** rtld/private errno mode, TLS model macros.
- **Integration role:** Shared tail for assembly syscall wrappers.
- **Risks/study notes:** Non-standard calling convention for `__syscall_set_errno` is easy to misuse.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/sysdep.h`
- **Purpose:** Main LoongArch Linux syscall/ABI macro layer for C and asm.
- **Important symbols/config:** `PSEUDO*` wrapper macros, `INTERNAL_SYSCALL0..7`, `SYS_ify`, vDSO symbol names/hash, time64 remaps on 32-bit, `HAVE_CLONE3_WRAPPER`.
- **Dependencies:** arch/base sysdep headers, TLS, kernel syscall numbers.
- **Integration role:** Foundation used by most low-level syscalls and inline syscall call sites.
- **Risks/study notes:** High blast radius; subtle macro or clobber mistakes can corrupt many APIs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/ucontext-macros.h`
- **Purpose:** Register save/restore offset macros for ucontext assembly routines.
- **Important symbols/config:** `SAVE_INT_REG`, `RESTORE_INT_REG`, forced 8-byte stride for `__gregs`.
- **Dependencies:** generated offsets (`ucontext_i.h`), asm load/store macros.
- **Integration role:** Shared correctness layer across `get/set/swapcontext` asm.
- **Risks/study notes:** Encodes assumption that `__gregs` elements are 64-bit on both la32/la64.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/ucontext_i.sym`
- **Purpose:** Symbol-offset specification used to generate constants header for assembly.
- **Important symbols/config:** offsets for `ucontext_t` fields (`UCONTEXT_*`, `MCONTEXT_*`, `STACK_*`), `_NSIG8`.
- **Dependencies:** `sys/ucontext.h`, glibc as-const generator.
- **Integration role:** Keeps assembly offset usage synchronized with C struct layout.
- **Risks/study notes:** Any struct layout drift must regenerate and rebuild; stale constants are catastrophic.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/vfork.S`
- **Purpose:** `vfork` wrapper implemented via `clone(CLONE_VM|CLONE_VFORK|SIGCHLD)`.
- **Important symbols/config:** `__vfork`, aliases `vfork` and `__libc_vfork`, syscall `__NR_clone`.
- **Dependencies:** syscall error handler.
- **Integration role:** Provides architecture-specific fast process creation semantics.
- **Risks/study notes:** Hardcoded flag literal `0x4111` depends on stable kernel flag values; symbolic constants would be clearer for audits.

