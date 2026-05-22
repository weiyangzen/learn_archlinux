# Chunk Research Report

- Worker slot: `16`
- Chunk id: `chunk-2ad6be1e2414-00003-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.21`
- Byte range: `524288-637657`
- Method: extracted and reviewed only the exact byte range.
- Boundary notes:
  - This chunk starts mid-entry (leading fragment begins inside preprocessor-condition lines for wchar scanf declarations), so the first commit context is incomplete.
  - This chunk ends at file EOF (`637657` bytes total), so trailing context is complete for the last visible entry.

## Scope Overview

This chunk covers a dense set of glibc changes (mostly Feb 2020) across:
- dynamic loader (`elf/`),
- Linux syscall abstraction headers across many architectures,
- Hurd/HTL pthread and C11 threads work,
- NSS module interface cleanup,
- resolver change-detection and race fixes,
- y2038 internal 64-bit time APIs,
- tests, locale updates, and architecture-specific fixes.

## Visible APIs / Config / Data

### Public or externally visible API/data additions or updates
- `nss/nss.h`:
  - Adds many NSS function typedef/signature declarations and `NSS_DECLARE_MODULE_FUNCTIONS` macro support used by modules (`nss_files`, `nss_dns`, `nss_db`, `nss_compat`, `nss_hesiod`, `nss_nisplus`).
- `include/rtld-malloc.h` (new internal header) and rtld allocator entrypoints:
  - New internal loader allocator symbols and wrappers: `__rtld_malloc`, `__rtld_calloc`, `__rtld_realloc`, `__rtld_free`, `rtld_malloc`, `rtld_calloc`, `rtld_realloc`, `rtld_free`.
- `elf/elf.h`:
  - Adds `R_RISCV_IRELATIVE`; updates `R_RISCV_NUM`.
- `io/bits/statx-generic.h`:
  - Adds `STATX_ATTR_VERITY`.
- `sysdeps/unix/sysv/linux/bits/fcntl-linux.h`:
  - Introduces `RWH_WRITE_LIFE_NOT_SET` and renames from `RWF_WRITE_LIFE_NOT_SET`.
- Time/y2038 internal interfaces (`include/time.h` + Linux sysdeps):
  - New/declared internal APIs and helpers such as `__settimeofday64`, `__timespec_get64`, `__sched_rr_get_interval64`, `__timerfd_gettime64`, `__timerfd_settime64`.
  - Adds `struct __timeval64`, `__suseconds64_t`, and conversion helpers (`valid_timeval_to_timeval64`, `valid_timeval64_to_timeval`, `timeval64_to_timespec64`, `timespec64_to_timeval64`), with later alpha-specific renames for compatibility helpers.
- `support/xunistd.h` + `support/xlstat.c`:
  - Adds `xlstat` helper.

### Build/configuration surface
- `elf/Makefile`:
  - Introduces/uses `rtld-stubbed-symbols` mechanism.
- Linux syscall framework refactor:
  - `sysdeps/unix/sysv/linux/sysdep.h` centralizes `INLINE_SYSCALL`, `INTERNAL_SYSCALL_DECL`, `INTERNAL_SYSCALL_ERROR_P`, `INTERNAL_SYSCALL_ERRNO` with per-arch removals/overrides.
- Many `Makefile` test moves from `nptl` to `sysdeps/pthread` for shared pthread test coverage.
- `scripts/check-installed-headers.sh` uses `-finput-charset=ascii`.
- `scripts/build-many-glibcs.py` kernel/binutils/gdbserver updates.

### ABI/version/control-list data
- Numerous `*.abilist` and `localplt.data` changes, notably due to rtld malloc symbol export behavior and HTL symbol visibility/private moves.
- `htl/Versions` and `elf/Versions` adjusted for symbol set changes.
- Linux syscall name/number data updates (`syscall-names.list`, `arch-syscall.h` with `__NR_clone3`).

## Control Flow and Behavioral Changes

### Dynamic loader memory allocation path hardening
- Loader no longer exports `free/calloc/malloc/realloc` directly from `ld.so`.
- Control flow in loader initialization now routes allocation through dedicated rtld allocator glue and late symbol lookup (`lookup_malloc_symbol`, `__rtld_malloc_init_real`, etc.).
- `dl-lookup`, `dl-minimal`, `rtld.c`, and symbol version string helpers are coordinated to avoid public allocator symbol exposure from the loader.

### Linux syscall execution path consolidation
- Architecture-local syscall macros are removed/normalized in many headers (aarch64, alpha, arm, csky, hppa, i386, ia64, m68k, microblaze, mips, nios2, powerpc, riscv, s390, sh, sparc, x86_64).
- Common behavior moves toward centralized Linux kABI-compatible error/return handling.
- Additional per-arch fixes avoid argument-register clobbering in inlined syscall wrappers (riscv, microblaze, sparc, mips).

### Hurd/HTL pthread and C11 threading behavior changes
- Large migration of pthread and C11 threads tests/implementation from `nptl` to `sysdeps/pthread`, enabling shared coverage between thread backends.
- HTL adds/adjusts cancellation handling paths (`__pthread_testcancel`, cancellation-point support in libc paths, nanosleep cancellation point).
- Semaphore/condition/barrier/rwlock behavior corrected in HTL (interruptibility, waiter checks, one-thread barrier behavior, busy/destroy semantics, self-join deadlock return).
- Spin-lock behavior and inline exposure adjusted (move away from public-header inline leakage; add dedicated wait helper and stronger spinning semantics).

### Resolver behavior and race handling
- `resolv` changes include file-change detection metadata capture and use of new internal `file_change_detection.h`.
- `__resolv_conf_get_current` / `__resolv_conf_load` path updated to prevent race/leak scenarios (including ABA race and fd leak fixes).

### Filesystem permission behavior
- Linux `fchmodat` path gains O_PATH-based emulation for `AT_SYMLINK_NOFOLLOW`; `lchmod` implemented via `fchmodat`.
- Associated tests (`io/tst-lchmod`, `linux/tst-o_path-locks`) validate behavior.

## Key Dependencies and Coupling

- Strong coupling between:
  - `elf/*` internals, symbol versioning machinery, and rtld allocator bootstrap behavior.
  - Generic Linux syscall core header and all arch-specific `sysdep.h` implementations.
  - HTL private pthread internals (`sysdeps/htl/pthreadP.h`, `sysdeps/mach/hurd/htl/*`) and shared `sysdeps/pthread` test/implementation layout.
  - NSS module implementations and the new central declaration pattern in `nss/nss.h`.
  - Resolver config cache logic and common file-change detection utility header.
- Kernel-interface dependency updates visible in constants/syscalls for Linux 5.5-era interfaces.

## Risks and Regression Surface

- Loader allocator refactor risk:
  - Early-init allocation or symbol-resolution order bugs can break startup in subtle ways.
  - ABI/export list drift across architectures (`ld.abilist` / `localplt.data`) may cause platform-specific regressions.
- Syscall macro consolidation risk:
  - Cross-architecture inline asm constraints, error-path conventions, and register preservation differences can introduce hard-to-detect runtime bugs.
- HTL behavioral churn risk:
  - Extensive concurrent primitive behavior changes (mutex/cond/sem/barrier/rwlock/cancellation) can create deadlocks, missed wakeups, or cancellation-state edge regressions.
- NSS declaration migration risk:
  - Function-pointer typing/name refactors may expose module loading/runtime dispatch mismatches.
- y2038 internal API expansion risk:
  - Conversion helper naming transitions (especially alpha compatibility paths) may cause compatibility regressions if mixed old/new helper usage remains.

## Unresolved Cross-Chunk References

- Start-of-chunk truncation:
  - The very first visible lines are continuation fragments from an earlier entry (wchar scanf declaration conditions and redirects), so full intent/files for that commit require previous chunk(s).
- High-volume “Suppressing diff as too many files differ” entry:
  - `linux: Remove INTERNAL_SYSCALL_DECL` notes broad changes without per-file list in this chunk; full impact requires full commit diff or surrounding context.
- Broad test-move series:
  - Many entries move files between `nptl` and `sysdeps/pthread`; exact final ownership and any residual backend-specific exceptions require earlier chunks or tree inspection beyond this byte-range-only log analysis.

## Notable Themes in This Chunk

- `ld.so` symbol visibility hardening around memory allocators.
- Major Linux syscall ABI/mechanics cleanup across most supported architectures.
- Large HTL maturity push (correctness, cancellation semantics, API hygiene, test portability).
- NSS module API declaration unification.
- y2038 incremental internal API rollout and compat helper normalization.
