# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libc_malloc_debug.abilist

Source group: `group-003067-b2c945e55718`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/Implies`
Purpose: Declares sysdeps layering for Linux/Alpha.  
Important symbols/config: pulls `alpha/nptl`, `wordsize-64`, and long-double compatibility layers `ieee754/ldbl-64-128` + `ldbl-opt`.  
Dependencies/integration: Drives build-time sysdeps resolution and ABI behavior for long-double transition.  
Risks/study notes: Order-sensitive; wrong implies chain can silently change symbol selection or ABI.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/Makefile`
Purpose: Alpha-specific per-subdir build wiring.  
Important symbols/config: adds routines (`ioperm`, `rt_sigaction`, old `osf_*` tv32 shims, `multc3/divtc3`), headers, `CFLAGS-ioperm.c = -Wa,-mev6`, conform xfail.  
Dependencies/integration: Connects Alpha source files into libc/libm by subdir.  
Risks/study notes: Missing routine registration causes unresolved symbols/version regressions; custom assembler flags are architecture-critical.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/Versions`
Purpose: Symbol version script for Alpha libc/ld/librt exports.  
Important symbols/config: defines `GLIBC_2.0`..`GLIBC_2.34`, `GLIBC_PRIVATE`; includes Alpha-unique exports (`inb/outb`, `sethae`, `pciconfig_*`, cache shape).  
Dependencies/integration: Core ABI contract consumed by linker and compatibility code.  
Risks/study notes: Any move/removal breaks old binaries; must match compat wrappers exactly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/____longjmp_chk.S`
Purpose: Fortified `__longjmp_chk` implementation for Alpha.  
Important symbols/config: pointer demangling via `PTR_DEMANGLE*`; stack validity checks; fallback `sigaltstack` probe; calls `__fortify_fail` on invalid frame.  
Dependencies/integration: Uses `jmpbuf-offsets.h`, `pointer_guard.h`, Linux syscalls; ties into `_FORTIFY_SOURCE`.  
Risks/study notes: Inline comment notes imperfect main-stack bounds checking; security-sensitive unwind path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/a.out.h`
Purpose: Alpha/OSF ECOFF+a.out structure/macro definitions.  
Important symbols/config: `filehdr/aouthdr/scnhdr/exec`, magic constants, segment offset/address macros, `nlist`, relocation info.  
Dependencies/integration: Legacy binary-format support for tools/compat code.  
Risks/study notes: Old format with layout assumptions; bitfield/packing portability concerns.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/adjtime.c`
Purpose: Alpha wrapper for generic Linux `adjtime` with version override.  
Important symbols/config: `#define VERSION_adjtime GLIBC_2.1`.  
Dependencies/integration: Includes shared `sysdeps/unix/sysv/linux/adjtime.c`.  
Risks/study notes: Pure ABI-version shim; wrong version macro would misbind symbol history.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/adjtimex.c`
Purpose: Alpha wrapper for generic `adjtimex` with symbol version override.  
Important symbols/config: `VERSION_adjtimex GLIBC_2.1`.  
Dependencies/integration: Reuses common Linux implementation.  
Risks/study notes: Same ABI-binding risk as `adjtime.c`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/aio_cancel.c`
Purpose: Multi-version `aio_cancel`/`aio_cancel64` plumbing across libc/librt eras.  
Important symbols/config: builds new path (`GLIBC_2_34`) and old compat path (`GLIBC_2_1`), including legacy `ECANCELED=125` behavior.  
Dependencies/integration: Re-includes `rt/aio_cancel.c` under different macro contexts; heavy `shlib-compat` usage.  
Risks/study notes: Subtle errno/behavior drift across symbol versions; dual-shlib compat is fragile.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/arch-syscall.h`
Purpose: Auto-generated Alpha syscall number table.  
Important symbols/config: defines `__NR_*`, including modern and legacy OSF entries.  
Dependencies/integration: Used by syscall wrappers/asm stubs.  
Risks/study notes: Must stay synchronized with kernel syscall list; generated file should not be hand-edited.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/brk_call.h`
Purpose: Alpha-specific low-level `brk` invocation helper.  
Important symbols/config: `__brk_call` retries with `brk(0)` when result is `-ENOMEM` to mimic generic behavior.  
Dependencies/integration: Used by allocator/brk management internals.  
Risks/study notes: Assumes Alpha syscall return convention; correctness impacts heap growth semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/c++-types.data`
Purpose: Type encoding map for C++ ABI/type tests on Alpha.  
Important symbols/config: maps typedefs to ABI encodings (`size_t:m`, `time_t:l`, etc.).  
Dependencies/integration: Consumed by tests/tooling validating ABI type layouts.  
Risks/study notes: Drift here indicates ABI mismatch and can break libstdc++/glibc interface assumptions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/clone.S`
Purpose: Raw `clone` syscall wrapper with child bootstrap on Alpha.  
Important symbols/config: validates fn/stack, aligns stack, places fn/arg, performs `__NR_clone`, child path calls fn then `exit`.  
Dependencies/integration: foundational for threading/runtime process creation; exports `__clone`/`clone`.  
Risks/study notes: Calling convention + stack layout are critical; easy to break unwind/debug behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/configure`
Purpose: Generated configure fragment for Alpha sysdeps.  
Important symbols/config: sets `libc_cv_gcc_unwind_find_fde=yes`.  
Dependencies/integration: Preserves historical unwinder export expectations.  
Risks/study notes: Generated file; edit `configure.ac` instead.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/configure.ac`
Purpose: Source configure fragment matching the generated `configure`.  
Important symbols/config: same unwinder export cache variable.  
Dependencies/integration: Autoconf input controlling architecture configure behavior.  
Risks/study notes: Changing this affects ABI/toolchain expectations for exception unwinding.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/dl-auxv.h`
Purpose: Alpha dynamic-loader auxv hook for cache metadata.  
Important symbols/config: `DL_PLATFORM_AUXV` writes `AT_L1I/L1D/L2/L3_CACHESHAPE` into `__libc_alpha_cache_shape`.  
Dependencies/integration: Included by loader support paths.  
Risks/study notes: Depends on auxv availability; defaults handled elsewhere.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/dl-support.c`
Purpose: Alpha loader-support composition unit.  
Important symbols/config: includes `dl-auxv.h` then generic `<elf/dl-support.c>`.  
Dependencies/integration: Injects platform auxv behavior into ld.so support code.  
Risks/study notes: Tiny glue; correctness depends on include order.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/dl-sysdep.c`
Purpose: Alpha loader sysdep implementation entry.  
Important symbols/config: defines `__libc_alpha_cache_shape[4] = {-2,...}` defaults before including generic Linux `dl-sysdep.c`.  
Dependencies/integration: runtime loader initialization path.  
Risks/study notes: Exported private data must match `Versions`/`GLIBC_PRIVATE`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/errlist-compat-data.h`
Purpose: Defines Alpha `sys_errlist/sys_nerr` compatibility generations.  
Important symbols/config: `DEFINE_COMPAT_ERRLIST` for multiple GLIBC version ranges with different list sizes.  
Dependencies/integration: Used by errlist compat machinery to preserve old symbol contents.  
Risks/study notes: Wrong counts break ABI for binaries relying on historical `sys_nerr`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/fraiseexcpt.S`
Purpose: Implements `feraiseexcept` via Alpha OSF `setsysinfo`.  
Important symbols/config: syscall `__NR_osf_setsysinfo` with `SSI_IEEE_RAISE_EXCEPTION`; returns `a3` error indicator.  
Dependencies/integration: libm fenv backend plus versioned compat alias for old libm.  
Risks/study notes: Nonstandard syscall path; does not set errno by design in this file.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/fstatfs.c`
Purpose: `fstatfs` syscall wrapper.  
Important symbols/config: `__fstatfs` via `INLINE_SYSCALL_CALL(fstatfs, fd, buf)`, hidden+weak aliases.  
Dependencies/integration: base filesystem stats API path.  
Risks/study notes: Straight wrapper; kernel/userspace struct compatibility handled elsewhere.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/fstatfs64.c`
Purpose: `fstatfs64` with fallback for old kernels lacking syscall.  
Important symbols/config: guarded by `__ASSUME_STATFS64`; fallback converts `struct statfs` -> `statfs64`.  
Dependencies/integration: relies on `kernel-features.h` feature gating and `__fstatfs`.  
Risks/study notes: Field-copy logic must stay aligned; fallback path can be under-tested on modern kernels.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/fxstat64.c`
Purpose: `__fxstat64` handling both kernel64 and legacy stat ABI versions.  
Important symbols/config: `_STAT_VER_KERNEL64` fast path to `fstat64`; else old `fstat` + `__xstat_conv`.  
Dependencies/integration: core stat ABI multiplexing for Alpha.  
Risks/study notes: Version-switch bugs surface as subtle struct corruption.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/fxstatat64.c`
Purpose: `__fxstatat64` wrapper for `fstatat64`.  
Important symbols/config: direct syscall call and strong alias `__fxstatat`.  
Dependencies/integration: stat-at API path for Alpha ABI.  
Risks/study notes: Simpler than other xstat wrappers; relies on kernel providing correct `fstatat64`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/getclktck.c`
Purpose: Sets Alpha system clock tick constant.  
Important symbols/config: `SYSTEM_CLK_TCK 1024` then includes generic Linux implementation.  
Dependencies/integration: affects `sysconf(_SC_CLK_TCK)`/timing assumptions.  
Risks/study notes: Architecture constant; mismatch impacts time conversions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/getcontext.S`
Purpose: Saves full CPU/FPU/signal-mask context into `ucontext_t`.  
Important symbols/config: internal `__getcontext_x`; stores all GPR/FPR, FPCR, PC/PS; reads signal mask via `__NR_osf_sigprocmask`.  
Dependencies/integration: used by `getcontext`, `swapcontext`, user-level context switching.  
Risks/study notes: Large hand-written asm; offset mismatches with `ucontext-offsets.h` are high risk.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/getdents.c`
Purpose: Alpha-specific `getdents` adaptation despite nominal dirent match macro.  
Important symbols/config: forces `_DIRENT_MATCHES_DIRENT64=0`, sets `DIRENT_SET_DP_INO` to also zero `__pad`.  
Dependencies/integration: wraps generic Linux `getdents.c` with Alpha layout fixups.  
Risks/study notes: Prevents stale padding/data leakage and ABI layout mismatches.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/getdents64.c`
Purpose: Alpha `getdents64` wrapper suppressing alias assumptions.  
Important symbols/config: undefines `_DIRENT_MATCHES_DIRENT64` before including generic impl.  
Dependencies/integration: keeps `getdents64` behavior separated from non-LFS dirent quirks.  
Risks/study notes: Needed to avoid incorrect aliasing between similar-but-not-identical structs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/getegid.S`
Purpose: Implements `getegid` via Alpha `getxgid` syscall pair return convention.  
Important symbols/config: moves `r1` to `r0` after `PSEUDO`.  
Dependencies/integration: Alpha-specific uid/gid syscall ABI glue.  
Risks/study notes: Depends on dual-return-register syscall convention.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/geteuid.S`
Purpose: Implements `geteuid` via `getxuid`.  
Important symbols/config: same `MOVE(r1, r0)` pattern.  
Dependencies/integration: uid syscall glue.  
Risks/study notes: Same return-convention sensitivity.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/gethostname.c`
Purpose: `gethostname` wrapper with explicit NUL-termination validation.  
Important symbols/config: uses syscall directly; if no `'\0'` in buffer, sets `EOVERFLOW`.  
Dependencies/integration: network identity API correctness layer.  
Risks/study notes: Behavior differs from naive truncation semantics; intentional strictness.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/getppid.S`
Purpose: Implements `getppid` via `getxpid` secondary return register.  
Important symbols/config: copies `r1` -> `r0`.  
Dependencies/integration: process-id syscall shim.  
Risks/study notes: Same Alpha-specific syscall result convention.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/getrlimit64.c`
Purpose: Versioned `getrlimit/getrlimit64` plus legacy infinity-value compatibility fix.  
Important symbols/config: exports GLIBC_2.27 versions; old symbols remap `RLIM64_INFINITY` to historical `0x7fff...`.  
Dependencies/integration: includes generic Linux implementation with `USE_VERSIONED_RLIMIT`.  
Risks/study notes: Critical ABI quirk for old binaries; incorrect mapping breaks resource-limit semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/gettimeofday.c`
Purpose: Alpha `gettimeofday` symbol-version override using generic code.  
Important symbols/config: `SET_VERSION`; default symbol version for `__gettimeofday` and `gettimeofday` set to `GLIBC_2.1`.  
Dependencies/integration: integrates `time/gettimeofday.c` with Alpha ABI history.  
Risks/study notes: Pure versioning glue.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/glob-lstat-compat.c`
Purpose: Sets old glob-lstat compatibility version.  
Important symbols/config: `GLOB_LSTAT_VERSION GLIBC_2_1`.  
Dependencies/integration: includes generic Linux glob compatibility source.  
Risks/study notes: Keeps old glob structure/function ABI stable.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/globfree.c`
Purpose: Provides versioned `globfree`/`globfree64` mapping for Alpha ABI.  
Important symbols/config: builds `__new_globfree`; exports `globfree@GLIBC_2.1`; aliases `globfree64` to same implementation.  
Dependencies/integration: pulls in `posix/globfree.c` under macro rename.  
Risks/study notes: Struct-version compatibility matters with `oldglob.c`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/ieee_get_fp_control.S`
Purpose: Reads Alpha IEEE FP software control word via OSF syscall.  
Important symbols/config: `GSI_IEEE_FP_CONTROL`, `__NR_osf_getsysinfo`.  
Dependencies/integration: used by fenv/startup FP control logic.  
Risks/study notes: Legacy syscall dependency; error path through syscall macros.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/ieee_set_fp_control.S`
Purpose: Writes Alpha IEEE FP control via OSF `setsysinfo`.  
Important symbols/config: `SSI_IEEE_FP_CONTROL`, `__NR_osf_setsysinfo`.  
Dependencies/integration: counterpart to getter; used by `__setfpucw`.  
Risks/study notes: Incorrect control-word mapping affects exceptions/rounding globally.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/ioperm.c`
Purpose: Large Alpha-specific ISA I/O port access subsystem (`ioperm/iopl/inb/outb/...`).  
Important symbols/config: platform/chipset tables, swizzle modes (JENSEN/SPARSE/DENSE), `/proc/cpuinfo` parsing, `pciconfig_iobase`, `/dev/mem` mmap+mprotect gating, HAE management.  
Dependencies/integration: exports classic port I/O APIs and helper symbols (`bus_base`, `hae_shift`) kept for ABI compatibility.  
Risks/study notes: Complex legacy hardware matrix; parsing fallback brittle; security/permission-sensitive (`/dev/mem`); concurrency/global-state concerns.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/ipc_priv.h`
Purpose: Alpha overrides old SysV IPC field types.  
Important symbols/config: `__OLD_IPC_ID_TYPE` and `__OLD_IPC_MODE_TYPE` as `unsigned int`.  
Dependencies/integration: feeds generic Linux IPC compatibility layer.  
Risks/study notes: Type mismatch here breaks old IPC ABI layout.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/kernel-features.h`
Purpose: Alpha kernel feature assumptions and version gates.  
Important symbols/config: disables/adjusts assumptions (`STATFS64`, `RENAMEAT2`, `EXECVEAT`, `CLONE3=0`, `TERMIOS2` pre-4.20, old SysV IPC behavior).  
Dependencies/integration: drives conditional code paths across sysdeps.  
Risks/study notes: Incorrect minimum-version gates cause ENOSYS bugs or wrong syscall selection.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/kernel_sigaction.h`
Purpose: Alpha kernel sigaction trampoline selection helper.  
Important symbols/config: `STUB(act,sigsetsize)` picks `__syscall_rt_sigreturn` vs `__syscall_sigreturn` by `SA_SIGINFO`.  
Dependencies/integration: used in sigaction syscall marshaling.  
Risks/study notes: Wrong stub selection breaks signal return/unwinding.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/kernel_stat.h`
Purpose: Defines Alpha kernel/user historical `stat` structs and conversion flags.  
Important symbols/config: `kernel_stat`, `kernel_stat64`, `glibc2_stat`, `glibc21_stat`, `STAT64_IS_KERNEL_STAT64`, etc.  
Dependencies/integration: consumed by xstat/stat wrappers and conversion functions.  
Risks/study notes: Layout correctness is ABI-critical; wrong flags corrupt file metadata APIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/kernel_sysinfo.h`
Purpose: Minimal copied constants from kernel `sysinfo.h`.  
Important symbols/config: `GSI_IEEE_FP_CONTROL`, `SSI_IEEE_FP_CONTROL`, `SSI_IEEE_RAISE_EXCEPTION`.  
Dependencies/integration: used by FP control/exception asm.  
Risks/study notes: Constant drift vs kernel headers would break syscalls.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/ld.abilist`
Purpose: Declares exported ABI symbols for `ld-linux` on Alpha.  
Important symbols/config: versioned data/functions like `_r_debug`, `__tls_get_addr`, stack guard, rseq fields.  
Dependencies/integration: checked by ABI test infrastructure during builds/releases.  
Risks/study notes: Contract file; accidental symbol set changes are release blockers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libBrokenLocale.abilist`
Purpose: ABI list for `libBrokenLocale`.  
Important symbols/config: `__ctype_get_mb_cur_max`.  
Dependencies/integration: ABI compliance baseline.  
Risks/study notes: Tiny but still version-locked.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libanl.abilist`
Purpose: ABI list for `libanl`.  
Important symbols/config: placeholder version symbol.  
Dependencies/integration: preserves historical SONAME ABI surface.  
Risks/study notes: Placeholder must persist even with merged/empty implementations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libc.abilist`
Purpose: Full exported symbol baseline for Alpha libc (very large).  
Important symbols/config: captures symbol names, versions, and some object sizes from `GLIBC_2.0` onward plus GCC unwinder symbols.  
Dependencies/integration: central ABI regression guard for libc.  
Risks/study notes: Any unintended diff indicates potential ABI break; file is reference data, not functional code.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libc_malloc_debug.abilist`
Purpose: ABI baseline for malloc debug library exports.  
Important symbols/config: hooks (`__malloc_hook`, etc.) and allocator/debug APIs across versions.  
Dependencies/integration: compatibility contract for debug alloc tooling/binaries.  
Risks/study notes: Legacy hooks remain for ABI even if discouraged.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libdl.abilist`
Purpose: ABI placeholder versions for `libdl`.  
Important symbols/config: repeated `__libdl_version_placeholder` across versions.  
Dependencies/integration: preserves symbol version history after libpthread/libdl consolidation changes.  
Risks/study notes: Placeholder removals can break linker expectations for old binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libm.abilist`
Purpose: Full Alpha libm ABI baseline across many GLIBC releases and float types.  
Important symbols/config: extensive scalar/complex/fenv/TS 18661 symbol version matrix, including long-double transition artifacts.  
Dependencies/integration: ABI audit source for math library exports.  
Risks/study notes: Very high ABI sensitivity; interacts with `nldbl-abi.h` and long-double compatibility layers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libnsl.abilist`
Purpose: ABI baseline for NIS/YP/NIS+ library exports.  
Important symbols/config: `yp_*`, `nis_*`, `xdr_*` symbol versions.  
Dependencies/integration: compatibility surface for legacy naming services.  
Risks/study notes: Legacy subsystem; compatibility retention mainly for old applications.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libpthread.abilist`
Purpose: ABI placeholders for historical `libpthread` versions.  
Important symbols/config: `__libpthread_version_placeholder` at many version tags.  
Dependencies/integration: supports post-merge libc/pthread compatibility.  
Risks/study notes: Placeholder versions are essential for dynamic linker version resolution.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libresolv.abilist`
Purpose: ABI baseline for resolver library exports.  
Important symbols/config: `res_*`, `ns_*`, parsing helpers and data tables across versions.  
Dependencies/integration: resolver ABI contract.  
Risks/study notes: Symbol/version churn must remain backward-compatible.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/librt-compat.c`
Purpose: Pulls old librt symbol versions after librt changes.  
Important symbols/config: compat alias of `__librt_version_placeholder` for `GLIBC_2_3..2_34`.  
Dependencies/integration: includes generic Linux `librt-compat.c`.  
Risks/study notes: Missing compat symbol breaks runtime linking for older binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/librt.abilist`
Purpose: ABI placeholder baseline for `librt`.  
Important symbols/config: `__librt_version_placeholder` at historical versions.  
Dependencies/integration: paired with librt compatibility glue.  
Risks/study notes: Placeholder persistence is intentional ABI scaffolding.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libthread_db.abilist`
Purpose: ABI baseline for thread debugging library interface (`libthread_db`).  
Important symbols/config: `td_*` debugger integration APIs/version tags.  
Dependencies/integration: consumed by GDB and thread-aware tooling.  
Risks/study notes: ABI stability is critical for debugger compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/libutil.abilist`
Purpose: ABI placeholder baseline for `libutil`.  
Important symbols/config: `__libutil_version_placeholder`.  
Dependencies/integration: version continuity for legacy shared object.  
Risks/study notes: Minimal but required for symbol-version resolution.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/localplt.data`
Purpose: Local PLT expectations/allowlist for Alpha builds.  
Important symbols/config: expected PLT uses for `_Ots*`, unwinder, malloc/free relocations, `__atan2` note.  
Dependencies/integration: used by PLT checks to control/track dynamic reloc behavior.  
Risks/study notes: Unexpected PLT entries may indicate performance/security regressions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/lxstat64.c`
Purpose: `__lxstat64` with kernel64 fast path and legacy conversion path.  
Important symbols/config: `_STAT_VER_KERNEL64` switch; old `lstat` + `__xstat_conv` fallback.  
Dependencies/integration: lstat ABI multiplexing.  
Risks/study notes: Same struct-version conversion sensitivity as other xstat wrappers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/makecontext.S`
Purpose: Builds a runnable context for `makecontext` and startup trampoline `__startcontext`.  
Important symbols/config: computes stack top incl. args, copies register/stack arguments, seeds PC to `__startcontext`, links `uc_link`.  
Dependencies/integration: paired with `getcontext/setcontext/swapcontext`.  
Risks/study notes: Argument marshalling and register-save offsets are fragile and architecture-specific.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/nldbl-abi.h`
Purpose: Defines ABI version constants for long-double transition compatibility.  
Important symbols/config: `NLDBL_VERSION GLIBC_2.4`, `LONG_DOUBLE_COMPAT_VERSION GLIBC_2_4`.  
Dependencies/integration: consumed by version scripts and `ldbl-opt` machinery.  
Risks/study notes: Central knob for dual-ABI math/function symboling.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/oldglob.c`
Purpose: Compatibility wrappers for pre-GLIBC_2.1 `glob_t` layout.  
Important symbols/config: defines `old_glob_t`; adapts to modern `glob_t`; compat symbols for `glob` and `globfree` at `GLIBC_2.0`.  
Dependencies/integration: bridges old apps to current glob implementation.  
Risks/study notes: Function-pointer field mapping is subtle; comments note historical dangling-symlink behavior quirk.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/osf_adjtime.c`
Purpose: GLIBC_2.0 tv32 compatibility for `adjtime`/`adjtimex`.  
Important symbols/config: `timex32` struct conversion to/from 64-bit `timex`; compat symbols for both names.  
Dependencies/integration: relies on timeval conversion helpers and modern `__adjtime/__adjtimex`.  
Risks/study notes: Large field-by-field translations; overflow/zeroing semantics matter for old binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/osf_getitimer.c`
Purpose: GLIBC_2.0 tv32 wrapper for `getitimer`.  
Important symbols/config: converts `itimerval` -> `__itimerval32`, always writes fields.  
Dependencies/integration: compatibility layer for old timeval ABI.  
Risks/study notes: Overflow behavior intentionally permissive on writeback.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/osf_getrusage.c`
Purpose: GLIBC_2.0 wrapper converting `rusage` to 32-bit form.  
Important symbols/config: `rusage64_to_rusage32`.  
Dependencies/integration: old ABI support for `getrusage`.  
Risks/study notes: Struct conversion correctness is ABI-critical.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/osf_gettimeofday.c`
Purpose: GLIBC_2.0 `gettimeofday` tv32 compatibility entrypoints.  
Important symbols/config: uses `__clock_gettime64(CLOCK_REALTIME)` then converts to `__timeval32`; zeroes timezone if provided.  
Dependencies/integration: provides both `__gettimeofday` and `gettimeofday` compat symbol bindings.  
Risks/study notes: Ignores legacy timezone semantics except zero-fill; intentional modern behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/osf_setitimer.c`
Purpose: GLIBC_2.0 tv32 wrapper for `setitimer`.  
Important symbols/config: converts input/output `itimerval32` with full writeback.  
Dependencies/integration: compatibility shim over `__setitimer`.  
Risks/study notes: Conversion overflow semantics may differ from strict validation expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/osf_settimeofday.c`
Purpose: GLIBC_2.0 tv32 wrapper for `settimeofday`.  
Important symbols/config: timezone-only path calls `__settimezone`; `tv32` path converts to `timespec` and uses `__clock_settime`.  
Dependencies/integration: preserves old symbol while using modern clock API backend.  
Risks/study notes: Explicit `EINVAL` when both `tz` and `tv32` set; behavior compatibility matters.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/osf_utimes.c`
Purpose: GLIBC_2.0 tv32 wrapper for `utimes`.  
Important symbols/config: converts two `timeval32` entries to `timeval` and calls `__utimes`.  
Dependencies/integration: old timestamp ABI support.  
Risks/study notes: Conversion edge cases for large times.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/osf_wait4.c`
Purpose: GLIBC_2.0 compatibility `wait4` wrapper with rusage32 output.  
Important symbols/config: calls `__wait4`, conditionally converts `rusage` result.  
Dependencies/integration: preserves old wait/resource ABI.  
Risks/study notes: Only converts on nonnegative child result and non-null usage pointer.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/pointer_guard.h`
Purpose: Alpha pointer-mangling/demangling macros for C and asm.  
Important symbols/config: XOR with `__pointer_chk_guard_local` or global guard depending on rtld/shared context; defines `PTR_MANGLE/DEMANGLE`.  
Dependencies/integration: used by setjmp/longjmp, fortify, and other pointer-protection sites.  
Risks/study notes: Security-critical; context-specific guard selection must stay correct.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/rt_sigaction.S`
Purpose: Signal-return trampolines and unwind metadata for Alpha signal frames.  
Important symbols/config: emits CFI for full sigcontext, defines hidden `__syscall_sigreturn` and `__syscall_rt_sigreturn`.  
Dependencies/integration: coupled with `kernel_sigaction.h` `STUB` macro and unwinder behavior.  
Risks/study notes: Unwind annotations are deliberately intricate; breakage affects backtraces/exceptions through signal handlers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/select.c`
Purpose: Versioned `select` implementation plus old `osf_select` compat entry.  
Important symbols/config: `__new_select` as `select@GLIBC_2.1`; `__select_tv32` for `GLIBC_2.0`.  
Dependencies/integration: cancellation-aware syscall path (`SYSCALL_CANCEL`).  
Risks/study notes: Mixed symbol versions must align with `Versions` and tv32 compatibility expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/setcontext.S`
Purpose: Restores context using `sigreturn` syscall path.  
Important symbols/config: `PSEUDO_PREPARE_ARGS` copies official signal mask into sigcontext before syscall; exports `setcontext`.  
Dependencies/integration: companion to `getcontext/makecontext/swapcontext`.  
Risks/study notes: Relies on kernel sigcontext layout; mask-copy step is key correctness detail.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/setfpucw.c`
Purpose: Process-startup FP control initialization (`__setfpucw`).  
Important symbols/config: converts glibc `_FPU_*` mask/rounding encoding to Alpha FPCR + software control (`__ieee_set_fp_control`).  
Dependencies/integration: ties `fpu_control.h`, `fenv_libc`, and Alpha FP syscalls together.  
Risks/study notes: Bit-conversion logic is dense; wrong mapping changes rounding/exceptions globally.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/setrlimit64.c`
Purpose: Versioned `setrlimit/setrlimit64` with old infinity constant compatibility.  
Important symbols/config: new symbols at `GLIBC_2.27`; old compat wrapper translates `OLD_RLIM64_INFINITY` before syscall.  
Dependencies/integration: mirrors `getrlimit64.c` strategy.  
Risks/study notes: Compatibility translation required for old binaries that used incorrect constant.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/settimeofday.c`
Purpose: Alpha wrapper for generic `settimeofday` with version override.  
Important symbols/config: `VERSION_settimeofday GLIBC_2.1`.  
Dependencies/integration: includes `time/settimeofday.c`.  
Risks/study notes: ABI-version pinning only.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/shlib-versions`
Purpose: Shared library ABI/SONAME version mapping for Alpha target.  
Important symbols/config: e.g., `libc=6.1`, `libm=6.1`, `ld=ld-linux.so.2`, per-library version baselines.  
Dependencies/integration: used by glibc build system for emitted SONAME/versioning.  
Risks/study notes: Changing values is an ABI-breaking release action.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/sigcontextinfo.h`
Purpose: Helper to extract PC from `ucontext_t` on Alpha.  
Important symbols/config: inline `sigcontext_get_pc` returns `ctx->uc_mcontext.sc_pc`.  
Dependencies/integration: used by signal/backtrace helpers needing architecture PC access.  
Risks/study notes: Tiny but layout-dependent on kernel ucontext definitions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/sizes.h`
Purpose: Architecture pointer-size declaration for build macros.  
Important symbols/config: `PTR_SIZE_STR "8"`.  
Dependencies/integration: used in generated headers/tests expecting pointer width metadata.  
Risks/study notes: Should always reflect Alpha LP64 model.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/statfs.c`
Purpose: `statfs` syscall wrapper.  
Important symbols/config: direct `INLINE_SYSCALL_CALL(statfs, file, buf)` with aliases.  
Dependencies/integration: filesystem stats API base path.  
Risks/study notes: Straight wrapper; compatibility mostly handled in `statfs64` path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/statfs64.c`
Purpose: `statfs64` wrapper with ENOSYS fallback conversion.  
Important symbols/config: guarded by `__ASSUME_STATFS64`; converts fields from `statfs` when needed.  
Dependencies/integration: coordinated with `kernel-features.h` and `statfs.c`.  
Risks/study notes: Same conversion correctness risk as `fstatfs64.c`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/swapcontext.S`
Purpose: `swapcontext` implementation chaining save+restore operations.  
Important symbols/config: invokes internal `__getcontext_x` then tail-calls `__setcontext`; PIC/non-PIC variants.  
Dependencies/integration: relies directly on get/setcontext assembly helpers.  
Risks/study notes: Control-flow and register conventions are delicate; profiling/PIC paths differ and must stay consistent.

