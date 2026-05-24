# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/struct_kernel_shmid64_ds.h

Source group: `group-003189-da603c2788a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/Implies`
- Purpose: Declares sysdeps implication so Linux SPARC pulls in `sparc/nptl`.
- Important symbols/configuration: Single line `sparc/nptl`.
- Dependencies: glibc sysdeps resolver and NPTL threading layer.
- Integration role: Ensures SPARC Linux build inherits SPARC-specific pthread/NPTL behavior.
- Risks: Wrong implication would silently select incorrect thread/syscall glue.
- Study notes: Check this first when tracing why SPARC thread files are included.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/Makefile`
- Purpose: SPARC Linux subdir build rules and ABI variant selection.
- Important symbols/configuration: `abi-variants := 32 64`; conditional routine additions for `rt`, `sysvipc`, `signal`.
- Dependencies: glibc subdir build system and symbol/routine lists.
- Integration role: Injects SPARC-specific objects (`rt-sysdep`, `getshmlba`, `sigreturn_stub`) into the right libraries/subdirs.
- Risks: Subdir-guarded additions are easy to miss during refactors; can cause missing symbols only in specific libs.
- Study notes: Map each `sysdep_routines`/`librt-routines` entry to the corresponding source file.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/Versions`
- Purpose: Symbol version script for SPARC Linux `libc` and `librt`.
- Important symbols/configuration: Legacy exports for `sys_errlist`/`sys_nerr`; `aio_cancel*`; `pthread_attr_setstack*`; `__getshmlba`; `tcgetattr`/`tcsetattr` at `GLIBC_2.42`; `GLIBC_PRIVATE` `__vdso_clock_gettime`; `librt` placeholder symbol.
- Dependencies: glibc versioned symbol machinery and matching definitions in C files.
- Integration role: Preserves ABI continuity across many historical glibc releases.
- Risks: Version-node mismatches break runtime linking for old binaries.
- Study notes: Cross-check with `aio_cancel.c`, `errlist-compat-data.h`, `librt-compat.c`, and `getshmlba.c`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/a.out.h`
- Purpose: SPARC-flavored GNU `a.out` format definitions/macros.
- Important symbols/configuration: `struct exec`, `machine_type`, magic constants (`OMAGIC/NMAGIC/ZMAGIC/QMAGIC/CMAGIC`), layout/address macros (`N_TXTOFF`, `N_DATADDR`, etc.), `struct nlist`, relocation types and `struct relocation_info`.
- Dependencies: `<bits/a.out.h>` and consumers of legacy object/executable metadata.
- Integration role: Provides compatibility parsing/interpretation for old `a.out` objects on SPARC.
- Risks: Bitfields and format assumptions are arch/ABI-sensitive; misuse can corrupt parsing.
- Study notes: Treat as compatibility surface; modern ELF paths dominate but old tooling may still include this header.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/aio_cancel.c`
- Purpose: SPARC-specific `aio_cancel`/`aio_cancel64` symbol-version wrapper.
- Important symbols/configuration: `__new_aio_cancel`, `__old_aio_cancel`, inclusion of shared `rt/aio_cancel.c`, version/compat symbol exports, historical `ECANCELED=125` path for old `librt`.
- Dependencies: `<shlib-compat.h>`, `<aio.h>`, `<errno.h>`, shared RT implementation.
- Integration role: Bridges old `librt` and newer `libc` symbol layouts while keeping behavior compatible.
- Risks: Compatibility branch errors can produce wrong errno behavior for legacy binaries.
- Study notes: This file is mostly ABI plumbing around one shared implementation.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/brk_call.h`
- Purpose: Inline SPARC `brk` syscall invocation helper.
- Important symbols/configuration: Trap immediate differs by ABI (`0x6d` for `__arch64__`, else `0x10`); uses `g1=__NR_brk`, argument/result in `o0`.
- Dependencies: kernel syscall numbering and SPARC trap ABI.
- Integration role: Low-level allocator/syscall path helper for program break management.
- Risks: Incorrect trap number/register constraints would fail heap extension in subtle ways.
- Study notes: Good reference for SPARC syscall calling convention in inline asm.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/configure`
- Purpose: Generated configure fragment for SPARC Linux sysdeps.
- Important symbols/configuration: `libc_cv_gcc_unwind_find_fde=yes`; `ldd_rewrite_script=.../ldd-rewrite.sed`.
- Dependencies: top-level configure process.
- Integration role: Forces expected unwind capability and ldd rewrite behavior for SPARC.
- Risks: Generated file; manual edits are lost.
- Study notes: Real source of intent is `configure.ac`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/configure.ac`
- Purpose: Autoconf input fragment (source of above generated configure file).
- Important symbols/configuration: same two assignments as `configure`.
- Dependencies: autoconf generation pipeline.
- Integration role: Persisted configuration intent for SPARC sysdeps.
- Risks: Divergence from generated `configure` if regeneration is skipped.
- Study notes: Edit here, not in generated `configure`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/dl-cache.h`
- Purpose: SPARC-specific system-directory normalization/expansion for `ld.so.cache` handling.
- Important symbols/configuration: `add_system_dir(dir)` macro strips trailing `/lib64` to `/lib` canonical path, then also adds `/lib64` sibling when path ends in `/lib`.
- Dependencies: `add_dir` callback and generic loader cache support via `<sysdeps/generic/dl-cache.h>`.
- Integration role: Ensures both lib and lib64 directories are recognized in dynamic loader cache logic.
- Risks: String-length/path assumptions can cause directory omission if unexpected forms appear.
- Study notes: Macro rewrites search roots, not ELF metadata.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/errlist-compat-data.h`
- Purpose: Declares SPARC compatibility `sys_errlist` data sizing across glibc versions.
- Important symbols/configuration: `DEFINE_COMPAT_ERRLIST(count, version)` blocks for `GLIBC_2.0` through `GLIBC_2.16` with counts `127..136`.
- Dependencies: `<errlist-compat.h>` and `SHLIB_COMPAT`.
- Integration role: Keeps legacy binaries seeing historical errno string tables.
- Risks: Off-by-one counts affect ABI-visible `_sys_nerr`/`sys_nerr`.
- Study notes: Tied directly to version nodes listed in `Versions`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/getrlimit64.c`
- Purpose: SPARC32 wrapper selecting generic Linux `getrlimit64` code with compatibility disabled.
- Important symbols/configuration: locally redefines `SHLIB_COMPAT(a,b,c)` to `0` before including shared implementation.
- Dependencies: `<shlib-compat.h>` and `sysdeps/unix/sysv/linux/getrlimit64.c`.
- Integration role: Reuses generic logic while suppressing unneeded compat branches for this target.
- Risks: Macro override side effects if include ordering changes.
- Study notes: Classic glibc pattern: thin arch wrapper around shared source include.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/getshmlba.c`
- Purpose: Implements `__getshmlba` (shared memory low boundary address multiple) for SPARC Linux.
- Important symbols/configuration: Uses `GLRO(dl_hwcap)` and `GLRO(dl_pagesize)`; `HWCAP_SPARC_V9` and `HWCAP_SPARC_FLUSH`; returns 16K/64K/256K-or-pagesize according to CPU features/page size.
- Dependencies: `<unistd.h>`, `<sys/shm.h>`, `<ldsodefs.h>`.
- Integration role: Exposes architecture-specific SHM alignment policy, versioned in `Versions` (`GLIBC_2.16`).
- Risks: Hardware-capability interpretation errors can break SysV SHM attach alignment.
- Study notes: Runtime decision logic depends on loader-populated hwcap globals.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/kernel-features.h`
- Purpose: SPARC overrides for kernel feature assumptions derived from kernel version.
- Important symbols/configuration: Undefines many `__ASSUME_*` macros based on `__LINUX_KERNEL_VERSION`, arch width, and compat-table availability; handles clone ABI (`__ASSUME_CLONE_BACKWARDS=1`, `__ASSUME_CLONE3=0`); undefines `__NR_pause` on sparc64.
- Dependencies: `#include_next <kernel-features.h>` baseline plus glibc syscall-feature framework.
- Integration role: Gates whether glibc uses direct syscalls vs fallbacks and compat wrappers.
- Risks: Wrong assumptions cause ENOSYS regressions or wrong syscall argument ABI.
- Study notes: Central file for “what kernel/SPARC combinations glibc assumes exists”.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/kernel_sigaction.h`
- Purpose: Declares SPARC kernel sigaction layout trait.
- Important symbols/configuration: `#define HAS_SA_RESTORER 1` before including generic Linux `kernel_sigaction.h`.
- Dependencies: shared sigaction translation code.
- Integration role: Ensures struct packing/field handling matches SPARC UAPI expectations.
- Risks: Mismatch would corrupt signal handler installation semantics.
- Study notes: Tiny but ABI-critical preprocessor override.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/ldd-rewrite.sed`
- Purpose: Rewrites `RTLDLIST` in `ldd` scripts for SPARC to include both `lib` and `lib64` dynamic loaders.
- Important symbols/configuration: sed substitution building quoted pair with `\2\4` and `\264\4`.
- Dependencies: configure variable `ldd_rewrite_script`.
- Integration role: Makes `ldd` probe both 32/64-bit loader paths.
- Risks: Regex fragility if `RTLDLIST` format changes.
- Study notes: Interacts directly with `configure(.ac)` setting.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/librt-compat.c`
- Purpose: Pulls in generic librt compatibility placeholders and binds SPARC-specific old version symbol.
- Important symbols/configuration: Includes shared `librt-compat.c`; adds `compat_symbol` for `__librt_version_placeholder` at `GLIBC_2_3` when compatible range applies.
- Dependencies: shared compatibility infra and symbol version scripts.
- Integration role: Keeps removed librt symbol versions linkable after librt/libc transitions.
- Risks: Missing placeholder mapping breaks old dynamic links unexpectedly.
- Study notes: Pure ABI preservation shim.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/profil-counter.h`
- Purpose: SPARC profiling signal-counter compatibility glue.
- Important symbols/configuration: Includes generic Linux `profil-counter.h`; defines `__profil_counter_global` for old `GLIBC_2_0..2_31` compat, using `si->sigc_regs.tpc` on 64-bit and `si->si_regs.pc` on 32-bit.
- Dependencies: `<signal.h>`, `<shlib-compat.h>`, profiling hooks.
- Integration role: Maintains historical `profil_counter` symbol ABI while extracting PC from arch-specific sigcontext.
- Risks: Wrong sigcontext field selection yields invalid profiling samples.
- Study notes: Useful example of 32/64 sigcontext divergence.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/readelflib.c`
- Purpose: SPARC-specific wrapper that dispatches ELF class handling and instantiates both 32-bit and 64-bit readers.
- Important symbols/configuration: `process_elf_file` checks `EI_CLASS`; 64-bit success sets `*flag = FLAG_SPARC_LIB64|FLAG_ELF_LIBC6`; dual inclusion of `elf/readelflib.c` with `__ELF_NATIVE_CLASS` set to `32` then `64`.
- Dependencies: ELF headers/macros and generic `elf/readelflib.c`.
- Integration role: Supports dynamic loader/cache tooling that classifies SPARC libraries by ELF class/flags.
- Risks: Flag override for 64-bit libs is SPARC-specific assumption (“always libc.so.6+”).
- Study notes: Another glibc “compile same shared source twice with macro remap” pattern.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/rt-sysdep.c`
- Purpose: Minimal RT sysdep object for SPARC.
- Important symbols/configuration: Single include of `sysdep.c`.
- Dependencies: `sysdep.c` in same directory and build rules in `Makefile` (`librt-routines += rt-sysdep`).
- Integration role: Ensures librt gets needed syscall/sysdep glue object.
- Risks: Indirect inclusion can hide coupling; changes in `sysdep.c` affect librt too.
- Study notes: Build-structure file rather than independent logic.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/socket-constants-time64.h`
- Purpose: Defines SPARC compat socket option constants used by time64 compatibility paths.
- Important symbols/configuration: `COMPAT_SO_*_OLD/NEW` for timeouts and timestamps (`RCVTIMEO`, `SNDTIMEO`, `TIMESTAMP`, `TIMESTAMPNS`).
- Dependencies: Consumers in socket time64 compat code.
- Integration role: Lets glibc translate between old/new kernel socket option numbers (notably around pre-v5.1 availability).
- Risks: Constant mismatch leads to wrong `setsockopt/getsockopt` behavior.
- Study notes: Pure constants header, high ABI sensitivity.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/struct_kernel_shmid64_ds.h`
- Purpose: Defines kernel-analogous `shmid64_ds` layout for SPARC `shmctl` interactions.
- Important symbols/configuration: Split high/low time fields (`*_high` + value), IPC permissions, segment size, PIDs, attach count, reserved fields.
- Dependencies: `struct ipc_perm`, `__pid_t`, `size_t` definitions from surrounding includes.
- Integration role: Used to marshal/unmarshal SysV shared memory metadata with kernel ABI layout.
- Risks: Layout/padding mismatch breaks shmctl data correctness.
- Study notes: Verify against kernel UAPI when debugging SysV IPC compatibility.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sysdep.c`
- Purpose: Reuses PowerPC Linux `sysdep.c` implementation for SPARC path.
- Important symbols/configuration: Single include `sysdeps/unix/sysv/linux/powerpc/sysdep.c`.
- Dependencies: PowerPC sysdep source expected to be architecture-neutral enough for this usage.
- Integration role: Avoids duplicating common syscall-support code.
- Risks: Cross-arch shared source can regress SPARC if PPC-specific assumptions leak in.
- Study notes: If SPARC syscall behavior changes, inspect included PPC file impact first.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sysdep.h`
- Purpose: Core SPARC Linux syscall/vDSO/internal ABI macro layer.
- Important symbols/configuration: assembler return/register aliases; `VDSO_NAME/HASH`; vDSO symbols (`__vdso_clock_gettime`, `__vdso_gettimeofday`); `INTERNAL_SYSCALL*` macros for 0..6 args using `%o0..%o5`; `INLINE_CLONE_SYSCALL` handling SPARC clone return convention via `%o0/%o1`.
- Dependencies: generic unix/sysv/linux sysdep headers, SPARC arch sysdep header, errno helpers, syscall constants.
- Integration role: Fundamental low-level interface used across many SPARC syscalls and threading paths.
- Risks: Extremely high impact; register/clobber/errno conventions must be exact.
- Study notes: Key file for understanding SPARC-specific syscall calling sequence and clone semantics.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/termios_arch.h`
- Purpose: SPARC architectural termios parameter and legacy struct definitions.
- Important symbols/configuration: `_TERMIOS2_NCCS=19`; `_HAVE_TERMIOS2_C_CC_BEFORE_C_LINE=0`; `_HAVE_STRUCT_OLD_TERMIOS=1`; `struct old_termios` with `OLD_NCCS=17`.
- Dependencies: termios type definitions (`tcflag_t`, `cc_t`).
- Integration role: Aligns libc termios translation with SPARC kernel/user ABI, including old termios support.
- Risks: Field ordering/size mismatches directly affect ioctl termios operations.
- Study notes: Check this when diagnosing tty ioctl compatibility issues.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/xstatver.h`
- Purpose: Defines version numbers for compatibility `xstat` and `xmknod` interfaces on SPARC Linux.
- Important symbols/configuration: `_STAT_VER_*` (`OLD=1`, `SVR4=2`, `LINUX=3`, default `_STAT_VER_LINUX`); `_MKNOD_VER_*` (`LINUX=1`, `SVR4=2`, default `_MKNOD_VER_LINUX`).
- Dependencies: compatibility wrappers that dispatch by versioned stat/mknod ABI.
- Integration role: Controls which struct/ABI variant compatibility entry points use.
- Risks: Wrong constants can route calls to incompatible struct layouts.
- Study notes: Important when tracing legacy `__xstat*` and `__xmknod*` behavior.

