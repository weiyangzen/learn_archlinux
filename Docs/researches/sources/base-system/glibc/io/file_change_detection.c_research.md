# Research: sources/base-system/glibc/io/file_change_detection.c

Source group: `group-002350-fcfedf02d702`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/io/Makefile`
- **Purpose/role:** Subdir build manifest for glibc `io` component (headers, routines, tests, time64 variants).
- **Important config:** `routines`, `routines_no_fortify`, `tests`, `tests-time64`, symbol-specific `CFLAGS-*` (notably exception/unwind flags for syscall wrappers and traversal code).
- **Dependencies/integration:** Pulls `../Makeconfig` and `../Rules`; conditionally enables `ftwtest*.out` under `run-built-tests`.
- **Risks/study notes:** Build behavior is highly feature-macro and test-runner dependent; fortify exclusions and time64 lists are key compatibility knobs.

## `sources/base-system/glibc/io/Versions`
- **Purpose/role:** ELF symbol version script for `libc` I/O APIs.
- **Important symbols:** Versioned exports from `GLIBC_2.0` through `GLIBC_2.34`; `GLIBC_PRIVATE` internal ABI (`__fcntl_nocancel`, file-change helpers, etc.).
- **Dependencies/integration:** Must match implemented symbols/aliases across C files; governs ABI stability and back-compat.
- **Risks/study notes:** Any symbol move/removal is ABI-breaking; duplicate names across versions (e.g., `nftw`) reflect compatibility layering.

## `sources/base-system/glibc/io/access.c`
- **Purpose/role:** Generic stub for `access`.
- **Important symbols:** `__access`, `weak_alias(access)`, `libc_hidden_def`, `stub_warning`.
- **Dependencies/integration:** Validates `file` and `type` bits, otherwise returns `ENOSYS`; arch/sysdeps should override.
- **Risks/study notes:** In stub builds, callers always fail; useful for catching unsupported targets.

## `sources/base-system/glibc/io/bug-ftw1.c`
- **Purpose/role:** Regression test for `ftw("/")` path formatting/root reporting.
- **Important symbols:** `callback`, `sawroot`, limits to first 10 callbacks.
- **Dependencies/integration:** Uses `ftw`, `mtrace`, string checks on returned names.
- **Risks/study notes:** Assumes root traversal semantics and printable path format invariants.

## `sources/base-system/glibc/io/bug-ftw2.c`
- **Purpose/role:** Regression test for `ftw(".")` naming and duplicate reporting.
- **Important symbols:** `sawcur`, `sawown`, callback checks `.` and `./bug-ftw2.c`.
- **Dependencies/integration:** Uses source file presence in CWD as oracle.
- **Risks/study notes:** Sensitive to invocation directory/content; validates relative-path normalization behavior.

## `sources/base-system/glibc/io/bug-ftw3.c`
- **Purpose/role:** Permission/`EACCES` behavior test for `ftw`.
- **Important symbols:** Creates nested temp dirs, removes execute permission on parent, checks return/errno/callback suppression.
- **Dependencies/integration:** Requires non-root UID; uses `mkdtemp/chmod/ftw`.
- **Risks/study notes:** Environment-dependent (`/tmp`, permissions); intended to catch incorrect descent past inaccessible parent.

## `sources/base-system/glibc/io/bug-ftw4.c`
- **Purpose/role:** FD-leak regression test for repeated `ftw64`.
- **Important symbols:** Alternating callback return, repeated loop (128 runs), compares FD growth.
- **Dependencies/integration:** Uses `open` before/after traversal as leak proxy.
- **Risks/study notes:** Heuristic threshold (`fd2 >= fd1 + 128`) can be noisy on unusual runtimes, but catches persistent leak patterns.

## `sources/base-system/glibc/io/bug-ftw5.c`
- **Purpose/role:** Tests `nftw` with `FTW_CHDIR | FTW_ACTIONRETVAL` and immediate `FTW_STOP`.
- **Important symbols:** Callback returns `FTW_STOP`, `TEST_FUNCTION` harness.
- **Dependencies/integration:** Uses glibc test skeleton.
- **Risks/study notes:** Verifies action-return contract and early termination path.

## `sources/base-system/glibc/io/chdir.c`
- **Purpose/role:** Generic stub for `chdir`.
- **Important symbols:** `__chdir`, `weak_alias(chdir)`, `stub_warning`.
- **Dependencies/integration:** Only NULL validation then `ENOSYS`.
- **Risks/study notes:** Stub platform cannot change CWD; errno path is deliberate.

## `sources/base-system/glibc/io/chmod.c`
- **Purpose/role:** Generic stub for `chmod`.
- **Important symbols:** `__chmod`, hidden def + weak alias.
- **Dependencies/integration:** NULL check then `ENOSYS`.
- **Risks/study notes:** Permission-changing APIs unavailable unless sysdeps override.

## `sources/base-system/glibc/io/chown.c`
- **Purpose/role:** Generic stub for `chown`.
- **Important symbols:** `__chown`, hidden def, weak alias.
- **Dependencies/integration:** NULL path check; returns `ENOSYS`.
- **Risks/study notes:** Same stub caveat for ownership operations.

## `sources/base-system/glibc/io/close.c`
- **Purpose/role:** Generic stub for `close`.
- **Important symbols:** `__close`, hidden def, weak alias.
- **Dependencies/integration:** Validates `fd >= 0`; otherwise `EBADF`, else `ENOSYS`.
- **Risks/study notes:** Stub still performs errno contract checks for invalid FD.

## `sources/base-system/glibc/io/close_range.c`
- **Purpose/role:** Fallback implementation of `close_range` via iterative close.
- **Important symbols:** `__close_range`, `__getdtablesize`, `__close_nocancel_nostatus`.
- **Dependencies/integration:** Accepts only `flags==0`; loops `[first,last]` capped by maxfd.
- **Risks/study notes:** O(n) close cost; ignores individual close errors by design.

## `sources/base-system/glibc/io/closefrom.c`
- **Purpose/role:** `closefrom(lowfd)` convenience wrapper with hard-fail fallback.
- **Important symbols:** `__closefrom`, `__close_range`, `__closefrom_fallback`, `__fortify_fail`.
- **Dependencies/integration:** First tries range close to `~0U`, then fallback walker.
- **Risks/study notes:** On total failure it aborts process (`__fortify_fail`), intentionally strict.

## `sources/base-system/glibc/io/copy_file_range.c`
- **Purpose/role:** Stub `copy_file_range`.
- **Important symbols:** public `copy_file_range`, `stub_warning`.
- **Dependencies/integration:** Always `ENOSYS`.
- **Risks/study notes:** Userspace should be prepared to fallback to read/write copy.

## `sources/base-system/glibc/io/creat.c`
- **Purpose/role:** `creat` wrapper around `__open`.
- **Important symbols:** `creat(file, mode)` -> `__open(... O_WRONLY|O_CREAT|O_TRUNC ...)`.
- **Dependencies/integration:** Depends on `open` implementation for semantics/cancellation.
- **Risks/study notes:** No local validation; inherits open-path behavior.

## `sources/base-system/glibc/io/creat64.c`
- **Purpose/role:** LFS variant `creat64` wrapping `__open64`.
- **Important symbols:** `creat64`.
- **Dependencies/integration:** Mirrors `creat.c` with 64-bit open entrypoint.
- **Risks/study notes:** Behavior parity relies on `__open64` correctness.

## `sources/base-system/glibc/io/cycle-check.c`
- **Purpose/role:** Constant-memory lazy directory cycle detection helper.
- **Important symbols:** `cycle_check_init`, `cycle_check`, `CC_MAGIC`, power-of-two checkpointing.
- **Dependencies/integration:** Used by FTS lazy mode (non-tight cycle check).
- **Risks/study notes:** Detection is intentionally delayed; may process cycle nodes multiple times before reporting.

## `sources/base-system/glibc/io/cycle-check.h`
- **Purpose/role:** API/types/macros for cycle-check helper.
- **Important symbols:** `struct cycle_check_state`, `CYCLE_CHECK_REFLECT_CHDIR_UP`, `_LIBC` renaming macros.
- **Dependencies/integration:** Depends on `dev-ino.h` and `same-inode.h`; used by `fts-cycle.c`.
- **Risks/study notes:** Macro requires prior `cycle_check` call; otherwise aborts.

## `sources/base-system/glibc/io/dev-ino.h`
- **Purpose/role:** Minimal `(dev,ino)` container type.
- **Important symbols:** `struct dev_ino`, `INO_T` override hook.
- **Dependencies/integration:** Shared by cycle detection and inode identity checks.
- **Risks/study notes:** Type width depends on platform/`INO_T` macro.

## `sources/base-system/glibc/io/dup.c`
- **Purpose/role:** Stub `dup`.
- **Important symbols:** `__dup`, weak alias, `stub_warning`.
- **Dependencies/integration:** No argument validation; always `ENOSYS`.
- **Risks/study notes:** Differs from some syscalls that pre-validate `fd`; stub keeps minimal behavior.

## `sources/base-system/glibc/io/dup2.c`
- **Purpose/role:** Stub `dup2` with basic API checks.
- **Important symbols:** `__dup2`, hidden def, weak alias.
- **Dependencies/integration:** Validates nonnegative fds; `fd==fd2` returns `fd2`.
- **Risks/study notes:** `fd==fd2` success path may mask unsupported backend in stub builds.

## `sources/base-system/glibc/io/dup3.c`
- **Purpose/role:** Stub `dup3`.
- **Important symbols:** `__dup3`, hidden def.
- **Dependencies/integration:** Same checks as `dup2`; no `flags` validation in stub.
- **Risks/study notes:** Missing `flags` validation in stub could differ from full implementation behavior.

## `sources/base-system/glibc/io/euidaccess.c`
- **Purpose/role:** Stub for `euidaccess/eaccess`.
- **Important symbols:** `__euidaccess`, dual weak aliases (`euidaccess`, `eaccess`).
- **Dependencies/integration:** Validates mode bits; returns `ENOSYS`.
- **Risks/study notes:** Alias pair must remain version-script consistent.

## `sources/base-system/glibc/io/faccessat.c`
- **Purpose/role:** Stub for `faccessat`.
- **Important symbols:** validates `flag` against `AT_SYMLINK_NOFOLLOW|AT_EACCESS`, validates `fd`.
- **Dependencies/integration:** returns `ENOSYS` after parameter checks.
- **Risks/study notes:** Correct EBADF/EINVAL contracts preserved even without syscall backend.

## `sources/base-system/glibc/io/fchdir.c`
- **Purpose/role:** Stub `fchdir`.
- **Important symbols:** `__fchdir`, weak alias.
- **Dependencies/integration:** no local fd validation; always `ENOSYS`.
- **Risks/study notes:** Caller-visible behavior differs from full kernels that may return `EBADF` first.

## `sources/base-system/glibc/io/fchmod.c`
- **Purpose/role:** Stub `fchmod`.
- **Important symbols:** `__fchmod`, weak alias.
- **Dependencies/integration:** checks `fd < 0` then returns `EINVAL`, else `ENOSYS`.
- **Risks/study notes:** Uses `EINVAL` for bad fd in stub (not `EBADF`), worth noting for tests.

## `sources/base-system/glibc/io/fchmodat.c`
- **Purpose/role:** Stub `fchmodat`.
- **Important symbols:** public `fchmodat`, `libc_hidden_def`.
- **Dependencies/integration:** validates pathname/flags/fd, then `ENOSYS`.
- **Risks/study notes:** Internal hidden def means other libc code can call it directly.

## `sources/base-system/glibc/io/fchown.c`
- **Purpose/role:** Stub `fchown`.
- **Important symbols:** `__fchown`, weak alias.
- **Dependencies/integration:** fd validation then `ENOSYS`.
- **Risks/study notes:** Same bad-fd errno nuance (`EINVAL`) as `fchmod` stub.

## `sources/base-system/glibc/io/fchownat.c`
- **Purpose/role:** Stub `fchownat`.
- **Important symbols:** `fchownat` with `AT_SYMLINK_NOFOLLOW` flag check.
- **Dependencies/integration:** validates path and dirfd rules, then `ENOSYS`.
- **Risks/study notes:** Maintains AT_* semantics contract even in unsupported targets.

## `sources/base-system/glibc/io/fcntl.c`
- **Purpose/role:** Stub `fcntl`.
- **Important symbols:** compile-time guard for `__O_CLOEXEC`, `__fcntl`, hidden def.
- **Dependencies/integration:** validates fd; varargs ignored in stub path.
- **Risks/study notes:** Preprocessor `#error` enforces header/platform consistency.

## `sources/base-system/glibc/io/fcntl.h`
- **Purpose/role:** Public API header for open/fcntl/lockf/AT_* flags and type definitions.
- **Important symbols/config:** `__OPEN_NEEDS_MODE`, large-file redirects, time64 redirects, fortify include (`bits/fcntl2.h`), AT_* constants.
- **Dependencies/integration:** Central bridge among `bits/fcntl.h`, feature macros, symbol redirection ABI.
- **Risks/study notes:** Macro/redirect complexity is high; any mismatch can silently change ABI/API surface.

## `sources/base-system/glibc/io/fcntl64.c`
- **Purpose/role:** Stub LFS `fcntl64`.
- **Important symbols:** `__fcntl64`, hidden def, weak alias.
- **Dependencies/integration:** mirrors `fcntl.c` with 64-bit symbol.
- **Risks/study notes:** Same vararg-stub limitations.

## `sources/base-system/glibc/io/file_change_detection.c`
- **Purpose/role:** Helper routines for detecting file content changes using stat metadata.
- **Important symbols:** `__file_is_unchanged`, `__file_change_detection_for_stat/path/fp`.
- **Dependencies/integration:** uses `__stat64_time64`, `__fstat64_time64`, `__fileno`; exported as `GLIBC_PRIVATE`.
- **Risks/study notes:** Non-regular files marked uncachable (`size=-1`); some path errors intentionally treated as empty-file state.

## `sources/base-system/glibc/io/flock.c`
- **Purpose/role:** Stub `flock`.
- **Important symbols:** `__flock`, weak alias, stub warning.
- **Dependencies/integration:** always `ENOSYS`.
- **Risks/study notes:** Advisory-lock feature absent on stub targets.

## `sources/base-system/glibc/io/fstat.c`
- **Purpose/role:** `fstat` implemented via `__fstatat(fd, "", ..., AT_EMPTY_PATH)`.
- **Important symbols:** `__fstat`, weak alias.
- **Dependencies/integration:** relies on `AT_EMPTY_PATH` semantics and `__fstatat`.
- **Risks/study notes:** If underlying `fstatat` stubbed, this path inherits failure (`ENOSYS`).

## `sources/base-system/glibc/io/fstat64.c`
- **Purpose/role:** LFS `fstat64` via `__fstatat64(... AT_EMPTY_PATH)`.
- **Important symbols:** `__fstat64`, hidden def, weak alias.
- **Dependencies/integration:** same delegation pattern as `fstat.c`.
- **Risks/study notes:** Depends on correct 64-bit `fstatat` backend.

## `sources/base-system/glibc/io/fstatat.c`
- **Purpose/role:** Stub `fstatat`.
- **Important symbols:** `__fstatat`, weak alias, stub warning.
- **Dependencies/integration:** validates `fd`, `buf`, and only allows `AT_SYMLINK_NOFOLLOW`.
- **Risks/study notes:** Restrictive flag validation preserves API expectations.

## `sources/base-system/glibc/io/fstatat64.c`
- **Purpose/role:** Stub `fstatat64`.
- **Important symbols:** `__fstatat64`, hidden def, weak alias.
- **Dependencies/integration:** mirrors `fstatat.c` for 64-bit struct.
- **Risks/study notes:** Same stub behavior propagated to many wrappers (`fstat64`, `lstat64`).

## `sources/base-system/glibc/io/fstatfs.c`
- **Purpose/role:** Stub `fstatfs`.
- **Important symbols:** `__fstatfs`, weak alias.
- **Dependencies/integration:** always `ENOSYS`.
- **Risks/study notes:** Filesystem-type dependent optimizations elsewhere may disable when this is missing.

## `sources/base-system/glibc/io/fstatfs64.c`
- **Purpose/role:** Stub `fstatfs64`.
- **Important symbols:** `__fstatfs64`, weak alias.
- **Dependencies/integration:** LFS mirror of `fstatfs`.
- **Risks/study notes:** Same unsupported-backend caveat.

## `sources/base-system/glibc/io/fstatvfs.c`
- **Purpose/role:** Stub `fstatvfs`.
- **Important symbols:** `__fstatvfs`, weak alias, `libc_hidden_weak(fstatvfs)`.
- **Dependencies/integration:** internal callers may bind hidden weak symbol.
- **Risks/study notes:** Hidden-weak visibility can affect link-time resolution.

## `sources/base-system/glibc/io/fstatvfs64.c`
- **Purpose/role:** Stub `fstatvfs64`.
- **Important symbols:** `__fstatvfs64`, weak alias.
- **Dependencies/integration:** 64-bit variant.
- **Risks/study notes:** No additional validation; always `ENOSYS`.

## `sources/base-system/glibc/io/fts-common.c`
- **Purpose/role:** Core implementation of `fts_*` traversal (shared by normal/LFS/time64 builds).
- **Important symbols/config:** `FTS_OPEN/READ/CLOSE/SET/CHILDREN`, options (`FTS_CWDFD`, `FTS_DEFER_STAT`, cycle checks), fd ring usage, inode-sort and leaf-optimization heuristics.
- **Dependencies/integration:** Includes `cycle-check.c`, `i-ring.c`, `fts-cycle.c`; uses `openat/fstatat/readdir/dirfd/hash`.
- **Risks/study notes:** Very stateful and security-sensitive (cwd switching, symlink handling, cycle detection). Performance and correctness depend on FS-specific heuristics and macro configuration.

## `sources/base-system/glibc/io/fts-cycle.c`
- **Purpose/role:** Pluggable cycle detection backend for FTS (tight hash-based vs lazy counter-based).
- **Important symbols:** `setup_dir`, `enter_dir`, `leave_dir`, `free_dir`, `Active_dir` hash key.
- **Dependencies/integration:** Used directly by `fts-common.c`.
- **Risks/study notes:** Tight mode uses more memory but immediate detection; lazy mode can report later and sets `fts_cycle` approximately.

## `sources/base-system/glibc/io/fts.c`
- **Purpose/role:** Non-LFS wrapper that includes shared implementation when off_t != off64_t.
- **Important symbols:** conditional include of `io/fts-common.c`.
- **Dependencies/integration:** Build-time type-size gate.
- **Risks/study notes:** Behavior entirely macro-controlled; easy to miss in code search because logic lives in included C.

## `sources/base-system/glibc/io/fts.h`
- **Purpose/role:** Public FTS API/types/options definitions.
- **Important symbols:** `FTS`, `FTSENT`, option flags (`FTS_LOGICAL`, `FTS_CWDFD`, `FTS_DEFER_STAT`, etc.), status codes (`FTS_D`, `FTS_NS`, ...), large-file/time64 redirects.
- **Dependencies/integration:** Contract consumed by `fts-common.c` and user programs.
- **Risks/study notes:** ABI-struct layout is sensitive; redirects and private flags add complexity.

## `sources/base-system/glibc/io/fts64-time64.c`
- **Purpose/role:** Time64-enabled LFS specialization of FTS when `__TIMESIZE != 64`.
- **Important symbols:** macro remapping to `__fts64_*_time64`, `STRUCT_STAT=__stat64_t64`.
- **Dependencies/integration:** Reuses `fts-common.c`.
- **Risks/study notes:** Typo-like macro names (`FSTENT64_TIME64`) deserve scrutiny during maintenance.

## `sources/base-system/glibc/io/fts64.c`
- **Purpose/role:** LFS specialization and symbol-export wiring for `fts64_*`.
- **Important symbols:** `__fts64_open/close/read/set/children`, weak aliases to public names; optional alias to plain `fts_*` when offsets match.
- **Dependencies/integration:** Includes `fts-common.c` with macro renaming.
- **Risks/study notes:** Macro renaming + aliasing chain is delicate for symbol collisions.

## `sources/base-system/glibc/io/ftw-common.c`
- **Purpose/role:** Shared iterative implementation for `ftw/nftw` and LFS/time64 variants.
- **Important symbols/config:** custom frame stack state machine, `FTW_ACTIONRETVAL` handling, descriptor budget logic, known-object tree (`tsearch`) for cycle avoidance.
- **Dependencies/integration:** Uses `readdir64`, `openat`, `fstatat`, `__tdestroy`, callbacks via adapter union.
- **Risks/study notes:** Complex control flow around `FTW_CHDIR`, early exits, and descriptor exhaustion fallback (cached entry content).

## `sources/base-system/glibc/io/ftw.c`
- **Purpose/role:** Non-LFS wrapper and symbol version mapping for `nftw`.
- **Important symbols:** includes `ftw-common.c`, `versioned_symbol(__new_nftw, nftw, GLIBC_2_3_3)`, compatibility symbol for old behavior.
- **Dependencies/integration:** Active only when off_t != off64_t.
- **Risks/study notes:** Versioned dual semantics (old ignores unknown flags) are ABI-critical.

## `sources/base-system/glibc/io/ftw.h`
- **Purpose/role:** Public declarations/constants for `ftw`/`nftw`.
- **Important symbols:** callback flags (`FTW_F`, `FTW_D`, ...), nftw options (`FTW_PHYS`, `FTW_CHDIR`, ...), GNU callback return controls (`FTW_SKIP_SUBTREE`, etc.), redirects.
- **Dependencies/integration:** Coordinates with `ftw-common.c` behavior and feature macros.
- **Risks/study notes:** Feature-guarded enums and redirect macros can alter visible API per compile mode.

## `sources/base-system/glibc/io/ftw64-time64.c`
- **Purpose/role:** Time64 + LFS specialization of `ftw/nftw`.
- **Important symbols:** macro remap to `__ftw64_time64`/`__nftw64_time64`, time64 stat entrypoints.
- **Dependencies/integration:** includes `ftw-common.c`.
- **Risks/study notes:** Compatibility depends on consistent callback typedef mapping.

## `sources/base-system/glibc/io/ftw64.c`
- **Purpose/role:** LFS implementation and symbol versioning for `ftw64/nftw64`.
- **Important symbols:** `__ftw64`, `__new_nftw64`, `__old_nftw64`, weak/versioned aliases, off_t compatibility aliases.
- **Dependencies/integration:** includes `ftw-common.c` with renaming.
- **Risks/study notes:** Multiple exported aliases increase regression risk when changing internal names.

## `sources/base-system/glibc/io/ftwtest-sh`
- **Purpose/role:** End-to-end shell test orchestrating many `nftw` scenarios.
- **Important symbols/config:** tests `--phys`, `--depth`, `--chdir`, early-exit, skip-subtree/siblings; expected outputs compared via `cmp/diff`.
- **Dependencies/integration:** drives compiled `ftwtest` binary; creates temp hierarchy with symlinks/permissions.
- **Risks/study notes:** Filesystem ordering differences are partially accounted for; still environment-sensitive (`/tmp`, locale, root checks).

## `sources/base-system/glibc/io/ftwtest-time64.c`
- **Purpose/role:** Time64 test wrapper.
- **Important symbols:** simply `#include "ftwtest.c"`.
- **Dependencies/integration:** Reuses same test logic under time64 compile flags.
- **Risks/study notes:** Ensures parity, but hides distinction in a thin include layer.

## `sources/base-system/glibc/io/ftwtest.c`
- **Purpose/role:** CLI test binary for nftw behavior and callback control semantics.
- **Important symbols:** option parsing for depth/chdir/phys/early-exit/skip-*; callback emits normalized trace; CWD-before/after integrity check.
- **Dependencies/integration:** consumed by `ftwtest-sh`.
- **Risks/study notes:** Early-exit mode uses magic return `26`; test expectations rely on stable formatting.

## `sources/base-system/glibc/io/futimens.c`
- **Purpose/role:** Stub `futimens`.
- **Important symbols:** public `futimens`, `stub_warning`.
- **Dependencies/integration:** always `ENOSYS`.
- **Risks/study notes:** timestamp-update APIs unavailable on stub targets.

## `sources/base-system/glibc/io/getcwd.c`
- **Purpose/role:** Stub `getcwd`.
- **Important symbols:** `__getcwd`, weak alias `getcwd`, hidden def, dual stub warnings.
- **Dependencies/integration:** always `ENOSYS`/NULL.
- **Risks/study notes:** Impacts many higher-level routines unless sysdeps replace it.

## `sources/base-system/glibc/io/getdirname.c`
- **Purpose/role:** Implements GNU `get_current_dir_name`.
- **Important symbols:** trusts `$PWD` only if `(dev,ino)` matches `"."`, else falls back to `__getcwd(NULL,0)`.
- **Dependencies/integration:** uses `__stat64_time64`, `__strdup`, `__getcwd`.
- **Risks/study notes:** Falls back to stubbed `__getcwd` on unsupported targets; correctness hinges on stat race assumptions.

## `sources/base-system/glibc/io/getwd.c`
- **Purpose/role:** Obsolete unsafe `getwd` compatibility function.
- **Important symbols:** fixed `PATH_MAX` temp buffer, error text via `__strerror_r`, `link_warning`.
- **Dependencies/integration:** uses `__getcwd` and then `strcpy` to caller buffer.
- **Risks/study notes:** Explicitly unsafe due to unknown destination size; retained for ABI only.

## `sources/base-system/glibc/io/i-ring.c`
- **Purpose/role:** Small fixed-size ring buffer utility (used for directory fd stack in FTS).
- **Important symbols:** `i_ring_init/empty/push/pop`; abort on pop-empty.
- **Dependencies/integration:** compiled inline into `fts-common.c` under `_LIBC`.
- **Risks/study notes:** Capacity is tiny (`__I_RING_SIZE=4` in header) so overflow displaces old entries by design.

## `sources/base-system/glibc/io/lchmod.c`
- **Purpose/role:** Generic `lchmod` implemented via `fchmodat(..., AT_SYMLINK_NOFOLLOW)`.
- **Important symbols:** `lchmod`.
- **Dependencies/integration:** depends on `fchmodat` backend.
- **Risks/study notes:** On platforms without `fchmodat`, inherits stub `ENOSYS`.

## `sources/base-system/glibc/io/lchown.c`
- **Purpose/role:** Stub `lchown`.
- **Important symbols:** `__lchown`, weak alias.
- **Dependencies/integration:** path NULL check then `ENOSYS`.
- **Risks/study notes:** Ownership change on symlinks unavailable in generic build.

## `sources/base-system/glibc/io/link.c`
- **Purpose/role:** Stub `link`.
- **Important symbols:** `__link`, weak alias, stub warning.
- **Dependencies/integration:** validates both paths non-NULL, then `ENOSYS`.
- **Risks/study notes:** Hard-link creation unsupported in stub targets.

## `sources/base-system/glibc/io/linkat.c`
- **Purpose/role:** Stub `linkat` with fd/path consistency checks.
- **Important symbols:** validates `fromfd/tofd` for relative paths; returns `EBADF` on invalid dirfd cases.
- **Dependencies/integration:** no backend, returns `ENOSYS` after checks.
- **Risks/study notes:** Useful reference for expected precondition errno behavior.

## `sources/base-system/glibc/io/lockf.c`
- **Purpose/role:** Non-LFS `lockf` wrapper implemented via `__fcntl`.
- **Important symbols:** maps `F_TEST/F_ULOCK/F_LOCK/F_TLOCK` to `flock` operations.
- **Dependencies/integration:** compiled only when `off_t` differs from `off64_t`.
- **Risks/study notes:** Behavior depends entirely on `__fcntl`; if `__fcntl` is stub, lockf fails accordingly.

## `sources/base-system/glibc/io/lockf64.c`
- **Purpose/role:** LFS `lockf64` wrapper via `__fcntl64`.
- **Important symbols:** `__lockf64`, weak aliases to `lockf64` and possibly `lockf`.
- **Dependencies/integration:** uses `struct flock64`, `F_GETLK64` etc.
- **Risks/study notes:** Alias-to-`lockf` when offsets match can mask which implementation is active.

## `sources/base-system/glibc/io/lseek.c`
- **Purpose/role:** Stub `lseek` with argument validation.
- **Important symbols:** `__libc_lseek`, aliases `__lseek/lseek`, hidden def.
- **Dependencies/integration:** checks fd and `whence`, then `ENOSYS`.
- **Risks/study notes:** Maintains POSIX errno contract for invalid `whence`/fd even without syscall.

## `sources/base-system/glibc/io/lseek64.c`
- **Purpose/role:** Stub `lseek64` with same validations.
- **Important symbols:** `__libc_lseek64`, aliases.
- **Dependencies/integration:** 64-bit offset path.
- **Risks/study notes:** Same as above.

## `sources/base-system/glibc/io/lstat.c`
- **Purpose/role:** `lstat` wrapper via `__fstatat(..., AT_SYMLINK_NOFOLLOW)`.
- **Important symbols:** `__lstat`, weak alias.
- **Dependencies/integration:** delegates to `fstatat`.
- **Risks/study notes:** Inherits `fstatat` limitations/stub behavior.

## `sources/base-system/glibc/io/lstat64.c`
- **Purpose/role:** LFS `lstat64` wrapper via `__fstatat64`.
- **Important symbols:** `__lstat64`, hidden def, weak alias.
- **Dependencies/integration:** same delegation pattern.
- **Risks/study notes:** 64-bit stat wrapper only as good as `fstatat64`.

## `sources/base-system/glibc/io/mkdir.c`
- **Purpose/role:** Stub `mkdir`.
- **Important symbols:** `__mkdir`, hidden def, weak alias.
- **Dependencies/integration:** path NULL check then `ENOSYS`.
- **Risks/study notes:** Directory creation unsupported on stub targets.

## `sources/base-system/glibc/io/mkdirat.c`
- **Purpose/role:** Stub `mkdirat` with dirfd-directory validation for relative paths.
- **Important symbols:** uses `__fstat64` and `S_ISDIR` precheck.
- **Dependencies/integration:** then returns `ENOSYS`.
- **Risks/study notes:** Performs meaningful `ENOTDIR`/fd validation even without syscall backend.

## `sources/base-system/glibc/io/mkfifo.c`
- **Purpose/role:** Stub `mkfifo`.
- **Important symbols:** validates non-NULL path, then `ENOSYS`.
- **Dependencies/integration:** direct public symbol.
- **Risks/study notes:** FIFO creation unsupported in generic stub build.

## `sources/base-system/glibc/io/mkfifoat.c`
- **Purpose/role:** Stub `mkfifoat` with relative-path dirfd validation.
- **Important symbols:** `__fstat64` + `S_ISDIR` check.
- **Dependencies/integration:** returns `ENOSYS` afterward.
- **Risks/study notes:** Same validation-vs-backend split as `mkdirat`.

## `sources/base-system/glibc/io/mknod.c`
- **Purpose/role:** Thin wrapper `__mknod -> __mknodat(AT_FDCWD,...)`.
- **Important symbols:** hidden def + weak alias.
- **Dependencies/integration:** delegates entirely to `mknodat` implementation.
- **Risks/study notes:** Any behavior differences must be fixed in `mknodat`, not here.

## `sources/base-system/glibc/io/mknodat.c`
- **Purpose/role:** Stub `mknodat`.
- **Important symbols:** `__mknodat`, hidden def, weak alias, stub warning.
- **Dependencies/integration:** always `ENOSYS`.
- **Risks/study notes:** Device/special-node creation unavailable in generic build.

## `sources/base-system/glibc/io/open.c`
- **Purpose/role:** Stub `open` entrypoint with vararg mode handling and fortify companion warning.
- **Important symbols:** `__libc_open`, aliases `__open/open`, `__OPEN_NEEDS_MODE`.
- **Dependencies/integration:** validates non-NULL file; parses mode if required; returns `ENOSYS`.
- **Risks/study notes:** Preserves call-shape/vararg ABI even without backend; protects `__open_2` warning visibility.

## `sources/base-system/glibc/io/open64.c`
- **Purpose/role:** Stub `open64` equivalent.
- **Important symbols:** `__libc_open64`, strong alias `__open64`, weak alias `open64`.
- **Dependencies/integration:** same mode parsing via `__OPEN_NEEDS_MODE`.
- **Risks/study notes:** LFS callers consistently fail with `ENOSYS` on stub targets.

## `sources/base-system/glibc/io/open64_2.c`
- **Purpose/role:** `_FORTIFY_SOURCE` checked wrapper for `open64`.
- **Important symbols:** `__open64_2`, `__fortify_fail` if mode-required flags missing.
- **Dependencies/integration:** delegates to `__open64` on valid call form.
- **Risks/study notes:** Hard abort on misuse is intentional security behavior.

## `sources/base-system/glibc/io/open_2.c`
- **Purpose/role:** `_FORTIFY_SOURCE` checked wrapper for `open`.
- **Important symbols:** `__open_2`, same mode-required guard.
- **Dependencies/integration:** delegates to `__open`.
- **Risks/study notes:** Same fail-fast semantics; useful when auditing fortified call paths.

