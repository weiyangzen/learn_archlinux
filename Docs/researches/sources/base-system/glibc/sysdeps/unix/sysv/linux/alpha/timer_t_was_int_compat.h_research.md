# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/timer_t_was_int_compat.h

Source group: `group-003068-1b506fbc3336`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/syscall.S`
- **Purpose:** Implements `__syscall`/`syscall` for Alpha, adapting Linux/Alpha syscall ABI to libc’s single-return-value convention.
- **Important symbols/config:** `LEAF(__syscall)`, `call_pal PAL_callsys`, `SYSCALL_ERROR_LABEL`, `weak_alias (__syscall, syscall)`.
- **Dependencies:** `sysdep.h` macros define prologue/epilogue and error-path behavior.
- **Integration role:** Generic variadic syscall entry point used when no dedicated asm stub exists.
- **Risks:** Folds `a3` error flag into `v0 = -errno`, so valid negative 64-bit syscall returns cannot be represented here (explicitly documented).
- **Study notes:** Argument shuffling is core: syscall nr `a0->v0`, args shift `a1..a5 -> a0..a4`, arg6 loaded from stack into `a5`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/syscall_cancel.S`
- **Purpose:** Cancellation-aware syscall trampoline (`__syscall_cancel_arch`) for pthread cancellation points.
- **Important symbols/config:** `__syscall_cancel_arch_start/end` markers, `TCB_CANCELED_BITMASK`, fallback call to `__syscall_do_cancel`.
- **Dependencies:** `sysdep.h`, `descr-const.h`, Alpha calling convention, DWARF CFI directives.
- **Integration role:** Used by cancellation wrappers to either run syscall or trigger cancellation if thread cancel bit is set.
- **Risks:** Stack/register argument remapping is subtle (8-arg signature); any offset mistake breaks syscall args. CFI/prologue correctness is critical for unwinding/debugging.
- **Study notes:** Post-syscall uses `cmovne a3, t0, v0` to convert kernel error-flag style into `-errno`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/syscalls.list`
- **Purpose:** Declarative list of Alpha syscall wrappers for glibc code generation/build machinery.
- **Important symbols/config:** Format columns (file/caller/syscall/args/strong/weak names), explicit symbol version tags like `getitimer@@GLIBC_2.1`.
- **Dependencies:** Consumed by glibc scripts that generate syscall stubs and symbol bindings.
- **Integration role:** Defines which syscalls are custom, aliased, extra, or versioned on Alpha.
- **Risks:** Incorrect arg descriptors or symbol/version entries cause ABI or runtime breakage.
- **Study notes:** Includes Alpha-specific legacy handling (e.g., timeval64 entries and OSF compatibility comments).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/sysconf.c`
- **Purpose:** Alpha override of `__sysconf` for cache-related `_SC_LEVEL*` queries, with fallback to generic Linux sysconf.
- **Important symbols/config:** `CSHAPE` packing macro, `__libc_alpha_cache_shape[4]`, CPU detection via `__builtin_alpha_implver` / `__builtin_alpha_amask`.
- **Dependencies:** libc cache-shape global state plus included generic file `sysdeps/unix/sysv/linux/sysconf.c` via macro-renaming trick.
- **Integration role:** Provides architecture-specific cache topology answers where kernel-provided data may be absent.
- **Risks:** Heuristic CPU-family cache inference is approximate; unknown sizes represented as `0`/`-1`; no L4 support by design.
- **Study notes:** Lazy initialization uses sentinel `-2`; only cache sysconf names are overridden locally.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/sysdep.h`
- **Purpose:** Core Alpha/Linux syscall ABI glue for both asm stubs and C inline syscall paths.
- **Important symbols/config:** `SYS_ify`, `PSEUDO*`/`ENTRY`/`LEAF` macros, `SYSCALL_ERROR_LABEL` variants (`RTLD_PRIVATE_ERRNO`, `PIC`), `internal_syscall0..6`, `syscall_promote`.
- **Dependencies:** Common sysdep headers, `dl-sysdep.h`, `tls.h`, asm headers `<asm/pal.h>`, `<alpha/regdef.h>`.
- **Integration role:** Foundational header used across most Alpha syscall wrappers.
- **Risks:** Register/clobber macro complexity is high; ABI-sensitive behavior (sign-extension and error-flag handling) is easy to break.
- **Study notes:** Explicitly preserves Alpha rule that 32-bit arguments are sign-extended before entering kernel.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/termios_arch.h`
- **Purpose:** Alpha/PowerPC termios architecture constants for kernel termios layout mediation.
- **Important symbols/config:** `_TERMIOS2_NCCS 19`, `_HAVE_TERMIOS2_C_CC_BEFORE_C_LINE 1`, `_HAVE_STRUCT_OLD_TERMIOS 0`.
- **Dependencies:** Must only be included via `k_termios.h` (`K_TERMIOS_H` guard).
- **Integration role:** Drives struct/field expectations in termios conversion code.
- **Risks:** Wrong constants would silently corrupt ioctl/termios ABI behavior.
- **Study notes:** Shared header naming indicates cross-arch reuse where layouts match.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/timer_t_was_int_compat.h`
- **Purpose:** Enables compatibility path for historical `timer_t`-as-`int` ABI on Alpha.
- **Important symbols/config:** `#define TIMER_T_WAS_INT_COMPAT 1`.
- **Dependencies:** Read by generic timer compatibility logic.
- **Integration role:** Controls symbol/type transition behavior without duplicating implementation.
- **Risks:** Removing/toggling can break old binaries expecting legacy ABI.
- **Study notes:** Pure feature flag header; no code.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/ucontext-offsets.sym`
- **Purpose:** Generates assembler-visible offsets for `ucontext_t`, `mcontext_t`, `stack_t`.
- **Important symbols/config:** `UC_*`, `SC_*`, `SS_*` offset symbols via `offsetof`.
- **Dependencies:** `<sys/ucontext.h>`, glibc `.sym` offset-generation pipeline.
- **Integration role:** Used by low-level asm (signal/context save/restore) to avoid hardcoded struct offsets.
- **Risks:** Any struct layout drift requires regenerating/consuming new offsets; mismatch causes hard-to-debug crashes.
- **Study notes:** Contains both `SC_FPCRS` and `SC_FPCR` to same field offset, likely alias compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/vfork.S`
- **Purpose:** Alpha implementation of `__libc_vfork` with proper thread-pointer handling.
- **Important symbols/config:** `rduniq` (thread pointer read), syscall `vfork`, aliases `vfork`, `__vfork`, hidden def.
- **Dependencies:** `sysdep.h`, `tcb-offsets.h`, syscall/error macros.
- **Integration role:** Exports libc `vfork` entry points with Alpha-specific TLS safeguard.
- **Risks:** Incorrect preservation of thread pointer across `vfork` can break TLS/thread state in parent/child.
- **Study notes:** Reuses common syscall prologue/error macros rather than open-coded error path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/wait4.c`
- **Purpose:** Alpha symbol-version wrapper around generic Linux `wait4` implementation.
- **Important symbols/config:** Temporary `weak_alias` suppression, `versioned_symbol (libc, __wait4, wait4, GLIBC_2_1)`.
- **Dependencies:** `shlib-compat.h`, included generic file `sysdeps/unix/sysv/linux/wait4.c`.
- **Integration role:** Keeps Alpha-specific ABI/version story while sharing core implementation.
- **Risks:** Macro redefinition pattern is brittle if generic file changes alias expectations.
- **Study notes:** Explicitly documents `GLIBC_2_0` implementation lives in `osf_wait4.c`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/wordexp.c`
- **Purpose:** Reuses SPARC64 Linux implementation for Alpha by direct include.
- **Important symbols/config:** Single include of `sysdeps/unix/sysv/linux/sparc/sparc64/wordexp.c`.
- **Dependencies:** Shared semantics in included SPARC64 file.
- **Integration role:** Avoids duplicate Alpha implementation where behavior is architecture-neutral enough.
- **Risks:** Hidden arch assumptions in reused source could regress Alpha if upstream SPARC-specific changes appear.
- **Study notes:** This file is a delegation shim, not an implementation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/xstat64.c`
- **Purpose:** Implements `__xstat64` with version-based dispatch between `stat64` syscall and old `stat` + conversion.
- **Important symbols/config:** `_STAT_VER_KERNEL64` fast path, `INTERNAL_SYSCALL_CALL(stat,...)`, `__xstat_conv`, `INLINE_SYSCALL_ERROR_RETURN_VALUE`.
- **Dependencies:** `kernel_stat.h`, `sysdep.h`, `xstatconv.h`, stat/fcntl headers.
- **Integration role:** Compatibility bridge for legacy `xstat` interfaces on Alpha.
- **Risks:** Legacy conversion path has less metadata fidelity (e.g., no nanosecond timestamps from old `stat`).
- **Study notes:** `weak_alias (__xstat64, __xstat)` ties historical API name to this implementation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/xstatconv.c`
- **Purpose:** Converts kernel `struct kernel_stat` into multiple libc-visible stat layout versions.
- **Important symbols/config:** `__xstat_conv`, cases `_STAT_VER_KERNEL`, `_STAT_VER_GLIBC2`, `_STAT_VER_GLIBC2_1`, `_STAT_VER_GLIBC2_3_4`; default `EINVAL`.
- **Dependencies:** `kernel_stat.h`, `<sys/stat.h>`, `<errno.h>`, `<xstatconv.h>`.
- **Integration role:** Shared conversion backend for compatibility stat-family wrappers.
- **Risks:** Manual field mapping is error-prone; reserved/padding init must stay correct for ABI stability.
- **Study notes:** For modern `stat64` struct path, `tv_nsec` fields are explicitly set to `0` in this conversion path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/xstatconv.h`
- **Purpose:** Internal declaration of conversion helper.
- **Important symbols/config:** `extern int __xstat_conv(...) attribute_hidden;`.
- **Dependencies:** Expects `struct kernel_stat` declaration from including context; includes `<sys/syscall.h>`.
- **Integration role:** Internal interface between `xstat*` wrappers and conversion implementation.
- **Risks:** Thin header with implicit type dependency can be fragile if include order changes.
- **Study notes:** `attribute_hidden` keeps symbol internal to libc linkage scope.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/xstatver.h`
- **Purpose:** Defines ABI version constants for `xstat`/`xmknod` compatibility APIs.
- **Important symbols/config:** `_STAT_VER_*` constants, `_STAT_VER_LINUX`, `_STAT_VER`; `_MKNOD_VER_*`.
- **Dependencies:** Consumed by stat compatibility wrappers and conversion logic.
- **Integration role:** Centralizes version-number contract for user/kernel struct translation layers.
- **Risks:** Values are ABI contract; changing them breaks compatibility. Alias values (`KERNEL64`, `GLIBC2_3_4`, `LINUX` all `3`) can confuse readers but are intentional.
- **Study notes:** Indicates Linux on Alpha has converged on version `3` as current stat interface.

