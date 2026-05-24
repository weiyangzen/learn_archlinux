# Research: sources/base-system/glibc/sysdeps/gnu/glob64-lstat-compat.c

Source group: `group-002689-27e0d35bc6b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/gnu/Makefile`
- **Purpose:** Sysdeps fragment that conditionally adds GNU-specific routines/headers by `$(subdir)` during glibc build.
- **Important symbols/config:** `sysdep_routines`, `sysdep_headers`, `librt-sysdep_routines`, `shared-only-routines`, and per-object flags like `CFLAGS-unwind-resume.c += -fexceptions -fasynchronous-unwind-tables`.
- **Dependencies:** Relies on glibc top-level make variables and subdir build orchestration (`login`, `inet`, `misc`, `csu`, `rt`, `sysvipc`).
- **Integration role:** Controls which GNU sysdeps APIs land in libc/librt and which headers are installed for those subsystems.
- **Risks:** Wrong `subdir` gating can silently drop symbols/headers; unwind routines require exception/unwind table flags for runtime correctness.
- **Study notes:** Track each listed routine/header to its source file and symbol version map to understand ABI exposure.

## FILE: `sources/base-system/glibc/sysdeps/gnu/configure`
- **Purpose:** Autoconf-generated configure fragment that sets GNU/FHS install path defaults.
- **Important symbols/config:** `libc_cv_slibdir`, `libc_cv_rtlddir`, `libc_cv_complocaledir`, `libc_cv_sysconfdir`, `libc_cv_localstatedir`, `libc_cv_rootsbindir`.
- **Dependencies:** Inputs from `prefix`, `libdir`, `sysconfdir`, `localstatedir`, and configure cache/state.
- **Integration role:** Ensures `/usr` prefix installs essential runtime bits under root-partition paths like `/lib`, `/etc`, `/var`, `/sbin`.
- **Risks:** Path override interactions can produce nonstandard runtime locations; this file is generated (`DO NOT EDIT`), so edits must happen in `configure.ac`.
- **Study notes:** Compare with installed `config.make`/configure output in a build tree to verify path resolution.

## FILE: `sources/base-system/glibc/sysdeps/gnu/configure.ac`
- **Purpose:** Source Autoconf logic for GNU sysdeps install-directory policy.
- **Important symbols/config:** `LIBC_SLIBDIR_RTLDDIR([lib],[lib])` and `/usr` case logic for sysconf/localstate/rootsbindir.
- **Dependencies:** glibc macro layer (`aclocal.m4`, `GLIBC_PROVIDES`), Autoconf generation pipeline.
- **Integration role:** Canonical source of the `configure` fragment behavior above.
- **Risks:** Macro-level changes affect loader/library install paths globally.
- **Study notes:** Prefer tracing macro expansion of `LIBC_SLIBDIR_RTLDDIR` to understand all side effects.

## FILE: `sources/base-system/glibc/sysdeps/gnu/errlist.h`
- **Purpose:** GNU errno-to-message mapping table with translator comments.
- **Important symbols/config:** `_S(errno, N_("message"))` entries guarded by `#ifdef` for platform-specific errno availability.
- **Dependencies:** `errno` macro definitions from target headers; gettext marker `N_`; consuming compilation unit defines `_S`.
- **Integration role:** Feeds `strerror`/error-message infrastructure and localization catalogs.
- **Risks:** Conditional coverage differences across platforms may change visible messages; duplicate/alias errno handling (`EWOULDBLOCK`, `EDEADLOCK`, `ENOTSUP`) must stay consistent.
- **Study notes:** Review with the file that defines `_S` to see table layout/emission and symbol-version behavior.

## FILE: `sources/base-system/glibc/sysdeps/gnu/getutmp.c`
- **Purpose:** Implements `getutmp` by copying `utmpx` to `utmp`, and aliases `getutmpx`.
- **Important symbols/config:** `assert(sizeof(struct utmp)==sizeof(struct utmpx))`, `memcpy`, `strong_alias(getutmp, getutmpx)`.
- **Dependencies:** `<utmp.h>`, `<utmpx.h>`, alias macros from glibc headers.
- **Integration role:** GNU compatibility bridge between `utmp` and `utmpx` representations.
- **Risks:** Assumes binary layout identity; assert only helps debug builds, while `memcpy` always executes in release.
- **Study notes:** Check target-specific `bits/utmpx.h` and `utmp` struct definitions for layout guarantees.

## FILE: `sources/base-system/glibc/sysdeps/gnu/getutmpx.c`
- **Purpose:** Placeholder indicating no separate implementation is needed.
- **Important symbols/config:** None; behavior is provided via alias in `getutmp.c`.
- **Dependencies:** Build/link rules must include alias object.
- **Integration role:** Keeps sysdeps source layout complete while avoiding duplicate code.
- **Risks:** If alias logic changes, this empty file can hide missing implementation until link/runtime checks.
- **Study notes:** Confirm symbol export for `getutmpx` in map/version scripts.

## FILE: `sources/base-system/glibc/sysdeps/gnu/glob-lstat-compat.c`
- **Purpose:** Builds backward-compatible `glob` variant that avoids `gl_lstat` for `GLOB_ALTDIRFUNC`.
- **Important symbols/config:** `__glob` renamed to `__glob_lstat_compat`; `GLOB_LSTAT=gl_stat`; `GLOB_ATTRIBUTE=attribute_compat_text_section`; `compat_symbol(... glob, GLIBC_2_0)`.
- **Dependencies:** `<posix/glob.c>` template inclusion, `shlib-compat.h`, symbol-versioning macros.
- **Integration role:** Preserves historical ABI/behavior for older glibc symbol versions.
- **Risks:** Macro-based source inclusion is fragile; behavior drift can occur if shared `glob.c` changes without compat expectations.
- **Study notes:** Diff this against non-compat `glob` build to isolate compatibility shims.

## FILE: `sources/base-system/glibc/sysdeps/gnu/glob64-lstat-compat.c`
- **Purpose:** 64-bit counterpart of lstat-compat glob for old `glob64` ABI.
- **Important symbols/config:** `dirent64`, `__readdir64`, `glob64_t`, `stat64`, `COMPILE_GLOB64`, `compat_symbol(... glob64, GLIBC_2_1)`.
- **Dependencies:** Same template model (`<posix/glob.c>`) plus 64-bit dirent/stat interfaces.
- **Integration role:** Maintains legacy `glob64` semantics for pre-2.27 consumers.
- **Risks:** Heavy macro remapping can introduce subtle type/API mismatches.
- **Study notes:** Verify exported symbol versions against ABI lists and test `GLOB_ALTDIRFUNC` behavior.

## FILE: `sources/base-system/glibc/sysdeps/gnu/glob64.c`
- **Purpose:** Main `glob64` implementation via macro-specialized inclusion of `posix/glob.c`.
- **Important symbols/config:** `__glob` -> `__glob64`, `glob_t` -> `glob64_t`, `stat` remapped to `stat64`, `versioned_symbol(... glob64, GLIBC_2_27)`.
- **Dependencies:** `dirent64`/`stat64`, shared template source, libc hidden/versioning macros.
- **Integration role:** Provides current `glob64` symbol and internal hidden aliasing.
- **Risks:** Template coupling means edits in shared glob core affect both 32/64 and compat variants.
- **Study notes:** Pair with `globfree64.c` and symbol map for full API lifecycle.

## FILE: `sources/base-system/glibc/sysdeps/gnu/globfree64.c`
- **Purpose:** `globfree64` specialization using shared `posix/globfree.c`.
- **Important symbols/config:** `glob_t` remapped to `glob64_t`; `libc_hidden_def(globfree64)`.
- **Dependencies:** `glob.h` types and shared globfree template.
- **Integration role:** Completes `glob64` memory management API.
- **Risks:** Must stay ABI-compatible with allocation strategy in `glob64` implementation.
- **Study notes:** Confirm no mismatch between allocation/free ownership fields in `glob64_t`.

## FILE: `sources/base-system/glibc/sysdeps/gnu/ifaddrs.c`
- **Purpose:** GNU `getifaddrs`/`freeifaddrs` implementation using ioctl-based interface enumeration.
- **Important symbols/config:** `__getifaddrs`, `__freeifaddrs`, `weak_alias` exports, helper APIs from `"ifreq.h"` (`__ifreq`, `__if_nextreq`, `__if_freereq`).
- **Dependencies:** AF_INET socket ioctls (`SIOCGIFCONF`, `SIOCGIFFLAGS`, `SIOCGIFNETMASK`, `SIOCGIFBRDADDR`, `SIOCGIFDSTADDR`) and libc internal syscall wrappers.
- **Integration role:** Supplies libc interface list API for platforms using this GNU sysdeps path.
- **Risks:** Commented limitation to IPv4 only; error path around `__ifreq` conflates “error vs none”; shown `IFF_BROADCAST` block has an unconditional brace block after failed ioctl, which appears to overwrite NULL/error handling.
- **Study notes:** Validate behavior against modern `getifaddrs` expectations (IPv6, AF_PACKET, link-layer data) and inspect whether another sysdeps overrides this on Linux.

## FILE: `sources/base-system/glibc/sysdeps/gnu/ldsodefs.h`
- **Purpose:** GNU overlay for dynamic loader ELF validation policy.
- **Important symbols/config:** `VALID_ELF_HEADER`, `VALID_ELF_OSABI`, `VALID_ELF_ABIVERSION`, `MORE_ELF_HEADER_DATA` with `ELFOSABI_GNU`.
- **Dependencies:** `<elf.h>`, `<libc-abis.h>`, inclusion chain with `#include_next <ldsodefs.h>`.
- **Integration role:** Lets rtld accept both SYSV and GNU ELF OSABI headers and enforce GNU ABI version bounds.
- **Risks:** Overly strict/lenient checks can break executable acceptance or weaken validation.
- **Study notes:** Trace where these macros are consumed in rtld startup path.

## FILE: `sources/base-system/glibc/sysdeps/gnu/rt-unwind-resume.c`
- **Purpose:** Reuses generic unwind resume implementation for librt context.
- **Important symbols/config:** `#include <unwind-resume.c>`; paired with Makefile flags enabling exceptions/unwind tables.
- **Dependencies:** Shared unwind source and compiler support for EH tables.
- **Integration role:** Ensures cancellation/unwind support in `librt` shared build.
- **Risks:** Include-based code reuse can obscure duplicate symbol/flag issues if build rules diverge.
- **Study notes:** Cross-check exported symbol name and linkage against `csu`’s `unwind-resume` object.

## FILE: `sources/base-system/glibc/sysdeps/gnu/updwtmp.c`
- **Purpose:** GNU wrapper adapting utmpx-style file names to legacy utmp/wtmp files before including common logic.
- **Important symbols/config:** `TRANSFORM_UTMP_FILE_NAME(file_name)` macro with `_PATH_UTMP "x"` / `_PATH_WTMP "x"` fallback if file absent.
- **Dependencies:** `<login/updwtmp.c>`, `_PATH_*` constants, `__access`.
- **Integration role:** Compatibility layer for systems where `utmpx` and `utmp` files are unified or renamed.
- **Risks:** Runtime `access` probe can race with file creation/removal; behavior depends on filesystem visibility/permissions.
- **Study notes:** Compare with distro file layout (`/var/run/utmp`, `/var/log/wtmp`, or replacements) when debugging account logs.

## FILE: `sources/base-system/glibc/sysdeps/gnu/utmp_file.c`
- **Purpose:** Same filename-transform wrapper pattern for utmp file handling core.
- **Important symbols/config:** Same `TRANSFORM_UTMP_FILE_NAME` macro; includes `<login/utmp_file.c>`.
- **Dependencies:** Login subsystem common source and path constants.
- **Integration role:** Normalizes file target names for GNU sysdeps behavior.
- **Risks:** Same TOCTOU and path-policy ambiguity as `updwtmp.c`.
- **Study notes:** Read alongside login core implementation to see exactly where transform macro is applied.

## FILE: `sources/base-system/glibc/sysdeps/gnu/utmpx.h`
- **Purpose:** GNU `utmpx` public header: types, constants, and function declarations.
- **Important symbols/config:** Includes `bits/utmpx.h`; GNU macros `UTMPX_FILE/WTMPX_FILE`; declarations for `setutxent/getutxent/...`, plus GNU extensions `utmpxname`, `updwtmpx`, `getutmp`, `getutmpx`.
- **Dependencies:** Feature-test macros (`__USE_GNU`), `features.h`, `sys/time.h`, target `bits/utmpx.h`.
- **Integration role:** Public API contract for user accounting database operations.
- **Risks:** API availability changes with feature macros; struct ABI depends on sysdep `bits/utmpx.h`.
- **Study notes:** Correlate with implementation files listed in `Makefile` and symbol version maps for exact visibility.

