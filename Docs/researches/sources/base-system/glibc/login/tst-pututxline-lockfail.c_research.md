# Research: sources/base-system/glibc/login/tst-pututxline-lockfail.c

Source group: `group-002404-ad910920f0fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/login/Makefile`
- **Purpose:** Build/install rules for glibc `login` subdir (utmp/utmpx, pty, login/logout helpers, tests).
- **Key config/symbols:** `routines`, `headers`, `tests`, conditional `pt_chown` build/install (`build-pt-chown`), `libutil` compatibility handling (`have-GLIBC_2.33`), fortified exclusions (`routines_no_fortify`), PIE/capability flags for `pt_chown`.
- **Dependencies:** Top-level `Makeconfig`/`Rules`, libcap (`have-libcap`), thread library for lock-failure/cache tests.
- **Integration role:** Declares ABI-relevant objects and test matrix; keeps old `libutil` consumers working while symbols migrated to libc.
- **Risks/study notes:** Setuid `pt_chown` install path/permissions are security-sensitive; conditional branches strongly affect runtime behavior and compatibility expectations.

## `sources/base-system/glibc/login/Versions`
- **Purpose:** Symbol version script for `libc` and `libutil` namespaces in login area.
- **Key symbols:** `GLIBC_2.0/2.1/.../2.34` entries for utmp/pty/login APIs; `__libutil_version_placeholder` in `libutil`.
- **Dependencies:** `shlib-compat` machinery and Makefile compatibility logic.
- **Integration role:** Preserves ABI continuity across migration of `forkpty/login/login_tty/logout/logwtmp/openpty` from `libutil` to `libc`.
- **Risks/study notes:** Version mistakes break old binaries; verify symbol ownership and version tags whenever moving symbols between DSOs.

## `sources/base-system/glibc/login/endutxent.c`
- **Purpose:** `utmpx` wrapper for `endutent`.
- **Key symbols:** `endutxent -> __endutent`.
- **Dependencies:** `<utmp.h>`, `<utmpx.h>`, internal `__endutent`.
- **Integration role:** Keeps utmpx API mapped onto shared utmp backend.
- **Risks/study notes:** Thin wrapper; behavior entirely inherited from utmp core locking/state.

## `sources/base-system/glibc/login/forkpty.c`
- **Purpose:** Implement `forkpty`: create PTY pair then fork with child attached to slave.
- **Key symbols:** `__forkpty`, `versioned_symbol(...GLIBC_2_34)`, `compat_symbol` for old `libutil`.
- **Dependencies:** `openpty`, `login_tty`, internal `__fork/__close`.
- **Integration role:** Core PTY session helper used by terminal emulators/remote shells.
- **Risks/study notes:** Parent must receive master fd, child must successfully `login_tty`; failure paths close both fds correctly.

## `sources/base-system/glibc/login/getlogin.c`
- **Purpose:** Stub `getlogin`.
- **Key symbols:** returns `NULL`, sets `ENOSYS`, `stub_warning(getlogin)`.
- **Dependencies:** errno/unistd stubs framework.
- **Integration role:** Placeholder for platforms without implementation.
- **Risks/study notes:** Callers must treat `NULL` as unsupported, not just “no login name”.

## `sources/base-system/glibc/login/getlogin_r.c`
- **Purpose:** Stub reentrant `getlogin_r`.
- **Key symbols:** `__getlogin_r`, weak alias `getlogin_r`, hidden defs, returns `ENOSYS`.
- **Dependencies:** errno and glibc alias macros.
- **Integration role:** ABI presence with unsupported runtime behavior on some targets.
- **Risks/study notes:** Returns error code directly; callers expecting POSIX semantics should already handle this.

## `sources/base-system/glibc/login/getlogin_r_chk.c`
- **Purpose:** FORTIFY checked wrapper.
- **Key symbols:** `__getlogin_r_chk`, `__chk_fail` on `buflen > nreal`.
- **Dependencies:** `_FORTIFY_SOURCE` runtime checking path.
- **Integration role:** Hardening layer over `getlogin_r`.
- **Risks/study notes:** Must avoid fortify recursion; Makefile excludes fortified routines accordingly.

## `sources/base-system/glibc/login/getpt.c`
- **Purpose:** Stub `getpt` and `posix_openpt`.
- **Key symbols:** `__getpt/getpt`, `__posix_openpt/posix_openpt`, both `ENOSYS`.
- **Dependencies:** alias/stub framework.
- **Integration role:** API availability for non-PTY platforms.
- **Risks/study notes:** PTY stack (`openpty`, `forkpty`) depends on real implementations elsewhere for functional builds.

## `sources/base-system/glibc/login/getutent.c`
- **Purpose:** Non-reentrant `getutent` wrapper using static buffer.
- **Key symbols:** static `buffer`, `__getutent` calls `__getutent_r`, freeres alias.
- **Dependencies:** malloc, utmp APIs, `set-freeres`.
- **Integration role:** Legacy API on top of reentrant core.
- **Risks/study notes:** Static storage is process-global and not thread-safe by itself; lock safety is in lower layer.

## `sources/base-system/glibc/login/getutent_r.c`
- **Purpose:** Thread-safe wrappers for `setutent/getutent_r/pututline/endutent`.
- **Key symbols:** global `__libc_utmp_lock`; wrappers call `__libc_*` functions under lock.
- **Dependencies:** `utmp-private.h` backend and libc lock primitives.
- **Integration role:** Synchronization boundary for high-level utmp APIs.
- **Risks/study notes:** Correct lock coverage is critical to avoid file position/cache races.

## `sources/base-system/glibc/login/getutid.c`
- **Purpose:** Non-reentrant `getutid` with static buffer.
- **Key symbols:** `__getutid`, calls `__getutid_r`, freeres alias.
- **Dependencies:** malloc and reentrant core.
- **Integration role:** Legacy convenience API.
- **Risks/study notes:** Same static-buffer caveats as `getutent`.

## `sources/base-system/glibc/login/getutid_r.c`
- **Purpose:** Reentrant `getutid_r` wrapper with input validation and locking.
- **Key symbols:** validates `id->ut_type`; sets `EINVAL`; calls `__libc_getutid_r` under `__libc_utmp_lock`.
- **Dependencies:** utmp type constants, backend core.
- **Integration role:** Front-door validation before backend search.
- **Risks/study notes:** Type validation is strict and enum-range assumptions are intentionally avoided.

## `sources/base-system/glibc/login/getutline.c`
- **Purpose:** Non-reentrant `getutline` with static buffer.
- **Key symbols:** `__getutline` -> `__getutline_r`, freeres alias.
- **Dependencies:** malloc and reentrant line-search logic.
- **Integration role:** Legacy API compatibility.
- **Risks/study notes:** Shared static result pointer behavior.

## `sources/base-system/glibc/login/getutline_r.c`
- **Purpose:** Reentrant `getutline_r` lock wrapper.
- **Key symbols:** `__getutline_r` calling `__libc_getutline_r` under shared lock.
- **Dependencies:** libc lock and backend.
- **Integration role:** Thread-safe line-based lookup entrypoint.
- **Risks/study notes:** All semantics (including ESRCH behavior) come from backend function.

## `sources/base-system/glibc/login/getutmp.c`
- **Purpose:** Convert `struct utmpx` to `struct utmp`.
- **Key symbols:** field-by-field copies plus `ut_tv`.
- **Dependencies:** layout compatibility between utmp/utmpx.
- **Integration role:** Interop helper for mixed APIs.
- **Risks/study notes:** Assumes corresponding field sizes; tied to ABI layout tests.

## `sources/base-system/glibc/login/getutmpx.c`
- **Purpose:** Convert `struct utmp` to `struct utmpx`.
- **Key symbols:** zero-init destination, copy compatible fields.
- **Dependencies:** utmp/utmpx layout contract.
- **Integration role:** Reverse interop helper.
- **Risks/study notes:** Zeroing protects against garbage in fields not explicitly copied.

## `sources/base-system/glibc/login/getutxent.c`
- **Purpose:** utmpx wrapper over `__getutent`.
- **Key symbols:** cast return to `struct utmpx *`.
- **Dependencies:** shared memory layout of `utmp` and `utmpx`.
- **Integration role:** Unifies utmpx front-end with utmp backend state.
- **Risks/study notes:** Cast-based aliasing depends on identical on-disk/in-memory representation.

## `sources/base-system/glibc/login/getutxid.c`
- **Purpose:** utmpx wrapper over `__getutid`.
- **Key symbols:** cast input/output between utmpx and utmp.
- **Dependencies:** shared structure contract.
- **Integration role:** utmpx lookup path reuse.
- **Risks/study notes:** Same representation-coupling risk as other wrappers.

## `sources/base-system/glibc/login/getutxline.c`
- **Purpose:** utmpx wrapper over `__getutline`.
- **Key symbols:** cast bridge.
- **Dependencies:** utmp/utmpx compatibility.
- **Integration role:** utmpx line-lookup API reuse.
- **Risks/study notes:** Behavior and errors mirror utmp implementation.

## `sources/base-system/glibc/login/grantpt.c`
- **Purpose:** Stub `grantpt`.
- **Key symbols:** returns `-1`, `ENOSYS`, hidden def + stub warning.
- **Dependencies:** stub framework.
- **Integration role:** placeholder where kernel/pty support absent.
- **Risks/study notes:** Functional PTY stack requires target-specific override.

## `sources/base-system/glibc/login/lastlog.h`
- **Purpose:** Compatibility header exposing `struct lastlog` via `<utmp.h>`.
- **Key symbols:** include-only shim.
- **Dependencies:** `bits/utmp.h` definitions pulled through `utmp.h`.
- **Integration role:** BSD-era source compatibility.
- **Risks/study notes:** No logic; layout stability is checked in tests.

## `sources/base-system/glibc/login/libutil-compat.c`
- **Purpose:** Keep legacy `libutil` version slot occupied.
- **Key symbols:** `__libutil_version_placeholder_1`, `compat_symbol(...GLIBC_2_0)`.
- **Dependencies:** `shlib-compat`, section attributes.
- **Integration role:** Prevents accidental weak version generation after symbol migration.
- **Risks/study notes:** Pure ABI artifact; easy to overlook during refactors.

## `sources/base-system/glibc/login/login.c`
- **Purpose:** Implement `login(3)` utmp+wtmp update for current tty/session.
- **Key symbols:** helper `tty_name`, main `__login`, `__utmpname`, `__setutent/__pututline/__endutent`, `__updwtmp`, version/compat symbols.
- **Dependencies:** ttyname API, utmp backend, time/process APIs.
- **Integration role:** Standard session-record writer; bridges runtime tty to accounting files.
- **Risks/study notes:** `strncpy` may leave non-NUL-terminated fields by design/fixed-size record semantics; tty discovery fallback and allocation paths must stay robust.

## `sources/base-system/glibc/login/login_tty.c`
- **Purpose:** Make fd controlling tty and bind stdio to it.
- **Key symbols:** `__login_tty`, `__setsid`, `TIOCSCTTY` path + fallback path, EBUSY retry loops for `dup2`.
- **Dependencies:** ioctl, dup/open/close primitives.
- **Integration role:** Critical child-side step in `forkpty`.
- **Risks/study notes:** Controlling-terminal semantics are platform-sensitive; fallback path is best-effort when `TIOCSCTTY` unavailable.

## `sources/base-system/glibc/login/logout.c`
- **Purpose:** Mark utmp entry as logged out (`DEAD_PROCESS`) and timestamp it.
- **Key symbols:** `__logout`, line-based lookup via `__getutline_r`, clear name/host, `__clock_gettime64`, `__pututline`.
- **Dependencies:** utmp backend and time conversion macros.
- **Integration role:** Counterpart to `login`; updates active-session record.
- **Risks/study notes:** Returns `0/1` status instead of errno-rich API; line matching correctness is central.

## `sources/base-system/glibc/login/logwtmp.c`
- **Purpose:** Append wtmp entry describing login/logout event.
- **Key symbols:** `__logwtmp`, sets type based on `name[0]`, fills fields, `__updwtmp`.
- **Dependencies:** process/time APIs and utmp writer.
- **Integration role:** Audit trail append path.
- **Risks/study notes:** Fixed-field truncation via `strncpy` is expected by format constraints.

## `sources/base-system/glibc/login/openpty.c`
- **Purpose:** Create PTY master/slave pair, set termios/winsize, optionally return slave path.
- **Key symbols:** helper `pts_name`, `__openpty`, `TIOCGPTPEER` fast path with path fallback, version/compat symbols.
- **Dependencies:** `__getpt`, `grantpt`, `unlockpt`, `__ptsname_r`, ioctl/open/tcsetattr.
- **Integration role:** Foundation for `forkpty` and PTY utilities.
- **Risks/study notes:** Dual allocation paths and cleanup logic are delicate; if stub PTY funcs are active, this fails early.

## `sources/base-system/glibc/login/ptsname.c`
- **Purpose:** Stub `ptsname`/`ptsname_r`.
- **Key symbols:** return `NULL` / `ENOSYS`, hidden alias for `__ptsname_r`.
- **Dependencies:** stub framework.
- **Integration role:** API surface for nonfunctional targets.
- **Risks/study notes:** Upstream PTY callers must handle unsupported mode.

## `sources/base-system/glibc/login/ptsname_r_chk.c`
- **Purpose:** FORTIFY wrapper for `ptsname_r`.
- **Key symbols:** `__ptsname_r_chk` with `__chk_fail` bound check.
- **Dependencies:** checked libc path.
- **Integration role:** hardening layer.
- **Risks/study notes:** Simple pass-through after size validation.

## `sources/base-system/glibc/login/pty.h`
- **Purpose:** Public declarations for `openpty` and `forkpty`.
- **Key symbols/config:** prototypes, feature macros, dependent struct forward declarations.
- **Dependencies:** termios/ioctl headers, glibc feature system.
- **Integration role:** External API contract.
- **Risks/study notes:** ABI/API stability for long-lived consumers.

## `sources/base-system/glibc/login/pututxline.c`
- **Purpose:** utmpx wrapper to write entry.
- **Key symbols:** `pututxline -> __pututline`.
- **Dependencies:** shared struct layout.
- **Integration role:** utmpx write API unified with utmp backend.
- **Risks/study notes:** Conversion is cast-only; relies on identical binary format.

## `sources/base-system/glibc/login/setlogin.c`
- **Purpose:** Stub `setlogin`.
- **Key symbols:** returns `-1`, sets `ENOSYS`.
- **Dependencies:** stub framework.
- **Integration role:** compatibility placeholder.
- **Risks/study notes:** Feature is historically BSD-specific; unsupported on many Linux setups.

## `sources/base-system/glibc/login/setutxent.c`
- **Purpose:** utmpx wrapper for rewind/init.
- **Key symbols:** `setutxent -> __setutent`.
- **Dependencies:** utmp backend.
- **Integration role:** shared file-position lifecycle.
- **Risks/study notes:** No extra logic; thread safety comes from lower layer.

## `sources/base-system/glibc/login/tst-getlogin.c`
- **Purpose:** Validate consistency between `getlogin` and `getlogin_r`.
- **Key checks:** Handles NULL from `getlogin`; compares strings if both succeed.
- **Dependencies:** test skeleton harness.
- **Integration role:** smoke test for login-name APIs.
- **Risks/study notes:** Environment-dependent (may skip deeper checks if getlogin unavailable).

## `sources/base-system/glibc/login/tst-grantpt.c`
- **Purpose:** Verify grantpt/unlockpt error codes and valid PTMX behavior.
- **Key checks:** `EBADF` on closed fd, `EINVAL` on regular file/non-ptmx, idempotent second `unlockpt`.
- **Dependencies:** support test helpers, temp file utilities.
- **Integration role:** PTY error-semantic regression coverage.
- **Risks/study notes:** Requires functional PTY support on target runtime.

## `sources/base-system/glibc/login/tst-ptsname.c`
- **Purpose:** Exercise `ptsname_r` success and failure modes.
- **Key checks:** success on ptmx, `ERANGE` for tiny buffer, `ENOTTY` for non-PTMX descriptors.
- **Dependencies:** real `/dev/tty`, temp file operations.
- **Integration role:** validates public errno contract.
- **Risks/study notes:** Device/environment availability may alter coverage paths.

## `sources/base-system/glibc/login/tst-pututxline-cache.c`
- **Purpose:** Regression test for stale-cache handling during concurrent utmpx writes (bug 24882).
- **Key mechanics:** two processes + shared barrier; truncate/replace entry in one process while other holds cached state; ensure second write chooses correct slot.
- **Dependencies:** support namespace/shared-memory/thread helpers.
- **Integration role:** protects cache-validation logic in `__libc_pututline`.
- **Risks/study notes:** Concurrency-heavy; sensitive to locking and process-isolation semantics.

## `sources/base-system/glibc/login/tst-pututxline-lockfail.c`
- **Purpose:** Regression test for lock-upgrade failure recovery in `pututxline` (bug 24902).
- **Key mechanics:** subprocess holds read lock, main write attempt fails (`EINTR`/`EAGAIN`), subsequent write must still succeed and overwrite correctly.
- **Dependencies:** advisory locking, subprocess/barrier support.
- **Integration role:** validates consistent internal state after lock-failure path.
- **Risks/study notes:** Distinguishes transient failure from persistent desynchronization bug.

## `sources/base-system/glibc/login/tst-updwtmpx.c`
- **Purpose:** Verify `updwtmpx` append behavior and misalignment repair.
- **Key checks:** truncates misaligned tail, writes full records only, no leaked fds.
- **Dependencies:** support descriptor tracker and temp files.
- **Integration role:** guards wtmp append atomicity/integrity guarantees.
- **Risks/study notes:** Critical for log-file consistency after partial/corrupt states.

## `sources/base-system/glibc/login/tst-utmp-size-64.c`
- **Purpose:** Run size checks under `_FILE_OFFSET_BITS=64` + `_TIME_BITS=64`.
- **Key symbols:** includes `tst-utmp-size.c`.
- **Dependencies:** build flags from Makefile.
- **Integration role:** ensures time64 mode does not alter on-disk utmp layout.
- **Risks/study notes:** ABI layout guardrail for compatibility across time transitions.

## `sources/base-system/glibc/login/tst-utmp-size.c`
- **Purpose:** Static-assert expected sizes of `utmp`, `utmpx`, `lastlog`.
- **Key symbols:** `UTMP_SIZE`, `LASTLOG_SIZE` from `<utmp-size.h>`.
- **Dependencies:** compile-time assertions.
- **Integration role:** hard ABI-size contract check.
- **Risks/study notes:** Fails build immediately if struct layout drifts.

## `sources/base-system/glibc/login/tst-utmp-unsigned-64.c`
- **Purpose:** Time64 variant of unsigned-epoch test.
- **Key symbols:** includes `tst-utmp-unsigned.c`.
- **Dependencies:** 64-bit time/file-offset build mode.
- **Integration role:** verifies signedness invariants remain under time64.
- **Risks/study notes:** Prevents accidental signed-time regressions in transitional ABI modes.

## `sources/base-system/glibc/login/tst-utmp-unsigned.c`
- **Purpose:** Ensure epoch/time fields are effectively unsigned in utmp-related structs.
- **Key mechanics:** constant-expression comparisons with high-bit values; unresolved linker symbols if conditions optimize incorrectly.
- **Dependencies:** compiler optimization behavior and struct definitions.
- **Integration role:** semantic ABI guard beyond raw struct size.
- **Risks/study notes:** Clever compile/link test pattern; brittle if compiler semantics change unexpectedly.

## `sources/base-system/glibc/login/tst-utmp.c`
- **Purpose:** End-to-end functional test for utmp APIs (and utmpx via macro mode).
- **Key coverage:** init/write/read cycle, login/logout simulation, lookup by line/id/type, full-file consistency checks.
- **Dependencies:** temporary utmp file via `utmpname`, shared skeleton harness.
- **Integration role:** broad behavioral regression test for core utmp operations.
- **Risks/study notes:** Includes dual-mode macro remap for utmpx; good file to study API expectations.

## `sources/base-system/glibc/login/tst-utmpx.c`
- **Purpose:** utmpx test variant.
- **Key symbols:** `#define UTMPX` then include `tst-utmp.c`.
- **Dependencies:** macro remapping in shared test source.
- **Integration role:** guarantees parity between utmp and utmpx behavior.
- **Risks/study notes:** Any divergence likely indicates wrapper/layout incompatibility.

## `sources/base-system/glibc/login/unlockpt.c`
- **Purpose:** Stub `unlockpt`.
- **Key symbols:** returns `-1`, `ENOSYS`, stub warning.
- **Dependencies:** stub framework.
- **Integration role:** API placeholder for unsupported PTY implementations.
- **Risks/study notes:** PTY flows cannot proceed when this stub is active.

## `sources/base-system/glibc/login/updwtmp.c`
- **Purpose:** Public/internal bridge for appending utmp entry to wtmp file.
- **Key symbols:** `__updwtmp` calls `__libc_updwtmp`; optional `TRANSFORM_UTMP_FILE_NAME`.
- **Dependencies:** utmp-private backend.
- **Integration role:** stable API endpoint delegating to file-handling core.
- **Risks/study notes:** File-name transform hook is a notable customization point.

## `sources/base-system/glibc/login/updwtmpx.c`
- **Purpose:** utmpx wrapper for wtmp updates.
- **Key symbols:** `updwtmpx` casts utmpx to utmp and calls `__updwtmp`.
- **Dependencies:** shared layout contract.
- **Integration role:** unifies wtmp/wtmpx storage path.
- **Risks/study notes:** Assumes identical record representation.

## `sources/base-system/glibc/login/utmp-private.h`
- **Purpose:** Internal declarations for lockless backend operations and shared globals.
- **Key symbols:** `__libc_*` utmp functions, `__libc_utmp_file_name`, `__libc_utmp_lock`.
- **Dependencies:** libc locking and utmp types.
- **Integration role:** interface boundary between public wrappers and `utmp_file.c`.
- **Risks/study notes:** Clear separation: backend assumes caller handles external synchronization where required.

## `sources/base-system/glibc/login/utmp.h`
- **Purpose:** Public API declarations/constants for utmp operations.
- **Key symbols/config:** `UTMP_FILE/WTMP_FILE` aliases, `login/logout/logwtmp/updwtmp`, stream-like APIs (`setutent/getutent/...`), reentrant APIs under `__USE_MISC`.
- **Dependencies:** `<bits/utmp.h>`, feature macros.
- **Integration role:** user-facing contract for session accounting interfaces.
- **Risks/study notes:** API shape reflects legacy semantics (global stream state + fixed-size records).

## `sources/base-system/glibc/login/utmp_file.c`
- **Purpose:** Core backend implementing utmp/wtmp file I/O, caching, and advisory locking.
- **Key symbols:** global state (`file_fd`, `file_offset`, `last_entry`), lock timeout path (`SIGALRM`), `__libc_setutent/getut*_r/pututline/endutent/updwtmp`, cache matcher `matches_last_entry`.
- **Dependencies:** nocancel syscalls, fcntl locks, `utmp-equal.h`, shared globals from `utmp-private.h`.
- **Integration role:** authoritative data-path for all utmp/utmpx wrappers.
- **Risks/study notes:** Most critical file: lock ordering, cache validation, partial-write rollback, misalignment truncation, and alarm/signal interaction are all subtle concurrency/integrity surfaces.

## `sources/base-system/glibc/login/utmpname.c`
- **Purpose:** Switch active utmp file path (process-global).
- **Key symbols:** `__libc_utmp_file_name`, default path `_PATH_UTMP`, `__utmpname` with lock + `__libc_endutent`.
- **Dependencies:** shared lock and backend close/reset.
- **Integration role:** testability and alternate-database support.
- **Risks/study notes:** Memory ownership transitions (default static vs strdup/free) are carefully managed under lock.

## `sources/base-system/glibc/login/utmpxname.c`
- **Purpose:** utmpx alias for `utmpname`.
- **Key symbols:** `utmpxname -> __utmpname`.
- **Dependencies:** utmp backend naming logic.
- **Integration role:** keeps utmp/utmpx file-selection behavior identical.
- **Risks/study notes:** Thin wrapper; all semantics/errors come from `__utmpname`.

