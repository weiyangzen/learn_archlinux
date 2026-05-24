# Research: sources/base-system/glibc/login/programs/utmpdump.c

Source group: `group-002405-e40300376299`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/login/programs/pt_chown.c`

- **Purpose**
  - Setuid helper for `grantpt(3)`: adjusts ownership/group/mode of the slave PTY corresponding to master FD `PTY_FILENO`.
  - Also provides `--help`/`--version` text via `argp`, but normal execution path is non-interactive (`argc == 1`).

- **Important symbols / configuration**
  - `do_pt_chown()` is the core flow: `ptsname` -> `stat64` char-device check -> resolve `TTY_GROUP` -> `chown` -> `chmod`.
  - Security/behavior macros from `pty-private.h`: `PTY_FILENO`, `TTY_GROUP`, `FAIL_EBADF`, `FAIL_EINVAL`, `FAIL_EACCES`, `FAIL_ENOMEM`, `FAIL_EXEC`.
  - Build/runtime conditionals:
    - `HAVE_LIBCAP`: drops to minimal caps (`CAP_CHOWN`, `CAP_FOWNER`) when real UID differs from effective UID.
    - i18n/version wiring: `PACKAGE`, `PKGVERSION`, `VERSION`, `REPORT_BUGS_TO`, `gettext`, `textdomain`.
  - Clears inherited signal mask at startup (`sigprocmask(SIG_SETMASK, emptyset, NULL)`).

- **Dependencies**
  - PTY/account libs and syscalls: `ptsname`, `stat64`, `getgrnam`, `chown`, `chmod`, `setuid`.
  - Optional Linux capabilities: `<sys/capability.h>`, `cap_*` APIs.
  - GNU arg parsing/i18n: `argp`, `libintl`.

- **Integration role**
  - Privileged bridge used by glibc PTY allocation (`grantpt`) to safely perform operations requiring elevated rights.
  - Exposes deterministic numeric failure codes expected by caller-side logic.

- **Risks / edge cases**
  - **Privileged helper surface**: any bug here impacts setuid root path.
  - Path-based sequence (`ptsname` + `stat64` + `chown/chmod`) implies potential TOCTOU considerations, though constrained by PTY semantics.
  - If `TTY_GROUP` is missing, falls back to caller’s `getgid()`, changing expected access model.
  - CLI branch intentionally drops privileges and refuses non-root install, but still parses localized help text and can allocate memory (`asprintf`).

- **Study notes**
  - Read `pty-private.h` to map exact failure-code contract to `grantpt`.
  - Check how modern glibc enables/disables this helper (some systems rely on devpts permissions instead).
  - Verify install-time hardening (setuid bit, file ownership, capability model) in packaging scripts.

---

## `sources/base-system/glibc/login/programs/utmpdump.c`

- **Purpose**
  - Minimal dumper for utmp-like records: iterates `getutent()` and prints fixed-format lines for inspection.

- **Important symbols / configuration**
  - `print_entry(struct utmp *up)` formats: `ut_type`, `ut_pid`, `ut_id`, `ut_user`, `ut_line`, `ut_host`, timestamp (`ctime`), microseconds.
  - Uses a temporary `struct timeval temp_tv` to avoid 32/64-bit layout/format issues with `ut_tv`.
  - Optional target file via first positional argument (`utmpname(argv[1])`); otherwise default utmp source.

- **Dependencies**
  - `<utmp.h>` APIs: `utmpname`, `setutent`, `getutent`, `endutent`.
  - Time formatting: `ctime`, `struct timeval`.

- **Integration role**
  - Developer/admin diagnostic utility for login accounting files (utmp/wtmp-like), useful for debugging record contents and binary compatibility.

- **Risks / edge cases**
  - Very limited error handling: ignores failures from `utmpname`, `setutent`, read errors.
  - Output is locale/timezone dependent (`ctime`) and truncates string fields by fixed widths.
  - `ctime` is non-reentrant, acceptable here due to single-threaded utility design.

- **Study notes**
  - Compare output expectations with downstream tooling that parses `utmpdump` text.
  - Confirm struct field sizes and ABI assumptions across architectures in surrounding glibc utmp code.

