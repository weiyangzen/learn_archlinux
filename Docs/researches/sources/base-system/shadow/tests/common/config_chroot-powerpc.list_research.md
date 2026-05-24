# Research: sources/base-system/shadow/tests/common/config_chroot-powerpc.list

Source group: `group-005028-fe3a242be44d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/common/Makefile`
- **Purpose:** Builds fault-injection/time-mocking shared objects used by tests.
- **Important symbols/config:** `all` target enumerates `.so` artifacts; pattern rule `%.so: %.c` compiles with `gcc -W -Wall -pedantic -g ... -shared -ldl`.
- **Dependencies:** `gcc`, linker `-ldl` for `dlsym`-based interposition.
- **Integration role:** Test harness can `LD_PRELOAD` these `.so` files to force specific syscall/libc failure paths.
- **Risks:** Hardcoded `gcc`; no arch/feature detection; all modules built with same flags even when `-ldl` is unnecessary.

### `sources/base-system/shadow/tests/common/compare_file.pl`
- **Purpose:** Compares generated passwd/shadow-like files against templates while tolerating dynamic hashes and `@TODAY@`.
- **Important symbols/config:** Template markers `@TODAY@`, `@PASS_DES ...@`, `@PASS_MD5 ...@`, `@PASS_SHA256 ...@`, `@PASS_SHA512 ...@`.
- **Dependencies:** Perl runtime; `/usr/bin/openssl`; `/usr/bin/mkpasswd`; `diff`; writable `tmp/`.
- **Integration role:** Post-check validator for tests that mutate account databases and password hashes.
- **Risks:** Regex/user interpolation may behave unexpectedly with special chars; `tmp/openssl.err` temp file is fixed-name (collision/race); assumes specific external binary paths and hash options exist.

### `sources/base-system/shadow/tests/common/config.sh`
- **Purpose:** Saves/restores system config around destructive tests; prepares/cleans chroot test staging.
- **Important symbols/config:** `build_path` from `BUILD_BASE_DIR` or `git rev-parse`; functions `save_config`, `change_config`, `restore_config`, `prepare_chroot`, `clean_chroot`.
- **Dependencies:** Root privileges, `find/sed/cp/rm/rmdir/ln/mv/git`; filesystem layout under `/` and `/root/tests/common`.
- **Integration role:** Core test lifecycle utility to make host mutations reversible and to bind runtime libs/files into `tmp/root`.
- **Risks:** Operates directly on host `/etc`-style paths; assumes files like `/root/.bashrc` exist; unquoted expansions in several places; hard-link strategy can fail across filesystems.

### `sources/base-system/shadow/tests/common/config_chroot-i386.list`
- **Purpose:** Enumerates i386 runtime and PAM/shared libraries to hard-link into chroot.
- **Important symbols/config:** Absolute paths for loader, libc, libcrypt, libnsl, PAM modules.
- **Dependencies:** Exact distro path/version layout (e.g., `*-2.13.so`).
- **Integration role:** Input list consumed by `prepare_chroot`/`clean_chroot`.
- **Risks:** Very version-specific; stale on modern systems where SONAME paths differ.

### `sources/base-system/shadow/tests/common/config_chroot-powerpc.list`
- **Purpose:** PowerPC equivalent of chroot runtime library list.
- **Important symbols/config:** Absolute `powerpc-linux-gnu` loader/lib/PAM paths.
- **Dependencies:** Matching powerpc multiarch filesystem.
- **Integration role:** Architecture-specific augmentation for chrooted test execution.
- **Risks:** Same brittleness as i386 list; likely outdated ABI/library versions.

### `sources/base-system/shadow/tests/common/fopen_failure.c`
- **Purpose:** Interposes `fopen64` and forces failure for a configured path.
- **Important symbols/config:** `FAILURE_PATH` env var; `next_fopen = dlsym(RTLD_NEXT, "fopen64")`; returns `NULL` with `errno=EIO`.
- **Dependencies:** `LD_PRELOAD`, glibc symbol `fopen64`, `libdl`.
- **Integration role:** Exercises error-handling paths for file-open operations.
- **Risks:** Missing `#include <string.h>` though `strcmp` used; only hooks `fopen64` (not `fopen`); debug print to stdout may affect tests.

### `sources/base-system/shadow/tests/common/link_failure.c`
- **Purpose:** Interposes `link` and fails when `newpath` matches `FAILURE_PATH`.
- **Important symbols/config:** `FAILURE_PATH`; forced `errno=EIO`.
- **Dependencies:** `LD_PRELOAD`, `dlsym`, libc `link`.
- **Integration role:** Simulates hard-link creation failures during atomic file update logic.
- **Risks:** Path-string equality only; won’t catch same inode via alternate path/symlink.

### `sources/base-system/shadow/tests/common/log.sh`
- **Purpose:** Uniform banner/status logging helpers for shell tests.
- **Important symbols/config:** `log_start`, `log_end`, `log_status`.
- **Dependencies:** POSIX shell + `cat` heredocs.
- **Integration role:** Improves readability of CI and local test output.
- **Risks:** Cosmetic only; no timestamping or structured machine-readable output.

### `sources/base-system/shadow/tests/common/open_RDONLY_failure.c`
- **Purpose:** Interposes `open64`; fails reads (`O_RDONLY`) on `FAILURE_PATH`.
- **Important symbols/config:** `(flag & O_ACCMODE) == O_RDONLY`; `errno=EIO`.
- **Dependencies:** `LD_PRELOAD`, `open64` symbol, `libdl`.
- **Integration role:** Tests behavior when read-open of sensitive files fails.
- **Risks:** Ignores variadic mode argument handling for `O_CREAT`; only hooks `open64`.

### `sources/base-system/shadow/tests/common/open_RDWR_failure.c`
- **Purpose:** Interposes `open64`; fails read-write opens (`O_RDWR`) on `FAILURE_PATH`.
- **Important symbols/config:** `(flag & O_ACCMODE) == O_RDWR`; `errno=EIO`.
- **Dependencies:** Same as readonly variant.
- **Integration role:** Targets update/write workflows requiring RW open.
- **Risks:** Same variadic/open64-only limitations; path match is strict string compare.

### `sources/base-system/shadow/tests/common/rename_failure.c`
- **Purpose:** Interposes `rename`; fails when destination path matches `FAILURE_PATH`.
- **Important symbols/config:** `rename(old,new)` wrapper; `errno=EIO`.
- **Dependencies:** `LD_PRELOAD`, `rename`, `dlsym`.
- **Integration role:** Validates rollback/recovery for atomic replace operations.
- **Risks:** Checks only destination string; does not model partial rename side effects.

### `sources/base-system/shadow/tests/common/rmdir_failure.c`
- **Purpose:** Interposes `rmdir`; fails on configured path.
- **Important symbols/config:** `errno=EBUSY` to mimic “resource busy”.
- **Dependencies:** `LD_PRELOAD`, libc `rmdir`.
- **Integration role:** Exercises cleanup/error branches when temp-dir removal fails.
- **Risks:** Path-equality matching only; may miss equivalent paths.

### `sources/base-system/shadow/tests/common/time_0.c`
- **Purpose:** Replaces `time()` to always return Unix epoch.
- **Important symbols/config:** `time(time_t *t)` returns `0`; logs `"time 0"`.
- **Dependencies:** `LD_PRELOAD` symbol interposition.
- **Integration role:** Deterministic timestamp edge-case testing (epoch behavior).
- **Risks:** Does not write `*t` when pointer provided (diverges from common libc behavior expectations).

### `sources/base-system/shadow/tests/common/time_past.c`
- **Purpose:** Interposes `time()` and shifts current time backward by `PAST_DAYS`.
- **Important symbols/config:** `PAST_DAYS` env var; `res -= 24*60*60*time_past`; updates `*t` if non-null.
- **Dependencies:** `LD_PRELOAD`, `dlsym(RTLD_NEXT,"time")`, libc `atoi/getenv`.
- **Integration role:** Tests age/expiry logic against simulated past timestamps.
- **Risks:** Bug-prone shadowing: local `const char *past` hides global `past`, so init guard never flips; if env missing, `atoi(NULL)` is undefined/likely crash.

### `sources/base-system/shadow/tests/common/unlink_failure.c`
- **Purpose:** Interposes `unlink`; fails deletion of `FAILURE_PATH`.
- **Important symbols/config:** Forced `errno=EBUSY`.
- **Dependencies:** `LD_PRELOAD`, libc `unlink`.
- **Integration role:** Simulates file-removal failure during rotate/replace operations.
- **Risks:** Simple path string compare; no canonicalization/symlink handling.

### `sources/base-system/shadow/tests/common/unlinkat_failure.c`
- **Purpose:** Interposes `unlinkat`; fails when target inode/device matches `FAILURE_PATH` target.
- **Important symbols/config:** Captures `failure_dev/failure_ino` via `lstat(FAILURE_PATH)`; checks candidate with `fstatat`.
- **Dependencies:** `LD_PRELOAD`, `unlinkat`, `lstat/fstatat`, `libdl`.
- **Integration role:** More robust delete-failure injection than string matching, works across relative paths/dirfds.
- **Risks:** If `FAILURE_PATH` unset or `lstat` fails, code still uses uninitialized/default inode/dev sentinel values; wrapper behavior then becomes less predictable.

