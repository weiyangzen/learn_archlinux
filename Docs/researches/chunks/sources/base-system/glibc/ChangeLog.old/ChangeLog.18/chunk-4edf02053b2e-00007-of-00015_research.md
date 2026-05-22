# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk: `chunk-4edf02053b2e-00007-of-00015`
- Byte range: `1572864-1835008`
- Approximate period covered by visible entries in this chunk: `2015-02-11` back to `2014-09-12`.
- This report is strictly based on visible ChangeLog text in this byte slice only.

## What This Chunk Contains
- High density of platform and ABI work in `sysdeps/*` (dominant directory), especially:
  - Linux syscall wrapper refactors (`syscalls.list` migrations, weak/hidden alias cleanups).
  - Multiarch/IFUNC tuning for `powerpc`, `i386`, `x86_64`, `s390`, `sparc`, `tile`, `aarch64`, `mips`.
  - Loader/rtld symbol visibility and startup path cleanup.
- Large NPTL/threading work:
  - Cancellation, low-level locks/futex integration, `pthread_create`/`createthread` refactor, setxid/signal handling, lock elision on powerpc, C11 atomics adoption.
- Math/fenv/soft-fp sweep:
  - Hidden alias conversion (`__fe*`, `__feraiseexcept`, etc.) across many architectures.
  - Behavior fixes (e.g., `sincos*` errno handling for infinities, underflow/soft-fp exception precision).
- Resolver/NSS/iconv/locale maintenance:
  - Linknamespace cleanup using internal aliases.
  - `resolv` parser safety and bounds fixes.
  - `strxfrm_l` caching rework.
- Build/config infrastructure changes:
  - `IS_IN` / `MODULE_NAME` macro model transition.
  - Toolchain/version checks (`gcc`, `bison`, `autoconf`, `texinfo`) and `--disable-werror` option.

## Visible APIs, Config, and Data Changes

### Public/externally observable API behavior
- Math errno behavior:
  - `__sincos`, `sincosf`, `sincosl` variants updated to set `errno=EDOM` for infinite arguments (BZ #15467), with tests added.
- POSIX/sysconf exposure updates:
  - `getconf`/`sysconf` tables generated from new `posix-conf-vars` flow; `_SC_REGEX_VERSION` returns `-1`; `_POSIX_IPV6` and `_POSIX_RAW_SOCKETS` added to `getconf` vars.
- Signal/thread behavior:
  - `pthread_sigmask` behavior and reserved RT signal handling reworked; several tests conditioned on `SIGCANCEL`, `SIGSETXID`, `SA_SIGINFO` availability.
- Wordexp security semantics:
  - `wordexp` (`WRDE_NOCMD`) hardened to return `WRDE_CMDSUB` instead of permitting command substitution execution (BZ #17625).
- Shared memory naming behavior:
  - `shm_open`/`shm_unlink` path generation centralized via `SHM_GET_NAME`, adding stricter error mapping and name construction behavior.

### Symbol namespace/aliasing model (ABI-facing internals)
- Broad renaming from legacy `__libc_*` entry names to canonical internal names and hidden/weak aliasing patterns, including (examples):
  - `waitpid` path: `__libc_waitpid -> __waitpid`.
  - `readv/writev`: `__libc_readv/__libc_writev -> __readv/__writev`.
  - `creat`: `__libc_creat -> creat` alias updates.
  - `inet` and `if_*` families moved to `__inet_*`, `__if_*` hidden/weak forms.
  - many fenv entry points switched to `__fe*` hidden patterns.
- This is primarily internal symbol hygiene, but it affects ABI glue, interposition behavior, and linknamespace compliance tests.

### Config/build system changes
- New/changed configure and build toggles:
  - `--disable-werror` introduced.
  - minimum toolchain/version checks updated repeatedly (`gcc`, `autoconf`, `bison`, `texinfo`).
- Macro model migration:
  - `NOT_IN_libc`/`IS_IN_*` patterns replaced by generalized `IS_IN(...)`, `IS_IN_LIB`, and `MODULE_NAME` plumbing.
- ABI name generation flow:
  - `lib-names` and `soversions` generation rules moved/restructured, including per-ABI `ld.so` soname handling.

### Data and table updates
- `elf/elf.h` additions for Nios II and MIPS ABI flags/relocations.
- `localplt.data` updates/removals across architectures.
- Locale and translation data refreshes (`po/*.po`, `locale` metadata such as ISO language additions).

## Control Flow and Execution Path Changes

### Dynamic linker / rtld
- Startup and relocation path edits:
  - `RTLD_START` and `_dl_start_user` assembly-level callsite fixes (`@PLT`/`@PLTPC` cleanup).
  - Hidden symbol usage (`rtld_hidden_*`) replaces older internal indirection macros (`INTDEF/INTUSE`).
  - `dl-load` verification path gains `elf_machine_reject_phdr_p` hook for platform-specific ELF rejection.
- TLS/dtv flow:
  - `_dl_resize_dtv` extraction and call-site integration; additional DTV resizing in TLS allocation paths.

### Thread creation/lifecycle
- `pthread_create`/`createthread` split and responsibility shift:
  - synchronization/reporting/thread count bookkeeping moved out of lower-level `create_thread` into caller-side orchestration.
  - explicit handling of failure cleanup, `setxid` futex wake, and event reporting.
- Cancellation and syscall wrappers:
  - architecture sysdep cancel paths normalized; many syscall wrappers shifted to ANSI prototypes.

### Locking and atomics
- C11-like atomic API introduced in `include/atomic.h` and propagated to per-arch atomic headers.
- low-level lock/futex code paths consolidated and assembly lock files removed for some architectures (e.g., SH path removals).
- powerpc lock elision pipeline introduced/expanded (new fields in pthread lock structs, new elision files and configuration).

### Math/fenv path normalization
- broad conversion of `fe*` entry points to hidden `__fe*` internals with weak aliases and architecture-private inline hooks.
- soft-fp control flow around exceptions/NaN/subnormal handling changed:
  - refined invalid-exception taxonomy,
  - denorm-zero behavior controls,
  - underflow trapping semantics in extension paths,
  - comparison macros gain explicit exception parameter.

## Dependencies and Coupling
- Strong coupling between:
  - `sysdeps/*/syscalls.list` and corresponding wrapper source deletion/addition.
  - `include/*` prototypes and hidden alias declarations used by call-site conversions.
  - `Makeconfig`/`Makerules` and generated headers/scripts (`libc-modules.h`, `posix-conf-vars.h`, `gnu/lib-names.h`).
- Architecture-specific changes are coordinated with central headers and tests (frequent cross-directory lockstep updates).
- Tests are often updated in same entries to validate behavior regressions (`libm-test.inc`, NPTL tests, stdio/libio tests, resolver tests).

## Risk Assessment From This Chunk

### High-risk areas
- Loader/rtld and symbol-visibility rewrites:
  - subtle startup/linking regressions possible across ABIs and static/shared combinations.
- Syscall wrapper migration to `syscalls.list`:
  - potential ABI/version-script mismatches and incorrect alias versioning if any architecture missed parity.
- NPTL locking/cancellation/creation refactors:
  - races, deadlocks, cancellation edge conditions, and signal interaction regressions are plausible.
- Soft-fp/fenv broad macro and exception behavior changes:
  - architecture-specific floating-point exception semantics may diverge unexpectedly.

### Medium-risk areas
- Resolver/NSS internal alias transitions (`__inet_*`, `__if_*`, `__fgets_unlocked`) and parser bounds changes.
- locale/intl merges and refactors (e.g., gettext sync) impacting behavior subtly under specific locales.

### Lower-risk areas
- Formatting/prototype modernizations and warning-suppression build fixes.
- Translation updates and pure documentation updates.

## Security-Relevant Notes Visible in Chunk
- Explicit CVE-linked fix:
  - `CVE-2012-3406` in `vfprintf` (large specs array moved to heap) with regression tests added.
- `wordexp` `WRDE_NOCMD` hardening to prevent command substitution execution path.
- `shm_open`/`shm_unlink` path/error handling changes that reduce unsafe edge behavior.
- Multiple bounds and warning-related fixes in resolver/libio paths, some hinting at prior undefined behavior risks.

## Bug IDs Referenced in This Chunk
- Very high volume of BZ references (106 unique visible in this slice), including examples:
  - `#15467`, `#16009`, `#16617`, `#16657`, `#16852`, `#17266`, `#17370`, `#17371`, `#17581`, `#17625`, `#17653`, `#17668`, `#17722`, `#17723`, `#17724`, `#17748`, `#17806`, `#17912`, `#17949`, and many others.

## Unresolved / Cross-Chunk References
- This chunk begins mid-entry (`-11 Joseph Myers ...`) and therefore depends on prior chunk context for:
  - exact date header and potential preceding bullets of the opening entry.
- This chunk contains many “moved to ... here / removed file” transitions that likely span earlier or later chunks for full rationale and complete before/after state.
- Several broad infrastructure migrations (`IS_IN`, `INTDEF/INTUSE` removals, syscalls-list unification, soft-fp macro sweeps) are partially visible here; full audit requires adjacent chunks to verify completion across all affected architectures/files.
- End of chunk stops at 2014-09-12 entry region; continuation details are expected in the next chunk.

## Practical Takeaway
- This slice captures a major stabilization and internal ABI-hygiene phase before glibc 2.21-era release work, with concentrated risk in rtld, NPTL, syscall wrapper generation, and cross-arch math/soft-fp behavior.
- Any downstream archaeology should prioritize:
  1. loader/rtld symbol visibility commits,
  2. NPTL creation/cancellation refactors,
  3. syscalls.list migrations for legacy wrappers,
  4. soft-fp exception semantic changes.
