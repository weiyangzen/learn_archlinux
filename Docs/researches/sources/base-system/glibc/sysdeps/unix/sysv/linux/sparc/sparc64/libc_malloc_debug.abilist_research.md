# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libc_malloc_debug.abilist

Source group: `group-003197-bc9ce918b98f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/Implies`
- **Purpose:** Pulls in the generic Linux 64-bit sysdeps layer for sparc64.
- **Key config:** `unix/sysv/linux/wordsize-64`.
- **Dependencies/role:** Establishes baseline ABI/word-size behavior before sparc64 overrides.
- **Risks/study notes:** Misordering in sysdeps resolution can silently select wrong implementations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/Makefile`
- **Purpose:** sparc64-specific build/link flags and conditional routines.
- **Key config:** `default-abi := 64`, `-fcall-used-g6`, linker `-melf64_sparc`, `__start_context` in `stdlib`, conform xfail for bug 23821.
- **Dependencies/role:** Hooks architecture policy into glibc subdir builds.
- **Risks/study notes:** Register-usage flag (`g6`) is ABI-sensitive; conform xfail can mask regressions if bug fixed upstream.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/Versions`
- **Purpose:** Symbol version script additions for sparc64 libc.
- **Key symbols:** EH helpers (`__register_frame*`, `__deregister_frame`, `__frame_state_for`), `wordexp` at `GLIBC_2.2.2`.
- **Dependencies/role:** Drives exported ABI/version tags.
- **Risks/study notes:** Version tag mistakes are ABI breaks; compare with `.abilist` consistency.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/____longjmp_chk.S`
- **Purpose:** FORTIFY checked longjmp implementation using sparc64 context traps.
- **Key symbols/config:** `____longjmp_chk`, stack-frame safety check, `__fortify_fail`, trap `ta 0x6f`, `sigaltstack` probe.
- **Dependencies/role:** Uses `jmp_buf` layout offsets and sparc stack-bias/window semantics.
- **Risks/study notes:** Hardcoded offsets and stack-bias assumptions are fragile; security-critical path for invalid longjmp detection.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/__longjmp.S`
- **Purpose:** Placeholder noting no separate `__longjmp` body needed.
- **Key symbols:** Delegated to context-based longjmp path.
- **Dependencies/role:** Avoids duplicate implementation.
- **Risks/study notes:** Alias/visibility must still be satisfied elsewhere (`longjmp.S`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/__start_context.S`
- **Purpose:** Trampoline when a `makecontext` target function returns.
- **Key symbols:** `__start_context`, calls `__setcontext` with `uc_link`, otherwise `exit(0)`.
- **Dependencies/role:** Runtime glue for ucontext lifecycle.
- **Risks/study notes:** Wrong calling convention here breaks coroutine-style context chains.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/arch-syscall.h`
- **Purpose:** Auto-generated sparc64 syscall number map.
- **Key config:** `__NR_*` constants including modern syscalls (`openat2`, `mseal`, etc.).
- **Dependencies/role:** Consumed by syscall wrappers/macros.
- **Risks/study notes:** Kernel/userspace drift can misroute syscalls; regenerate with tooling when updating kernel API set.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/bsd-_setjmp.S`
- **Purpose:** Alias note: `_setjmp` implemented in `setjmp.S`.
- **Role:** Source organization/compat shim.
- **Risks/study notes:** None beyond ensuring linkage to real symbol.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/bsd-setjmp.S`
- **Purpose:** Alias note: `setjmp` implemented in `setjmp.S`.
- **Role:** Source organization/compat shim.
- **Risks/study notes:** Same as above.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/c++-types.data`
- **Purpose:** ABI type map for C++ conformance/type tests on sparc64.
- **Key content:** Canonical primitive and pthread typedef encodings.
- **Dependencies/role:** Used by conformance testing infra.
- **Risks/study notes:** Any mismatch indicates ABI layout/type drift; useful when diagnosing test deltas.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/clone.S`
- **Purpose:** Architecture-specific `clone` wrapper and child thread start trampoline.
- **Key symbols/config:** `__clone`, `__thread_start`, stack setup with `STACK_BIAS`, errno path.
- **Dependencies/role:** Core thread/process creation plumbing for NPTL and low-level callers.
- **Risks/study notes:** Stack/register window handling is easy to break; argument ordering to kernel must match sparc64 ABI exactly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/configure`
- **Purpose:** Generated configure fragment selecting 64-bit library install dirs.
- **Key config:** `/lib64` for shared libs/rtld; may remap default `libdir` to `lib64`.
- **Dependencies/role:** Installation layout policy.
- **Risks/study notes:** Packaging/loader path mismatches can make binaries unloadable.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/configure.ac`
- **Purpose:** Autoconf source for above directory policy.
- **Key macro:** `LIBC_SLIBDIR_RTLDDIR([lib64], [lib64])`.
- **Dependencies/role:** Input to generated `configure`.
- **Risks/study notes:** Changes require regen; keep in sync with distro multilib expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/dl-cache.h`
- **Purpose:** sparc64 dynamic loader cache flag validation.
- **Key config:** `_DL_CACHE_DEFAULT_ID 0x103`, `_dl_cache_check_flags`.
- **Dependencies/role:** Included by generic `dl-cache.h` via `#include_next`.
- **Risks/study notes:** Wrong cache ID handling can hide valid libs or accept wrong cache format.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/getcontext.S`
- **Purpose:** Save current user context using trap mechanism.
- **Key symbols/config:** `__getcontext`, trap `ta 0x6e`, fixes `uc_link`, rewrites saved PC/NPC, sigmask word assumptions.
- **Dependencies/role:** Foundation for setjmp/ucontext/swapcontext.
- **Risks/study notes:** `SIGMASK_WORDS == 16` hard requirement; PC patching logic is architecture-fragile.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/ipc_priv.h`
- **Purpose:** sparc64 SysV IPC argument-shape overrides.
- **Key config:** custom `SEMCTL_ARG_ADDRESS`, `MSGRCV_ARGS`, `SEMTIMEDOP_IPC_ARGS`.
- **Dependencies/role:** Included in IPC syscall wrappers to match kernel ABI quirks.
- **Risks/study notes:** Very easy source of silent ABI bugs in sem/msg operations if macros drift.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/kernel_stat.h`
- **Purpose:** Kernel-side `stat`/`stat64` struct definitions and conversion flags.
- **Key config:** `kernel_stat`, `kernel_stat64`, `XSTAT_IS_XSTAT64 1`, `STATFS_IS_STATFS64` by arch width.
- **Dependencies/role:** Used by stat conversion and syscall wrappers.
- **Risks/study notes:** Field-size/layout mismatches corrupt metadata observed by apps.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/kstat_cp.h`
- **Purpose:** Inline copier from `kernel_stat64` to libc `stat64`.
- **Key symbol:** `__cp_stat64_kstat64`.
- **Dependencies/role:** Centralized mapping logic for stat-family wrappers.
- **Risks/study notes:** Must preserve padding/reserved fields correctness for ABI cleanliness.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/ld.abilist`
- **Purpose:** Dynamic loader ABI contract for sparc64.
- **Key symbols:** `_r_debug`, `__tls_get_addr`, `__rseq_*`, placeholder version symbol.
- **Dependencies/role:** ABI regression check input.
- **Risks/study notes:** Any accidental symbol/signature change trips ABI compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libBrokenLocale.abilist`
- **Purpose:** ABI list for `libBrokenLocale`.
- **Key symbol:** `__ctype_get_mb_cur_max`.
- **Role:** Ensures stable exported surface.
- **Risks/study notes:** Small surface but still version-locked.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libanl.abilist`
- **Purpose:** ABI list for `libanl`.
- **Key symbol:** `__libanl_version_placeholder`.
- **Role:** Placeholder-only ABI presence.
- **Risks/study notes:** Mostly versioning metadata.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libc.abilist`
- **Purpose:** Massive authoritative exported libc symbol/version inventory.
- **Key content:** Function/data exports across `GLIBC_2.0`..`GLIBC_2.44`, including sparc-specific and compat symbols.
- **Dependencies/role:** Primary ABI guardrail in CI/release checks.
- **Risks/study notes:** High-risk file for accidental ABI drift; study diffs by version block, not whole-file scanning.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libc_malloc_debug.abilist`
- **Purpose:** ABI contract for malloc debug DSO.
- **Key symbols:** malloc hooks legacy vars/functions plus newer `mallinfo2`, sized-free APIs.
- **Dependencies/role:** Preserves compatibility for tooling relying on debug allocator exports.
- **Risks/study notes:** Legacy hook symbols are compatibility burden.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libc_sigaction.c`
- **Purpose:** sparc64 `sigaction` wrapper customization.
- **Key config:** `STUB` macro uses `__rt_sigreturn_stub - 8` and sigset size; includes generic Linux implementation.
- **Dependencies/role:** Bridges generic code to sparc64 kernel expectation for `sa_restorer`.
- **Risks/study notes:** Restorer address convention is architecture-specific and security-sensitive.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libdl.abilist`
- **Purpose:** ABI placeholders for `libdl`.
- **Key symbols:** version placeholders across historical GLIBC tags.
- **Role:** Maintains SONAME/version continuity after libdl integration changes.
- **Risks/study notes:** Mostly compatibility bookkeeping.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libm.abilist`
- **Purpose:** Full libm exported API/version map.
- **Key content:** Scalar, complex, f128/f32x families, finite/compat variants, newer C2x math additions.
- **Dependencies/role:** ABI gate for math library evolution.
- **Risks/study notes:** Huge surface; changes must be versioned carefully to avoid ABI breaks.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libnsl.abilist`
- **Purpose:** ABI list for NIS/YP (`libnsl`) interfaces.
- **Key symbols:** `yp_*`, `nis_*`, related `xdr_*`.
- **Dependencies/role:** Legacy network naming service compatibility.
- **Risks/study notes:** Old APIs still consumed in legacy environments; avoid unversioned removals.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libpthread.abilist`
- **Purpose:** Historical `libpthread` placeholder symbol versions.
- **Key symbols:** `__libpthread_version_placeholder` for many GLIBC tags.
- **Role:** Supports post-2.34 libpthread merge compatibility.
- **Risks/study notes:** Critical for old binaries expecting separate `libpthread.so`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libresolv.abilist`
- **Purpose:** ABI inventory for resolver library.
- **Key symbols:** classic resolver and `ns_*` parsing/util APIs.
- **Dependencies/role:** DNS/resolver compatibility boundary.
- **Risks/study notes:** Data symbol sizes in ABI list must remain exact.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/librt.abilist`
- **Purpose:** `librt` placeholder version symbols.
- **Role:** Compatibility metadata post library consolidation.
- **Risks/study notes:** Same pattern as libpthread/libdl placeholders.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libthread_db.abilist`
- **Purpose:** ABI for thread debugger interface (`libthread_db`).
- **Key symbols:** `td_*` thread agent/control/introspection APIs.
- **Dependencies/role:** Used by debuggers (e.g., GDB) to inspect pthread state.
- **Risks/study notes:** ABI break here harms debugging tools rather than runtime execution.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/libutil.abilist`
- **Purpose:** `libutil` placeholder ABI.
- **Key symbol:** `__libutil_version_placeholder`.
- **Role:** Compatibility marker.
- **Risks/study notes:** Minimal but required for historical linking behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/localplt.data`
- **Purpose:** Local-PLT policy/expectation list for sparc64.
- **Key content:** Allowed/checked PLT refs from libc/libm (notably `_Qp_*`, allocators, unwind, `matherr`).
- **Dependencies/role:** Hardening/performance check for unwanted PLT indirections.
- **Risks/study notes:** Stale expectations can fail build checks or hide new indirections.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/longjmp.S`
- **Purpose:** Main longjmp implementation via `setcontext` trap.
- **Key symbols:** `__libc_siglongjmp` plus aliases (`longjmp`, `_longjmp`, `siglongjmp`), writes return value into saved `g1`.
- **Dependencies/role:** Pair with `setjmp.S` layout/offsets.
- **Risks/study notes:** Depends on exact `jmp_buf` structure and trap semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/makecontext.c`
- **Purpose:** Build a user context stack/register frame for future execution.
- **Key symbols/config:** `__makecontext`, sets `MC_PC/NPC/O6/O7`, uses `__start_context`, stack align to 16, handles args >6 on stack.
- **Dependencies/role:** Core ucontext API implementation.
- **Risks/study notes:** Stack-bias and register-window conventions are critical; varargs promotion assumptions matter.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/personality.c`
- **Purpose:** Apply architecture workaround for kernel sign-extension bug in `personality`.
- **Key config:** `PERSONALITY_TRUNCATE_ARGUMENT`.
- **Dependencies/role:** Reuses generic Linux implementation with sparc64 quirk macro.
- **Risks/study notes:** Removing macro can reintroduce subtle ABI/behavior bug on affected kernels.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/pointer_guard.h`
- **Purpose:** Pointer mangling/demangling for security hardening.
- **Key symbols/config:** `PTR_MANGLE`/`PTR_DEMANGLE`, rtld fallback to generic guard, TLS guard via `%g7`.
- **Dependencies/role:** Used by setjmp/longjmp and other pointer-storing internals.
- **Risks/study notes:** Inconsistent mangle scheme between producer/consumer causes crashes; loader early-init path is special.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/setcontext.S`
- **Purpose:** Restore context (`setcontext`/`__setcontext`) via trap.
- **Key behavior:** Copies `UC_SIGMASK` to internal slot then `ta 0x6f`; `setcontext` wrapper passes `restoremask=1`.
- **Dependencies/role:** Core counterpart to `getcontext` and longjmp path.
- **Risks/study notes:** Very thin wrapper; correctness depends on kernel trap contract.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/setjmp.S`
- **Purpose:** `setjmp`/`_setjmp`/`__sigsetjmp` based on `getcontext` trap.
- **Key symbols/config:** Stores `O_mask_was_saved`, returns via `%g1`, trap `ta 0x6e`.
- **Dependencies/role:** Producer side for `longjmp` consumer.
- **Risks/study notes:** Offset coupling with `longjmp` must remain synchronized.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/shlib-versions`
- **Purpose:** Shared library SONAME/version baseline mapping.
- **Key config:** `libc=6`, `libm=6`, `ld=ld-linux.so.2`, etc.
- **Dependencies/role:** Link/install/versioning metadata.
- **Risks/study notes:** Loader name here is compatibility-critical for runtime resolution.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/sigcontextinfo.h`
- **Purpose:** Signal-frame introspection helpers for SA_SIGINFO on sparc64.
- **Key symbols:** `struct pt_regs`, `sigcontext_get_pc`, `STACK_BIAS`.
- **Dependencies/role:** Used by unwinding/backtrace/signal diagnostics paths.
- **Risks/study notes:** Comment notes sparc64 passes `siginfo_t*` differently; easy source of mis-decoding if assumed like other archs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/sigjmp.S`
- **Purpose:** Placeholder: no separate `__sigjmp_save` needed.
- **Role:** Documents implementation choice (getcontext path).
- **Risks/study notes:** Ensure aliases resolve to working symbols elsewhere.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/sigreturn_stub.S`
- **Purpose:** Minimal restorer stub for signal return syscall.
- **Key symbols/config:** `__rt_sigreturn_stub`, syscall `__NR_rt_sigreturn`, explicit no window/stack changes.
- **Dependencies/role:** Referenced by `libc_sigaction.c` STUB macro.
- **Risks/study notes:** Must remain tiny and ABI-conformant; any prologue/epilogue change can break signal return.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/sizes.h`
- **Purpose:** Architecture size constant definitions.
- **Key config:** `PTR_SIZE_STR "8"`.
- **Dependencies/role:** Used by generic size-dependent templates/build logic.
- **Risks/study notes:** Small but foundational for generated paths/macros.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/swapcontext.c`
- **Purpose:** Save current context and switch to another.
- **Key symbols:** `__swapcontext`, local `__swapcontext_ret` asm label patching saved PC/NPC.
- **Dependencies/role:** Built on `__getcontext` + `__setcontext`.
- **Risks/study notes:** Return-address patching is subtle; incorrect PC/NPC update yields infinite loops or wrong returns.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/syscall.S`
- **Purpose:** Generic variadic `syscall(2)` wrapper for sparc64.
- **Key behavior:** Moves args/registers, loads 6th arg from biased stack, trap `ta 0x6d`, errors via `__syscall_error`.
- **Dependencies/role:** Backend for user-facing `syscall`.
- **Risks/study notes:** Stack slot offset (`STACK_BIAS + 176`) is architecture-fragile.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/syscall_cancel.S`
- **Purpose:** Cancellable syscall entry used by pthread cancellation machinery.
- **Key symbols/config:** `__syscall_cancel_arch`, checks `TCB_CANCELED_BITMASK`, calls `__syscall_do_cancel`, labels for start/end probes.
- **Dependencies/role:** Integrates low-level syscall path with NPTL cancellation state.
- **Risks/study notes:** Cancellation race handling is delicate; unwinding/CFI correctness matters.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/syscalls.list`
- **Purpose:** Declarative list for generating selected syscall wrappers.
- **Key entries:** `getpeername`, `getsockname`, `getsockopt`, `shutdown`, `socketpair`.
- **Dependencies/role:** Input to glibc syscall generation tooling.
- **Risks/study notes:** Missing/incorrect arg counts generate bad wrappers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/sysdep.h`
- **Purpose:** Core sparc64 Linux syscall/ABI macro layer for C and asm.
- **Key config/symbols:** `SYS_ify`, `PSEUDO*` macros, `SYSCALL_ERROR_HANDLER` variants, `STACK_BIAS 2047`, inline syscall asm strings/clobbers.
- **Dependencies/role:** Shared foundation for most low-level syscall stubs.
- **Risks/study notes:** Highest leverage header; small macro changes can affect many syscalls and errno behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/timer_t_was_int_compat.h`
- **Purpose:** Marks historical `timer_t` compatibility mode.
- **Key config:** `TIMER_T_WAS_INT_COMPAT 1`.
- **Dependencies/role:** Guides symbol compat shims in timer APIs.
- **Risks/study notes:** Required for old ABI consumers during type-transition history.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/ucontext_i.h`
- **Purpose:** Internal offset constants into sparc64 `ucontext_t`.
- **Key config:** `UC_LINK`, `UC_M_PC`, `UC_M_NPC`, `UC_SIGMASK`, `SIGMASK_WORDS`.
- **Dependencies/role:** Shared by `getcontext.S`/`setcontext.S`.
- **Risks/study notes:** Offset drift vs struct definition causes catastrophic context corruption.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/vfork.S`
- **Purpose:** sparc64 `vfork` wrapper.
- **Key behavior:** syscall then post-return bit trick (`sub %o1,1` / `andcc`) to normalize parent/child return semantics.
- **Dependencies/role:** Low-level process creation primitive.
- **Risks/study notes:** Non-obvious return-value logic deserves focused validation on real kernel behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/wordexp.c`
- **Purpose:** sparc64 wordexp symbol-version compatibility wrapper.
- **Key symbols:** `__new_wordexp` bound to `GLIBC_2.2.2`, compat `__old_wordexp` for older struct layout.
- **Dependencies/role:** Includes generic `posix/wordexp.c` with macro renaming.
- **Risks/study notes:** Old/new `wordexp_t` layout bridging is ABI-sensitive and easy to regress.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sparc64/xstatconv.c`
- **Purpose:** Convert kernel `stat` formats to libc `stat`/`stat64` across versioned interfaces.
- **Key symbols:** `__xstat_conv`, `__xstat32_conv`, handling `_STAT_VER_*`, kernel struct reinterpretation hack.
- **Dependencies/role:** Used by `xstat` family wrappers to preserve legacy ABI behavior.
- **Risks/study notes:** Conversion logic must track kernel struct fields exactly; wrong version handling returns `EINVAL` or corrupt metadata.

