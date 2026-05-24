# Research: sources/base-system/util-linux/login-utils/sulogin-consoles.c

Source group: `group-009275-1488ececbe6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/login-utils/sulogin-consoles.c`
- **Purpose:** Detects real console device(s) for `sulogin`, builds a `struct console` list, and optionally mounts minimal `/proc` and `/dev` in emergency boot contexts.
- **Important symbols/config:** `detect_consoles()` (top-level resolver), `append_console()`, `scandev()`, Linux-specific detectors (`detect_consoles_from_proc/sysfs/cmdline/tiocgdev`), `emergency_do_mounts()/emergency_do_umounts()`. Compile-time gates: `__linux__`, `TIOCGDEV`, `USE_SULOGIN_EMERGENCY_MOUNT`, `HAVE_LIBSELINUX`.
- **Dependencies:** util-linux infra (`c.h`, `list.h` via header, `ttyutils` data types), libc I/O/syscalls, `/proc` + `/sys` kernel interfaces, `/dev` scanning, ioctl APIs (`VT_GETSTATE`, `TIOCGDEV`).
- **Integration role:** Feeds `sulogin.c` with ordered consoles and reconnect decision; central for multi-console prompt behavior in single-user/emergency mode.
- **Risks:** Heavy environment dependence (missing `/proc`, `/sys`, devtmpfs), multiple fallback paths can diverge by kernel/userspace setup, and emergency `mknod`/symlink creation is privileged and side-effectful. Console identity may be ambiguous on unusual tty stacks.
- **Study notes:** Read `detect_consoles()` top-down first, then each Linux detector in order. Track return codes (`0/1/2/<0`) because they control fallback behavior.

### `sources/base-system/util-linux/login-utils/sulogin-consoles.h`
- **Purpose:** Public interface and console state model for sulogin console detection/management.
- **Important symbols/config:** `struct console` fields (`tty`, `fd`, `flags`, `cp`, `tio`, SELinux context pointers), flags `CON_SERIAL`, `CON_NOTTY`, `CON_EIO`; APIs `detect_consoles()`, `emergency_do_mounts()`, `emergency_do_umounts()`.
- **Dependencies:** `list.h`, `ttyutils.h`, `termios`, std integer/types.
- **Integration role:** Shared contract between detection logic (`sulogin-consoles.c`) and login flow (`sulogin.c`).
- **Risks:** Flag semantics are implicit; misuse of `fd`/`flags` lifecycle can break terminal handling.
- **Study notes:** Treat this as the canonical data-flow map for console objects throughout sulogin.

### `sources/base-system/util-linux/login-utils/sulogin.8.adoc`
- **Purpose:** User/admin-facing manual for `sulogin` behavior and options.
- **Important symbols/config:** Documents `-e/--force`, `-p/--login-shell`, `-t/--timeout`, and `SUSHELL`/`sushell`.
- **Dependencies:** AsciiDoc includes (`man-common/*`), translation hooks (`po4a`, translation include).
- **Integration role:** Defines expected operational/security semantics, especially around locked-root + `--force`.
- **Risks:** Security-sensitive wording for `--force`; docs must stay aligned with code path that permits shell without password in damaged/locked-account cases.
- **Study notes:** Cross-check prompt and locked-account behavior against `doprompt()` and main auth loop in `sulogin.c`.

### `sources/base-system/util-linux/login-utils/sulogin.c`
- **Purpose:** Implements single-user authentication flow, tty preparation, password prompt/read/verify, and root shell exec.
- **Important symbols/config:** `getrootpwent()` (normal + manual passwd/shadow fallback), `tcinit()/tcfinal()` terminal shaping, `getpasswd()` raw input path with timeout, `sushell()` environment + exec, signal handlers, `main()` multi-console fork orchestration. Feature gates: `HAVE_LIBSELINUX`, `USE_PLYMOUTH_SUPPORT`, `TIOCGSERIAL`, `KDGKBMODE`, `USE_SULOGIN_EMERGENCY_MOUNT`.
- **Dependencies:** libc auth APIs (`getpwnam`, `getspnam`, `crypt`), tty ioctls/termios, util-linux helpers (`env`, `strutils`, `ttyutils`, i18n), optional SELinux + Plymouth.
- **Integration role:** Core single-user login binary; consumes console list from `detect_consoles()` and enforces root-auth gate before shell.
- **Risks:** Complex signal/process/tty state machine; small ordering mistakes can leave broken controlling tty or zombie children. Password parsing/validation includes legacy hash assumptions. Recovery mode (`-e`) weakens auth by design and is physically-security dependent.
- **Study notes:** Best reading order: `main()` control flow, then auth (`getrootpwent`/`getpasswd`), then tty lifecycle (`tcinit`/`setup`/`tcfinal`), then SELinux overlays.

### `sources/base-system/util-linux/login-utils/utmpdump.1.adoc`
- **Purpose:** Manual for dumping/undumping utmp/wtmp records.
- **Important symbols/config:** Options `-f`, `-o`, `-r`; notes about format instability and timestamp-format change since v2.28.
- **Dependencies:** AsciiDoc manpage scaffold/includes.
- **Integration role:** Sets user expectations: debugging-oriented tool, reverse mode compatibility caveats.
- **Risks:** Docs explicitly warn `-r` is format-sensitive and not robust for routine ops; easy misuse for production log surgery.
- **Study notes:** Pair with parser assumptions in `utmpdump.c` (`gettok`, timestamp parsing) to understand why warning exists.

### `sources/base-system/util-linux/login-utils/utmpdump.c`
- **Purpose:** Converts binary utmpx records to human-readable lines and can reconstruct records (`--reverse`); supports follow mode.
- **Important symbols/config:** `print_utline()`, `dump()`, `undump()`, `gettok()`, timestamp helpers `strtotime()`/`strtousec()`, optional `follow_by_inotify()` with `HAVE_INOTIFY_INIT`.
- **Dependencies:** `utmpx`, network address conversion (`inet_ntop/pton`), util-linux time/i18n/close helpers, optional inotify.
- **Integration role:** Diagnostic utility for login accounting files (`utmp`/`wtmp`) in login-utils suite.
- **Risks:** Reverse parser is intentionally brittle (delimiter-based, malformed-line unsafe assumptions). Format drift across versions/timezones can corrupt reconstructed timestamps.
- **Study notes:** Treat output as semi-stable debug format, not strict interchange format. Verify timestamp expectations (UTC ISO-8601 with subseconds) when scripting.

### `sources/base-system/util-linux/login-utils/vipw.8.adoc`
- **Purpose:** Manual for `vipw`/`vigr` safe editing workflow with lock semantics.
- **Important symbols/config:** `EDITOR` environment override; describes lock-and-edit model and shadow-file follow-up behavior at high level.
- **Dependencies:** AsciiDoc includes/translations.
- **Integration role:** Operational guide for privileged passwd/group edits via this toolchain.
- **Risks:** Minimal options doc means behavior relies on convention; admins may overlook shadow follow-up prompt behavior.
- **Study notes:** Compare with `vipw.c` flow: lock, temp copy, external editor, atomic replace, optional shadow edit prompt.

### `sources/base-system/util-linux/login-utils/vipw.c`
- **Purpose:** Implements `vipw`/`vigr`: lock passwd/group db, edit temp file, validate change occurred, preserve backup/context, replace original.
- **Important symbols/config:** `pw_init()`, `pw_tmpfile()`, `pw_edit()`, `pw_write()`, `edit_file()`, shared error exit `pw_error()`. Uses `program_invocation_short_name` to switch `vipw` vs `vigr`.
- **Dependencies:** passwd lock APIs (`lckpwdf/ulckpwdf`), util-linux file copy/stream/i18n helpers, optional SELinux context copy, external editor via `EDITOR`.
- **Integration role:** Safety wrapper around direct editing of `/etc/passwd`, `/etc/group`, and optionally shadow counterparts.
- **Risks:** Editor invocation is sensitive to `EDITOR` formatting (space-containing commands are not robustly tokenized for `execlp`). Runtime depends on lock correctness and atomic rename semantics; interrupted flows rely on cleanup path.
- **Study notes:** Focus on file lifecycle: open+lock original, clone to temp, edit, detect no-op, chmod policy (`0644` vs `0400`), backup link, rename commit, unlock.

