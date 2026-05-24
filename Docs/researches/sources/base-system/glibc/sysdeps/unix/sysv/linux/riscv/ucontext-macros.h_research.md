# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/ucontext-macros.h

Source group: `group-003164-6c9c454b7cd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/Implies`
- **Purpose:** Pulls in `riscv/nptl` sysdeps for this Linux/RISC-V layer.
- **Integration role:** Declares dependency ordering in glibc sysdeps resolution.
- **Risk:** If this implication is removed/misordered, threading/NPTL arch glue can silently regress.
- **Study note:** `Implies` files are build-graph metadata, not runtime code.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/Makefile`
- **Purpose:** RISC-V sysdeps build rules and ABI matrix wiring.
- **Important config/symbols:**  
  `sysdep_headers` adds `sys/cachectl.h`, `sys/hwprobe.h`; `sysdep_routines` adds `flush-icache`, `hwprobe`; `gen-as-const-headers += ucontext_i.sym`; ABI list `ilp32 ilp32d lp64 lp64d`; per-ABI preprocessor conditions.
- **Dependencies:** glibc subdir build (`misc`, `stdlib`), configure-provided `default-abi`.
- **Integration role:** Ensures arch-specific headers/routines compile and ABI-dispatch logic is validated early.
- **Risk:** Wrong `default-abi` hard-fails build (`$(error ...)`); wrong ABI condition can misroute multi-ABI installs.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/Versions`
- **Purpose:** Symbol version map for RISC-V Linux sysdeps.
- **Important symbols:** `_dl_var_init` (`GLIBC_PRIVATE`, loader internals), `__riscv_flush_icache` (`GLIBC_2.27`), `__riscv_hwprobe` (`GLIBC_2.40`).
- **Integration role:** Controls ABI compatibility and export visibility.
- **Risk:** Version mis-tagging breaks backward compatibility or symbol resolution across libc upgrades.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/clone.S`
- **Purpose:** `clone` wrapper plus child trampoline for function-style thread start.
- **Important symbols/flow:** `__clone`, `__thread_start`, weak alias `clone`; stack aligned with `ALMASK`; rejects null `fn`/`child_stack`; syscall via `__NR_clone`; child loads saved `fn`/arg from stack then `exit`.
- **Dependencies:** `sysdep.h`, `tls.h`, `tcb-offsets.h`, `__syscall_error`, kernel `clone`.
- **Integration role:** NPTL/process creation primitive with ABI-correct register shuffling.
- **Risks:** Subtle register/stack ABI breakage causes hard-to-debug crashes; child path assumes saved frame layout exactly.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/clone3.S`
- **Purpose:** `clone3` wrapper with user-space function trampoline semantics.
- **Important symbols/flow:** `__clone3`, `__thread_start_clone3`; validates `cl_args` and function pointer; syscall uses only kernel args (`a0`,`a1`); child path calls `a2(a3)` then exits.
- **Dependencies:** `sysdep.h`, `asm/errno.h`, `__syscall_error`, kernel `clone3`.
- **Integration role:** Modern clone API support (`HAVE_CLONE3_WRAPPER` in sysdep header).
- **Risks:** Relies on register preservation of function/arg across syscall return-to-child path; any calling convention mismatch is fatal.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/configure`
- **Purpose:** Generated autoconf script fragment for RISC-V ABI/kernel/layout detection.
- **Important config:** Detects integer ABI (`lp64` vs `ilp32`) and float ABI (`d` vs soft), sets `default-abi`, raises `arch_minimum_kernel` to `5.4.0` for `ilp32`, selects ABI-specific `slibdir`/`rtlddir`, sets `ldd_rewrite_script`.
- **Dependencies:** preprocessor probes, `EGREP_TRADITIONAL`, machine tuple.
- **Integration role:** Feeds make/config vars used by build/install/runtime loader path rules.
- **Risks:** Misdetection yields wrong loader/lib paths and broken runtime link behavior.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/configure.ac`
- **Purpose:** Source autoconf logic (upstream of generated `configure`).
- **Important config:** Same ABI probes and policy as `configure`; uses `LIBC_CONFIG_VAR`, `LIBC_SLIBDIR_RTLDDIR`.
- **Dependencies:** glibc autoconf macros and machine triplet.
- **Integration role:** Canonical maintainable config source; regenerated into `configure`.
- **Risk:** Edits must happen here, not in generated file, or changes are lost.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/dl-cache.h`
- **Purpose:** RISC-V-specific ld.so cache flag matching and directory expansion.
- **Important symbols/config:** `_DL_CACHE_DEFAULT_ID` keyed on float ABI; `_dl_cache_check_flags`; `add_system_dir(dir)` expands `/lib` roots to `/lib64/lp64[d]` and `/lib32/ilp32[d]`.
- **Dependencies:** `ldconfig.h`, generic `dl-cache.h`, `add_dir`.
- **Integration role:** Makes loader cache and path scanning ABI-aware across mixed directory conventions.
- **Risks:** Path rewrite logic is string-based; malformed/custom paths may be missed or over-expanded.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/flush-icache.c`
- **Purpose:** Implements `__riscv_flush_icache` via vDSO with syscall fallback.
- **Important symbols:** `dl_vdso_vsym("__vdso_flush_icache")`, fallback `INLINE_SYSCALL(riscv_flush_icache,...)`; IFUNC in shared builds, cached function pointer in static builds.
- **Dependencies:** `dl-vdso.h`, atomic ops, `sys/cachectl.h`, syscall headers.
- **Integration role:** Performance-sensitive instruction-cache maintenance API with emulator fallback.
- **Risks:** vDSO lookup/fallback correctness is critical for JIT/self-modifying code behavior.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/getcontext.S`
- **Purpose:** Saves preserved register/FPU state and signal mask into `ucontext_t`.
- **Important symbols:** `__getcontext`/`getcontext`; uses `SAVE_INT_REG`, `SAVE_FP_REG`; captures `rt_sigprocmask`.
- **Dependencies:** `ucontext-macros.h`, kernel `rt_sigprocmask`, `__syscall_error`.
- **Integration role:** User-level context switching/coroutines/signal machinery primitive.
- **Risks:** Incomplete register save would cause non-deterministic resume corruption.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/hwprobe.c`
- **Purpose:** Wrapper for RISC-V hardware feature probing syscall/vDSO path.
- **Important symbols:** `__riscv_hwprobe`; `INTERNAL_VSYSCALL(riscv_hwprobe, ...)`; returns `-r` to translate negative errno style to positive errno code.
- **Dependencies:** `sys/hwprobe.h`, `sysdep-vdso.h`, syscall layer.
- **Integration role:** Exposes CPU capability probing in libc-private/public plumbing.
- **Risks:** Return convention is easy to misuse if callers expect normal `-1/errno` libc semantics.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/kernel-features.h`
- **Purpose:** Kernel-version feature assumptions for this arch.
- **Important config:** Forces `__ASSUME_CLONE_BACKWARDS`; disables `__ASSUME_SET_ROBUST_LIST` before kernel 4.20.
- **Dependencies:** generic `kernel-features.h`, `__LINUX_KERNEL_VERSION`.
- **Integration role:** Compile-time feature gating for syscall/threading behavior.
- **Risk:** Incorrect assumptions can enable unsupported kernel paths and break at runtime.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/ldd-rewrite.sed`
- **Purpose:** Rewrites `RTLDLIST` to include all RISC-V ABI loader variants.
- **Important config:** Sed regex/backrefs generate lp64/lp64d/ilp32/ilp32d loader names from matched base.
- **Dependencies:** `ldd` script processing and install path conventions.
- **Integration role:** Makes `ldd` resolve/report ABI-specific dynamic linkers correctly.
- **Risks:** Dense regex is brittle and hard to maintain/debug.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/localplt.data`
- **Purpose:** Declares allowed PLT entries for local-PLT checking.
- **Important symbols:** `calloc`, `free`, `malloc`, `realloc`, optional `memset ?`.
- **Dependencies:** `scripts/check-localplt.awk`.
- **Integration role:** Prevents unexpected PLT indirections while whitelisting intentional interposable calls.
- **Risks:** Overly broad whitelist can hide performance/security-relevant regressions.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/makecontext.c`
- **Purpose:** Initializes `ucontext_t` for `makecontext` on RISC-V.
- **Important symbols/flow:** `__makecontext`; sets `REG_RA/S0=0` for trace termination; `S1=func`, `S2=uc_link`, `PC=__start_context`; populates `a0..a7` then stack args with alignment.
- **Dependencies:** `sys/ucontext.h`, varargs, `ALMASK`, `__start_context`.
- **Integration role:** Pairs with `setcontext`/`swapcontext` to run user functions on synthetic stacks.
- **Risks:** Argument/register/stack ABI mismatch leads to silent call corruption.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/readelflib.c`
- **Purpose:** RISC-V ELF inspection/filtering for loader/cache tooling.
- **Important symbols/config:** `process_elf_file`; sets `FLAG_ELF_LIBC6`; interprets `EF_RISCV_FLOAT_ABI_{SOFT,DOUBLE}`; rejects unsupported flags beyond `SUPPORTED_ELF_FLAGS`.
- **Dependencies:** generic `elf/readelflib.c` included twice for 32/64-bit handlers.
- **Integration role:** Ensures only ABI-compatible libraries are accepted/tagged.
- **Risks:** Strict flag filtering may reject future extension flags until explicitly supported.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/setcontext.S`
- **Purpose:** Restores context (`ucontext_t`) and resumes execution.
- **Important symbols/flow:** `__setcontext`, `setcontext`, `__start_context`; restores signal mask, FP state, preserved/int regs, jumps to saved PC.
- **Dependencies:** `ucontext-macros.h`, kernel `rt_sigprocmask`, `exit`.
- **Integration role:** Core resume path for user-space context API.
- **Risks:** Only intended for synchronous context switches; misuse in async contexts is unsafe.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/shlib-versions`
- **Purpose:** ABI-conditional dynamic loader soname and default symbol baseline.
- **Important config:**  
  RV64 (`lp64/lp64d`) default `GLIBC_2.27`; RV32 (`ilp32/ilp32d`) default `GLIBC_2.33`; loader names like `ld-linux-riscv64-lp64d.so.1`.
- **Dependencies:** `RISCV_ABI_XLEN`, `RISCV_ABI_FLEN`.
- **Integration role:** Drives installed loader naming and minimum symbol version contract.
- **Risk:** Wrong branch causes loader lookup failures across ABI variants.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/sigcontextinfo.h`
- **Purpose:** Tiny helper for signal-context PC extraction.
- **Important symbols:** `sigcontext_get_pc(const ucontext_t*)` returns `__gregs[REG_PC]`.
- **Dependencies:** `sys/ucontext.h`.
- **Integration role:** Used by signal/unwind/debug helpers needing program counter.
- **Risk:** Tightly coupled to `ucontext_t` layout and `REG_PC` definition.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/swapcontext.S`
- **Purpose:** Atomic-style save current context and switch to another.
- **Important symbols/flow:** `__swapcontext`/`swapcontext`; saves old regs/fp/sigmask into `oucp`, installs target sigmask from `ucp`, restores target state, jumps to target PC.
- **Dependencies:** `ucontext-macros.h`, `rt_sigprocmask`, `__syscall_error`.
- **Integration role:** Core cooperative context switching primitive.
- **Risks:** Similar ABI fragility as get/setcontext; signal mask ordering is critical for correctness.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/syscall.c`
- **Purpose:** Public variadic-like `syscall()` entry implementation for RISC-V.
- **Important symbols:** `INTERNAL_SYSCALL_NCS_CALL`; error detection via `INTERNAL_SYSCALL_ERROR_P`; delegates to `__syscall_error`.
- **Dependencies:** arch syscall macros in `sysdep.h`.
- **Integration role:** Generic escape hatch for direct syscalls from libc API.
- **Risk:** Depends on arch error-range conventions; mismatch would mis-handle return values.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/syscall_cancel.S`
- **Purpose:** Cancellation-aware syscall wrapper for pthread cancellation points.
- **Important symbols/flow:** `__syscall_cancel_arch`; checks `TCB_CANCELED_BITMASK`; if canceled calls `__syscall_do_cancel`; otherwise performs syscall with shifted arguments; exposes `__syscall_cancel_arch_start/end`.
- **Dependencies:** `descr-const.h`, TCB layout, NPTL cancel machinery.
- **Integration role:** Arch backend for cancellable libc syscalls.
- **Risks:** Incorrect register shuffling or cancel-bit interpretation can cause missed cancellation or wrong syscall args.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/sysconf.c`
- **Purpose:** RISC-V override for cache-related `sysconf` names using auxv.
- **Important symbols:** `__sysconf`; helpers parse cache geometry fields (`assoc` high 16 bits, `line` low 16 bits) from `AT_Lx_CACHEGEOMETRY`; fallback to generic Linux `sysconf`.
- **Dependencies:** `__getauxval2`, auxv `AT_L1/L2/L3_*` constants, generic `sysdeps/unix/sysv/linux/sysconf.c`.
- **Integration role:** Exposes per-level cache topology via standard POSIX interface.
- **Risks:** If auxv keys are absent, returns `-1` with `EINVAL`; callers must handle unsupported metrics.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/sysdep.S`
- **Purpose:** Central syscall error handlers in assembly.
- **Important symbols:** `__syscall_error`, `__syscall_set_errno`; validates negative range `[-4095,-1]`, stores errno via rtld-private or TLS path, returns `-1`.
- **Dependencies:** TLS model, `errno` symbol mapping, `sysdep.h` conventions.
- **Integration role:** Shared tail path for many assembly syscall wrappers.
- **Risks:** TLS/errno storage path bugs affect nearly all syscall error reporting.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/sysdep.h`
- **Purpose:** RISC-V syscall/ABI macro layer for both asm and C.
- **Important symbols/config:**  
  `SYS_ify`; RV32 time64 syscall remaps (`__NR_*_time64`); asm `PSEUDO*` wrappers; vDSO version/hash (`LINUX_4.15` RV64, `LINUX_5.4` RV32); `HAVE_CLONE3_WRAPPER`; `HAVE_RISCV_HWPROBE`; inline `internal_syscall0..7`; vector-reg clobber list under `__riscv_v`.
- **Dependencies:** generic linux sysdep headers, TLS, kernel syscall numbering.
- **Integration role:** Foundation for all arch syscall stubs and internal syscall invocations.
- **Risks:** This is high blast-radius code; small macro mistakes propagate across libc syscall behavior/perf.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/ucontext-macros.h`
- **Purpose:** Shared save/restore macros and offsets for ucontext assembly routines.
- **Important symbols:** `MCONTEXT_FSR`, `SAVE/RESTORE_{FP,INT}_REG`, CFI variants.
- **Dependencies:** `ucontext_i.h` generated constants, `sysdep.h`, `sys/asm.h`.
- **Integration role:** Keeps `getcontext/setcontext/swapcontext` implementations consistent.
- **Risk:** Offset drift vs actual struct layout would break all context APIs.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/ucontext_i.sym`
- **Purpose:** Defines generated constants/offsets for assembly from C types.
- **Important symbols:** `_NSIG8`, `UCONTEXT_*`, `STACK_*`, `MCONTEXT_{GREGS,FPREGS}`, `UCONTEXT_SIZE`.
- **Dependencies:** `sys/ucontext.h`, `signal.h`, `offsetof`.
- **Integration role:** Build-time bridge preventing hardcoded offset divergence.
- **Risk:** If generation step is skipped/stale, assembly code may target wrong offsets.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/vfork.S`
- **Purpose:** Implements `vfork` as `clone(CLONE_VFORK|CLONE_VM|SIGCHLD, sp)`.
- **Important symbols:** `__libc_vfork`, aliases `vfork`, `__vfork`; syscall `__NR_clone`; error path to `__syscall_error`.
- **Dependencies:** clone semantics, signal constants from `<asm/signal.h>`.
- **Integration role:** Lightweight process creation path consistent with Linux RISC-V clone ABI.
- **Risks:** `vfork` semantics are inherently fragile for callers; wrapper itself is thin and kernel-behavior dependent.

