# Research: sources/base-system/openssh-portable/openbsd-compat/regress/opensslvertest.c

Source group: `group-004287-7ea0ccfca784`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `openbsd-compat/regress/Makefile.in`
- **Purpose:** Builds and runs the OpenBSD-compat regression binaries for portability shims (`closefrom`, `snprintf`, `strdup`, `strtonum`, OpenSSL version compatibility, `utimensat`).
- **Important symbols/config:** Autoconf substitutions (`@CC@`, `@CFLAGS@`, `@CPPFLAGS@`, `@LDFLAGS@`, `@LIBS@`, `@CHANNELLIBS@`, `@EXEEXT@`), `TESTPROGS`, `LIBCOMPAT=../libopenbsd-compat.a`, `LIBSSH=../../libssh.a`.
- **Build/link behavior:** Generic `.c:` suffix rule links each test against both compat/static SSH libs plus platform libs; `t-exec` runs newly built prerequisites via `$?`.
- **Integration role:** Test harness for validating that compatibility-layer functions behave correctly on non-OpenBSD targets before/alongside wider OpenSSH runtime use.
- **Risks:** `$?` in `t-exec` means only out-of-date prerequisites run; depending on invocation, this can skip some tests. Linking statically to local archives can mask issues that would appear with shared/system variants.
- **Study notes:** Confirm what `all: t-exec ${OTHERTESTS}` resolves to in generated `Makefile`; `OTHERTESTS` likely injected by configure/platform conditionals.

## `openbsd-compat/regress/closefromtest.c`
- **Purpose:** Verifies `closefrom(int lowfd)` closes descriptors from `lowfd` upward and leaves lower descriptors usable.
- **Important symbols/config:** `NUM_OPENS=10`, `fail()`, `/dev/null` fixture, two `closefrom` calls (`closefrom(fds[max])` and `closefrom(fds[0])`).
- **Dependencies:** `closefrom` implementation from compat layer; POSIX fd syscalls (`open/read/close`).
- **Integration role:** Guards process-sanitization behavior used by daemon/session paths that must close inherited FDs safely.
- **Risks:** Early `exit(0)` on open failure marks “can’t test” as pass; can hide platform breakage. Uses `/dev/null` availability assumption.
- **Study notes:** Test checks coarse behavior only; no coverage for sparse fd tables or very high fd values.

## `openbsd-compat/regress/opensslvertest.c`
- **Purpose:** Table-driven validation of `ssh_compatible_openssl(headerver, libver)` policy across OpenSSL version families.
- **Important symbols/config:** `struct version_test`, `version_tests[]` with expected allow/deny decisions for 1.0.1, 1.1.1, 3.0.1 patterns; conditional `#ifdef WITH_OPENSSL`.
- **Dependencies:** External function `ssh_compatible_openssl` (from OpenSSH/OpenSSL integration code), OpenSSL-style packed version numbers.
- **Integration role:** Enforces startup/runtime compatibility gate to prevent running with unsupported ABI/API version combinations.
- **Risks:** Hard-coded expectations can lag upstream OpenSSL policy changes; test silently no-ops when `WITH_OPENSSL` is unset.
- **Study notes:** Notable policy shift encoded: OpenSSL 3.x allows broader minor/fix compatibility than 1.0/1.1 test cases.

## `openbsd-compat/regress/snprintftest.c`
- **Purpose:** Checks `snprintf`/`vsnprintf` semantics needed by portable code: truncation NUL-termination, bounded reads, and return value contract.
- **Important symbols/config:** `BUFSZ=2048`, `x_snprintf()` wrapper for `vsnprintf`, `failed` accumulator.
- **Dependencies:** libc `snprintf/vsnprintf`, `malloc`, `strcmp`, `memset`.
- **Integration role:** Detects broken libc formatting behavior that compat layer or higher-level code may rely on for safe string handling.
- **Risks:** Assumes C99-like return semantics; exotic/libc-legacy behavior may fail even if project has workarounds elsewhere.
- **Study notes:** The `%.*s` case is specifically probing over-read resistance with unterminated source buffers.

## `openbsd-compat/regress/strduptest.c`
- **Purpose:** Minimal sanity checks for `strdup` correctness and allocation success.
- **Important symbols/config:** `test(const char *a)` duplicates and compares; `fail` global used as exit status.
- **Dependencies:** libc/compat `strdup`, `strcmp`, `free`.
- **Integration role:** Confirms baseline string duplication primitive expected by broader portable code.
- **Risks:** Very light coverage; no stress, OOM-path validation beyond null return check, or non-ASCII/large input cases.
- **Study notes:** `test("\0")` is effectively equivalent to `test("")` in C string terms; included as explicit edge-case intent.

## `openbsd-compat/regress/strtonumtest.c`
- **Purpose:** Validates `strtonum` parsing, bounds enforcement, and error signaling (`errstr` via non-NULL `q`).
- **Important symbols/config:** Platform compatibility remaps for `LLONG_MAX/MIN` (`LONGLONG_*`, `LONG_LONG_*`), `test(p, lb, ub, ok)`.
- **Dependencies:** compat-provided `strtonum`; standard integer limit macros.
- **Integration role:** Ensures robust numeric parsing utility used in security-sensitive config/runtime input handling.
- **Risks:** Only checks accept/reject via `errstr` nullness, not exact error category strings (`invalid`, `too small`, `too large`).
- **Study notes:** Includes critical overflow boundary vectors around signed 64-bit min/max and invalid bound order (`lb > ub`).

## `openbsd-compat/regress/utimensattest.c`
- **Purpose:** Tests `utimensat` compat behavior for normal file timestamp updates and symlink `AT_SYMLINK_NOFOLLOW` handling.
- **Important symbols/config:** `TMPFILE`, `TMPFILE2`, fallback `#ifndef AT_SYMLINK_NOFOLLOW`, explicit `int utimensat(...)` declaration, `cleanup()/fail()`.
- **Dependencies:** filesystem syscalls (`open/stat/rename/symlink/unlink`), `utimensat` (native or compat shim), `timespec`.
- **Integration role:** Verifies timestamp-setting API used by file-transfer/update paths behaves safely across platforms lacking full POSIX support.
- **Risks:** Atime and nanosecond-precision checks are compiled out (`#if 0`), so precision regressions can slip. Symlink test accepts “fail or no-follow” behavior rather than strict POSIX symlink timestamp update.
- **Study notes:** Commentary documents intentional compat limitation: when `NOFOLLOW` cannot be honored fully, preferred behavior is to avoid mutating target file.

